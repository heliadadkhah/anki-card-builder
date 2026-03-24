# Anki Card Style Presets

Nine curated aesthetic directions. Each preset is a creative brief, not literal CSS. Generate cards that *feel* like the preset — express the spirit with your own specific values.

In this file, references like "word", "definition", and "grammar" describe visual roles inherited from the original vocabulary-focused version of the project. In the generalized note model, interpret them as `Prompt`, `Answer`, and `Breakdown`.

Read this file during setup Phase 1.4 (style selection). Do NOT load it during normal add-card usage.

---

## Mood → Preset Mapping

The user picks up to 2 moods. Find 3 presets that best match:

| Mood | Best fits |
|------|-----------|
| Calm & Distraction-Free | Notebook, Warm Parchment, Forest Night |
| Dark & Scholarly | Scholar Dark, Forest Night, Editorial Ink |
| Bold & Geometric | Swiss Clean, Terminal, Neon Focus |
| Warm & Earthy | Warm Parchment, Notebook, Forest Night |
| Playful & Colorful | Pastel Study, Neon Focus, Notebook |
| Technical & Precise | Terminal, Swiss Clean, Scholar Dark |
| Elegant & Literary | Editorial Ink, Scholar Dark, Warm Parchment |
| Energized & Vibrant | Neon Focus, Pastel Study, Swiss Clean |

When two moods are selected, prefer presets that appear in both rows. If no overlap, pick 2 from the first mood + 1 from the second.

---

## 1. Notebook

**Mood:** Calm & Focused
**Feel:** A page from a well-loved paper journal. Warm, quiet, distraction-free.

**Typography**
- Word: Bodoni Moda, serif, weight 400 — large, slightly condensed
- Body: DM Sans, weight 300–400
- Grammar: Courier New or monospace — plain text table preserved with `white-space: pre-wrap`

**Colors**
- Page background: warm cream `#f8f6f1`
- Text: near-black `#1a1a1a`
- Definition label: mint `#98d4bb`
- Grammar label: soft lavender `#c7b8ea`
- Examples label: blush pink `#f4b8c5`
- Grammar block bg: `#ede9e2`
- Dividers, borders: `#ddd9d0`
- Example bullet bg: blush pink circle

**Signature elements**
- Front: word alone, large Bodoni Moda, centered vertically and horizontally — nothing else
- Back: word (smaller) → thin horizontal rule → three labeled sections stacked
- Labels: tiny uppercase, wide letter-spacing (0.15em+), colored per accent
- Grammar: slightly tinted monospace block, 2px border-radius
- Examples: `<ol>` styled with custom numbered circles in blush pink; dashed separator between items
- Entrance: subtle `fadeUp` (opacity + translateY 12px, 0.35s) — stagger back sections

**Anti-patterns for this preset:** no borders, no card shadows, no dark colors — let the cream breathe.

---

## 2. Scholar Dark

**Mood:** Elegant & Deep
**Feel:** A graduate seminar note card. Serious, refined, typographically theatrical.

**Typography**
- Word: Cormorant Garamond, serif — italic on front, upright on back, large
- Body: IBM Plex Sans, weight 300
- Grammar: IBM Plex Mono, small

**Colors**
- Background: near-black `#111111` (pure dark, no blue tint)
- Text: warm off-white `#f0ece4`
- Accent (labels + decorative): warm gold `#c9a84c`
- Grammar block bg: `#1e1e1e`
- Grammar border: gold left-bar
- Divider: thin `#2a2a2a` rule with a gold tint
- Example translation (em): muted `#888`

**Signature elements**
- Front: word in Cormorant italic, centered, with a very subtle warm gold text-shadow glow
- Back: word (upright, mid-size) → thin gold horizontal rule → three sections
- Labels: gold, small-caps or uppercase, tracked wide
- Grammar: darker surface block, 3px gold border-left
- Examples: generous line-height, translation in muted italic — intellectual restraint
- Entrance: slow opacity fade only (no translateY) — 0.5s, ease-out — feels weighty

**Anti-patterns:** no light greys, no cool tones, no rounded corners — severity is the point.

---

## 3. Swiss Clean

**Mood:** Crisp & Precise
**Feel:** A Bauhaus flashcard. No decoration. Maximum contrast. Every element earns its place.

**Typography**
- Word: Archivo Black (weight 800) — heavy geometric sans-serif
- Body: Nunito, weight 400
- Grammar: Space Mono or JetBrains Mono

**Colors**
- Background: pure white `#ffffff`
- Text: pure black `#000000`
- Accent: signal red `#e63329` — used only on labels and list numbers, nowhere else
- Grammar block bg: `#f5f5f5`
- Divider: 2px solid `#000000` (thick, deliberate)

**Signature elements**
- Front: word left-aligned (not centered) and vertically centered — creates deliberate visual tension
- Back: word (Archivo Black, large, left) → 2px black rule → sections
- Labels: red uppercase text with 3px red `border-left` bar — the only color on the page
- Grammar: square corners (no border-radius), `#f5f5f5` bg, monospace
- Examples: numbered `01.` `02.` `03.` in red — no bullets, just numerals
- Entrance: none — appears instantly (Swiss precision has no time for animation)

**Anti-patterns:** no rounded corners, no shadows, no icons, no gradients.

---

## 4. Forest Night

**Mood:** Calm & Sophisticated
**Feel:** Deep focus in a quiet forest after dark. Organic, meditative, green-tinted darkness.

**Typography**
- Word: Lora, serif, weight 600
- Body: Source Sans 3 (or Source Sans Pro), weight 300–400
- Grammar: Source Code Pro or Courier New

**Colors**
- Background: deep forest `#172018` (very dark green, almost black)
- Card surface: slightly lighter `#1e2d21`
- Text: soft leaf-white `#e2eed4`
- Accent (labels + bullets): sage green `#7eb87e`
- Accent 2 (example markers): warm moss `#a0b87a`
- Grammar block bg: `#192c1c`
- Grammar border-left: sage green
- Divider: `#263c29`

**Signature elements**
- Front: word centered, Lora 600, large, with a very faint darker-green text-shadow for depth
- Back: word (top) → sage rule → sections
- Labels: sage uppercase, small, tracked
- Grammar: darker surface block, sage border-left
- Examples: thin sage `border-left` on each item, generous leading
- Entrance: slow, peaceful fadeUp (0.6s, `ease-out`) — like eyes adjusting to forest dark

**Anti-patterns:** no bright or neon greens, no pure black (keep the warm forest darkness), no white text (use leaf-white tint).

---

## 5. Pastel Study

**Mood:** Playful & Energized
**Feel:** A colorful, organized study corner. Cheerful but not distracting. Modern, friendly.

**Typography**
- Word: Plus Jakarta Sans, weight 700–800
- Body: Plus Jakarta Sans, weight 400–500
- Grammar: Fira Code or JetBrains Mono

**Colors**
- Background: warm white `#fef9f5` or soft `#fff`
- Card: white `#ffffff` with soft drop shadow
- Accent palette (rotate across labels): coral `#ff7f6b`, sky `#7eb8f7`, mint `#6ddbb6`, lavender `#b89ef5`
- Grammar block bg: soft lavender tint `#f7f5ff`
- Text: near-black `#1a1a2e`
- Divider: very light `#e8e0f0`

**Signature elements**
- Front: word large and bold, centered, with a small colorful pill accent below (a decorative touch — colored underline or badge, not a second label)
- Back: sections with labels rendered as colorful rounded pill badges — not flat text
- Grammar: lavender-tint bg, `border-radius: 8px`, monospace, cozy padding
- Examples: small colored circles for 01/02/03 in rotating pastel colors
- Entrance: bouncy scale + fade (`scale(0.95) → scale(1)`, `0.3s`, `ease-out`)
- Consistent `border-radius: 8px+` throughout — nothing has sharp corners

**Anti-patterns:** no dark colors, no flat/muted palette — the whole point is controlled cheerfulness.

---

## 6. Terminal

**Mood:** Crisp & Precise
**Feel:** A developer's reference card. Dark, monospace, terse. No decoration — only signal.

**Typography**
- Everything: JetBrains Mono or Fira Code — monospace throughout, no exceptions
- Word: bold 700 weight
- Body: regular 400
- Grammar: same monospace, `font-size: 0.85em`

**Colors**
- Background: GitHub dark `#0d1117`
- Surface: `#161b22`
- Text: `#e6edf3`
- Accent (word, labels, bullets): terminal green `#3fb950`
- Grammar bg: `#0d1117`
- Grammar border: `#30363d` (all sides)
- Comments / secondary: muted `#8b949e`
- Divider: `#21262d`

**Signature elements**
- Front: word displayed as a terminal prompt — `> WORD` — with a blinking cursor `▋` after it
  ```css
  .word::after { content: ' ▋'; animation: blink 1s step-end infinite; }
  @keyframes blink { 0%, 100% { opacity: 1; } 50% { opacity: 0; } }
  ```
- Back: word (no prompt on back) → `---` divider in muted green → sections
- Labels styled as code comments: `// answer`, `// breakdown`, `// examples`
- Grammar: code block appearance — border all four sides in `#30363d`, dark bg, monospace
- Examples: numbered `[1]`, `[2]`, `[3]` in terminal green
- Entrance: none — instant appear (terminal responsiveness)

**Anti-patterns:** no serif fonts, no colors other than green + dark greys, no animations except the cursor blink.

---

## 7. Warm Parchment

**Mood:** Warm & Earthy
**Feel:** An antique reference card. Aged, unhurried, like pulling a note from a wooden card catalog.

**Typography**
- Word: Playfair Display, serif, weight 700 — slightly larger than comfortable, confident
- Body: Lato or Source Serif 4, weight 300
- Grammar: Courier Prime (a refined monospace with old-typewriter energy)

**Colors**
- Background: aged parchment `#f5eed8` or `#f0e6c8`
- Card surface: same or slightly warmer `#f7efdf`
- Text: dark ink `#2c1f0e`
- Accent 1 (labels): warm terracotta `#c4602a`
- Accent 2 (grammar label): dusty sage `#6b8c6e`
- Accent 3 (examples label): burnt amber `#b5822d`
- Grammar block bg: `#ede0c4`
- Divider: `#c9b89a`

**Signature elements**
- Front: word in Playfair Display, centered, very slight sepia warmth — feels hand-stamped
- Back: word (smaller, upright) → warm brown rule → sections
- Labels: terracotta, small caps, moderate letter-spacing
- Grammar: Courier Prime block, parchment-darker bg, no radius — like a typed card
- Examples: hanging indent style, amber accent number, no circles — just numerals
- Entrance: very slow, gentle fade only — `0.5s, ease` — deliberate, unhurried
- No rounded corners, no shadows — aged flatness

**Anti-patterns:** no cool greys, no white backgrounds, no modern sans-serif.

---

## 8. Editorial Ink

**Mood:** Elegant & Literary
**Feel:** A page from a beautifully typeset reference book. Stark contrast, loud typography, quiet layout.

**Typography**
- Word: Fraunces, display serif, weight 900 (extra black) — enormous on the front
- Body: Work Sans, weight 400
- Grammar: Source Code Pro, small, light

**Colors**
- Background: warm white `#faf9f6`
- Text: near-black ink `#141414`
- Accent (one only): deep crimson `#9b1c1c` — used ONLY on the definition label
- Grammar block bg: `#f2f0eb`
- Divider: `#141414` at `0.15` opacity — subtle ink wash
- All other labels: plain black, no color

**Signature elements**
- Front: word in Fraunces 900, very large (3.5em+), left-aligned — the word fills the card
- Back: word (medium, left) → ink-wash rule → sections
- Only the Definition label gets color (crimson) — all other labels are black; this restraint is the signature
- Grammar: Source Code Pro, light grey bg block, no border, tight
- Examples: numbered with typographic bullets `①` `②` `③` — editorial detail
- Entrance: no animation — instant, like turning a page
- Pull-quote energy: the word should feel like a headline

**Anti-patterns:** no colors beyond crimson accent, no rounded corners, no colored labels on grammar/examples — restraint is the whole point.

---

## 9. Neon Focus

**Mood:** Energized & Vibrant
**Feel:** A study card for night-owl sessions. Electric, modern, dopamine-charged without being chaotic.

**Typography**
- Word: Syne, weight 800 — geometric, wide, futuristic
- Body: DM Sans, weight 400
- Grammar: JetBrains Mono, small

**Colors**
- Background: deep charcoal `#111318`
- Card surface: `#16191f`
- Text: crisp white `#f0f2f5`
- Accent (word highlight + labels): electric cyan `#00e5d4` or `#22d3ee`
- Secondary accent (example markers): vivid violet `#a855f7`
- Grammar block bg: `#0d1117`
- Grammar border: cyan at low opacity
- Divider: `#252a35`

**Signature elements**
- Front: word in Syne 800, centered, with a subtle cyan glow (`text-shadow: 0 0 30px rgba(0,229,212,0.4)`)
- Back: word (smaller, Syne) → neon rule → sections
- Labels: cyan, uppercase, tight — electric urgency
- Grammar: code-block aesthetic (like Terminal) but with a faint cyan border
- Examples: violet `•` bullet with generous line-height — two-accent rhythm
- Entrance: fast scale-in + fade (`scale(0.97) → 1`, `0.2s`, `ease-out`) — snappy, alert
- No warm colors anywhere — entirely cool spectrum

**Anti-patterns:** no warm tones, no serif fonts, no pastel softness — maintain the night-session electric focus.

---

## General rules when generating from presets

- Express the feeling — don't copy color hex codes blindly. Slightly adjust to taste.
- Keep font imports minimal: 1–2 families maximum.
- Test mentally: "Does this look like something a designer made, or like an AI default?"
- The `{{Breakdown}}` field contains newlines and spaces — always use `white-space: pre-wrap`.
- Use `em` not `px` for font sizes (Anki renders at different base sizes across platforms).
- Keep animations under 0.6s and subtle — Anki cards flip many times per session.
