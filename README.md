# Anki Card Builder

A Claude Code skill for building and syncing Anki cards through AnkiConnect.

It turns rough study prompts into structured Anki notes from the terminal. You describe what you want to study, Claude generates the card content, and the note lands in the right Anki deck with your chosen card style.

## Why This Exists

Most Anki tooling assumes you already have clean source material or a fixed import format. This project is for the messier reality: half-formed prompts, comparisons, questions, short lists, concepts, and definitions that you want turned into cards quickly.

It is designed to stay general-purpose:

- language learning
- technical concepts
- formulas and definitions
- history facts
- interview prep
- short Q&A prompts

## What It Builds

The default note type uses a simple shared structure:

- `Prompt`
- `Answer`
- `Breakdown`
- `Example1`
- `Example2`
- `Example3`

That shape is broad enough for many subjects while still giving Claude a useful scaffold.

## Features

- subject-to-deck routing based on your setup
- concise generated answers and supporting breakdowns
- up to three examples or supporting cases per note
- custom card styling through generated previews and templates
- project-local mode and global Claude skill mode

## Requirements

- [Anki](https://apps.ankiweb.net)
- AnkiConnect add-on
  Install from `Tools -> Add-ons -> Get Add-ons` using code `2055492159`, then restart Anki
- [Claude Code](https://claude.ai/claude-code)
- Python 3

## Install

### Project Mode

Use this if you want the repo as a standalone project:

```bash
git clone https://github.com/YOUR_USERNAME/anki-card-builder
cd anki-card-builder
claude
```

Claude Code will load [CLAUDE.md](./CLAUDE.md). Run `/setup` to configure the workflow.

### Global Skill Mode

Use this if you want the skill available from any Claude Code session:

```bash
git clone https://github.com/YOUR_USERNAME/anki-card-builder ~/.claude/skills/anki
```

Then use `/anki ...` anywhere.

## Setup

Run `/setup` in project mode or `/anki setup` in global skill mode.

Setup asks for:

- what subjects you study
- which Anki deck each subject should use
- a fallback deck
- explanation language preference
- number of examples per card
- preferred visual card style

The generated config is saved to `config.json`, which stays untracked.

## Example Inputs

Language:

```text
ephemeral
erlernen vs lernen
Man lernt nie aus.
```

General study:

```text
CAP theorem
What is the difference between TCP and UDP?
photosynthesis: how plants convert light into energy
When did the Thirty Years' War start?
```

## How It Works

1. Claude interprets each prompt as one study card.
2. The subject is inferred and routed to the configured deck.
3. Claude generates `Answer`, `Breakdown`, and examples.
4. The note is sent to Anki through AnkiConnect.
5. If needed, the note type is created or updated automatically.

## Config

Example `config.json`:

```json
{
  "version": 2,
  "preset_name": "Notebook",
  "note_type": "Anki Claude",
  "examples_count": 3,
  "explanation_language": "match",
  "subject_decks": {
    "german": "German",
    "chemistry": "Science::Chemistry",
    "python": "Programming::Python"
  },
  "fallback_deck": "Default",
  "tags": ["claude-added"]
}
```

Fields:

- `preset_name`: selected visual direction
- `note_type`: Anki note type name
- `examples_count`: how many examples to generate
- `explanation_language`: `"match"` or `"english"`
- `subject_decks`: lowercase subject to deck mapping
- `fallback_deck`: default deck when no subject matches
- `tags`: tags applied to created notes

See [config.example.json](./config.example.json) for a starter file.

## Design System

Visual design lives in:

- [CARD_PRESETS.md](./docs/design/CARD_PRESETS.md)
- [card-template.md](./docs/design/card-template.md)

During setup, Claude generates previews and writes the chosen result to `templates/custom.json`.

Contributors can also add reusable template JSON files under `templates/`.

## Scripts

- `python3 scripts/check_anki.py` checks whether AnkiConnect is reachable
- `python3 scripts/get_decks.py` lists deck names
- `python3 scripts/get_models.py` lists note type names
- `python3 scripts/create_model.py --template custom` creates or updates the note type
- `python3 scripts/add_notes.py` sends notes from JSON on stdin
- `python3 scripts/preview.py <file.html> ...` opens generated previews

## Manual Smoke Test

1. Open Anki.
2. Confirm AnkiConnect is installed and active.
3. Run `/setup` or `/anki setup`.
4. Create one language card and one non-language card.
5. Confirm both appear in the expected decks and render correctly.

## Contributing

See [CONTRIBUTING.md](./CONTRIBUTING.md).

## License

MIT. See [LICENSE](./LICENSE).
