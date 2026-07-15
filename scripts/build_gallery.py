#!/usr/bin/env python3
"""Build the README preview grid, full HTML gallery, and compact template catalog."""
from __future__ import annotations

import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INDEX = json.loads((ROOT / "assets" / "template-index.json").read_text())
FEATURED = ["soft-editorial", "sakura-chroma", "neo-grid-bold", "blue-professional", "creative-mode", "long-table", "studio", "retro-zine", "vellum", "signal", "block-frame", "biennale-yellow"]
FEATURED_NOTES = {
    "soft-editorial": "温暖纸张感、优雅衬线字体；适合有叙事感的分享、文化或品牌内容。",
    "sakura-chroma": "日系复古唱片包装感；适合有鲜明主题、想让人一眼记住的演示。",
    "neo-grid-bold": "大字与网格的潮流编辑风；适合创意提案、产品发布与年轻团队。",
    "blue-professional": "克制的奶油底与钴蓝色；适合工作汇报、策略、数据和管理层沟通。",
    "creative-mode": "明快多色、表达力强；适合创意工作、课程、活动和轻松的品牌介绍。",
    "long-table": "温暖餐桌与杂志气质；适合社群、生活方式、故事型主题。",
    "studio": "黑底黄字、舞台感强；适合设计、创意、产品和高能量的开场。",
    "retro-zine": "复印小志与手写感；适合个人表达、独立创作和非正式分享。",
    "vellum": "深蓝与暖黄、安静有学术气质；适合研究、培训和深度内容。",
    "signal": "深色、稳重、有机构感；适合策略、组织、年度总结和正式叙事。",
    "block-frame": "粗黑边框与彩色块；适合大胆、直接、需要强调重点的表达。",
    "biennale-yellow": "亮黄与靛蓝、具有展览海报感；适合艺术、文化和主题活动。",
}


def preview(slug: str) -> str:
    matches = sorted((ROOT / "assets" / "previews").glob(f"{slug}-*.png"))
    return f"../assets/previews/{matches[0].name}" if matches else ""


def card(item: dict, prefix: str = "../") -> str:
    image = preview(item["slug"])
    image = prefix + image.removeprefix("../")
    return f'''<article class="card"><img src="{html.escape(image)}" alt="{html.escape(item['name'])} preview"><div><h2>{html.escape(item['name'])}</h2><p>{html.escape(item['tagline'])}</p><code>{html.escape(item['slug'])}</code></div></article>'''


def readme_template(item: dict) -> str:
    """Render a compact, three-across preview strip for a GitHub README."""
    images = sorted((ROOT / "assets" / "previews").glob(f"{item['slug']}-*.png"))
    preview_strip = "\n".join(
        f'<img src="assets/previews/{image.name}" width="32%" alt="{html.escape(item["name"])} — slide {image.stem.rsplit("-", 1)[-1]}">'
        for image in images[:3]
    )
    return f"### {item['name']} (`{item['slug']}`)\n\n<p>{preview_strip}</p>"


def main() -> None:
    templates = INDEX["templates"]
    by_slug = {item["slug"]: item for item in templates}
    featured = [by_slug[slug] for slug in FEATURED if slug in by_slug]
    css = """body{margin:0;background:#f5f2eb;color:#151515;font:16px/1.45 system-ui,sans-serif}main{max-width:1400px;margin:auto;padding:48px 24px}h1{font-size:clamp(2.2rem,5vw,4.5rem);line-height:1;margin:0 0 12px}.lead{max-width:720px;color:#555}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:20px;margin-top:32px}.card{overflow:hidden;background:white;border:1px solid #ded8cf;border-radius:16px;box-shadow:0 8px 24px #0000000d}.card img{display:block;width:100%;aspect-ratio:16/9;object-fit:cover;background:#ddd}.card div{padding:16px}.card h2{margin:0 0 6px;font-size:1.15rem}.card p{margin:0 0 14px;color:#555}.card code{background:#eee7dd;padding:3px 6px;border-radius:5px}.notice{padding:14px 16px;border-left:4px solid #e2a900;background:#fff8d9}a{color:#0b55aa}"""
    gallery = f"""<!doctype html><html lang=\"zh-CN\"><meta charset=\"utf-8\"><meta name=\"viewport\" content=\"width=device-width,initial-scale=1\"><title>HTML 演示模板画廊</title><style>{css}</style><main><p><a href=\"../index.html\">← 返回项目首页</a></p><h1>34 套 HTML 演示模板</h1><p class=\"lead\">每张卡片都是模板真实截图。先凭视觉选择喜欢的风格，再把卡片下方的模板代号告诉 AI；成品会沿用该模板的字体、配色、构图和动效语言。</p><p class=\"notice\">模板来自 Zara Zhang 的 <a href=\"https://github.com/zarazhangrui/beautiful-html-templates\">beautiful-html-templates</a>，按 MIT 许可证随本项目分发；完整声明见 <code>THIRD_PARTY_NOTICES.md</code>。</p><section class=\"grid\">{''.join(card(item) for item in templates)}</section></main></html>"""
    (ROOT / "gallery").mkdir(exist_ok=True)
    (ROOT / "gallery" / "index.html").write_text(gallery)
    template_sections = "\n\n".join(readme_template(item) for item in templates)
    readme = f"""# HTML Presentation Designer

Create beautiful, interactive web presentations with an AI coding agent.

Start from scratch with a topic, rough outline, or text pasted into chat. Or turn an existing PPTX, PDF, document, image folder, or HTML deck into a new presentation. You bring the story; the Skill helps you make it clear, distinctive, and ready to share.

## What it helps you make

- **A new presentation from an idea or outline** — no existing slides required.
- **A redesigned web presentation from existing material** — including PPTX, PDF, documents, images, and local folders.
- **A presentation for the way it will be used** — a live talk, a shareable link, or touch browsing on a phone or tablet.
- **A real HTML/web presentation** — ready to open offline, export as a PDF, or deploy online when you choose.

## What happens when you use it

1. **Share your starting point.** Paste a brief, outline, or text; attach a PPTX/PDF/images; or point the agent to a local folder.
2. **Confirm four choices in one go.** Before it looks at style, the Skill always asks for your purpose, approximate slide count, content status, and content density — even if some of that seems obvious from your material. This keeps the direction explicit instead of guessed.
3. **Choose the visual direction.** Only after those four answers does it show or suggest templates. Name a template below, ask for three suggested directions, deliberately mix named templates, or request a new visual system.
4. **Review the story, then get the deck.** The agent reads your materials, proposes a concise structure, builds the HTML presentation, and checks every slide for overflow, missing assets, contrast, and offline use.
5. **Choose how to deliver it.** Keep the files, export a PDF, get publishing instructions, or explicitly ask for deployment help.

## Install and start

Run **one** of these commands in Terminal. After installing, start a new conversation in your coding agent and use the matching call below.

### Codex

```bash
git clone https://github.com/leobuilder/html-presentation-designer.git ~/.codex/skills/html-presentation-designer
```

Or, instead of using Terminal, paste this into Codex and let it install the Skill for you:

```text
Install the Skill from https://github.com/leobuilder/html-presentation-designer
```

After installation, paste this into a new Codex task:

```text
Use $html-presentation-designer to create a web presentation about my new product. I only have a rough outline; show me three visual directions first.
```

### Claude Code

```bash
git clone https://github.com/leobuilder/html-presentation-designer.git ~/.claude/skills/html-presentation-designer
```

Then start Claude Code and type:

```text
/html-presentation-designer
```

Follow it with your request, for example: `Create a speaker-led HTML presentation for a community workshop.`

### Gemini CLI

```bash
gemini skills install https://github.com/leobuilder/html-presentation-designer
```

Then run `/skills list` to confirm it appears, and start a new Gemini CLI chat with:

```text
Use the html-presentation-designer skill to redesign my existing PPTX as a web presentation. Keep the useful content and images, then show me template options.
```

### Another coding agent

Clone the repository into that agent's Skills folder. If it uses a different folder, use its documented Skills location; otherwise, give the agent this repository link and ask it to read `SKILL.md` before working:

```text
https://github.com/leobuilder/html-presentation-designer
```

## Template gallery

Choose by looking, not by guessing. Every template below shows three real slides at a compact size; the three previews sit side by side so you can scan the full library quickly. Tell your agent the template name in backticks, such as `soft-editorial`.

{template_sections}

## How the Skill is organized

The Skill follows progressive disclosure: it gives the agent only the information needed for the current step, rather than loading every template and reference at once.

| Name | Purpose | Loaded when |
| --- | --- | --- |
| `SKILL.md` | Core workflow, quality rules, and safety constraints | Every invocation |
| `assets/previews/` + `references/template-catalog.md` | Template names, screenshots, and matching guidance | Visual selection |
| `assets/templates/<template>/` | The selected template's HTML, styles, assets, and design guide | After you choose that template |
| `assets/runtime/` | Optional touch, navigation, fullscreen, and safe-area enhancements | Only when the playback scene needs them |
| `scripts/extract_content.py` | Extracts usable content and images from input files | When you provide a PPTX, PDF, or folder |
| `scripts/check_deck.py` + rendering tools | Catches overflow, missing local assets, and offline problems | Before handoff |
| `scripts/export_pdf.mjs` + `scripts/deploy-vercel.sh` | PDF export and explicitly approved deployment | Only after the deck is complete |
| `references/` | Input, playback, licensing, and deployment guidance | Only when that topic applies |

## Design approach

This Skill is designed to make good web presentations approachable without forcing every project into one look or workflow.

1. **Show, then choose.** You react to real previews instead of trying to describe a visual style in design vocabulary.
2. **Keep the promise of the chosen style.** A selected template keeps its typography, color, composition, and motion language; a requested mix or free direction becomes its own consistent system.
3. **Let the message lead.** It works from a blank brief as comfortably as it works from existing slides, while adapting density to a live speaker or a reading-first audience.
4. **Add interaction only when it helps.** Navigation, progressive reveal, touch controls, zoom, and fullscreen guidance are selected for the actual viewing scene, not added as decoration.
5. **Keep control with you.** Your presentation stays local unless you decide to export or publish it; the Skill identifies private material and asks before any upload.

## Keep, share, deploy, or export

After the deck passes its visual and offline checks, choose one of these paths:

| What you want | What to do |
| --- | --- |
| **Keep it on your computer** | Open the delivered `index.html` (or main `.html` file) in any modern browser. No account or upload is needed. |
| **Get a live link with help** | Tell the agent: `Help me deploy this deck to Vercel. I confirm that the files may be uploaded.` It will first ask about privacy and your preferred visibility. |
| **Deploy to Vercel yourself** | From the Skill folder, run `bash scripts/deploy-vercel.sh /path/to/my-deck --confirm-upload`. You will complete Vercel login and visibility choices yourself. |
| **Publish manually** | Ask for GitHub Pages, Netlify, or Vercel instructions. The agent will explain the current steps without uploading anything. |
| **Export a PDF** | Run `node scripts/export_pdf.mjs /path/to/my-deck/index.html presentation.pdf` when Playwright is available, or ask the agent to export it for you. |

Before an online deployment, the Skill asks whether the deck includes private photos, client material, internal information, logos, QR codes, contact details, or other personal data. It never uploads, publishes, or connects an account without your explicit approval.

## Make something worth looking at

Start with an idea. React to what you see. Keep refining until the visual language feels like it belongs to your story.

## Credits

Created by [@leobuilder](https://github.com/leobuilder), inspired by [@zarazhangrui](https://github.com/zarazhangrui).

## License

This project includes a fixed snapshot of [beautiful-html-templates](https://github.com/zarazhangrui/beautiful-html-templates), copyright © Zara Zhang, distributed under the MIT License. See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for the complete notice. User-provided material and third-party fonts, images, logos, and photos keep their own licenses.
"""
    (ROOT / "README.md").write_text(readme)
    home = f"""<!doctype html><html lang=\"zh-CN\"><meta charset=\"utf-8\"><meta name=\"viewport\" content=\"width=device-width,initial-scale=1\"><title>HTML Presentation Designer</title><style>{css}</style><main><h1>把你的内容做成好看的 HTML 演示</h1><p class=\"lead\">这是一个通用 Presentation Skill：你可以给它一句 brief、PPTX、PDF、文档或本地文件夹；它会先让你按真实截图选择视觉模板，再生成可以本地打开、可交互的 HTML 演示。</p><p class=\"notice\"><strong>怎样开始：</strong>先看下方 12 套精选，选择喜欢的模板代号；如果还不满意，打开 <a href=\"gallery/index.html\">全部 34 套模板画廊</a>。之后将目标、受众、语言和已有材料告诉 AI 即可。</p><h2>12 套精选模板</h2><section class=\"grid\">{''.join(card(item, prefix='') for item in featured)}</section><p style=\"margin-top:32px\"><a href=\"gallery/index.html\">查看完整 34 套模板 →</a></p></main></html>"""
    (ROOT / "index.html").write_text(home)
    catalog = ["# Template catalog", "", "Use this compact file to shortlist templates before reading an individual `assets/templates/<slug>/design.md`.", ""]
    for item in templates:
        catalog.extend([f"## {item['name']} (`{item['slug']}`)", item["tagline"], f"- Mood: {', '.join(item['mood'])}", f"- Formality: {item['formality']}; density: {item['density']}; scheme: {item['scheme']}", f"- Best for: {item['best_for']}", f"- Avoid when: {item['avoid_for']}", ""])
    (ROOT / "references" / "template-catalog.md").write_text("\n".join(catalog))


if __name__ == "__main__":
    main()
