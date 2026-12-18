---
name: my-dashboard-style
description: Binding design style for all HTML dashboards by [YOUR BRAND], with color and font tokens for light and dark mode, page layout, required texts, chart rules and a checklist. Always load this skill before you build or change a dashboard, a KPI report, a chart, a KPI tile or a data table as HTML, even if the style is not mentioned. It tells you which extra files to load depending on what the page contains.
user-invocable: true
argument-hint: "[file or short description of the dashboard]"
allowed-tools: Bash, Read
---

# Dashboard style “[STYLE NAME]”

<!-- Replace every [PLACEHOLDER]. Keep a short "because ..." after each rule: Claude follows rules better when it knows why they exist. Keep this file under ~250 lines and move details into the extra files. -->

Applies to every HTML page with data that you build for [YOUR BRAND].

## 1. Precedence when rules conflict

1. Explicit wishes in the current request, because they are the latest intent.
2. This skill, because it defines the brand for dashboards.
3. General standards (WCAG AA, chart library defaults), because they only fill gaps.

## 2. What to load when

| File | Load when the page contains … |
|---|---|
| `charts/echarts.md` | any chart |
| `charts/colors.md` | any chart, a KPI with a change, or a color scale |
| `charts/[chart-type].md` | one file per chart type you use |
| `components/kpi.md` | KPI tiles |
| `components/tables.md` | a table |
| `components/forms.md` | filters, dropdowns, buttons |

## 3. Tokens

Copy this block into `<style>` unchanged. Every color on the page comes from a token, because otherwise light and dark drift apart.

```css
:root {
  color-scheme: light;
  --font-head: [FONT], Arial, sans-serif;
  --font-num: [FONT], Arial, sans-serif;
  --font-text: [FONT], Arial, sans-serif;
  --w-head: [700]; --w-num: [600];
  --s-title: [32px]; --s-kpi: [28px]; --s-text: [15px]; --s-label: [12px]; --lh: [1.5];
  --u: [4px]; --r: [8px]; --r-bar: [4px]; --bw: [1px];
  --c-accent: [#HEX]; --c-brand: [#HEX]; --c-on-accent: [#HEX];
  --c-page: [#HEX]; --c-card: [#HEX]; --c-line: [#HEX]; --c-grid: [#HEX];
  --c-text: [#HEX]; --c-text-muted: [#HEX]; --c-kpi: [#HEX];
  --c-bar: [#HEX]; --c-bar-hl: [#HEX]; --c-cy: [#HEX]; --c-py: [#HEX];
  --c-good: [#HEX]; --c-bad: [#HEX]; --c-warn: [#HEX]; --c-warn-bg: [#HEX];
}
@media (prefers-color-scheme: dark) {
  :root:not([data-theme=light]) {
    color-scheme: dark;
    /* the same color tokens with dark values */
  }
}
```

## 4. Fonts

- Headings: [FONT, WEIGHT]. Numbers: [FONT], always `font-variant-numeric: tabular-nums`, because columns must line up. Text and labels: [FONT].
- How the fonts are loaded: [link / system font / self-hosted].
- Sizes: title, KPI, text, labels. Nothing below [12px], because it becomes unreadable on phones.

## 5. Page layout

Top to bottom, so every page reads the same way:
1. Brand: [logo file in `assets/` or wordmark].
2. Header: title, one sentence under the title, data date and source.
3. Sample data banner when the data is made up.
4. Filter row.
5. KPI tiles, 2 to 4.
6. Charts in cards.
7. Detail table.
8. Footer: source, data date, definitions.

## 6. Required texts

- Sentence under the title: what, which period, which limitation, because readers draw wrong conclusions otherwise.
- Data date as [DATE FORMAT] and the source, because numbers without an origin cannot be checked.
- Banner for made-up data: “[SAMPLE DATA SENTENCE]”, because screenshots get passed around.

## 7. Layout

- Spacing in multiples of [4px], corners [8px], [borders or shadows], max. width [1200px].
- Phones below [640px]: [what changes, what stays the same].
- Light and dark: [follow the system / toggle / both].

## 8. Principles

- [3 to 5 guiding principles, e.g. “Data loud, everything else quiet”, “Never color alone”, “Red only for bad news”.]
- Number format: [locale, decimals, units], always through `Intl.NumberFormat('[LOCALE]')`.

## 9. Checklist

Run these commands against the finished file (`F=dashboard.html`) and fix every hit before handing it over.

```bash
grep -c -- "--c-accent" "$F"              # >= 1: token block is in
grep -c "prefers-color-scheme: dark" "$F"  # >= 1: dark mode present
grep -c "tabular-nums" "$F"                # >= 1: equal-width digits
grep -nE "toFixed\(" "$F"                  # empty: only Intl.NumberFormat
# add one line per rule you want to enforce
```
