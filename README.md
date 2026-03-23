# Anki Claude

A [Claude Code](https://claude.ai/claude-code) skill that adds vocabulary flashcards to [Anki](https://apps.ankiweb.net) from your terminal. Type a word, phrase, or comparison — Claude generates the definition, grammar table, and example sentences, then pushes the card directly into Anki.

---

## Templates

| Notebook | Dark Botanical | Swiss Modern |
|---|---|---|
| Cream background, Bodoni Moda serif, colored tab accents | Dark background, Cormorant Garamond, warm gold accents | White background, Archivo Black, bold red accent bar |

---

## Prerequisites

- **Anki** installed ([ankiweb.net](https://apps.ankiweb.net))
- **AnkiConnect** add-on — open Anki, go to `Tools → Add-ons → Get Add-ons`, enter code `2055492159`, restart Anki
- **Claude Code** ([claude.ai/claude-code](https://claude.ai/claude-code))
- **Python 3** (pre-installed on macOS/Linux)

---

## Installation

Clone the repo directly into your Claude Code skills directory:

```bash
git clone https://github.com/YOUR_USERNAME/anki-claude ~/.claude/skills/anki
```

That's it. The skill is immediately available in any Claude Code session.

---

## First use — setup wizard

On your first `/anki` invocation (or any time you run `/anki setup`), Claude will walk you through a one-time setup:

1. **Language → deck mapping** — tell Claude which languages you study and which Anki deck each maps to
2. **Template selection** — three previews open in your browser; pick the one you like
3. **Preferences** — definition language, number of examples per card

Your config is saved to `~/.claude/skills/anki/config.json` (gitignored).

---

## Usage

Just type `/anki` followed by whatever you want to add:

```
/anki ephemeral
/anki erlernen, aufschnappen, einhalten
/anki erlernen vs lernen
/anki Man lernt nie aus.
/anki when to use Konjunktiv II?
/anki serendipity: the luck of finding good things unexpectedly
```

**What Claude does for each item:**
- Detects the language → picks the right deck from your config
- Writes a definition (in the word's own language, or English — your choice)
- Generates a grammar table (verb conjugations, noun gender, tenses, etc.)
- Writes N example sentences with the target word bolded
- Pushes everything to Anki in one batch

**Supported input formats:**

| Format | Result |
|---|---|
| `word` | Single card, definition generated |
| `word: definition` | Single card, uses your definition |
| `word — translation` | Single card, uses your translation |
| `X vs Y` | One card comparing two words/concepts |
| `A sentence.` | Phrase card with meaning + usage notes |
| `A grammar question?` | Concept card with structured explanation |
| `word1, word2, word3` | Multiple cards in one command |

---

## Config reference (`config.json`)

```json
{
  "version": 1,
  "template": "notebook",
  "note_type": "Anki Claude",
  "examples_count": 3,
  "definition_language": "target",
  "language_decks": {
    "german":  "deu",
    "english": "Default",
    "spanish": "Spanish"
  },
  "fallback_deck": "Default",
  "tags": ["claude-added"]
}
```

| Field | Description |
|---|---|
| `template` | Visual template: `notebook`, `dark-botanical`, or `swiss-modern` |
| `note_type` | Name of the Anki note type (default: `Anki Claude`) |
| `examples_count` | Number of example sentences per card (2–4) |
| `definition_language` | `"target"` = write definition in the word's language; `"english"` = always English |
| `language_decks` | Map of lowercase language name → Anki deck name |
| `fallback_deck` | Deck to use when no language matches |
| `tags` | Tags applied to every card |

To reconfigure: `/anki setup`

---

## Adding custom templates

1. Copy any existing file in `templates/` as a starting point
2. Edit the `css`, `front`, and `back` fields
3. Run `python3 scripts/preview.py your-template-name` to preview it
4. Update `config.json` to use your new template
5. Run `/anki setup` to push the new template to Anki

Template JSON structure:

```json
{
  "template_id":   "my-template",
  "display_name":  "My Template",
  "description":   "One line description shown during setup",
  "fields":        ["Word", "Definition", "Grammar", "Example1", "Example2", "Example3"],
  "css":           "/* full stylesheet */",
  "front":         "<!-- front card HTML using {{Word}} -->",
  "back":          "<!-- back card HTML using all {{Field}} vars -->"
}
```

---

## Scripts reference

All scripts live in `scripts/` and can be run directly:

| Script | What it does |
|---|---|
| `check_anki.py` | Verify AnkiConnect is running |
| `get_decks.py` | List all Anki deck names |
| `get_models.py` | List all Anki note type names |
| `create_model.py --template <name>` | Create or update the note type |
| `add_notes.py` | Add notes from JSON on stdin |
| `preview.py [template]` | Open template preview(s) in browser |

---

## Troubleshooting

**"AnkiConnect not found"**
Make sure Anki is open. AnkiConnect must be installed (code `2055492159`) and Anki must be running before using the skill.

**Cards end up in the wrong deck**
Check your `language_decks` mapping in `config.json`. Deck names are case-sensitive. Run `/anki setup` to reconfigure.

**"Note type not found" after reinstall**
Run `/anki setup` to recreate the note type in Anki with your chosen template.

**Duplicate cards**
The skill checks for duplicates within the target deck and skips them silently, reporting the count in the summary.

---

## Contributing

Pull requests welcome. To add a new template, see *Adding custom templates* above — the bar is just a JSON file and a preview that looks good.

---

## License

MIT
