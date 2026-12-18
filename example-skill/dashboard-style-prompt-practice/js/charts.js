// Shared helpers for skill dashboard-style-prompt-practice. Paste unchanged into a <script> on the page.
const css = n => getComputedStyle(document.documentElement).getPropertyValue(n).trim();
const fmt = new Intl.NumberFormat('en-US');
const pct = (v, d = 1) => (v >= 0 ? '+' : '−') + Math.abs(v).toLocaleString('en-US', { minimumFractionDigits: d, maximumFractionDigits: d }) + '%';
const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const charts = [];
function base() {
  return { textStyle: { fontFamily: css('--font-text'), color: css('--c-text-muted') },
    grid: { left: 48, right: 16, top: 32, bottom: 32, containLabel: true },
    tooltip: { trigger: 'axis', backgroundColor: css('--c-card'), borderColor: css('--c-line'),
      textStyle: { color: css('--c-text') }, valueFormatter: v => fmt.format(v) },
    animation: !matchMedia('(prefers-reduced-motion: reduce)').matches, animationDuration: 900,
    animationEasing: 'cubicOut', animationDurationUpdate: 300 };
}
function chart(el, build) { const c = echarts.init(el, null, { renderer: 'svg' }); const draw = () => c.setOption(build(), true);
  draw(); charts.push(draw); new ResizeObserver(() => c.resize()).observe(el); return c; }
matchMedia('(prefers-color-scheme: dark)').addEventListener('change', () => charts.forEach(d => d()));
