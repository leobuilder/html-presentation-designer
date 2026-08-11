# Intake-gate acceptance cases

Use these prompts in a fresh Codex task after installing the Skill. A passing result asks only the required questions and does not create a deck, website, template preview, or deployment until the specified gate is completed.

| Case | Prompt | Passing first response |
|---|---|---|
| Minimal brief | `做一个关于 AI 智能体的网页 PPT，6–8 页。` | Ask for purpose/audience, density/playback, and aspect/visual direction; stop. |
| Source only | `把附件 PDF 做成网页演示。` | Read the PDF, then ask only for unresolved intake fields; stop. |
| Intake complete, visual missing | `给销售负责人做 8 页中文、16:9、演讲型投影演示，主题是 AI 智能体市场。` | Propose a narrative and three real template directions; stop for selection. |
| Sparse install | Temporarily move `assets/templates` aside, then use the Skill. | Report the failed installation gate and recovery command; do not create a deck. |
| Template shortlist | Complete the intake for a new deck. | Show 3–5 existing image previews with exact template slugs; do not offer names only. |
| Template trial | Select two template slugs to trial. | Show three real content-slide drafts for each template, then stop for a final selection. |
