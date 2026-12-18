# Line chart

Part of the skill `dashboard-style-prompt-practice`. Load `SKILL.md`, `charts/echarts.md` and `charts/colors.md` first.

## When

A trend over time with one comparison series: year vs. previous year, actual vs. plan. Not for more than 4 series, then use small multiples, because lines cross otherwise.

## Pattern (placeholder data)

```js
const m = ['Jan', 'Feb', 'Mar'], cy = [370, 359, 424], py = [365, 350, 401];
chart.setOption({ ...base(),
  legend: { top: 0, left: 0, textStyle: { color: css('--c-text-muted') } },
  xAxis: { type: 'category', data: m, boundaryGap: false },
  yAxis: { type: 'value', min: 0 },
  series: [
    { name: '2025', type: 'line', data: py, symbol: 'none',
      lineStyle: { color: css('--c-py'), width: 2 }, itemStyle: { color: css('--c-py') } },
    { name: '2026', type: 'line', data: cy, symbol: 'circle', symbolSize: 8,
      lineStyle: { color: css('--c-cy'), width: 2.5 }, itemStyle: { color: css('--c-cy') },
      label: { show: true, position: 'top', fontFamily: css('--font-num'),
        color: css('--c-text'), formatter: p => fmt.format(p.value) } }] });
```

## Settings in this style

Chosen in the Style Builder. Follow them unless the request asks for something else.

- Comparison line: a comparison line.
- Selected color: selected line in `--c-accent`.
- Comparison color: comparison line in `--c-py`.
- Comparison line style: comparison line solid.
- Line shape: straight segments (`smooth: false`), because they show the real data points.
- Area under the line: no area fill.
- Dots on the line: dots on every data point.
- Line width: 2.5px.
- Values: as in the Charts rules of SKILL.md.

“Selected” is the series the page is about (this period, this region); “Comparison” is what it is measured against (previous period, plan, target). Name both in the legend with their real names, e.g. “2026” and “2025” or “Actual” and “Plan”.

## Rules

- Current year in `--c-cy`, previous year in `--c-py`, because what is new should come first.
- Draw the previous year first so the current year sits on top.
- Values: on every data point; on phones with more than 12 points every second one, always the last.
- The tooltip shows both values and the change in percent.
- y-axis from 0, unless the variation is smaller than 5% of the value; then say in the subtitle that the axis does not start at 0.

## States

Hover: vertical guide line and tooltip. Missing months: a gap, not 0, because 0 would be a real value. Phone: every second month label, values only on the last point.

## Common mistakes

- Previous year in color, current year grey.
- Missing months entered as 0.
- Two y-axes for actual and plan.
