# Questionnaire: eight topics to settle before you write a dashboard design skill

Answer these before you open the builder or write `SKILL.md`. The [Style Builder](../builder/) covers topics 3 to 7 with sliders and color pickers. Topics 1, 2 and 8 are decisions only you can make.

## 1. Purpose and scope

- [ ] Who looks at the dashboards (roles)? On which device (desktop, phone, both, rough share)?
- [ ] How often and what for (daily or weekly, a decision or an overview)?
- [ ] Where are they published, and who has access?
- [ ] Which rules are binding, and which are only recommendations?

## 2. Brand and identity

- [ ] Logo (file or none), where it sits, how large.
- [ ] Brand name, tone of the texts.
- [ ] If you work for a company *and* for your own brand: two separate skills, or one skill with two themes?

## 3. Colors

- [ ] One accent color, the neutrals (page, card, text, muted text, borders, grid).
- [ ] Fixed meanings: good, bad, warning. Never color alone (add ▲▼ or a sign)?
- [ ] Series colors: bars without highlight, highlight, current year vs. previous year, groups up to 6 and above 6.
- [ ] Light and dark mode, contrast target (e.g. WCAG AA).

## 4. Fonts and numbers

- [ ] Font pairing: headings, numbers (tabular digits), body text.
- [ ] Size steps: title, KPI value, text, label.
- [ ] Number and date format, units (thousands, millions), rounding, language.

## 5. Layout

- [ ] Page grid and maximum width, spacing unit (e.g. 4px), corner radius.
- [ ] Header (title, one sentence under it, data date), order: intro, KPIs, charts, details.
- [ ] Borders or shadows, what changes on phones (from which width).

## 6. Components

- [ ] Which named building blocks you need: KPI tile, comparison value, chart types, table, filters, tabs, map.
- [ ] For each: look (corners, borders), states (normal, hover, active, disabled), default variant.

## 7. Chart rules

- [ ] Which chart for which question (ranking, trend, bridge, share).
- [ ] Axes (start at 0?), labels on data points, legends, tooltips.
- [ ] Animation (on load only? respect “reduce motion”), what is forbidden (two y-axes, pie charts with 9 slices …).

## 8. Required elements and quality

- [ ] Data date, source, definitions, a banner for sample data.
- [ ] Accessibility: contrast, never color alone, keyboard focus, table view for charts.
- [ ] Tech: one HTML file? Which chart library and version? Escape data before it goes into HTML. Filters are not access control.
- [ ] A checklist with search commands that Claude runs against its own result before handing it over.
- [ ] Who maintains the skill, and how you version it.
