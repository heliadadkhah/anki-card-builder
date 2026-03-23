#!/usr/bin/env python3
"""Create (or update) the Anki Claude note type using a template file."""
import json, os, sys, urllib.request

ANKI_URL  = "http://localhost:8765"
BASE_DIR  = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def post(payload):
    data = json.dumps(payload).encode()
    req  = urllib.request.Request(ANKI_URL, data=data,
                                  headers={"Content-Type": "application/json"})
    return json.loads(urllib.request.urlopen(req, timeout=5).read())

def load_template(template_id):
    path = os.path.join(BASE_DIR, "templates", f"{template_id}.json")
    if not os.path.exists(path):
        available = [f[:-5] for f in os.listdir(os.path.join(BASE_DIR, "templates"))
                     if f.endswith(".json")]
        print(json.dumps({"ok": False, "error": f"Template '{template_id}' not found. Available: {available}"}))
        sys.exit(1)
    with open(path, encoding="utf-8") as f:
        return json.load(f)

def model_exists(name):
    r = post({"action": "modelNames", "version": 6})
    return name in r.get("result", [])

def create_or_update(tmpl, note_type_name):
    css   = tmpl["css"]
    front = tmpl["front"]
    back  = tmpl["back"]

    if model_exists(note_type_name):
        # Update existing model's styling and templates
        post({"action": "updateModelStyling", "version": 6,
              "params": {"model": {"name": note_type_name, "css": css}}})
        post({"action": "updateModelTemplates", "version": 6,
              "params": {"model": {"name": note_type_name,
                                   "templates": {"Card 1": {"Front": front, "Back": back}}}}})
        return False  # already existed
    else:
        post({"action": "createModel", "version": 6, "params": {
            "modelName": note_type_name,
            "inOrderFields": tmpl["fields"],
            "css": css,
            "cardTemplates": [{"Name": "Card 1", "Front": front, "Back": back}]
        }})
        return True  # freshly created

def main():
    import argparse
    parser = argparse.ArgumentParser(description="Create or update an Anki Claude note type")
    parser.add_argument("--template",  required=True, help="Template id (e.g. notebook)")
    parser.add_argument("--note-type", default="Anki Claude", help="Note type name in Anki")
    args = parser.parse_args()

    tmpl    = load_template(args.template)
    created = create_or_update(tmpl, args.note_type)
    print(json.dumps({"ok": True, "created": created, "note_type": args.note_type,
                      "template": args.template}))

if __name__ == "__main__":
    main()
