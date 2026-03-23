#!/usr/bin/env python3
"""Fetch all note type names from Anki."""
import json, sys, urllib.request

ANKI_URL = "http://localhost:8765"

def main():
    data = json.dumps({"action": "modelNames", "version": 6}).encode()
    req = urllib.request.Request(ANKI_URL, data=data,
                                 headers={"Content-Type": "application/json"})
    resp = json.loads(urllib.request.urlopen(req, timeout=5).read())
    print(json.dumps(sorted(resp.get("result", []))))

if __name__ == "__main__":
    main()
