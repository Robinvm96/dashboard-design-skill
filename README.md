# Dashboard Design Skill

Companion repository for the article **“How to create your custom Dashboard Design Skill”** on [Prompt & Practice](https://promptandpracticeai.substack.com).

> New Claude prompts, tools and skills, regularly: [subscribe to Prompt & Practice](https://promptandpracticeai.substack.com/subscribe).

Ask Claude for a dashboard and you get a good one: clean, with KPIs, charts and filters. Ask again in a new chat and you get a slightly different good one. A **design skill** fixes that. It is a small folder of instructions that Claude reads before every dashboard, so every page comes out in your colors, fonts, layout and rules.

This repo gives you everything to build your own:

| Folder | What it is |
|---|---|
| [`builder/`](builder/) | **Style Builder**, a single HTML file. Pick a style, adjust it with a live preview, download your skill as a ZIP. |
| [`example-skill/`](example-skill/) | A finished skill (“Prompt & Practice” style) as a folder and as a ZIP, so you can see what a result looks like. |
| [`template/`](template/) | An empty skill with placeholders, for anyone who prefers to write it by hand. |
| [`guide/`](guide/) | The [questionnaire](guide/questionnaire.md) (eight topics to decide first) and a [prompt](guide/build-prompt.md) that lets Claude build the skill with you. |
| [`before-after/`](before-after/) | The test from the article: the same prompt and made-up CSV, with and without the skill. |

![Style Builder with the sample dashboard](docs/screenshots/builder-dashboard-light.png)

## Quick start

1. **Open the builder.** Download [`builder/index.html`](builder/index.html) and open it in your browser, or use the hosted version if GitHub Pages is switched on for this repo (`https://<user>.github.io/dashboard-design-skill/builder/`). It needs no install; fonts load from Google Fonts.
2. **Pick a style.** Start from one of the seven presets on the left.
3. **Make it yours.** Colors for light and dark, fonts, text roles (title, KPI value, labels, chart values …), spacing, number and date format, logo. Switch the preview between light and dark, desktop and phone.
4. **Tune the components.** Open the *Components* tab, pick a part under *Show* (KPI tile, bar chart, line, waterfall, table, filters, tabs) and decide how it should look. The defaults are fine if you want to skip this.
5. **Export.** Give the skill a name and click **Download skill as ZIP**.
6. **Upload it to Claude.** In claude.ai go to *Settings → Capabilities → Skills*, upload the ZIP and switch it on.
7. **Test it.** Open a new chat and ask for a dashboard, for example with the CSV and prompt from [`before-after/`](before-after/). Claude should load the skill by itself; the chat shows when it does.

Not sure what to choose? Go through the [questionnaire](guide/questionnaire.md) first.

## What is in a skill

```
dashboard-style-prompt-practice/
  SKILL.md                 core: precedence, tokens, fonts, layout, required texts, principles, checklist
  charts/echarts.md        chart basics (ECharts)
  charts/colors.md         color rules for charts and KPIs
  charts/bar-ranking.md    bar chart for rankings
  charts/bar-comparison.md bars vs. previous year or plan
  charts/line.md           line chart
  charts/waterfall.md
  components/kpi.md        KPI tile
  components/delta.md      how changes are written (+2.8% vs. prev. year)
  components/tables.md
  components/forms.md      filters and buttons
  components/tabs.md
  js/charts.js             shared chart helpers
```

`SKILL.md` tells Claude which of the other files to read, depending on what the page contains. That keeps the core short and Claude's context small.

## Notes

- **Sample data only.** Every number in this repo is made up and marked as such.
- **The example brand is an example.** “Prompt & Practice” and its colors are the author's own style, included only to show what a finished skill looks like. Build your own style rather than reusing it.
- The ZIP download works when you open the builder as a local file or on GitHub Pages. Inside a Claude artifact shared outside your organization, downloads may be blocked; copy the files from the list under the download button instead.

## Roadmap

- “After” runs with the skill in [`before-after/`](before-after/) (coming soon)
- A map component (regions on a map)
- More presets

## More like this

This repo is part of [Prompt & Practice](https://promptandpracticeai.substack.com), a newsletter about using Claude in real work: prompts, tools and skills you can copy, with the material behind them on GitHub.

- Newsletter: [promptandpracticeai.substack.com](https://promptandpracticeai.substack.com/subscribe)
- YouTube: [@prompt.and.practice](https://www.youtube.com/@prompt.and.practice)

The skills you export from the builder contain your brand only. Nothing from Prompt & Practice ends up in your dashboards.

## License

Code and templates: [MIT](LICENSE). The “Prompt & Practice” name and brand style are not covered by the license.
