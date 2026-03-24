#!/usr/bin/env python3
"""
Add study notes to Anki via AnkiConnect.

Reads a JSON array of note objects from stdin:
  [
    {
      "deckName":   "German",
      "prompt":     "einhalten",
      "answer":     "...",
      "breakdown":  "...",
      "example1":   "...",
      "example2":   "...",
      "example3":   "...",
      "noteType":   "Anki Claude",   (optional, defaults to "Anki Claude")
      "tags":       ["claude-added"] (optional)
    },
    ...
  ]

Prints a JSON result to stdout:
  {
    "results": [
      {"prompt": "einhalten", "status": "added",     "noteId": 1234567890},
      {"prompt": "aufhoeren", "status": "duplicate"},
      {"prompt": "lernen",    "status": "error",      "error": "..."}
    ],
    "summary": {"added": 1, "duplicates": 1, "errors": 0}
  }
"""
import json, sys, urllib.request, urllib.error

ANKI_URL = "http://localhost:8765"

def post(payload):
    data = json.dumps(payload).encode()
    req  = urllib.request.Request(ANKI_URL, data=data,
                                  headers={"Content-Type": "application/json"})
    return json.loads(urllib.request.urlopen(req, timeout=10).read())

def note_to_anki(note):
    prompt = note.get("prompt", note.get("word", ""))
    answer = note.get("answer", note.get("definition", ""))
    breakdown = note.get("breakdown", note.get("grammar", ""))
    return {
        "deckName":  note["deckName"],
        "modelName": note.get("noteType", "Anki Claude"),
        "fields": {
            "Prompt":     prompt,
            "Answer":     answer,
            "Breakdown":  breakdown,
            "Example1":   note.get("example1", ""),
            "Example2":   note.get("example2", ""),
            "Example3":   note.get("example3", ""),
        },
        "options": {
            "allowDuplicate": False,
            "duplicateScope": "deck",
        },
        "tags": note.get("tags", ["claude-added"]),
    }

def add_single(note):
    """Add one note; returns (status, note_id_or_none, error_or_none)."""
    anki_note = note_to_anki(note)
    try:
        r = post({"action": "addNotes", "version": 6,
                  "params": {"notes": [anki_note]}})
        if r.get("error"):
            err = str(r["error"])
            if "duplicate" in err.lower():
                return "duplicate", None, None
            return "error", None, err
        result_list = r.get("result", [None])
        note_id = result_list[0] if result_list else None
        if note_id is None:
            return "duplicate", None, None
        return "added", note_id, None
    except Exception as e:
        return "error", None, str(e)

def add_batch(notes):
    """Try batch add; on any error fall back to per-note submission."""
    anki_notes = [note_to_anki(n) for n in notes]
    try:
        r = post({"action": "addNotes", "version": 6,
                  "params": {"notes": anki_notes}})
        # Batch succeeded — map results
        if not r.get("error"):
            result_ids = r.get("result", [])
            out = []
            for i, note in enumerate(notes):
                nid = result_ids[i] if i < len(result_ids) else None
                prompt = note.get("prompt", note.get("word", ""))
                if nid is None:
                    out.append({"prompt": prompt, "status": "duplicate"})
                else:
                    out.append({"prompt": prompt, "status": "added", "noteId": nid})
            return out
    except Exception:
        pass

    # Batch failed (likely a duplicate in the mix) — fall back one-by-one
    out = []
    for note in notes:
        status, nid, err = add_single(note)
        entry = {"prompt": note.get("prompt", note.get("word", "")), "status": status}
        if nid:  entry["noteId"] = nid
        if err:  entry["error"]  = err
        out.append(entry)
    return out

def main():
    raw = sys.stdin.buffer.read().decode("utf-8")
    notes = json.loads(raw)

    if not isinstance(notes, list):
        print(json.dumps({"error": "Input must be a JSON array of note objects"}))
        sys.exit(1)

    results = add_batch(notes)

    summary = {"added": 0, "duplicates": 0, "errors": 0}
    for r in results:
        s = r["status"]
        if   s == "added":     summary["added"]      += 1
        elif s == "duplicate": summary["duplicates"]  += 1
        else:                  summary["errors"]      += 1

    print(json.dumps({"results": results, "summary": summary}, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
