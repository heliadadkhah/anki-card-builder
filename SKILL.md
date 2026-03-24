---
name: anki
description: >
  Add study cards to Anki via AnkiConnect. Handles first-time setup, subject to
  deck routing, generated card content, and visual template selection.
---

# Anki Claude

Add study cards to Anki from Claude Code. One command, any subject the user can explain clearly.

## Base Directory

The skill directory is provided at invocation time. Set:

```bash
SKILL_DIR=<PATH>
```

All scripts and reference files are relative to that directory.

## Mode Detection

```bash
ls "$SKILL_DIR/config.json" 2>/dev/null && echo EXISTS || echo MISSING
```

- `EXISTS`: add-card mode
- `MISSING`: setup mode

Also use setup mode if the user asks to reconfigure, reset, or change card styling.

## Setup Mode

### 1. Check AnkiConnect

```bash
python3 "$SKILL_DIR/scripts/check_anki.py"
```

### 2. Fetch Decks

```bash
python3 "$SKILL_DIR/scripts/get_decks.py"
```

### 3. Collect Config

Ask the user:

- what they study
- how many examples each card should include
- whether explanations should match the subject language or always be in English

Extract subjects and map each one to a deck. Also ask for a fallback deck.

Write `config.json` as:

```json
{
  "version": 2,
  "preset_name": "<chosen preset name>",
  "note_type": "Anki Claude",
  "examples_count": 3,
  "explanation_language": "match",
  "subject_decks": {
    "german": "German",
    "chemistry": "Science::Chemistry"
  },
  "fallback_deck": "Default",
  "tags": ["claude-added"]
}
```

### 4. Choose A Style

Read `docs/design/CARD_PRESETS.md`, generate three previews, then open them:

```bash
python3 "$SKILL_DIR/scripts/preview.py" \
  "$SKILL_DIR/.claude-design/card-previews/preview-a.html" \
  "$SKILL_DIR/.claude-design/card-previews/preview-b.html" \
  "$SKILL_DIR/.claude-design/card-previews/preview-c.html"
```

Write the selected template to `templates/custom.json`.

### 5. Create The Note Type

```bash
python3 "$SKILL_DIR/scripts/create_model.py" --template custom
```

## Add-Card Mode

### 1. Load Config

Read `config.json` and use:

- `subject_decks`
- `fallback_deck`
- `note_type`
- `examples_count`
- `explanation_language`

### 2. Check AnkiConnect

```bash
python3 "$SKILL_DIR/scripts/check_anki.py"
```

### 3. Ensure Note Type Exists

```bash
python3 "$SKILL_DIR/scripts/get_models.py"
```

If the note type is missing and `templates/custom.json` exists:

```bash
python3 "$SKILL_DIR/scripts/create_model.py" --template custom
```

### 4. Parse Input

Each item becomes one card.

Common forms:

- single term
- `prompt: supplied answer`
- question
- comparison
- sentence or phrase
- short comma-separated list

### 5. Generate Structured Content

For each item, produce:

- `Prompt`
- `Answer`
- `Breakdown`
- `Example1`
- `Example2`
- `Example3`

Interpret `Breakdown` broadly:

- language learning: grammar, conjugation, usage notes
- STEM: formulas, steps, constraints, classifications
- history: dates, actors, significance, timeline
- interview prep: distinctions, edge cases, tradeoffs

### 6. Route To Deck

Infer the subject from user intent and map it with `subject_decks`. Fall back to `fallback_deck`.

### 7. Add Notes

Send notes to:

```bash
python3 "$SKILL_DIR/scripts/add_notes.py"
```

Payload shape:

```json
[
  {
    "deckName": "History",
    "prompt": "When did the Thirty Years' War start?",
    "answer": "The war began in 1618 with the Bohemian Revolt.",
    "breakdown": "Start: 1618\nImmediate trigger: Defenestration of Prague\nMain context: religious and political conflict in the Holy Roman Empire",
    "example1": "1618 marks the beginning of the conflict.",
    "example2": "The Peace of Westphalia in 1648 ended the war.",
    "example3": "The conflict expanded far beyond Bohemia.",
    "tags": ["claude-added"]
  }
]
```
