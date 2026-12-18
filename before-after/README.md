# Before and after: the same prompt, with and without the skill

This is the test behind the article. Same prompt, same CSV. The only difference: “after” has the design skill installed.

## The prompt

```
Build me a sales dashboard as a single HTML file from the attached CSV.
The data is made-up sample data.
```

Attachment: [`data/sales-sample-data.csv`](data/sales-sample-data.csv). 460 rows, January 2025 to November 2026, columns `month, region, product_group, revenue_eur, plan_eur, units`. Generated with [`data/generate_sample_data.py`](data/generate_sample_data.py) (fixed seed, so every run sees the same numbers). **All numbers are made up.**

## How to repeat the test

1. Open a new chat on claude.ai, outside any project, with no custom style and your own skills switched off.
2. Paste the prompt, attach the CSV, send. Save the HTML Claude returns as `before.html`.
3. Upload your skill (see the main README), switch it on, open another new chat and send exactly the same prompt and CSV. Save the result as `after.html`.
4. Open both side by side, in light mode, dark mode and at phone width.

Write down the date, the model, whether Claude asked questions and which skills it loaded (it shows in the chat).

## Before: three runs without a skill (December 17, 2026)

The original runs were done with a German version of the prompt and of the CSV (same numbers, German column names), so the labels in these files are German.

| Run | File | Screenshots |
|---|---|---|
| Fable 5.2, run A | [before-fable-5-2-a.html](before/before-fable-5-2-a.html) | [light](before/screenshots/before-fable-5-2-a-desktop-light.png) · [dark](before/screenshots/before-fable-5-2-a-desktop-dark.png) · [phone](before/screenshots/before-fable-5-2-a-phone.png) |
| Fable 5.2, run B | [before-fable-5-2-b.html](before/before-fable-5-2-b.html) | [light](before/screenshots/before-fable-5-2-b-desktop-light.png) · [dark](before/screenshots/before-fable-5-2-b-desktop-dark.png) · [phone](before/screenshots/before-fable-5-2-b-phone.png) |
| Opus 5.5 | [before-opus-5-5.html](before/before-opus-5-5.html) | [light](before/screenshots/before-opus-5-5-desktop-light.png) · [dark](before/screenshots/before-opus-5-5-desktop-dark.png) · [phone](before/screenshots/before-opus-5-5-phone.png) |

What stood out:

- None of the runs asked a question. All three were surprisingly tidy.
- All three look almost the same: system font, the same blue, four KPIs with a previous-year comparison, a line of actual vs. plan, bars with a plan marker, a red/blue heatmap.
- The details drift from run to run: “4.9 M €” vs. “4.88 M €”, “units” vs. “pcs”, a sample-data banner in one run and not in the next, data date, source and definitions missing in the first run.

So the point is not “ugly vs. pretty”. Without a skill the dashboards are fine but generic, and they are not consistent from one chat to the next.

## After: with the skill

Coming soon. The “after” runs with the example skill [`dashboard-style-prompt-practice`](../example-skill/) will be added here.

## After: the same test with the skill (December 18, 2026)

| Run | File | Screenshots |
|---|---|---|
| Opus 5.5, skill switched on | [after-opus-5-5.html](after/after-opus-5-5.html) | [light](after/screenshots/after-opus-5-5-light.png) · [dark](after/screenshots/after-opus-5-5-dark.png) · [phone](after/screenshots/after-opus-5-5-phone.png) |

New chat, no project, Opus 5.5, the same German prompt and CSV (pasted as text this time, which is why the source line says `attachment.txt`). The only difference: the Prompt & Practice dashboard skill was switched on.

- Claude asked no questions. Its first line said it would stick to the dashboard style.
- The result has the wordmark, the skill's colors and fonts, the sample-data banner, data date and source, and light, dark and phone layouts.
- Claude said it checked all three views and ran the skill's checklist with no findings.
