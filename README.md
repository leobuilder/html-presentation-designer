# HTML Presentation Designer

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
git clone --depth 1 https://github.com/leobuilder/html-presentation-designer.git ~/.codex/skills/html-presentation-designer
~/.codex/skills/html-presentation-designer/scripts/verify-install.sh
```

Or, instead of using Terminal, paste this into Codex and let it install the Skill for you:

```text
Install the Skill from https://github.com/leobuilder/html-presentation-designer
```

If the install reports that templates or scripts are missing, it was installed as a sparse checkout. Run the displayed recovery command, then rerun `scripts/verify-install.sh`; do not use the Skill until the check passes.

After installation, paste this into a new Codex task:

```text
Use $html-presentation-designer to create a web presentation about my new product. I only have a rough outline; show me three visual directions first.
```

### How visual selection works

After the required intake, the Skill shows 3–5 existing template preview images and asks you to choose up to three templates to trial. It then makes three real content-slide drafts for each selected template before asking you to choose a final direction or a deliberate mix. If your agent cannot render local images, open [Template gallery](https://github.com/leobuilder/html-presentation-designer#template-gallery), scroll to the named template headings, and reply with the exact template slugs you want to trial.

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

### 8-Bit Orbit (`8-bit-orbit`)

<p><img src="assets/previews/8-bit-orbit-1.png" width="32%" alt="8-Bit Orbit — slide 1">
<img src="assets/previews/8-bit-orbit-5.png" width="32%" alt="8-Bit Orbit — slide 5">
<img src="assets/previews/8-bit-orbit-6.png" width="32%" alt="8-Bit Orbit — slide 6"></p>

### Biennale Yellow (`biennale-yellow`)

<p><img src="assets/previews/biennale-yellow-1.png" width="32%" alt="Biennale Yellow — slide 1">
<img src="assets/previews/biennale-yellow-5.png" width="32%" alt="Biennale Yellow — slide 5">
<img src="assets/previews/biennale-yellow-8.png" width="32%" alt="Biennale Yellow — slide 8"></p>

### BlockFrame (`block-frame`)

<p><img src="assets/previews/block-frame-1.png" width="32%" alt="BlockFrame — slide 1">
<img src="assets/previews/block-frame-4.png" width="32%" alt="BlockFrame — slide 4">
<img src="assets/previews/block-frame-8.png" width="32%" alt="BlockFrame — slide 8"></p>

### Blue Professional (`blue-professional`)

<p><img src="assets/previews/blue-professional-1.png" width="32%" alt="Blue Professional — slide 1">
<img src="assets/previews/blue-professional-6.png" width="32%" alt="Blue Professional — slide 6">
<img src="assets/previews/blue-professional-8.png" width="32%" alt="Blue Professional — slide 8"></p>

### Bold Poster (`bold-poster`)

<p><img src="assets/previews/bold-poster-1.png" width="32%" alt="Bold Poster — slide 1">
<img src="assets/previews/bold-poster-4.png" width="32%" alt="Bold Poster — slide 4">
<img src="assets/previews/bold-poster-8.png" width="32%" alt="Bold Poster — slide 8"></p>

### Broadside (`broadside`)

<p><img src="assets/previews/broadside-1.png" width="32%" alt="Broadside — slide 1">
<img src="assets/previews/broadside-13.png" width="32%" alt="Broadside — slide 13">
<img src="assets/previews/broadside-4.png" width="32%" alt="Broadside — slide 4"></p>

### Capsule (`capsule`)

<p><img src="assets/previews/capsule-1.png" width="32%" alt="Capsule — slide 1">
<img src="assets/previews/capsule-4.png" width="32%" alt="Capsule — slide 4">
<img src="assets/previews/capsule-8.png" width="32%" alt="Capsule — slide 8"></p>

### Cartesian (`cartesian`)

<p><img src="assets/previews/cartesian-1.png" width="32%" alt="Cartesian — slide 1">
<img src="assets/previews/cartesian-4.png" width="32%" alt="Cartesian — slide 4">
<img src="assets/previews/cartesian-8.png" width="32%" alt="Cartesian — slide 8"></p>

### Cobalt Grid (`cobalt-grid`)

<p><img src="assets/previews/cobalt-grid-1.png" width="32%" alt="Cobalt Grid — slide 1">
<img src="assets/previews/cobalt-grid-3.png" width="32%" alt="Cobalt Grid — slide 3">
<img src="assets/previews/cobalt-grid-5.png" width="32%" alt="Cobalt Grid — slide 5"></p>

### Coral (`coral`)

<p><img src="assets/previews/coral-1.png" width="32%" alt="Coral — slide 1">
<img src="assets/previews/coral-4.png" width="32%" alt="Coral — slide 4">
<img src="assets/previews/coral-8.png" width="32%" alt="Coral — slide 8"></p>

### Creative Mode (`creative-mode`)

<p><img src="assets/previews/creative-mode-1.png" width="32%" alt="Creative Mode — slide 1">
<img src="assets/previews/creative-mode-4.png" width="32%" alt="Creative Mode — slide 4">
<img src="assets/previews/creative-mode-6.png" width="32%" alt="Creative Mode — slide 6"></p>

### Daisy Days (`daisy-days`)

<p><img src="assets/previews/daisy-days-1.png" width="32%" alt="Daisy Days — slide 1">
<img src="assets/previews/daisy-days-4.png" width="32%" alt="Daisy Days — slide 4">
<img src="assets/previews/daisy-days-8.png" width="32%" alt="Daisy Days — slide 8"></p>

### Editorial Forest (`editorial-forest`)

<p><img src="assets/previews/editorial-forest-1.png" width="32%" alt="Editorial Forest — slide 1">
<img src="assets/previews/editorial-forest-2.png" width="32%" alt="Editorial Forest — slide 2">
<img src="assets/previews/editorial-forest-5.png" width="32%" alt="Editorial Forest — slide 5"></p>

### Editorial Tri-Tone (`editorial-tri-tone`)

<p><img src="assets/previews/editorial-tri-tone-1.png" width="32%" alt="Editorial Tri-Tone — slide 1">
<img src="assets/previews/editorial-tri-tone-3.png" width="32%" alt="Editorial Tri-Tone — slide 3">
<img src="assets/previews/editorial-tri-tone-4.png" width="32%" alt="Editorial Tri-Tone — slide 4"></p>

### Emerald Editorial (`emerald-editorial`)

<p><img src="assets/previews/emerald-editorial-1.png" width="32%" alt="Emerald Editorial — slide 1">
<img src="assets/previews/emerald-editorial-3.png" width="32%" alt="Emerald Editorial — slide 3">
<img src="assets/previews/emerald-editorial-6.png" width="32%" alt="Emerald Editorial — slide 6"></p>

### Grove (`grove`)

<p><img src="assets/previews/grove-1.png" width="32%" alt="Grove — slide 1">
<img src="assets/previews/grove-4.png" width="32%" alt="Grove — slide 4">
<img src="assets/previews/grove-8.png" width="32%" alt="Grove — slide 8"></p>

### Long Table (`long-table`)

<p><img src="assets/previews/long-table-1.png" width="32%" alt="Long Table — slide 1">
<img src="assets/previews/long-table-3.png" width="32%" alt="Long Table — slide 3">
<img src="assets/previews/long-table-7.png" width="32%" alt="Long Table — slide 7"></p>

### Mat (`mat`)

<p><img src="assets/previews/mat-1.png" width="32%" alt="Mat — slide 1">
<img src="assets/previews/mat-4.png" width="32%" alt="Mat — slide 4">
<img src="assets/previews/mat-8.png" width="32%" alt="Mat — slide 8"></p>

### Monochrome (`monochrome`)

<p><img src="assets/previews/monochrome-1.png" width="32%" alt="Monochrome — slide 1">
<img src="assets/previews/monochrome-12.png" width="32%" alt="Monochrome — slide 12">
<img src="assets/previews/monochrome-4.png" width="32%" alt="Monochrome — slide 4"></p>

### Neo-Grid Bold (`neo-grid-bold`)

<p><img src="assets/previews/neo-grid-bold-1.png" width="32%" alt="Neo-Grid Bold — slide 1">
<img src="assets/previews/neo-grid-bold-3.png" width="32%" alt="Neo-Grid Bold — slide 3">
<img src="assets/previews/neo-grid-bold-8.png" width="32%" alt="Neo-Grid Bold — slide 8"></p>

### People's Platform (Block & Bold) (`peoples-platform`)

<p><img src="assets/previews/peoples-platform-1.png" width="32%" alt="People&#x27;s Platform (Block &amp; Bold) — slide 1">
<img src="assets/previews/peoples-platform-4.png" width="32%" alt="People&#x27;s Platform (Block &amp; Bold) — slide 4">
<img src="assets/previews/peoples-platform-8.png" width="32%" alt="People&#x27;s Platform (Block &amp; Bold) — slide 8"></p>

### Pin & Paper (`pin-and-paper`)

<p><img src="assets/previews/pin-and-paper-1.png" width="32%" alt="Pin &amp; Paper — slide 1">
<img src="assets/previews/pin-and-paper-11.png" width="32%" alt="Pin &amp; Paper — slide 11">
<img src="assets/previews/pin-and-paper-3.png" width="32%" alt="Pin &amp; Paper — slide 3"></p>

### Pink Script — After Hours (`pink-script`)

<p><img src="assets/previews/pink-script-1.png" width="32%" alt="Pink Script — After Hours — slide 1">
<img src="assets/previews/pink-script-4.png" width="32%" alt="Pink Script — After Hours — slide 4">
<img src="assets/previews/pink-script-8.png" width="32%" alt="Pink Script — After Hours — slide 8"></p>

### Playful (`playful`)

<p><img src="assets/previews/playful-1.png" width="32%" alt="Playful — slide 1">
<img src="assets/previews/playful-6.png" width="32%" alt="Playful — slide 6">
<img src="assets/previews/playful-8.png" width="32%" alt="Playful — slide 8"></p>

### Raw Grid (`raw-grid`)

<p><img src="assets/previews/raw-grid-1.png" width="32%" alt="Raw Grid — slide 1">
<img src="assets/previews/raw-grid-4.png" width="32%" alt="Raw Grid — slide 4">
<img src="assets/previews/raw-grid-8.png" width="32%" alt="Raw Grid — slide 8"></p>

### Retro Windows (`retro-windows`)

<p><img src="assets/previews/retro-windows-1.png" width="32%" alt="Retro Windows — slide 1">
<img src="assets/previews/retro-windows-4.png" width="32%" alt="Retro Windows — slide 4">
<img src="assets/previews/retro-windows-8.png" width="32%" alt="Retro Windows — slide 8"></p>

### Retro Zine (`retro-zine`)

<p><img src="assets/previews/retro-zine-1.png" width="32%" alt="Retro Zine — slide 1">
<img src="assets/previews/retro-zine-4.png" width="32%" alt="Retro Zine — slide 4">
<img src="assets/previews/retro-zine-8.png" width="32%" alt="Retro Zine — slide 8"></p>

### Sakura Chroma (`sakura-chroma`)

<p><img src="assets/previews/sakura-chroma-1.png" width="32%" alt="Sakura Chroma — slide 1">
<img src="assets/previews/sakura-chroma-3.png" width="32%" alt="Sakura Chroma — slide 3">
<img src="assets/previews/sakura-chroma-4.png" width="32%" alt="Sakura Chroma — slide 4"></p>

### Scatterbrain (`scatterbrain`)

<p><img src="assets/previews/scatterbrain-1.png" width="32%" alt="Scatterbrain — slide 1">
<img src="assets/previews/scatterbrain-4.png" width="32%" alt="Scatterbrain — slide 4">
<img src="assets/previews/scatterbrain-8.png" width="32%" alt="Scatterbrain — slide 8"></p>

### Signal (`signal`)

<p><img src="assets/previews/signal-1.png" width="32%" alt="Signal — slide 1">
<img src="assets/previews/signal-18.png" width="32%" alt="Signal — slide 18">
<img src="assets/previews/signal-8.png" width="32%" alt="Signal — slide 8"></p>

### Soft Editorial (`soft-editorial`)

<p><img src="assets/previews/soft-editorial-10.png" width="32%" alt="Soft Editorial — slide 10">
<img src="assets/previews/soft-editorial-4.png" width="32%" alt="Soft Editorial — slide 4">
<img src="assets/previews/soft-editorial-6.png" width="32%" alt="Soft Editorial — slide 6"></p>

### Stencil & Tablet (`stencil-tablet`)

<p><img src="assets/previews/stencil-tablet-1.png" width="32%" alt="Stencil &amp; Tablet — slide 1">
<img src="assets/previews/stencil-tablet-3.png" width="32%" alt="Stencil &amp; Tablet — slide 3">
<img src="assets/previews/stencil-tablet-8.png" width="32%" alt="Stencil &amp; Tablet — slide 8"></p>

### Studio (`studio`)

<p><img src="assets/previews/studio-1.png" width="32%" alt="Studio — slide 1">
<img src="assets/previews/studio-4.png" width="32%" alt="Studio — slide 4">
<img src="assets/previews/studio-8.png" width="32%" alt="Studio — slide 8"></p>

### Vellum (`vellum`)

<p><img src="assets/previews/vellum-1.png" width="32%" alt="Vellum — slide 1">
<img src="assets/previews/vellum-4.png" width="32%" alt="Vellum — slide 4">
<img src="assets/previews/vellum-8.png" width="32%" alt="Vellum — slide 8"></p>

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
