## CHUNK Research Notes  
**File:** `sources/desktop/gtk/demos/gtk-demo/color.names.txt`  
**Chunk:** `chunk-34f7e00edad3-00010-of-00012` (IDs roughly `7065`–`7855`, `raptor` → `sorrento`)

### Purpose
This slice is a structured color dictionary segment used by GTK demo assets: many named colors plus multi-space color metrics and cross-references to nearby named colors.

### Observed Data Structure
Most full records follow a stable pattern:

`<id> <name> rgb R G B hex #RRGGBB hsv H S V xyz X Y Z lab L a b lch L C H cmyk C M Y K <nearest1>:<nearest2>:... <n> <tag1>:<tag2>:...`

Key fields visible here:
- Primary identity: numeric ID + canonical name.
- Core color spaces: `rgb`, `hex`, `hsv`, `xyz`, `lab`, `lch`, `cmyk`.
- Similarity list: `other_name[other_id][r,g,b](distance)` repeated, colon-separated.
- A trailing integer field (semantics unclear from chunk alone).
- Keyword/tag bag at end, colon-separated.

### Important Symbols / Format Constraints
- Names use underscores, apostrophes, slashes, dots, and numbers (`robin's_egg_blue`, `green/yellow`, `PMS814_2X`, `st._patrick's_blue`).
- HTML entity escaping appears in names (`robin&#039;s_egg_blue`).
- Case is mixed (`PMS...`, lowercase tokens).
- Many reciprocal references and alias pairs exist (`red_oxide` ↔ `rata`, `rosybrown` variants).

### Dependencies (inferred)
- Any consumer/parser must support strict token parsing plus special handling for:
  - escaped apostrophes/entities,
  - colon-delimited lists,
  - bracketed similarity metadata.
- Likely consumed by demo tooling that resolves color names and displays conversions/similarity relationships.

### Integration Role
This chunk is part of a larger lookup corpus enabling:
- named-color resolution,
- color-space conversion display,
- nearest-color suggestion/search,
- tag-based grouping/filtering.

### Risks
- Chunk begins mid-record (`ka_dark_stone...`), so boundary-safe parsing is required.
- Duplicate/near-duplicate entries with same or nearly same RGB (`raspberry`, `red`, `robin_egg_blue` families) can cause ambiguity.
- Non-normalized naming/escaping (`robin's` vs `robin&#039;s`) can break exact-match lookups.
- Contains potentially problematic terms (e.g., vulgar names) that may require filtering in UI contexts.
- Unknown trailing numeric field could be misinterpreted without full schema documentation.

### Study Notes
- For robust ingestion, detect valid row starts with a strict prefix like `^\d+\s+\S+\s+rgb\s+`.
- Normalize entities and aliases into a canonical key map.
- Treat similarity list and tag list as separate parsed arrays.
- Build validation tests for:
  - duplicate names with distinct RGB,
  - exact RGB duplicates under different names,
  - entity/unescaped apostrophe equivalence,
  - chunk-boundary truncation handling.
