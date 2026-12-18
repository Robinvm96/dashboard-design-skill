# Bar chart (ranking)

Part of the skill `dashboard-style-prompt-practice`. Load `SKILL.md`, `charts/echarts.md` and `charts/colors.md` first.

## When

Ranking, comparison of groups, shares with more than 5 parts. Horizontal as soon as names are longer than 8 characters, because they stay readable that way. Not for time series with more than 12 points, use a line for that.

## Pattern (placeholder data)

```js
const rows = [['South', 1586], ['West', 1279], ['North', 1235], ['East', 782]]; // descending
chart.setOption({ ...base(),
  tooltip: { ...base().tooltip, trigger: 'item' },
  xAxis: { type: 'value', show: false },
  yAxis: { type: 'category', inverse: true, data: rows.map(r => r[0]),
    axisLine: { show: false }, axisTick: { show: false } },
  series: [{ type: 'bar', barWidth: '60%',
    data: rows.map((r, i) => ({ value: r[1],
      itemStyle: { color: css('--c-bar'), borderRadius: [0, 2, 2, 0] } })),
    emphasis: { itemStyle: { color: css('--c-bar-hl') } },
    label: { show: true, position: 'right', formatter: p => fmt.format(p.value),
      fontFamily: css('--font-num'), color: css('--c-text') } }] });
```

## Settings in this style

Chosen in the Style Builder. Follow them unless the request asks for something else.

- Direction: horizontal bars: categories on the y-axis (`inverse: true`), because names stay readable.
- Order: largest first, because the ranking is the message.
- Values: as in the Charts rules of SKILL.md.
- Value size: value labels at 85% of `--t-chart-value`.
- Bar thickness: `barWidth: '30%'`.
- Highlight: grey bars, accent on hover.
- Reference line: no reference line.
- Category names: category names left of the bar.

## Rules

- Sorted descending, unless the categories have their own order (months, levels), because otherwise readers have to hunt for the ranking.
- bars grey (`--c-bar`), on hover `--c-bar-hl`.
- Values: at the end of the bar, in `--font-num`; the unit in the subtitle, not on every value, because it is calmer.
- The axis starts at 0, because bar lengths lie otherwise.
- A subtitle names the period and the unit.

## States

Normal grey, hover `--c-bar-hl`, selected (click filters) permanently `--c-bar-hl` and the others at 40% opacity, disabled all at 40%. Light and dark through tokens. Phone: horizontal, name above the bar if it is longer than 10 characters.

## Common mistakes

- Every bar in a different color.
- Axis starting at a value above 0.
- Value label covering the bar, because `position: 'inside'` does not fit short bars.
