#!/usr/bin/env bash
# Deploy an already checked local deck only after explicit, informed user consent.
set -euo pipefail

if [[ "${1:-}" == "--help" || "${1:-}" == "-h" ]]; then
  echo "Usage: deploy-vercel.sh <deck-file-or-directory> --confirm-upload"
  echo "Requires explicit user approval and an authenticated Vercel CLI session."
  exit 0
fi

target="${1:-}"
confirmation="${2:-}"
if [[ -z "$target" || "$confirmation" != "--confirm-upload" ]]; then
  echo "Refusing to upload. Usage: deploy-vercel.sh <deck-file-or-directory> --confirm-upload" >&2
  exit 2
fi
if [[ ! -e "$target" ]]; then
  echo "Deck path does not exist: $target" >&2
  exit 2
fi

echo "Uploading '$target' to Vercel. Confirm the user has approved this upload and completed any login prompt."
npx vercel --prod "$target"
