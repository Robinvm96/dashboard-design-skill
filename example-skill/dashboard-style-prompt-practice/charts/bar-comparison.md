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

- Compare with: the previous year (`--c-py`).
- Comparison shown as: a second bar side by side, comparison left, current right.
- Values: as in the Charts rules of SKILL.md.
- Space between months: `barCategoryGap: '15%'`.

## Rules

- Form: previous year on the left in `--c-py`, current year on the right in `--c-cy`, because people read from old to new.
- Values on the current year: on every data point; on phones with more than 12 points every second one, always the last; previous year in the tooltip only.
- The tooltip shows both years and the change as in `components/delta.md`.
- Axis from 0.

## Common mistakes

- Previous year in color, current year grey.
- Missing months of the current year shown as 0.
