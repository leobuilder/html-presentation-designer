#!/usr/bin/env bash
# Verify that this Skill has its required runtime resources, not only SKILL.md.
set -euo pipefail

root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
required=(
  "SKILL.md"
  "README.md"
  "gallery/index.html"
  "assets/template-index.json"
  "assets/previews"
  "assets/runtime/presentation-enhancements.js"
  "assets/templates"
  "references/template-catalog.md"
  "references/playback-modes.md"
  "references/deployment.md"
  "scripts/copy_template.py"
  "scripts/check_deck.py"
  "scripts/extract_content.py"
  "scripts/prepare_offline.py"
)

missing=()
for path in "${required[@]}"; do
  [[ -e "$root/$path" ]] || missing+=("$path")
done

template_count=0
if [[ -d "$root/assets/templates" ]]; then
  template_count="$(find "$root/assets/templates" -mindepth 1 -maxdepth 1 -type d | wc -l | tr -d ' ')"
  (( template_count >= 34 )) || missing+=("assets/templates (expected at least 34 templates; found $template_count)")
fi

if (( ${#missing[@]} == 0 )); then
  printf 'HTML Presentation Designer installation is complete (%s templates).\n' "$template_count"
  exit 0
fi

printf 'HTML Presentation Designer installation is incomplete. Missing:\n' >&2
printf '  - %s\n' "${missing[@]}" >&2

if [[ -d "$root/.git" ]] && git -C "$root" config --bool core.sparseCheckout 2>/dev/null | grep -qx true; then
  cat >&2 <<EOF

This checkout is sparse. Restore the required directories, then run this check again:
  git -C "$root" sparse-checkout set --cone assets references scripts gallery agents
EOF
else
  cat >&2 <<EOF

Reinstall from a complete repository checkout, then run this check again:
  git clone --depth 1 https://github.com/leobuilder/html-presentation-designer.git "$root"
EOF
fi
exit 2
