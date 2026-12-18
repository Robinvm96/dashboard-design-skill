# Bars vs. comparison

Part of the skill `dashboard-style-prompt-practice`. Load `SKILL.md`, `charts/echarts.md` and `charts/colors.md` first.

## When

Monthly or quarterly values where the single period matters (revenue per month). For the trend over many points prefer `line.md`.

## Pattern (placeholder data)

```js
const m = ['Jan', 'Feb', 'Mar'], cy = [370, 359, 424], py = [365, 350, 401];
chart.setOption({ ...base(), legend: { top: 0, left: 0 },
  xAxis: { type: 'category', data: m }, yAxis: { type: 'value', min: 0 },
  series: [
    { name: '2025', type: 'bar', data: py, itemStyle: { color: css('--c-py'), borderRadius: [2, 2, 0, 0] } },
    { name: '2026', type: 'bar', data: cy, itemStyle: { color: css('--c-cy'), borderRadius: [2, 2, 0, 0] },
      label: { show: true, position: 'top', formatter: p => fmt.format(p.value) } }
  ] });
```

## Settings in this style

Chosen in the Style Builder. Follow them unless the request asks for something else.

- Comparison shown as: a second bar side by side, comparison left, selected right.
- Selected color: selected bars in `--c-accent`.
- Comparison color: comparison in `--c-py`.
- Values on selected bars: values on the selected bars as in the Charts rules of SKILL.md.
- Values on comparison bars: no values on the comparison bars.
- Value axis: value axis shown.
- Grid lines: grid lines as in the Charts rules of SKILL.md.
- Space between groups: `barCategoryGap: '15%'`.
- Space between selected and comparison: no space between the selected and the comparison bar (`barGap: '0%'`).

“Selected” is the series the page is about (this period, this region); “Comparison” is what it is measured against (previous period, plan, target). Name both in the legend with their real names, e.g. “2026” and “2025” or “Actual” and “Plan”.

## Rules

- Form: previous year on the left in `--c-py`, current year on the right in `--c-cy`, because people read from old to new.
- Values on the current year: on every data point; on phones with more than 12 points every second one, always the last; previous year in the tooltip only.
- The tooltip shows both years and the change as in `components/delta.md`.
- Axis from 0.

## Common mistakes

- Previous year in color, current year grey.
- Missing months of the current year shown as 0.
