# Table

Part of the skill `dashboard-style-prompt-practice`. Load `SKILL.md` first.

## When

Detail values to look things up, below the charts. Not as a replacement for a chart when the point is a trend.

## Pattern (placeholder data)

```html
<div class="tbl"><table>
  <thead><tr><th>Region</th><th>Actual</th><th>Plan</th><th>Variance</th></tr></thead>
  <tbody><tr><td>South</td><td>1,586</td><td>1,530</td><td class="up">▲ +3.6%</td></tr></tbody>
</table></div>
```
```css
.tbl { overflow-x: auto; }
table { width: 100%; border-collapse: collapse; }
th, td { padding: calc(var(--u)*2); border-bottom: 1px solid var(--c-line); text-align: right; }
th:first-child, td:first-child { text-align: left; }
th { font: var(--t-label); color: var(--c-text-muted); text-transform: uppercase; letter-spacing: 0.06em; }
td { font: var(--t-table-num); color: var(--c-text); font-variant-numeric: tabular-nums; }
```

## Settings in this style

Chosen in the Style Builder. Follow them unless the request asks for something else.

- Row height: compact rows (cell padding `calc(var(--u)*1)` vertical).
- Row separators: hairlines between rows.
- Header: header as small muted labels.
- Variance column: variance as colored text with sign.
- Total row: a total row at the bottom, bold, with a 2px line above.

## Rules

- Text left, numbers right, because digits must line up.
- The unit in the column header, not in every cell.
- Only hairlines between rows, no zebra stripes, because they make the data quieter.
- Sortable when there are more than 10 rows: an arrow ▲▼ in the header shows the direction.

## States

Hover: row in `--c-card`. Sorted: header in `--c-text`. Phone: the table scrolls inside its card, the first column stays readable.

## Common mistakes

- Numbers left-aligned.
- The whole page scrolls sideways instead of the table.
