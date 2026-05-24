## CHUNK Notes — `sources/desktop/gtk/demos/gtk-demo/color.names.txt` (bytes 1048576–1310720)

### Purpose
This chunk is a structured color dictionary segment (IDs ~3172–3956) with rich per-color metadata.  
It appears to support demo-time color lookup, comparison, and naming in GTK’s `gtk-demo` color tooling.

### Key Structure / Symbols
Each record is mostly one line with:
- Numeric color ID + canonical name (e.g., `3172 dotcom`)
- Color-space fields: `rgb`, `hex`, `hsv`, `xyz`, `lab`, `lch`, `cmyk`
- A nearest-neighbor list (`name[id][r,g,b](distance):...`)
- A trailing token count + colon-separated keyword tags

Example pattern (inferred):
`<id> <name> rgb ... hex ... hsv ... xyz ... lab ... lch ... cmyk ... <neighbors> <tag_count> <tags>`

### Dependencies / Integration Role
- Likely consumed by GTK demo parsing code to populate:
  - Named-color tables
  - Search/filter by tags
  - Similar-color suggestions using neighbor distance values
- Depends on a parser that can handle fixed keywords (`rgb`, `hex`, etc.) and variable text fields.

### Risks / Data Quality Concerns
- Malformed fragment at chunk start (`][109,94,84]...`) suggests chunk boundary cuts a record; full-file parsers must be line-safe.
- Duplicate names with different values exist (e.g., repeated names like `double_colonial_white`, `downriver`, `fuchsia`, etc.), so name is not a unique key.
- Escaping/encoding edge cases: HTML entity `&#039;`, slash tokens (`magenta_/_fuchsia`), apostrophes, accented chars (`café_au_lait`), mixed punctuation.
- Some entries include very high-saturation “electric/fluorescent” colors; UI previews may need gamut/contrast handling.

### Study Notes
- The dataset is not just a color-name map; it embeds cross-color similarity and searchable taxonomy tags.
- IDs appear stable and are safer than names for internal references.
- If reusing this data, normalize names/tags and treat neighbor-distance fields as optional-but-valuable metadata.
