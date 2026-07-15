# Input sources

Do not inspect or extract supplied material until the mandatory four-field intake in `SKILL.md` is answered. The intake is a deliberate confirmation step: never skip it because a brief, filename, or attachment appears to contain the answer.

After that intake, read existing material before asking the user to repeat it.

## Brief or chat text

Extract the objective, audience, speaker, message hierarchy, source facts, language, and any explicit visual or brand constraints. The user's confirmed purpose, slide count, content status, and density take precedence over an inferred reading of the material.

## PPTX or PDF

Run `scripts/extract_content.py <file>`. Treat extracted text and media as a source packet. Rebuild the presentation in the selected HTML template rather than attempting a pixel-identical conversion.

## Folder of assets

Run `scripts/extract_content.py <folder>`, then identify candidate logos, photos, charts, and documents. Preserve file names and do not move or publish user assets without permission.

## Existing HTML deck

Read the markup, styles, runtime, and assets. Keep the user's material where feasible, but apply one selected template system consistently. If the user wants only a targeted refinement, do not replace the whole deck.
