# Licensing and publication

## Bundled templates

All bundled template code and preview images are a fixed snapshot of `zarazhangrui/beautiful-html-templates`, MIT License, Copyright (c) 2026 Zara Zhang. Preserve `THIRD_PARTY_NOTICES.md` when redistributing this Skill or a substantial portion of its bundled template code.

## User and third-party assets

- Treat user-provided files as private unless the user explicitly asks to publish them.
- Do not claim that the MIT template license covers logos, portraits, QR codes, photographs, remote images, or web fonts.
- Keep a source note for every newly added external image or font. Prefer user-owned assets or resources with a confirmed compatible license.
- Google Fonts links in an upstream template are remote dependencies, not bundled MIT assets. For a truly offline deck, either vendor the font files together with their applicable license notices or remove the links with `scripts/prepare_offline.py` and disclose the fallback typography.

## Publishing checklist

- Before uploading, identify photos, videos, logos, QR codes, personal details, customer material, and internal data. Ask the user whether those files may be uploaded to the selected host.
- Tell the user that a public Netlify, Vercel, or GitHub Pages deployment exposes all bundled deck assets to anyone with access to the URL. Do not describe an unguessable URL as private.
- Explain that GitHub Pages normally exposes source files as well as the rendered page.
- Do not deploy, push, or connect an account without explicit user authorization.
