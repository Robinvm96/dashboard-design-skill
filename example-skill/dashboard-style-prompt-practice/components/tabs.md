# Tabs

Part of the skill `dashboard-style-prompt-practice`. Load `SKILL.md` and `components/forms.md` first.

## When

Two to five views of the same data (overview, regions, products). Not for steps that follow one another, and not for more than five, then use a dropdown.

## Pattern

```html
<div class="tabs" role="tablist">
  <button role="tab" aria-selected="true" aria-controls="p1">Overview</button>
  <button role="tab" aria-selected="false" aria-controls="p2">Regions</button>
</div>
```
```css
.tabs button { font: 600 15px var(--font-text); background: none; border: 0; color: var(--c-text-muted); min-height: 44px; padding: 0 calc(var(--u)*3); }
.tabs { display: flex; border-bottom: 1px solid var(--c-line); }
.tabs [aria-selected=true] { color: var(--c-text); box-shadow: inset 0 -2px var(--c-accent); }
```

## Settings in this style

Chosen in the Style Builder. Follow them unless the request asks for something else.

- Style: underlined text.
- Width: tabs as wide as their text.
- Size: normal size (15px, 44px high).
- Counts in tabs: no counts.

## Rules

- Form: text with an underline in `--c-accent`.
- The active tab lives in the hash (`#regions`), because links and reloads otherwise jump to the first one.
- Arrow keys switch between tabs, because that is the usual keyboard behaviour.
- Re-measure charts in hidden tabs when they are shown (`resize()`).

## States

Normal quiet, hover `--c-text`, active as above, disabled 40%. Phone: tabs scroll horizontally if they do not fit.

## Common mistakes

- A chart in a hidden tab has width 0.
