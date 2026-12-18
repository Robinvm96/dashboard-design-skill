# ECharts basics

Part of the skill `dashboard-style-prompt-practice`. Load `SKILL.md` first.

## When

Every chart. Not for a single number, use `components/kpi.md` for that, because a tile is read faster.

## Setup

```html
<script src="https://cdnjs.cloudflare.com/ajax/libs/echarts/5.5.1/echarts.min.js"></script>
```

One fixed version, because defaults change between versions.

## Pattern (placeholder data)

```js
const css = n => getComputedStyle(document.documentElement).getPropertyValue(n).trim();
const fmt = new Intl.NumberFormat('en-US');
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
function base() {
  return {
    textStyle: { fontFamily: css('--font-text'), color: css('--c-text-muted') },
    grid: { left: 48, right: 16, top: 32, bottom: 32, containLabel: true },
    tooltip: { trigger: 'axis', backgroundColor: css('--c-card'),
      borderColor: css('--c-line'), textStyle: { color: css('--c-text') },
      valueFormatter: v => fmt.format(v) },
    animation: !reduce, animationDuration: 900, animationEasing: 'cubicOut',
    animationDurationUpdate: 300
  };
}
const chart = echarts.init(document.getElementById('c1'), null, { renderer: 'svg' });
chart.setOption({ ...base(), xAxis: { type: 'category', data: ['A', 'B'] },
  yAxis: { type: 'value', splitLine: { lineStyle: { color: css('--c-grid') } } },
  series: [{ type: 'bar', data: [120, 80] }] });
matchMedia('(prefers-color-scheme: dark)').addEventListener('change', redraw);
new ResizeObserver(() => chart.resize()).observe(document.getElementById('c1'));
```

## Rules

- Colors only through `css('--c-…')`, because fixed values are wrong in dark mode.
- Every chart has a tooltip, because no axis can be read precisely on a phone.
- Legend from two series up, top left, because it is read before the chart.
- One y-axis, never two, because two scales suggest false relationships.
- Grid subtle in `--c-grid`. Axis text: font from `--t-axis`, color `--c-text-muted`. Values on bars and points: font from `--t-chart-value`, color `--c-text`. In ECharts set `fontFamily`, `fontSize` and `fontWeight` from the same values, because ECharts cannot read a CSS font shorthand.
- Renderer `svg`, because text stays sharp and the font applies.
- Animation only on the first draw (900 ms): in ECharts lines run from left to right by themselves, bars grow from the axis. When filtering, call `setOption` without `notMerge` so only a 300 ms cross-fade happens.

## States

Normal: as above. Hover: tooltip, highlight as in `colors.md`. Empty: the sentence “There is no data for this selection.” instead of empty axes. Light and dark: on switch call `redraw()` with freshly read colors. Phone: height 240px, every second axis label.

## Common mistakes

- Colors read once on load, dark mode stays light.
- `toFixed` instead of `Intl.NumberFormat`: wrong separators.
- Chart initialised in a hidden tab: width 0, so call `resize()` when it becomes visible.
