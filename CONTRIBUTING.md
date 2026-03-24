# Contributing

## Scope

This project is for generating general-purpose study cards for Anki through Claude Code and AnkiConnect. Contributions should preserve that broader scope rather than drifting back into a language-only tool.

## Good Contributions

- clearer setup and troubleshooting docs
- more reliable AnkiConnect integration
- better subject-to-deck routing
- improved prompt handling across study domains
- reusable template JSON files under `templates/`
- higher-quality card preview generation instructions

## Before Opening A PR

1. Run a manual smoke test with Anki open.
2. Verify setup still works from a clean checkout.
3. Verify at least one language card and one non-language card render correctly.
4. Keep generated local state out of the repo:
   `config.json`, `templates/custom.json`, `.claude/`, `.claude-design/`

## Template Contributions

If you add a reusable template under `templates/`:

- keep the existing six-field note model
- support both desktop and mobile widths
- preserve whitespace in `Breakdown`
- avoid hardcoding subject-specific sample content into the production template

## Style

- keep docs concise and executable
- prefer backward-compatible changes where practical
- avoid introducing personalized defaults or private local workflow assumptions
