## `sources/desktop/gtk/demos/gtk-demo/color.names.txt` (chunk `0-262144`)
- **Purpose**: Large static color-name dataset (declared total: 9,284 colors) for mapping named colors to multiple color spaces and nearest-name metadata.
- **What this chunk contains**: File header/spec plus early records (`index 0` onward, starting at `PMS100`, moving through yellows/oranges/reds/pinks/purples/blues/greens into grays and earth tones, reaching `PMS617` in this slice).

### Important symbols/configuration
- **Record schema (from header)**:  
  `INDEX NAME rgb R G B hex HEX hsv H S V xyz X Y Z lab L A B lch L C H cmyk C M Y K NEIGHBOUR_STR NUM_NEIGHBOURS_MAXDE WORD_TAGS`
- **Nearest-neighbor encoding**: `name[idx][r,g,b](deltaE)` entries joined by `:`.
- **Distance rule**: `NUM_NEIGHBOURS_MAXDE` counts neighbors with `deltaE <= 5`; `WORD_TAGS` derived from those neighbor names (fallback to nearest if none `<5`).
- **Notable format reality**: data lines include `hex #RRGGBB` (with `#`), despite header text saying “without leading #”.

### Dependencies
- **Upstream data sources listed in-file**: `bang-v2`, `colorhexa`, `crayola`, `n3`, `ntc`, `pantone`, `raveling`, `resene`, `rgb.txt`, `steve.hollasch`, `wikipedia`, `xkcd`.
- **Implicit consumer dependency**: parser/loader in GTK demo code must match this exact token/field layout.

### Integration role
- Acts as a **reference asset** for color-name lookup, nearest-name suggestions, and tag-based naming hints in the GTK demo ecosystem.

### Risks
- **Parsing fragility**: mixed token styles (`_`, digits, `2X`, apostrophes), long neighbor payloads, and large line width.
- **Data consistency drift**: header/spec vs actual data differences (e.g., `#` in hex).
- **Content sensitivity**: includes colloquial/offensive names from source corpora; may be unsuitable for user-facing UI without filtering.
- **Staleness**: snapshot version (`v0.33`, dated `16 Oct 2017`) and HTTP source URL in header.

### Study notes
- Prefer a **keyword-anchored parser** (`rgb`, `hex`, `hsv`, `xyz`, `lab`, `lch`, `cmyk`) over fixed-column assumptions.
- Treat `NEIGHBOUR_STR` and `WORD_TAGS` as separate tail fields; `WORD_TAGS` is colon-delimited lexical hints, not a single canonical name.
- This is only a **partial chunk**; full-range analysis needs remaining chunks for complete coverage/validation.
