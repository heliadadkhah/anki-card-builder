# Anki Claude

Add study cards to Anki from Claude Code. This repository is a project-local skill: it turns user prompts into structured Anki notes and sends them through AnkiConnect.

Scripts live in `./scripts/`. Design references live in `./docs/design/CARD_PRESETS.md` and `./docs/design/card-template.md`. User config lives in `./config.json` and is gitignored.

## Activate When

Activate when the user:

- types `/anki ...` or `/setup`
- asks to add something to Anki
- provides study prompts, concepts, questions, comparisons, or short lists for memorization

## Mode Detection

Check whether setup already exists:

```bash
ls ./config.json 2>/dev/null && echo EXISTS || echo MISSING
```

- `EXISTS`: continue in add-card mode
- `MISSING`: run setup mode

Also run setup mode if the user asks to reconfigure, reset, or change the card style.

## Setup Mode

### 1. Check AnkiConnect

```bash
python3 ./scripts/check_anki.py
```

If unavailable, tell the user to open Anki, install AnkiConnect (`2055492159`), restart Anki, and try again.

### 2. Fetch Decks

```bash
python3 ./scripts/get_decks.py
```

### 3. Collect Setup Inputs

Ask the user:

- what they study
- how many examples each card should include
- whether explanations should match the subject language or always be in English

Extract subjects from their answer, then map each subject to an Anki deck. Also collect a fallback deck.

Write `config.json` in this shape:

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

### 4. Style Selection

Read `./docs/design/CARD_PRESETS.md` and ask the user how they want the cards to feel. Pick three matching presets, generate three preview HTML files, and open them:

```bash
python3 ./scripts/preview.py \
  .claude-design/card-previews/preview-a.html \
  .claude-design/card-previews/preview-b.html \
  .claude-design/card-previews/preview-c.html
```

Use the chosen style to generate `templates/custom.json`.

### 5. Create Or Update The Note Type

```bash
python3 ./scripts/create_model.py --template custom
```

## Add-Card Mode

### 1. Load Config

Read `./config.json` and extract:

- `subject_decks`
- `fallback_deck`
- `note_type`
- `examples_count`
- `explanation_language`

### 2. Check AnkiConnect

```bash
python3 ./scripts/check_anki.py
```

### 3. Ensure Note Type Exists

```bash
python3 ./scripts/get_models.py
```

If the configured note type is missing and `templates/custom.json` exists, recreate it:

```bash
python3 ./scripts/create_model.py --template custom
```

If both the note type and `templates/custom.json` are missing, tell the user to run `/setup`.

### 4. Parse Input

Treat each user item as one card prompt.

Supported patterns:

- single term
- `term: supplied answer`
- `term - supplied answer`
- question
- comparison
- phrase or sentence
- comma-separated or bulleted short lists

Do not over-split comparisons or natural-language prompts.

### 5. Route To A Deck

Infer the subject from the user request and map it through `subject_decks`. Use `fallback_deck` if there is no clear match.

### 6. Generate Note Content

Generate:

- `Prompt`: the front of the card
- `Answer`: concise answer or explanation
- `Breakdown`: structure, grammar, steps, distinctions, formulas, or key notes
- `Example1..3`: examples, contexts, or supporting cases

`Breakdown` should stay useful across domains. For languages it can include grammar; for technical topics it can include structure, formulas, cases, or heuristics; for history it can include timeline or significance.

### 7. Add Notes

Send JSON to:

```bash
python3 ./scripts/add_notes.py
```

Each note should look like:

```json
[
  {
    "deckName": "Programming::Python",
    "prompt": "CAP theorem",
    "answer": "A distributed system can guarantee at most two of consistency, availability, and partition tolerance during a partition.",
    "breakdown": "Consistency: all nodes see the same write\nAvailability: every request receives a response\nPartition tolerance: system continues despite network splits",
    "example1": "Dynamo-style systems often prefer AP tradeoffs.",
    "example2": "Traditional relational setups often optimize for CA until partitions matter.",
    "example3": "A real network split forces a distributed system to choose between C and A.",
    "tags": ["claude-added"]
  }
]
```
