# Prompt: let Claude build the skill with you

Use this prompt if you would rather have Claude write the skill from your answers than export it from the builder. Paste it into a new chat, fill in Part B (or paste the “Decision form” the builder exports), and let Claude ask about the gaps.

---

You are building a design skill for HTML dashboards for me. A skill is a folder with a file `SKILL.md` that you read and follow before every dashboard. There is no existing style guide. All decisions are in Part B. Do not invent values that are missing there; ask me instead.

## Part A: the structure to build

### A1. Folder structure

```
[skill-name]/
  SKILL.md              the core every page needs
  components/           one building block per file
    kpi.md tabs.md tables.md forms.md icons.md   (only what I choose in B6)
  charts/
    echarts.md          basics every chart needs
    colors.md           color rules for charts, maps, KPIs
    [type].md           one file per chart type from B7
  js/charts.js          shared helpers pasted into the page (optional)
  assets/               logo, icons, font files (only what I name in B4 and B5)
  gallery.html          shows all documented charts for checking (optional)
```

### A2. Front matter of SKILL.md

`name`, `description`, `user-invocable: true`, `argument-hint`, `allowed-tools: Bash, Read`. The description says in two or three sentences what the skill contains and when it is loaded. Write it so that you load the skill by yourself before every dashboard.

### A3. Content of the main file (core only, no code longer than 20 lines)

1. Precedence: which source wins when rules conflict
2. Table of contents: a table “file, condition, when to load it”, so you only read what the page contains
3. Token block as CSS variables in `:root`, for light and dark: fonts, text, backgrounds, borders, status, dashboard colors, chart colors (categories up to 6 and above 6 groups, series without highlight, year comparison, color steps)
4. Fonts: which for what, how they are loaded, allowed weights, heading rules
5. Page layout: header, title, description sentence, filter row, KPIs, charts, table, footer
6. Required texts: sentence under the title (what, period, limitation), data date and source, banner for sample data
7. Layout: spacing grid, corners, borders, phone rules, light/dark toggle
8. A checklist with search commands that you run against the finished file

### A4. Structure of every extra file

First sentence: belongs to the skill, load the main file first. Then: when to use the building block and when not, a pattern as short code with placeholder data, only values from the token block, rules with a half-sentence reason, states (normal, hover, active, disabled, light, dark, phone), a section “Common mistakes”. At most 100 lines.

### A5. How to work

1. Read Part B. List all empty or contradictory fields and ask before you write anything.
2. Build the core first, show it to me, and only build the extra files after I approve.
3. Add a half-sentence to every rule saying why it exists.
4. At the end: a list of open points, and a test plan that checks whether the skill really loads by itself for a dashboard task.

## Part B: fields I fill in

- **B1. Purpose and audience:** who looks at the dashboards [roles]; device [desktop / phone / both, share]; how often and what for [daily / weekly, decision or overview]; where published [place, access]
- **B2. Principles (3 to 5):** [e.g. data loud, everything else quiet / never color alone / red only for alarms]
- **B3. Colors:** accent [hex]; neutrals [hex list]; status good / warning / critical [hex, hex, hex]; categories up to 6 groups [hex list], above 6 groups [hex list]; bars without highlight [hex], hover and highlight [hex]; year comparison current / previous [hex / hex]; dark mode [yes/no, different values]
- **B4. Fonts and numbers:** heading [font, weight]; numbers [font]; body [font]; sizes [title, card, text, label]; number format [e.g. 1,234.5, MMM D, YYYY]; language [en / de / several]
- **B5. Page layout and brand:** logo [file or none]; header [content]; contact link [yes/no, address]; required header elements [data date, source, filters, toggle]; footer [source, definitions, version]
- **B6. Components I need:** [KPI tile / tabs / map / table / form / icons / more]; per component look [corners, border], states [list]
- **B7. Chart types and rules:** types [bar, line, waterfall, map, more]; labels [values on every point yes/no, exceptions]; tooltips and legends [rules]; good and bad [colors, symbols]; year comparison [how shown]
- **B8. Layout and phone:** spacing grid [e.g. 4px]; corners [radius]; borders or shadows [choice]; phone from [width]: [what changes, what does not]
- **B9. Interaction:** filters [where, effect on everything or single charts]; selection and hover [behaviour]; keyboard and focus [rules]
- **B10. Accessibility:** contrast [target]; never color alone [yes/no]; table view per chart [yes/no]
- **B11. Tech, delivery, security:** ECharts version, no external sources [yes/no]; escape data in HTML [yes/no]; filters are not access control [yes/no, note]; publishing [process, review first, then live]
- **B12. Quality and maintenance:** checklist [points every page must meet]; who maintains the skill [name]; versioning [how]
