# Waterfall

Part of the skill `dashboard-style-prompt-practice`. Load `SKILL.md`, `charts/echarts.md` and `charts/colors.md` first.

## When

A bridge from one total to another: plan to actual, previous year to current year, revenue to profit. At most 8 steps, the rest as “Other”, because it becomes unreadable otherwise.

## Pattern (placeholder data)

```js
const steps = [['Plan', 4958, 'sum'], ['North', 11], ['South', 56], ['West', -68], ['East', -75], ['Actual', 4882, 'sum']];
let run = 0; const base_ = [], val = [];
for (const [n, v, t] of steps) { if (t) { base_.push(0); val.push(v); run = v; }
  else { base_.push(v >= 0 ? run : run + v); val.push(Math.abs(v)); run += v; } }
chart.setOption({ ...base(), xAxis: { type: 'category', data: steps.map(s => s[0]) },
  yAxis: { type: 'value', min: v => Math.floor(v.min * 0.96) },
  series: [{ type: 'bar', stack: 'w', data: base_, itemStyle: { color: 'transparent' }, tooltip: { show: false } },
    { type: 'bar', stack: 'w', data: val.map((v, i) => ({ value: v, itemStyle: { color:
      steps[i][2] ? css('--c-accent') : steps[i][1] >= 0 ? css('--c-good') : css('--c-bad') } })),
      label: { show: true, position: 'top', formatter: p => { const s = steps[p.dataIndex];
        return s[2] ? fmt.format(s[1]) : (s[1] >= 0 ? '▲ +' : '▼ −') + fmt.format(Math.abs(s[1])); } } }] });
```

## Settings in this style

Chosen in the Style Builder. Follow them unless the request asks for something else.

- Bridge: from plan to actual.
- Steps: steps in their business order.
- Axis: the axis is zoomed to the range of the totals, and the subtitle says it does not start at 0.
- Total bars: total bars filled in `--c-accent`.
- Connector lines: dashed connector lines between steps.

## Rules

- Totals in `--c-accent`, growth `--c-good`, decline `--c-bad`, because the totals are the anchors.
- Every step with value and sign and ▲ ▼.
- Dashed connector lines in `--c-text-muted` between the steps.
- If the axis does not start at 0, say so in the subtitle, because small steps look exaggerated otherwise.
- Order: total, steps by size or by business logic, total.

## Common mistakes

- The invisible helper series shows up in the tooltip.
- A total colored as a difference.
