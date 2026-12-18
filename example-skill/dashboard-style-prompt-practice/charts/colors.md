# Color rules for charts and KPIs

Part of the skill `dashboard-style-prompt-practice`. Load `SKILL.md` and `charts/echarts.md` first.

## Mapping

| Case | Token | Why |
|---|---|---|
| Bars without highlight | `--c-bar` | grey lets the highlight speak |
| Highlight, hover | `--c-bar-hl` | one color for “look here” |
| Current year | `--c-cy` | what is new gets the accent |
| Previous year | `--c-py` | the comparison stays in the background |
| Good, growth | `--c-good` plus ▲ | never color alone |
| Bad, decline | `--c-bad` plus ▼ | never color alone |
| Warning, demo | `--c-warn` on `--c-warn-bg` | a notice, not an alarm |
| Unranked groups, up to 6 | `--c-accent`, then `--c-bar` and `--c-py`; from 4 groups prefer labelled bars side by side | the palette has only one accent color |
| Steps high to low | `--c-accent` at 100, 75, 50, 30% opacity | one color, clearly ordered |

## Rules

- Highlight: bars grey (`--c-bar`), on hover `--c-bar-hl`, because the eye needs only one place to go.
- No mixed hues, no gradients except the steps above, because every color has a meaning.
- Good and bad depend on the metric: for costs a decline is good. When in doubt, ask.
- Never use status colors as series colors, because a series would otherwise look “bad”.

## Common mistakes

- Red for an ordinary series.
- Previous year in a second accent color instead of grey.
- New hex values in chart code instead of tokens (the checklist finds them).
