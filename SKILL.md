---
name: anki
description: >
  Add vocabulary flashcards to Anki via AnkiConnect. Triggers on /anki,
  "add to anki", "push to anki", "make anki cards", or any list of words/phrases
  to study. Handles first-time setup automatically. Supports any language,
  flexible input formats, and multiple visual templates.
---

# Anki Claude

Add vocabulary cards to Anki from Claude Code. One command, any language.

---

## Phase 0 — Locate skill directory & detect mode

The skill's base directory is shown in the invocation header as
`Base directory for this skill: <PATH>`. All scripts and config live there.
Set `SKILL_DIR=<PATH>` for use in every subsequent command.

**Check for `config.json`:**
```bash
ls "$SKILL_DIR/config.json" 2>/dev/null && echo EXISTS || echo MISSING
```

- File exists → **Add Mode** (Phase 2)
- File missing → **Setup Mode** (Phase 1)

Also enter Setup Mode if the user says "setup", "reconfigure", or "reset".

---

## Phase 1 — Setup Wizard (first time only)

### Step 1.1 — Check AnkiConnect

```bash
python3 "$SKILL_DIR/scripts/check_anki.py"
```

If `ok` is false, stop and show:

> **AnkiConnect not found.**
> 1. Open **Anki** on your computer.
> 2. Go to **Tools → Add-ons → Get Add-ons** and enter code `2055492159`.
> 3. Restart Anki, then try `/anki` again.

### Step 1.2 — Fetch existing decks

```bash
python3 "$SKILL_DIR/scripts/get_decks.py"
```

Save the deck list — you'll need it to validate user choices in the next step.

### Step 1.3 — Ask setup questions

Use the AskUserQuestion tool with **all questions in a single call**:

**Q1 — Languages** (multiSelect: true):
"Which languages are you studying?"
Options: German, Spanish, French, Italian, Portuguese, Japanese, Mandarin, Arabic, English vocabulary, Other

**Q2 — Fallback deck** (single):
"Which deck should cards go into when no language matches?"
Options: Default, plus each deck from Step 1.2 (up to 4 most common ones)

**Q3 — Examples count** (single):
"How many example sentences per card?"
Options: 2, 3 (Recommended), 4

**Q4 — Definition language** (single):
"How should definitions be written?"
Options:
- "In the word's own language (Recommended)" — German definition for German words
- "Always in English" — all definitions in English

After the user answers, for each selected language ask a follow-up:
"Which Anki deck should [Language] cards go into?"
Show the deck list from Step 1.2 as options.

### Step 1.4 — Show template previews

```bash
python3 "$SKILL_DIR/scripts/preview.py"
```

This opens all templates in the browser. Then ask the user:
"Which template do you prefer? (A / B / C or the template name)"

Available templates (read by scanning `$SKILL_DIR/templates/*.json`):
- **A — Notebook**: Cream background, Bodoni Moda serif, colored tab accents
- **B — Dark Botanical**: Dark background, Cormorant Garamond, warm gold accents
- **C — Swiss Modern**: White background, Archivo Black, bold red accent bar

### Step 1.5 — Create the note type

```bash
python3 "$SKILL_DIR/scripts/create_model.py" --template <chosen_template>
```

### Step 1.6 — Save config.json

Write `$SKILL_DIR/config.json` using the Write tool with this structure:

```json
{
  "version": 1,
  "template": "<chosen_template>",
  "note_type": "Anki Claude",
  "examples_count": <2|3|4>,
  "definition_language": <"target"|"english">,
  "language_decks": {
    "<lowercase_language>": "<deck_name>",
    ...
  },
  "fallback_deck": "<deck_name>",
  "tags": ["claude-added"]
}
```

### Step 1.7 — Confirm

Tell the user setup is complete, show a summary of their config, and remind them:
> You can reconfigure at any time with `/anki setup`.

---

## Phase 2 — Add Cards (normal use)

### Step 2.1 — Load config

Read `$SKILL_DIR/config.json`. Extract `language_decks`, `fallback_deck`,
`note_type`, `examples_count`, and `definition_language`.

### Step 2.2 — Check AnkiConnect

```bash
python3 "$SKILL_DIR/scripts/check_anki.py"
```

Stop with install instructions if it fails (same as Step 1.1).

### Step 2.3 — Check note type exists

```bash
python3 "$SKILL_DIR/scripts/get_models.py"
```

If `"Anki Claude"` (or `config.note_type`) is not in the list, recreate it:

```bash
python3 "$SKILL_DIR/scripts/create_model.py" --template <config.template>
```

### Step 2.4 — Parse the input

The input is flexible. Each item becomes **one card**. Do not split or over-parse.

| Format | Front | Back |
|---|---|---|
| Single word | `ephemeral` | generate |
| `word: definition` | `ephemeral` | use supplied definition |
| `word — translation` | `ephemeral` | use supplied translation |
| Phrase or comparison | `erlernen vs lernen` | generate explanation |
| Question | `when to use Konjunktiv II?` | generate answer |
| Numbered / bulleted | strip marker, rest = front | generate |

**Key rule:** if the input is anything other than a bare single word with a
clear separator (`:` or `—`), treat the **entire thing as the front of one card**.
Never split on `vs`, `vs.`, `oder`, `or`, `/`, or similar connectors.

### Step 2.5 — Detect language & deck per item

For each parsed item:

1. Check for an explicit language signal from the user ("these are German words")
2. Detect from the word itself (morphology, script, characters)
3. Look up the detected language (lowercase) in `config.language_decks`
4. If no match → use `config.fallback_deck`

### Step 2.6 — Generate card content

For each item, produce all content fields. Do not call external APIs — generate inline.

#### Definition

- **Single word:** 1–2 sentences, lead with part of speech `(v.)`, `(n.)`, `(adj.)`
- **Comparison / phrase / question:** explain the distinction or concept concisely
- **Language:**
  - If `definition_language == "target"`: write in the word's own language
  - If `definition_language == "english"`: always write in English

#### Grammar

Adapt to language and part of speech. Keep it scannable.

**German verbs:**
```
Infinitiv:    einhalten
Präsens:      ich halte ein · du hältst ein · er hält ein
Präteritum:   ich hielt ein
Partizip II:  eingehalten
Hilfsverb:    haben
Trennbar:     ja  (ein|halten)
```

**German nouns:**
```
Artikel:  der/die/das …
Genitiv:  des/der …
Plural:   die …
```

**German adjectives:**
```
Positiv:     …
Komparativ:  …
Superlativ:  am …sten
```

**English verbs:**
```
Base:   …   Past: …   PP: …   -ing: …
```

**Spanish / French / Italian verbs:** include present tense conjugation table
(all persons), preterite/passé composé, infinitive.

**Japanese:** include reading (hiragana/furigana), kanji breakdown, JLPT level if known.

**Other languages:** include what's most useful — conjugation, gender, declension, etc.

For phrases, comparisons, or grammar questions: write a brief structural note
(e.g. which mood/tense is used, what triggers the construction).

If the front is a proper noun or has no relevant grammar → write `—`.

#### Examples

Generate exactly `config.examples_count` sentences.

- Common, natural sentences ordered easy → harder
- Bold the target word using `<b>` tags
- For foreign-language words: native-language sentence, then English translation in `<em>` tags
- For comparisons: show both items in contrast across the examples
- For grammar questions: show the construction in use

### Step 2.7 — Build the notes payload

Construct a JSON array with one object per card:

```json
[
  {
    "deckName":   "<resolved deck>",
    "word":       "<front>",
    "definition": "<definition>",
    "grammar":    "<grammar>",
    "example1":   "<example 1>",
    "example2":   "<example 2>",
    "example3":   "<example 3>",
    "tags":       ["claude-added"]
  }
]
```

If `examples_count` is 2, leave `example3` as `""`.
If `examples_count` is 4, add an `example4` field — but note the standard note
type only has 3 example fields; either truncate to 3 or ask the user.

### Step 2.8 — Add to Anki

Pipe the JSON to `add_notes.py`:

```bash
python3 "$SKILL_DIR/scripts/add_notes.py" <<'EOF'
<NOTES_JSON>
EOF
```

Parse the JSON output. The script handles batch submission with per-note
duplicate fallback automatically.

### Step 2.9 — Report back

Show a summary table:

| # | Front | Deck | Status |
|---|---|---|---|
| 1 | einhalten | deu | ✓ Added |
| 2 | aufhören  | deu | ⊘ Duplicate |

Then: **"X cards added, Y duplicates skipped."**

---

## Edge cases

- **Ambiguous language**: if you genuinely can't tell, ask the user before generating.
- **No deck match**: use `fallback_deck` silently; note it in the summary.
- **Missing fields** (e.g. word that can't be defined): set the field to
  `[fill in manually]` and flag it in the summary.
- **Large batches (>50)**: split into chunks of 50, report after each chunk.
- **Note type missing after config exists**: recreate it silently with
  `create_model.py --template <config.template>` before adding cards.
