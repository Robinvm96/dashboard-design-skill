# Filters and buttons

Part of the skill `dashboard-style-prompt-practice`. Load `SKILL.md` first.

## When

A filter row below the header when readers should narrow down by period or group. At most four filters, because nobody uses more.

## Pattern

```html
<div class="filters">
  <label>Region <select id="f-region"><option value="">All regions</option></select></label>
  <button type="button" class="reset">Reset filters</button>
</div>
```
```css
.filters { display: flex; flex-wrap: wrap; gap: calc(var(--u)*3); align-items: center; }
.filters label { font: 600 var(--s-label) var(--font-text); color: var(--c-text-muted); text-transform: uppercase; letter-spacing: 0.06em; }
select, button { font: 16px var(--font-text); min-height: 44px; border: var(--bw) solid var(--c-line);
  border-radius: var(--r); background: var(--c-card); color: var(--c-text); padding: 0 calc(var(--u)*3); }
:focus-visible { outline: 2px solid var(--c-accent); outline-offset: 2px; }
```

## Settings in this style

Chosen in the Style Builder. Follow them unless the request asks for something else.

- Filter control: filters as dropdowns (`<select>`).
- Filter label: the filter label left of the control.
- Main button: main button filled in `--c-accent`.
- Reset button: a “Reset filters” button next to the filters.
- Control height: controls 44px high.

## Rules

- Filters apply to the whole page: tiles, charts, table and the sentence under the title, because partial filters confuse.
- First option “All …”, the default is everything.
- 44px targets and 16px text, because phones zoom in otherwise.
- Focus always visible, everything usable by keyboard.
- Filters are not access control: anything in the file can be seen by anyone.

## States

Normal, hover border `--c-text-muted`, active (value set) border `--c-accent`, disabled 40% opacity. Phone: filters wrap below each other.

## Common mistakes

- The filter changes the chart but not the tiles.
- The selection is lost on reload, although it could live in the URL hash.
