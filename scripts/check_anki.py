#!/usr/bin/env python3
"""Verify AnkiConnect is reachable."""
import json, sys, urllib.request, urllib.error

ANKI_URL = "http://localhost:8765"

def main():
    try:
        data = json.dumps({"action": "version", "version": 6}).encode()
        req = urllib.request.Request(ANKI_URL, data=data,
                                     headers={"Content-Type": "application/json"})
        resp = json.loads(urllib.request.urlopen(req, timeout=3).read())
        print(json.dumps({"ok": True, "version": resp.get("result")}))
        sys.exit(0)
    except Exception as e:
        print(json.dumps({"ok": False, "error": str(e)}))
        sys.exit(1)

if __name__ == "__main__":
    main()
