# Deployment choices

Ask only after the local deck passes its offline check. Offer these choices:

1. Keep the deck local.
2. Receive manual instructions for Vercel, Netlify, or GitHub Pages.
3. Assist with a Vercel deployment.

Before option 3, confirm all of the following in one message:

- The selected host and whether the resulting URL may be publicly accessible.
- Whether the deck contains photos, videos, logos, QR codes, contact details, customer material, or internal data.
- The user's explicit permission to upload that material to the selected host.
- That the user will complete any provider login or authorization prompt.

Never upload by default. If consent is not explicit, provide instructions only.

## Assisted Vercel deployment

Use `scripts/deploy-vercel.sh <deck-path> --confirm-upload` only after the checklist is confirmed. The helper uses the user's locally authenticated Vercel CLI via `npx`; it may prompt for login, team, project, and visibility choices. Report the returned URL, but do not infer that it is private.

## Manual publishing notes

- **GitHub Pages:** suitable for public decks; repository files are typically visible.
- **Netlify:** deploy a folder or site archive through the user-controlled dashboard or CLI; explain the visibility implications.
- **Vercel:** deploy a folder through its dashboard or CLI; verify the account and project visibility with the user.
