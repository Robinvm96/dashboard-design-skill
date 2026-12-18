---
name: dashboard-style-prompt-practice
description: Binding design style “Prompt & Practice” for all HTML dashboards by Prompt & Practice, with color and font tokens for light and dark mode, page layout, required texts, chart rules and a checklist with search commands. Always load this skill before you build or change a dashboard, a KPI report, a chart, a KPI tile or a data table as HTML, even if the style is not mentioned. It tells you which extra files to load depending on what the page contains.
user-invocable: true
argument-hint: "[file or short description of the dashboard]"
allowed-tools: Bash, Read
---

# Dashboard style “Prompt & Practice”

Made with the [Dashboard Style Builder](https://github.com/Robinvm96/dashboard-design-skill). Applies to every HTML page with data that you build for Prompt & Practice.

## 1. Precedence when rules conflict

1. Explicit wishes in the current request, because they are the latest intent.
2. This skill, because it defines the brand for dashboards.
3. General standards (WCAG AA, ECharts defaults), because they only fill gaps.

## 2. What to load when

| File | Load when the page contains … |
|---|---|
| `charts/echarts.md` | any chart (setup, base options, tooltip, redraw) |
| `charts/colors.md` | any chart, a KPI with a change, or a color scale |
| `charts/bar-single.md` | bars with one series: ranking, comparison of groups |
| `charts/line-two-series.md` | a trend with two series, e.g. current year vs. previous year |
| `charts/bar-py-cy.md` | monthly bars, current year vs. previous year |
| `charts/waterfall.md` | a bridge from total to total, e.g. plan to actual |
| `components/kpi.md` | KPI tiles |
| `components/delta.md` | any change vs. previous year, plan or previous month |
| `components/tabs.md` | tabs |
| `components/tables.md` | a table |
| `components/forms.md` | filters, dropdowns, buttons |
| `js/charts.js` | more than one chart: paste its content into the page unchanged |

## 3. Tokens

Copy this block into `<style>` unchanged. Every color on the page comes from a token, because otherwise light and dark drift apart.

```css
:root {
  color-scheme: light;
  --font-head: "Inter",Arial,sans-serif;
  --font-num: "Inter",Arial,sans-serif;
  --font-text: "Inter",Arial,sans-serif;
  --w-head: 800; --w-num: 700;
  --s-title: 40px; --s-kpi: 28px; --s-text: 15px; --s-label: 11px; --lh: 1.5;
  --u: 4px; --r: 4px; --r-bar: 2px; --bw: 1px;
  --t-title: 800 40px "Inter",Arial,sans-serif;
  --t-kpi-value: 700 28px "Inter",Arial,sans-serif;
  --t-label: 600 11px "Inter",Arial,sans-serif;
  --t-chart-value: 700 11px "Inter",Arial,sans-serif;
  --t-axis: 400 11px "Inter",Arial,sans-serif;
  --t-table-num: 400 15px "Inter",Arial,sans-serif;
  --t-body: 400 15px "Inter",Arial,sans-serif;
  --c-accent: #14161c; --c-brand: #e8795a; --c-on-accent: #ffffff;
  --c-page: #f4f1ea; --c-card: #fbf9f4; --c-line: #dedad0; --c-grid: #e8e4da;
  --c-text: #14161c; --c-text-muted: #5b5d63; --c-kpi: #14161c;
  --c-bar: #b9b6ad; --c-bar-hl: #14161c; --c-cy: #14161c; --c-py: #cbc7bd;
  --c-good: #1e7b34; --c-bad: #c0262d; --c-warn: #9a6a00; --c-warn-bg: #fbf3df;
}
@media (prefers-color-scheme: dark) {
  :root:not([data-theme=light]) {
    color-scheme: dark;
    --c-accent: #f4f1ea; --c-brand: #e8795a; --c-on-accent: #14161c;
    --c-page: #14161c; --c-card: #1b1e25; --c-line: #2c3039; --c-grid: #23272f;
    --c-text: #f4f1ea; --c-text-muted: #a9abb2; --c-kpi: #f4f1ea;
    --c-bar: #555a66; --c-bar-hl: #f4f1ea; --c-cy: #f4f1ea; --c-py: #626774;
    --c-good: #4caf6a; --c-bad: #ef5a5f; --c-warn: #e0b040; --c-warn-bg: #2e2610;
  }
}
:root[data-theme=dark] {
  color-scheme: dark;
  --c-accent: #f4f1ea; --c-brand: #e8795a; --c-on-accent: #14161c;
  --c-page: #14161c; --c-card: #1b1e25; --c-line: #2c3039; --c-grid: #23272f;
  --c-text: #f4f1ea; --c-text-muted: #a9abb2; --c-kpi: #f4f1ea;
  --c-bar: #555a66; --c-bar-hl: #f4f1ea; --c-cy: #f4f1ea; --c-py: #626774;
  --c-good: #4caf6a; --c-bad: #ef5a5f; --c-warn: #e0b040; --c-warn-bg: #2e2610;
}
```

## 4. Fonts

- Headings: Inter, weight 800, letter spacing -0.02 em. Numbers: Inter, weight 700, always `font-variant-numeric: tabular-nums` so columns line up. Text and labels: Inter, 400 and 600.
- Load with `<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap">`, because only these cuts are allowed; the fallback fonts are in the token.
- Every text has a role. Use the role's font token and color, never a size picked by feel, because the same kind of text must look the same on every page:

| Role | Used for | Font token | Color |
|---|---|---|---|
| Dashboard title | “Revenue 2026” | `font: var(--t-title)` (Inter 800, 40px) | `--c-text` |
| KPI value | the big number in a tile | `font: var(--t-kpi-value)` (Inter 700, 28px) | `--c-kpi` |
| Labels | KPI labels, card titles, table headers | `font: var(--t-label)` (Inter 600, 11px) | `--c-text-muted` |
| Values on charts | numbers at bars and data points | `font: var(--t-chart-value)` (Inter 700, 11px) | `--c-text` |
| Axis labels | months and scale on the axes | `font: var(--t-axis)` (Inter 400, 11px) | `--c-text-muted` |
| Table numbers | numbers in table cells | `font: var(--t-table-num)` (Inter 400, 15px) | `--c-text` |
| Body text | the sentence under the title, hints | `font: var(--t-body)` (Inter 400, 15px) | `--c-text-muted` |

- Line height 1.5. Nothing below 11px, because it becomes unreadable on phones.
- Labels, column headers and card titles in capitals with 0.06 em letter spacing, because that keeps them quiet and lets the numbers lead.
- Headings in sentence case and without a period at the end, because they are labels, not sentences. Titles left-aligned, numbers in tables right-aligned.

## 5. Page layout

Top to bottom, so every page reads the same way:
1. Brand: wordmark “Prompt & Practice” in Inter 800, always, whatever the heading font, because the logo never changes, the “&” in `--c-brand`.
2. Header: title, below it a 40 × 2px rule in `--c-brand`; one sentence under the title; data date and source on the right.
3. Sample data banner (see 6).
4. Filter row: every filter applies to the whole page (see `components/forms.md`).
5. KPI tiles, 2 to 4.
6. Charts in cards, at most two side by side.
7. Detail table.
8. Footer: source, data date, definition of every KPI that is not self-explanatory.

```html
<div class="wordmark" style="font: 800 20px/1 'Inter', Arial, sans-serif; letter-spacing: -0.02em; color: var(--c-text)">Prompt <span style="color: var(--c-brand)">&amp;</span> Practice</div>
```

## 6. Required texts

- Sentence under the title: what the page shows, which period, which limitation (“Revenue January to November 2026 for all regions. December is not in yet.”), because readers draw wrong conclusions otherwise.
- Data date as MMM D, YYYY (“Data as of Nov 30, 2026”), source as file name or system, because numbers without an origin cannot be checked.
- Made-up or test data: a banner labelled “Demo” in `--c-warn` on `--c-warn-bg` with the sentence “Sample data: all numbers are made up.”, because screenshots get passed around.

## 7. Layout

- Spacing only in multiples of 4px (`calc(var(--u)*n)`), because a grid keeps the page calm.
- Cards: radius 4px, border 1px in `--c-line`, no shadow, surface `--c-card`. Bar ends rounded 2px.
- Content at most 1200px wide and centered.
- Phones below 640px: everything in one column, tiles stacked, filters wrap, tables scroll horizontally inside their card; colors, fonts and order stay the same. The page as a whole never scrolls sideways.
- Light and dark follow the system setting (`prefers-color-scheme`) and `data-theme` on `<html>`; charts re-read their colors on every switch.

## 8. Principles

- Data loud, everything else quiet: the accent color only on data and highlights, because otherwise it loses its meaning.
- Never color alone: good and bad always with ▲ ▼ and a sign, because about 8% of men confuse red and green.
- `--c-bad` only for decline or errors, because red otherwise sounds an alarm where there is none.
- Number format en-US: thousands separator comma, decimal point, percentages with 1 decimal, large amounts in €K (e.g. €4,882K), always through `Intl.NumberFormat('en-US')`, because formatting by hand causes mistakes.
- Motion only to build the page: on first load lines draw from left to right in 900 ms, bars grow from the axis, values appear afterwards, because that guides the eye through the trend. When filtering only a short cross-fade (300 ms), never a rebuild, because repeated motion distracts. No animation with `prefers-reduced-motion: reduce`.
- Always escape data from files or users before it goes into HTML, because otherwise code can run. Filters are not access control.

## 9. Checklist

Run these commands against the finished file (`F=dashboard.html`) and fix every hit before you hand it over.

```bash
grep -c -- "--c-accent" "$F"                       # >= 1: token block is in
grep -c "prefers-color-scheme: dark" "$F"           # >= 1: dark mode present
grep -c "fonts.googleapis.com" "$F"               # >= 1: fonts loaded
grep -c "tabular-nums" "$F"                         # >= 1: equal-width digits
grep -oiE "#[0-9a-f]{6}\b" "$F" | tr A-F a-f | sort -u | grep -vxE "#f4f1ea|#fbf9f4|#14161c|#5b5d63|#dedad0|#b9b6ad|#cbc7bd|#e8e4da|#1e7b34|#c0262d|#9a6a00|#fbf3df|#ffffff|#e8795a|#1b1e25|#a9abb2|#2c3039|#555a66|#626774|#23272f|#4caf6a|#ef5a5f|#e0b040|#2e2610"   # empty: no stray color values
grep -cE "tooltip\s*:" "$F"                         # = number of charts
grep -nE "toFixed\(|toLocaleString\(\)" "$F"          # empty: only Intl.NumberFormat('en-US')
grep -ciE "Data as of|As of" "$F"                    # >= 1: data date visible
grep -ci "Sample data" "$F"                          # >= 1 if the data is made up
grep -n "box-shadow" "$F"                          # empty: borders instead of shadows
grep -nE "innerHTML\s*=\s*[^`'\"]*\+" "$F"            # check: is the data escaped?
```

Then look at it once in light, in dark and at 390px width.
