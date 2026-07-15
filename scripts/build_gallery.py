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
    """Render three source screenshots for a GitHub README, without extra copy."""
    images = sorted((ROOT / "assets" / "previews").glob(f"{item['slug']}-*.png"))
    markdown_images = "\n".join(
        f"![{item['name']} — slide {image.stem.rsplit('-', 1)[-1]}](assets/previews/{image.name})"
        for image in images[:3]
    )
    return f"### {item['name']}\n\n{markdown_images}"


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

Create beautiful, interactive HTML presentations with an AI coding agent.

Start from nothing — a topic, rough outline, or text pasted into chat is enough. Or bring an existing PPTX, PDF, document, image folder, or HTML deck and turn it into a new web presentation. Describe what you want to communicate, choose a visual direction, and let the Skill build it.

## Key features

- **Start from scratch or redesign existing material.** Work from an idea, outline, notes, documents, PPTX, PDF, images, or a local folder.
- **Choose visually, not verbally.** Compare real presentation previews before committing to a direction.
- **Use a template, mix directions, or create something new.** Preserve a named template faithfully, deliberately mix named styles, or ask for a newly designed visual system.
- **Adapt to the audience and device.** Build for a live talk, a shared link, or touch browsing on phones and tablets.
- **Deliver a real web presentation.** Receive a complete HTML presentation that can be opened locally or deployed online, depending on your needs.

## Install and use

### Codex

Place this repository in `~/.codex/skills/html-presentation-designer/`, or in `<your-project>/.codex/skills/html-presentation-designer/`.

Then ask:

```text
Use $html-presentation-designer to create an HTML presentation about my new product.
```

### Claude Code and other coding agents

Clone this repository into your agent's configured Skills directory, or give the agent access to this repository's `SKILL.md`. Then describe your goal in plain language.

```text
Create a speaker-led HTML presentation for a community workshop.
I only have a rough outline. Show me three visual directions first.
```

```text
Redesign this existing PPTX as an HTML presentation.
Keep the content and useful images, but create a more distinctive visual style.
```

## Template gallery

The Skill includes 34 bundled HTML presentation systems. Each one is shown below with three real slides. Tell your agent the template name you like, or ask it to help you compare directions.

{template_sections}

## Architecture

```text
SKILL.md              Workflow and quality rules for the agent
assets/templates/     34 bundled visual systems
assets/previews/      Real template screenshots
assets/runtime/       Optional navigation and touch enhancements
scripts/              Extraction, checking, export, and deployment tools
references/           Input, playback, licensing, and deployment guidance
```

The agent first reads a compact template catalog, then loads the selected template's full design system only after you choose a direction.

## Share or export

Every deck can remain as files on your computer or be deployed online, depending on your needs. After creation, choose to keep it local, receive manual publishing instructions, or explicitly authorize the agent to assist with a Vercel deployment.

Before any upload, the Skill asks whether the deck contains private photos, client material, internal information, logos, QR codes, or personal details. It never publishes, uploads, or connects an account without your approval. PDF export is also available when you need a static version.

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
