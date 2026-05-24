## `sources/desktop/gtk/demos/gtk-demo/color.names.txt` (CHUNK `chunk-34f7e00edad3-00006-of-00012`)

### Purpose
This chunk is part of a large static color catalog used by GTK demo assets: human-readable color names mapped to machine-usable color-space values and related-name metadata.

### Observed Data Schema
Each record appears to follow a dense, flat format:

`<id> <name> rgb R G B hex #...... hsv ... xyz ... lab ... lch ... cmyk ... <nearest-color-list> <unknown-int> <tag-list>`

Notable fields visible here:
- Primary identifier: numeric index (e.g., `3957`, `4545`).
- Canonical color name (snake_case, sometimes with `/`, apostrophes, or non-ASCII).
- Multiple color-space representations: `rgb`, `hex`, `hsv`, `xyz`, `lab`, `lch`, `cmyk`.
- Neighbor candidates: `name[id][r,g,b](distance)` entries (likely nearest matches).
- Final colon-separated keywords/tokens for search/indexing.

### Important Symbols / Configuration Clues
- Name variants and aliases are common:
  - same RGB under different labels (`hooker_green` / `hooker's_green` style variants).
  - repeated base names with different values (`green`, `grey`, `indian_red`, etc.).
- Naming includes special characters that parsers must tolerate:
  - apostrophes (`hooker's_green`, `davy's_grey`)
  - slashes (`green/blue`, `grey/green`)
  - accented Unicode (`halayà_úbe`)
- Prefix integers and trailing integer field are structurally important; semantics of the trailing integer are not explicit in this chunk.

### Dependencies
- This is data-only; likely consumed by GTK demo code that parses color records for lookup, display, and similarity/search.
- No executable logic in this file, but strong dependency on parser assumptions (token order and separators).

### Integration Role
- Acts as a source-of-truth lookup table for named colors in the demo.
- Supports both UI rendering (exact color values) and discovery/search (aliases, keyword tags, nearest-color relationships).

### Risks
- **Parsing fragility:** format is dense and delimiter-heavy; small parser mistakes can misalign fields.
- **Non-unique names/RGBs:** consumers must decide whether to key by id, name, or value.
- **Unicode and punctuation handling:** non-ASCII and punctuation can break simplistic tokenizers.
- **Chunk boundaries are partial:** this chunk starts and ends mid-stream (`:mosaic...` prefix at start, truncated final record), so standalone parsing of this chunk will fail without surrounding data.

### Study Notes
- If building tooling around this file, prefer a strict tokenizer for known field labels (`rgb`, `hex`, `hsv`, etc.) rather than positional splits alone.
- Use record `id` as the stable key; treat names/tags as non-unique metadata.
- Validate parser behavior on edge names (`green/blue`, `hooker's_green`, `halayà_úbe`) before full-file ingestion.
