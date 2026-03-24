# Anki Card Template Architecture

Reference for generating CSS and HTML for the shared note type.

The note model is intentionally general-purpose. It should work for vocabulary, questions, comparisons, definitions, formulas, and short conceptual prompts.

## Anki Rendering Context

- Anki wraps card bodies in `<div class="card">`
- reset browser margins on `html` and `body`
- target roughly `360px` to `500px` widths
- use relative units for typography
- preserve existing HTML in fields
- do not use `{{FrontSide}}` on the back

## Fields

| Placeholder | Meaning |
|---|---|
| `{{Prompt}}` | The front of the card |
| `{{Answer}}` | The main answer or explanation |
| `{{Breakdown}}` | Structured notes, grammar, formula steps, distinctions, or key context |
| `{{Example1}}` | Example, application, or supporting case |
| `{{Example2}}` | Example, application, or supporting case |
| `{{Example3}}` | Example, application, or supporting case |

## Front Template

```html
<div class="card-front">
  <div class="prompt">{{Prompt}}</div>
</div>
```

Design rules:

- show only the prompt
- keep it visually dominant
- center it unless the chosen preset intentionally uses tension through alignment

## Back Template

```html
<div class="card-back">
  <div class="prompt-heading">{{Prompt}}</div>
  <hr class="divider">

  <div class="section section-answer">
    <div class="label">Answer</div>
    <div class="answer">{{Answer}}</div>
  </div>

  <div class="section section-breakdown">
    <div class="label">Breakdown</div>
    <div class="breakdown">{{Breakdown}}</div>
  </div>

  <div class="section section-examples">
    <div class="label">Examples</div>
    <ol class="examples">
      <li>{{Example1}}</li>
      <li>{{Example2}}</li>
      <li>{{Example3}}</li>
    </ol>
  </div>
</div>
```

## CSS Rules

Reset:

```css
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body { margin: 0 !important; padding: 0 !important; background: var(--bg) !important; }
#qa, #qa_box, .mobile #qa { margin: 0 !important; padding: 0 !important; }
.card { font-family: var(--font-body), sans-serif; background: var(--bg); }
```

Back content should scroll naturally if it overflows. Do not force fixed heights.

The structured field must preserve whitespace:

```css
.breakdown {
  white-space: pre-wrap;
  font-family: var(--font-mono), monospace;
  line-height: 1.8;
}
```

Keep animations subtle. Avoid animating the front card.

## Output Format

Save generated templates as `templates/custom.json`:

```json
{
  "template_id": "custom",
  "display_name": "<Preset Name>",
  "description": "<one line>",
  "fields": ["Prompt", "Answer", "Breakdown", "Example1", "Example2", "Example3"],
  "css": "<full stylesheet as one string>",
  "front": "<front HTML as one string>",
  "back": "<back HTML as one string>"
}
```

## Sample Data

Language example:

```json
{
  "prompt": "aufschnappen",
  "answer": "(v.) To pick something up incidentally, often by overhearing or catching it in passing.",
  "breakdown": "Language: German\nType: separable verb\nPresent: ich schnappe auf\nPast participle: aufgeschnappt",
  "example1": "Ich habe das Wort irgendwo <b>aufgeschnappt</b>. <em>I picked up that word somewhere.</em>",
  "example2": "Kinder <b>schnappen</b> neue Wörter schnell <b>auf</b>.",
  "example3": "Sie hat im Büro ein Gerücht <b>aufgeschnappt</b>."
}
```

General study example:

```json
{
  "prompt": "CAP theorem",
  "answer": "During a network partition, a distributed system can provide at most two of consistency, availability, and partition tolerance.",
  "breakdown": "Consistency: all nodes see the same data\nAvailability: every request gets a response\nPartition tolerance: the system tolerates communication failures between nodes",
  "example1": "A partition forces the system to trade off consistency versus availability.",
  "example2": "Many distributed databases expose this tradeoff differently.",
  "example3": "The theorem matters most when partitions are possible."
}
```
