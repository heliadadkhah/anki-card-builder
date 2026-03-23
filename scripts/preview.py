#!/usr/bin/env python3
"""
Generate HTML previews for all available templates and open them in the browser.

Usage:
  python3 scripts/preview.py              # open all templates
  python3 scripts/preview.py notebook     # open a specific template
"""
import json, os, subprocess, sys, tempfile

BASE_DIR       = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATES_DIR  = os.path.join(BASE_DIR, "templates")

SAMPLE = {
    "word":       "aufschnappen",
    "definition": "(v.) Ein Wort oder eine Information beiläufig aufnehmen — meist durch Mithören.",
    "grammar":    "Infinitiv:    aufschnappen\nPräsens:      ich schnappe auf · er schnappt auf\nPräteritum:   ich schnappte auf\nPartizip II:  aufgeschnappt\nHilfsverb:    haben\nTrennbar:     ja  (auf|schnappen)",
    "example1":   "Ich habe das Wort irgendwo <b>aufgeschnappt</b>. <em>I picked up that word somewhere.</em>",
    "example2":   "Kinder <b>schnappen</b> neue Wörter erstaunlich schnell <b>auf</b>. <em>Children pick up new words amazingly fast.</em>",
    "example3":   "Sie hat im Büro ein Gerücht <b>aufgeschnappt</b>. <em>She overheard a rumor at the office.</em>",
}

def build_html(tmpl, sample=SAMPLE):
    back = tmpl["back"]
    back = back.replace("{{Word}}",       sample["word"])
    back = back.replace("{{Definition}}", sample["definition"])
    back = back.replace("{{Grammar}}",    sample["grammar"])
    back = back.replace("{{Example1}}",   sample["example1"])
    back = back.replace("{{Example2}}",   sample["example2"])
    back = back.replace("{{Example3}}",   sample["example3"])

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{tmpl['display_name']}</title>
  <style>{tmpl['css']}</style>
</head>
<body class="card">{back}</body>
</html>"""

def load_template(name):
    path = os.path.join(TEMPLATES_DIR, f"{name}.json")
    with open(path, encoding="utf-8") as f:
        return json.load(f)

def list_templates():
    return sorted(
        f[:-5] for f in os.listdir(TEMPLATES_DIR)
        if f.endswith(".json") and not f.startswith("_")
    )

def main():
    requested = sys.argv[1:]
    names = requested if requested else list_templates()
    labels = "ABCDEFGHIJ"

    print(f"\nOpening {len(names)} preview(s):\n")
    for i, name in enumerate(names):
        try:
            tmpl = load_template(name)
        except FileNotFoundError:
            print(f"  ✗ Template '{name}' not found")
            continue

        html = build_html(tmpl)
        out  = os.path.join(tempfile.gettempdir(),
                            f"anki-claude-preview-{labels[i]}-{name}.html")
        with open(out, "w", encoding="utf-8") as f:
            f.write(html)

        subprocess.Popen(["open", out])
        print(f"  {labels[i]} — {tmpl['display_name']}: {tmpl['description']}")

    print()

if __name__ == "__main__":
    main()
