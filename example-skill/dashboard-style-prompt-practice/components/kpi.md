# KPI tile

Part of the skill `dashboard-style-prompt-practice`. Load `SKILL.md` first, and `charts/colors.md` for changes.

## When

The two to four most important numbers at the top of the page. Never more than four in a row, because then none of them is important.

## Pattern (placeholder data)

```html
<div class="kpi">
  <div class="kpi-label">Revenue</div>
  <div class="kpi-value">€4,882K</div>
  <div class="kpi-delta"><span class="up">▲ +2.8%</span> vs. prev. year</div>
</div>
```
```css
.kpi { background: var(--c-card); border: var(--bw) solid var(--c-line); border-radius: var(--r); padding: calc(var(--u)*4); }
.kpi-label { font: 600 var(--s-label) var(--font-text); color: var(--c-text-muted); text-transform: uppercase; letter-spacing: 0.06em; }
.kpi-value { font: var(--w-num) var(--s-kpi)/1.15 var(--font-num); font-variant-numeric: tabular-nums; color: var(--c-kpi); }
.kpi-delta { font-size: var(--s-label); color: var(--c-text-muted); }
.up { color: var(--c-good); } .down { color: var(--c-bad); }
```

## Default variant

Label, value and a comparison value below. Use other variants only when the request asks for them.

## Rules

- Value with unit, change with sign and ▲ ▼ and reference (“vs. prev. year”), because a number without a comparison says nothing.
- Large amounts in €K, percentages with 1 decimal.
- Tiles equally high, grid `repeat(auto-fit, minmax(180px, 1fr))`, because they then wrap by themselves.

## States

Normal; no hover, because tiles are not clickable (otherwise border in `--c-accent`); no value: “–” and a note in the tooltip. Phone: one or two columns.

## Common mistakes

- Change shown only by color, without symbol and sign.
- Number without a reference period.
