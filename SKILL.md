---
name: html-presentation-designer
description: Create or redesign polished standalone HTML presentations from a brief, documents, PPTX, PDF, images, or local project files. Use when Codex needs to turn presentation material into an interactive, offline-capable web deck; help a user choose or mix bundled templates, create a free visual direction, add projection/shared-link/touch controls, assist with explicitly authorized deployment, or inspect and refine an existing HTML deck.
---

# HTML Presentation Designer

Create an offline-capable HTML deck. Do not create a PPTX. Treat supplied PPTX/PDF files as content and asset sources, not layouts to reproduce pixel-for-pixel.

## Mandatory gates

Complete these gates in order. Do not build, initialize a website, generate images, make template previews, start a development server, or research beyond supplied material until the current gate is complete.

1. **Installation gate.** Run `scripts/verify-install.sh` before using bundled templates, scripts, references, or the gallery. If it fails, stop and report the missing resources. When it identifies a sparse Git checkout, restore the listed directories, rerun the check, and proceed only after it passes. Do not silently replace missing templates with an unapproved free redraw.
2. **Intake gate.** Use the four required confirmation fields in Workflow step 2. If any answer is absent, ask the complete four-question intake and end the turn. Do not read or extract supplied material, infer an answer, or continue to style work.
3. **Visual-direction gate.** After the intake and source-reading steps are complete, propose the narrative structure, show 3–5 existing template preview images, and wait for the user to select templates to trial. Do not create the full deck before the user chooses a direction after reviewing content previews.

If a website-building or hosting skill also applies, treat it as a delivery capability only: do not initialize, build, or publish a site until all three gates above are complete. Never publish unless the user explicitly authorizes deployment.

## Workflow

1. **Run the installation gate.** Execute `scripts/verify-install.sh` and stop if it fails.
2. **Run the mandatory intake before any source or style work.** In one turn, collect all four fields below, even when the brief, filename, attached material, or prior conversation appears to supply one or more of them. These are confirmation choices, not facts the agent may freely infer:
   - **Purpose:** what the presentation needs to achieve.
   - **Slide count:** the desired approximate page count or range.
   - **Content status:** choose one: topic only; rough outline/notes; developed text/document; existing deck (PPTX/PDF/HTML); or a mixed source packet.
   - **Content density:** choose `speaker-led` (short, presentation-first slides) or `reading-first` (self-explanatory slides).
   - Use the host's native structured-question UI when it is available. Otherwise send all four questions in one numbered message; use this shape and do not split it across turns:
     1. Purpose: what should this presentation achieve?
     2. Slide count: what approximate number or range do you want?
     3. Content status: `1` topic only, `2` rough outline/notes, `3` developed text/document, `4` existing PPTX/PDF/HTML, or `5` mixed sources?
     4. Density: `1` speaker-led or `2` reading-first?
   - A user may explicitly choose “agent decides” for a field; record that as their answer rather than silently inferring it.
3. **Hard gate:** do not read or extract supplied material, propose an outline, shortlist templates, generate title slides, make any visual/style preview, initialize a site, or start a development server until answers to all four intake fields are received.
4. After the intake is answered, read supplied material. For files, run `scripts/extract_content.py <file-or-directory>`. Confirm only any still-needed delivery details: audience, language, aspect ratio (default 16:9), and playback scene.
5. Propose a concise narrative structure. For speaker-led decks, split ideas across more slides rather than shrinking text; for reading-first decks, make each page self-explanatory without becoming crowded.
6. Complete the visual-direction gate in two rounds. Do not skip either round:

   **Round A — select templates to trial.** Recommend 3–5 visually distinct bundled templates, selected with `references/template-catalog.md`. Show one existing preview image for every recommended template directly in the response, using a local file from `assets/previews/` and naming its exact slug. Do not offer names alone when image rendering is available. State one concise reason each template suits the brief and ask the user to select one to three templates to trial.

   - If the host cannot render local images, give this fallback link: `https://github.com/leobuilder/html-presentation-designer#template-gallery`. Tell the user to open **Template gallery**, scroll to the named template headings, and reply with one to three exact slugs to trial. Do not merely link to the repository home page.
   - If the user already names one or more templates, still show their existing preview images before trial work unless they explicitly say they have reviewed them.

   **Round B — compare real content previews.** For every template the user selects to trial, create exactly three content-slide draft designs using the same three narrative beats. Render and show those three pages before creating the full deck. They must be real adaptations of the chosen template, not a title card, wireframe, or text description. Label each set with its template slug. Then ask the user to choose one template or explicitly name a fusion; do not continue to the full deck in the same turn.

   Let the user choose a template before creating the full deck:
   - Start with the 12 featured templates in `README.md` or `gallery/index.html`.
   - Read `references/template-catalog.md` to match mood, density, scheme, and formality.
   - If the user does not name a template, shortlist three visually distinct candidates and make title-slide previews using their actual title and subtitle. Also offer a template mix or a free redraw direction.
   - If the user names one template, preserve it. If they name multiple templates or explicitly request mixes/free directions, make the requested number of real content previews and let them choose.
   - A free redraw must be newly authored for the brief; do not relabel a bundled template as a free direction. A mix must identify the source templates and the deliberate combination.
   - Treat a free-redraw preview as a design system: once selected, preserve its typography, palette, composition, decorative vocabulary, and motion across the full deck.
   - Accept an exact template name from the full 34-template catalog.
7. After the user chooses a final template or approved fusion, copy the selected template with `scripts/copy_template.py <slug> <output-dir>`. Read that template's `design.md` and `template.html` before adapting it.
8. Preserve the selected template's fonts, palette, grid, decorative vocabulary, slide classes, and native navigation runtime. Replace only placeholder content, images, labels, dates, names, and statistics. Extend missing layouts using the selected design system. Do not mix templates unless the user explicitly chose a mix. For an offline delivery, vendor any required font files with their own licenses, or use `scripts/prepare_offline.py <deck.html>` and explicitly disclose the system-font fallback.
9. Add only the controls required by the playback scene. Read `references/playback-modes.md` before implementing controls. Preserve a template's native runtime when it already covers the scene. Use `assets/runtime/presentation-enhancements.js` only for a deck whose structure it supports, and do not add a second competing navigation system.
10. Run `scripts/check_deck.py <deck-directory-or-html> --offline` and visually inspect each rendered slide. Fix overflow, clipped text, missing local assets, remote dependencies, poor contrast, and control overlap before handoff.

## Playback scenes

Ask the user to choose one when not evident from the request.

- **Projection / speaker-led:** retain keyboard and click navigation; add progressive reveal or speaker notes only when useful.
- **Shared link:** add page status, jump navigation, fullscreen affordance, and clear reading behavior.
- **Touch browsing:** add touch navigation, safe-area spacing, and optional pinch-to-zoom/pan. Do not promise forced landscape or identical fullscreen behavior on all iOS and Android browsers; provide a graceful rotate/fullscreen hint instead.

## Template and asset rules

- The 34 bundled templates originate from `beautiful-html-templates` and are MIT licensed. Keep `THIRD_PARTY_NOTICES.md` in every redistributed copy of this skill.
- The MIT notice does not license third-party fonts, linked images, or user-provided assets. Track their origins separately and never label them MIT by default.
- Keep user photos, QR codes, logos, and other private assets local. Do not deploy or publish them without explicit permission.
- Template preview is a promise: the final deck must visibly retain its selected template's system. If local font licensing forces a fallback, say that the typography is approximate before handoff.

## Delivery

Deliver a local HTML file and its resource directory. Confirm it opens offline. Offer PDF export only on request. Then ask whether the user wants to keep it local, receive manual publishing instructions, or have deployment assisted. Before any upload, read `references/deployment.md`, identify private assets, name the host and visibility, and obtain explicit permission to upload. Use `scripts/deploy-vercel.sh` only after the user explicitly chooses Vercel-assisted deployment and completes any required login. Never deploy, push, or connect an account by default.

## Resources

- `README.md` — GitHub installation instructions and 12 featured visual previews.
- `gallery/index.html` — complete 34-template visual catalog.
- `references/template-catalog.md` — names, tags, and matching guidance.
- `references/input-sources.md` — source-material handling rules.
- `references/playback-modes.md` — scene-specific interaction rules.
- `references/licensing.md` — attribution and publication checklist.
- `references/deployment.md` — deployment choice, privacy, and host-specific rules.
- `assets/templates/<slug>/` — selected template source and its design guide.
- `assets/runtime/presentation-enhancements.js` — optional, opt-in touch and navigation enhancements.
- `scripts/deploy-vercel.sh` — explicit-consent Vercel deployment helper.
