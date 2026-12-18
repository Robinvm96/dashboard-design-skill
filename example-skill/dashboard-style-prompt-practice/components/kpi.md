# KPI tile

Part of the skill `dashboard-style-prompt-practice`. Load `SKILL.md` first, and `components/delta.md` and `charts/colors.md` for changes.

## When

The two to four most important numbers at the top of the page. Never more than four in a row, because then none of them is important.

## What a tile shows

Always: the label (above) and the value. Then, in this order:
1. comparison with the previous year

## Chart under the value

No chart under the value.

Use exactly these parts on every tile, because tiles must read the same way. Leave a part out only where the data for it does not exist (e.g. no plan for units), never invent it.

## Pattern (placeholder data)

```html
<div class="kpi">
  <div class="kpi-label">Revenue</div>
  <div class="kpi-value">€4,882K</div>
  <div class="kpi-delta"><span class="delta up">▲ +2.8%</span> <span class="ref">vs. prev. year</span></div>
</div>
```
```css
.kpis { display: grid; gap: calc(var(--u)*4); grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)); }
.kpi { padding: calc(var(--u)*4); border-radius: var(--r); border: var(--bw) solid var(--c-line); background: var(--c-card); }
.kpi-label { font: var(--t-label); color: var(--c-text-muted); text-transform: uppercase; letter-spacing: 0.06em; }
.kpi-value { font: var(--t-kpi-value); line-height: 1.15; font-variant-numeric: tabular-nums; color: var(--c-kpi); }
.kpi-delta { font-size: var(--s-label); color: var(--c-text-muted); }
@media (max-width: 640px) { .kpis { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
```

## Rules

- Value: abbreviated in €K, e.g. €4,882K, because the reader needs the size, not the last euro.
- Comparisons as percent, written as in `components/delta.md`. Shares and rates (attainment, margins) change in percentage points (“pp”), never in percent.
- Frame: a 1px border in `--c-line`.
- Everything left-aligned in the tile, because the eye starts at the label. Tiles fill the row automatically. Two per row on phones.
- Fixed for every style: the label sits above the value; the period is clear from the tile or the sentence under the title; numbers stand immediately and never count up, because a moving number cannot be read; good and bad depend on the metric (falling costs are good), ask when unsure.

## States

Normal; no hover, because tiles are not clickable (if a tile filters the page, border in `--c-accent` on hover and when active); no value: “–” with the reason in `title`; value not available yet: “–” and “pending” in muted text. Phone: two columns.

## Common mistakes

- Change shown only by color, without symbol and sign.
- Percent instead of percentage points for rates.
- A tile with a different set of parts than its neighbours.
