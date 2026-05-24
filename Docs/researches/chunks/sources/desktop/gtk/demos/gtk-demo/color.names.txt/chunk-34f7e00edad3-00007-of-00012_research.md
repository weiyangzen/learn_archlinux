## `sources/desktop/gtk/demos/gtk-demo/color.names.txt` (chunk `34f7e00edad3-00007-of-00012`)

### Purpose
This chunk is a large, structured color-knowledge table: canonical/alias color names plus multiple color-space representations and similarity metadata. It appears designed for lookup/search, conversion display, and “nearest color” style features.

### Important symbols / structure seen
- Record pattern (inferred from repeated lines):
  - `id`
  - `name`
  - `rgb r g b`
  - `hex #RRGGBB`
  - `hsv h s v`
  - `xyz x y z`
  - `lab l a b`
  - `lch l c h`
  - `cmyk c m y k`
  - nearest-color list like `other_name[other_id][r,g,b](distance)` separated by `:`
  - trailing numeric field
  - trailing keyword/tag tokens (colon-separated words)
- Dense aliasing/synonyms:
  - Example patterns: `lavender_blush` vs `lavenderblush`, `robin&#039;s_egg_blue` vs `robin's_egg_blue`.
- Many repeated base names with variant values (e.g., multiple `khaki`, `lemon`, `light_blue`, etc.).

### Dependencies
- Data-only file; no code in this chunk.
- Likely consumed by parser logic elsewhere that depends on strict token order, separators (`[]()#:`, spaces), and numeric field expectations.

### Integration role
- Acts as a source dataset for GTK demo color features (name search, similarity suggestions, and/or cross-space color info display).
- Supports fuzzy/related-name behavior via nearest-color lists and tag tokens.

### Risks
- Parser fragility risk due to:
  - escaped HTML entity variants (`&#039;`) and raw apostrophes,
  - slash-containing names (`magenta_/_fuchsia`),
  - many aliases/duplicates and near-duplicates.
- Data quality drift risk:
  - inconsistent naming spellings (`mandarian_orange`),
  - repeated names mapping to different RGB values.
- Chunk boundaries show partial lines at start/end, so full-line validation is impossible from this slice alone.

### Study notes
- Treat this as a normalized-but-noisy lexical/color index, not a strict unique name→single value map.
- Any consumer should:
  - normalize aliases and entities,
  - tolerate duplicate names,
  - avoid assuming trailing numeric fields have a single semantic without schema confirmation from earlier chunks/parser code.
