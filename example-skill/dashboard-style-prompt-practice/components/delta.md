# Comparison value

Part of the skill `dashboard-style-prompt-practice`. Load `SKILL.md` first.

## When

Every change vs. previous year, plan or previous month: in tiles, tables and tooltips. The same everywhere, because readers would otherwise have to learn the pattern again.

## Pattern

```html
<span class="delta up">▲ +2.8%</span> <span class="ref">vs. prev. year</span>
```
```css
.delta.up { color: var(--c-good); } .delta.down { color: var(--c-bad); }
.ref { color: var(--c-text-muted); }
```

## Rules

- Form: colored text without a surface, because that is the chosen default.
- Always a sign, the symbol ▲ ▼ and a reference (“vs. prev. year”, “vs. plan”), because the number alone says nothing.
- A real minus sign (−, U+2212), because the hyphen is too short.
- Percentages with 1 decimal; percentage points as “pp” when rates are compared.
- Good and bad depend on the metric: rising costs are `down`. When in doubt, ask.
- Zero: “±0.0%” in `--c-text-muted`, because it is neither good nor bad.

## Common mistakes

- Color only, no sign.
- Percent and percentage points mixed up.
