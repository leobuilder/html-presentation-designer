# Input sources

Read existing material before asking the user to repeat it.

## Brief or chat text

Extract the objective, audience, speaker, message hierarchy, source facts, language, and any explicit visual or brand constraints. Ask only for facts that materially change the deck.

## PPTX or PDF

Run `scripts/extract_content.py <file>`. Treat extracted text and media as a source packet. Rebuild the presentation in the selected HTML template rather than attempting a pixel-identical conversion.

## Folder of assets

Run `scripts/extract_content.py <folder>`, then identify candidate logos, photos, charts, and documents. Preserve file names and do not move or publish user assets without permission.

## Existing HTML deck

Read the markup, styles, runtime, and assets. Keep the user's material where feasible, but apply one selected template system consistently. If the user wants only a targeted refinement, do not replace the whole deck.
