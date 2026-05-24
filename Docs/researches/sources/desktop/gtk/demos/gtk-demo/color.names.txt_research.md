# Research: sources/desktop/gtk/demos/gtk-demo/color.names.txt

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/gtk/demos/gtk-demo/color.names.txt`
Chunk count: 12

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/gtk/demos/gtk-demo/color.names.txt/chunk-34f7e00edad3-00001-of-00012_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/desktop/gtk/demos/gtk-demo/color.names.txt/chunk-34f7e00edad3-00002-of-00012_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/desktop/gtk/demos/gtk-demo/color.names.txt/chunk-34f7e00edad3-00003-of-00012_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/desktop/gtk/demos/gtk-demo/color.names.txt/chunk-34f7e00edad3-00004-of-00012_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/desktop/gtk/demos/gtk-demo/color.names.txt/chunk-34f7e00edad3-00005-of-00012_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/desktop/gtk/demos/gtk-demo/color.names.txt/chunk-34f7e00edad3-00006-of-00012_research.md` |
| 7 | 1572864-1835008 | `Docs/researches/chunks/sources/desktop/gtk/demos/gtk-demo/color.names.txt/chunk-34f7e00edad3-00007-of-00012_research.md` |
| 8 | 1835008-2097152 | `Docs/researches/chunks/sources/desktop/gtk/demos/gtk-demo/color.names.txt/chunk-34f7e00edad3-00008-of-00012_research.md` |
| 9 | 2097152-2359296 | `Docs/researches/chunks/sources/desktop/gtk/demos/gtk-demo/color.names.txt/chunk-34f7e00edad3-00009-of-00012_research.md` |
| 10 | 2359296-2621440 | `Docs/researches/chunks/sources/desktop/gtk/demos/gtk-demo/color.names.txt/chunk-34f7e00edad3-00010-of-00012_research.md` |
| 11 | 2621440-2883584 | `Docs/researches/chunks/sources/desktop/gtk/demos/gtk-demo/color.names.txt/chunk-34f7e00edad3-00011-of-00012_research.md` |
| 12 | 2883584-3100196 | `Docs/researches/chunks/sources/desktop/gtk/demos/gtk-demo/color.names.txt/chunk-34f7e00edad3-00012-of-00012_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-34f7e00edad3-00001-of-00012`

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

### Chunk 2: `chunk-34f7e00edad3-00002-of-00012`

## Chunk: `sources/desktop/gtk/demos/gtk-demo/color.names.txt` (bytes `262144-524288`)

- **Purpose**
  - This chunk is a large, line-oriented color reference dataset used by GTK demo assets.
  - It maps many named colors (including PMS and common names) to multiple color-space representations and near-name neighbors.

- **Observed structure (inferred from rows)**
  - Typical row pattern:  
    `index name rgb R G B hex #...... hsv ... xyz ... lab ... lch ... cmyk ... neighbor1[...]... neighborN[...] rank/tier tokens`
  - Fields visible in this chunk:
    - Numeric row/index (`797`, `1450`, etc.).
    - Canonical name (`PMS620`, `azure`, `black_bean`, etc.).
    - Color spaces: `rgb`, `hex`, `hsv`, `xyz`, `lab`, `lch`, `cmyk`.
    - Similar-color candidates with IDs and RGB plus a distance-like value in parentheses.
    - Final tokenized keywords (`foo:bar:baz`) and a small integer class/rank field.

- **Important symbols / data conventions**
  - Names use mixed styles: underscores, slashes (`blue/grey`), uppercase PMS labels, aliases, and repeated names with different RGBs.
  - Some entries are explicit aliases with same values (`azure` / `azure_mist` / `azure_mist/web`).
  - Escaped text appears (`mountain&#039;s`), suggesting HTML-escaped upstream data in places.
  - Includes extreme colors (`#000000`, `#FFFFFF`, `#00FFFF`) and many near-duplicates.

- **Dependencies and integration role**
  - No executable logic in this chunk; it is a data dependency.
  - Likely consumed by GTK demo color-name lookup/search/matching UI, where:
    - multi-space fields support conversions/display,
    - neighbor lists support “closest color” features,
    - token tails support keyword search/indexing.

- **Risks / maintenance concerns**
  - **Parsing fragility**: whitespace-delimited parsing can break because rows contain variable tail sections.
  - **Name collisions**: repeated canonical names with different RGB values can cause ambiguous lookups if keyed only by name.
  - **Alias normalization**: variants (`blue/grey`, `_`, case differences, PMS prefixes) need consistent normalization rules.
  - **Data cleanliness**: escaped entities and style variance can leak into UI/search unless sanitized.
  - **Chunked processing risk**: this is mid-file; consumers must not assume header/context exists in each chunk.

- **Study notes**
  - Build a schema-aware parser instead of naive split-by-space.
  - Decide primary key strategy early (`index` + `name` is safer than `name` alone).
  - Normalize display/search names separately from canonical storage names.
  - If using nearest-neighbor data, verify whether the trailing float is a distance metric and preserve precision.

### Chunk 3: `chunk-34f7e00edad3-00003-of-00012`

### Chunk Notes: `sources/desktop/gtk/demos/gtk-demo/color.names.txt` (bytes 524288–786432)

**Purpose**
- This chunk is a mid-file slice of a large color knowledge dataset used by GTK demo assets.
- It catalogs many named colors (roughly entries `1589`–`2374` here), especially `blue_*`, `brown_*`, `bright_*`, `brilliant_*`, and early `c*` names.

**Observed Record Structure**
- Most lines follow a dense schema:
  - `id name rgb ... hex ... hsv ... xyz ... lab ... lch ... cmyk ...`
  - then a nearest-color list like `other_name[id][r,g,b](distance)` repeated
  - then a trailing integer and colon-separated keyword tokens.
- Example patterns suggest the file is optimized for both numeric color-space lookup and name-based matching.
- Chunk boundaries show partial/truncated content:
  - Starts with a nonstandard fragment (`308:blumine:orient:sky:steel:blue`).
  - Ends mid-token (`PMS417:ch`), so this is not a self-contained parse unit.

**Important Symbols / Data Conventions**
- Repeated color-space fields: `rgb`, `hex`, `hsv`, `xyz`, `lab`, `lch`, `cmyk`.
- Neighbor linkage embeds:
  - referenced color id (`[...]`),
  - RGB tuple,
  - a parenthesized numeric distance.
- Name normalization uses lowercase with underscores/slashes; includes standards-like tokens (`PMS...`) and colloquial names.
- Escaped/non-ASCII variants appear (e.g., `café_*`, `mountain&#039;s`), so text normalization matters.

**Dependencies / Integration Role**
- No code dependencies inside the file; dependency is external parsers/loaders that must understand this exact text grammar.
- Likely consumed by GTK demo color search/matching UI logic (from path context), where:
  - numeric spaces support similarity,
  - token suffixes support fuzzy name queries/synonyms.

**Risks**
- Parser fragility due to:
  - mixed delimiters (spaces, brackets, parentheses, colons),
  - duplicate/alias rows with same RGB under different names,
  - special characters/HTML entities.
- Boundary truncation means streaming/chunked processing must tolerate incomplete first/last lines.
- Large static file size raises indexing/perf concerns if reparsed repeatedly at runtime.

**Study Notes**
- Build a strict line parser with staged tokenization (core fields first, then neighbor tuples, then final integer/tags).
- Treat last integer before tags as opaque unless validated against full-file spec.
- Add dedup/alias handling keyed by both `name` and `rgb`.
- Ensure UTF-8 + entity-safe normalization for search correctness.

### Chunk 4: `chunk-34f7e00edad3-00004-of-00012`

### `sources/desktop/gtk/demos/gtk-demo/color.names.txt` (chunk `786432-1048576`)
- **Purpose:** This chunk is part of a large color-knowledge dataset used by GTK demo assets. It enumerates named colors plus multiple color-space representations and related-name metadata.
- **Observed record shape:** Most lines follow `id name rgb ... hex ... hsv ... xyz ... lab ... lch ... cmyk ... related_colors ... keyword_tail`.  
- **Important symbols/configuration:**  
  - Numeric primary key (`2375`…`3171` in this chunk).  
  - Canonical color name (`snake_case`, sometimes punctuation like `cyan_/_aqua`).  
  - Multi-space numeric descriptors (`rgb`, `hex`, `hsv`, `xyz`, `lab`, `lch`, `cmyk`).  
  - Related-color list entries like `name[id][r,g,b](distance)` (appears to be nearest-match metadata).  
  - Trailing integer + colon-delimited tokens (likely search/index keywords).
- **Dependencies:** Pure data file; downstream code must parse tokenized text reliably. Cross-references depend on other rows in the same file via embedded IDs.
- **Integration role:** Supports color lookup/search/demo rendering and likely fuzzy matching by synonyms/related colors in `gtk-demo`.
- **Risks/quality notes:**  
  - Chunk starts and ends mid-line, so standalone chunk parsing is unsafe without boundary repair.  
  - Duplicate names map to multiple RGB values (`coral`, `cornflower`, `deep_pink`, etc.), so name alone is not a unique key.  
  - HTML entities and punctuation appear in names (`mountain&#039;s`, `robin&#039;s_egg_blue`), which can break naive normalization.  
  - Large dense rows and repeated aliases increase parser fragility if split by simplistic delimiters.
- **Study notes:**  
  - Treat `id` as stable identity, not the color name.  
  - Build a parser with explicit field markers (`rgb`, `hex`, `hsv`, etc.) rather than fixed column offsets.  
  - Normalize aliases carefully (entity decoding, punctuation policy) before indexing/search.  
  - Validate cross-reference IDs and similarity-distance tuples during ingestion.

### Chunk 5: `chunk-34f7e00edad3-00005-of-00012`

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

### Chunk 6: `chunk-34f7e00edad3-00006-of-00012`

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

### Chunk 7: `chunk-34f7e00edad3-00007-of-00012`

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

### Chunk 8: `chunk-34f7e00edad3-00008-of-00012`

## `sources/desktop/gtk/demos/gtk-demo/color.names.txt` (CHUNK `34f7e00edad3-00008-of-00012`)

- **Purpose:** This chunk is part of a large color knowledge table mapping color names to numeric color representations and related-name metadata, likely for color search/matching in the GTK demo set.
- **Chunk scope:** Covers roughly IDs `5506` through `6294` (from `mangrove` to `pacify`) and starts/ends mid-record, so it is not independently parseable without adjacent chunks.
- **Important symbols/structure observed per record:**
  - Numeric record id + primary name.
  - Color-space fields: `rgb`, `hex`, `hsv`, `xyz`, `lab`, `lch`, `cmyk`.
  - A nearest-neighbor list like `name[id][r,g,b](distance)` (colon-separated).
  - A trailing integer plus colon-separated keywords/tokens.
- **Data characteristics in this segment:**
  - Heavy synonym/alias duplication (e.g., `maroon`/`maroon_flush`, `medium_violet`/`medium_violet_red`, `mint_cream`/`mintcream`, `old_lace`/`oldlace`).
  - Canonical web/X11-style names are mixed with Pantone-like labels (`PMS...`) and colloquial names.
  - Encoded entities appear (e.g., `robin&#039;s_egg_blue`), so decoding/normalization matters.
- **Dependencies:** Pure data file; functional dependency is on whichever parser/indexer consumes it. That parser must handle strict token separators, float values, bracketed tuples, and mixed naming conventions.
- **Integration role (inferred from format/path):** Serves as a source-of-truth dictionary for name lookup, nearest-color suggestions, and potentially fuzzy keyword search in the GTK demo color tooling.
- **Risks:**
  - Parsing fragility due to dense single-line schema and chunk boundaries.
  - Duplicate semantic colors under different names can skew “unique color” counts.
  - Mixed escaping/formatting (`_`, apostrophe entity, numeric tokens) may break naive tokenizers.
  - Potential ambiguity of trailing integer field semantics if undocumented.
- **Study notes:**
  - Build parser with explicit grammar/state machine, not split-on-space only.
  - Normalize names (`lowercase`, entity decode, delimiter policy) before indexing.
  - Keep both **name-level** and **hex/RGB-level** indices to manage aliases cleanly.
  - Treat this chunk as partial context; validate field meaning against earlier/later chunks or parser code before hard assumptions.

### Chunk 9: `chunk-34f7e00edad3-00009-of-00012`

## CHUNK Notes — `sources/desktop/gtk/demos/gtk-demo/color.names.txt` (bytes 2097152–2359296)

### Purpose
This chunk is a large slice of a color-knowledge dataset used by GTK demo assets, not executable code. It encodes many named colors plus multiple color-space representations and similarity metadata.

### Observed Structure (per entry)
Most lines follow a dense record format like:

`<id> <name> rgb R G B hex #RRGGBB hsv H S V xyz X Y Z lab L a b lch L C H cmyk C M Y K <nearest1>[id][r,g,b](distance):... <count> <search_tokens>`

Key fields visible here:
- Canonical numeric id (`6295`…`7064` in this chunk)
- Color name (`pale_*`, `pink_*`, `purple_*`, `quarter_*`, etc.)
- Multiple color models: `rgb`, `hex`, `hsv`, `xyz`, `lab`, `lch`, `cmyk`
- Nearest-neighbor aliases/synonyms with distances in parentheses
- Trailing token list for lookup/indexing

### Important Symbols / Configuration-like Data
- Bracketed references: `[<other-id>][r,g,b](<delta>)` appear to define nearest related colors.
- Names include variants/aliases and escaped forms:
  - Apostrophe and HTML entity variants coexist (for example `purple_mountain's_majesty` and `purple_mountain&#039;s_majesty`).
  - Repeated canonical values under different names (aliasing).
- Large “quarter_*” block suggests tint/series families that may be generated or taxonomy-driven.

### Dependencies and Integration Role
- Likely consumed by GTK demo tooling/components for:
  - Named color lookup
  - Search/autocomplete by tokens
  - Approximate matching via nearest-neighbor distances
  - Conversions/presentation in multiple color spaces
- No code dependencies are visible in this chunk, but parsers must understand this exact text schema.

### Risks
- **Parser fragility:** mixed delimiters, long lines, and multiple embedded mini-formats.
- **Alias duplication:** many semantic duplicates can cause ambiguous reverse lookup.
- **Escaping inconsistencies:** raw apostrophes vs HTML entities may split identity if not normalized.
- **Chunk boundary truncation:** final line is cut (`style_pasifi...`), so this view is incomplete by design.

### Study Notes
- Treat file as authoritative data table with strict line grammar.
- Normalize names before indexing (`'` vs `&#039;`, underscore conventions).
- Validate numeric field counts defensively; do not assume all lines are perfectly uniform.
- If building tooling, test with this segment’s heavy alias density (`pale_*`, `pink_*`, `purple_*`, `quarter_*`) since it stresses dedup and fuzzy-match logic.

### Chunk 10: `chunk-34f7e00edad3-00010-of-00012`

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

### Chunk 11: `chunk-34f7e00edad3-00011-of-00012`

## CHUNK Notes — `sources/desktop/gtk/demos/gtk-demo/color.names.txt` (bytes `2621440-2883584`)

**Purpose**
- This chunk is a dense color-catalog data segment (entries roughly `7856` through `8642`).
- It maps color names to multiple color-space representations and similarity metadata.

**Observed Record Structure**
- Most lines follow a fixed schema:
- `<id> <name> rgb R G B hex #RRGGBB hsv H S V xyz X Y Z lab L a b lch L C H cmyk C M Y K <nearest1>[id][r,g,b](dist):... <n> <keyword1:keyword2:...>`
- The chunk begins and ends mid-record, so parser logic must tolerate partial lines at boundaries.

**Important Symbols / Data Conventions**
- Canonical name tokens include underscores/apostrophes/slashes/numbers (examples: `st._patrick's_blue`, `cyan_/_aqua`, `PMS803_2X`).
- Many aliases/duplicates exist with identical RGB (e.g., `teal`/`stormcloud`, `tawny`/`tenn`/`tenne`).
- “Nearest” list encodes related colors with an internal id, RGB triplet, and a distance score in parentheses.
- Final integer + colon-delimited token list appears to be a compact search/index hint set.

**Dependencies / Contract**
- This is data-only; dependency is the consumer/parser in `gtk-demo` (inference).
- Any loader depends on strict token order, numeric parsing, delimiter handling (`[]`, `()`, `:`, `_`, `/`, apostrophes), and UTF-8-safe text handling.

**Integration Role (inference)**
- Likely feeds demo features like color search, name lookup, and nearest-color suggestions.
- Supports both canonical names and broad alias vocabulary (PMS, style/palette names, common web names).

**Risks**
- Very large flat text file: startup/read-time and memory pressure if fully loaded eagerly.
- Format fragility: minor delimiter changes can break parsers.
- Duplicate names with different RGB and duplicate RGB with different names can cause ambiguous lookup behavior.
- Boundary truncation risk when chunked/streamed processing is used.

**Study Notes**
- Useful anchor fields for parser tests: `id`, `name`, `rgb`, `hex`, and first nearest-neighbor tuple.
- Validate edge-case names with punctuation and mixed casing.
- Build tests for: duplicate keys, identical colors under multiple names, and incomplete trailing/leading records.

### Chunk 12: `chunk-34f7e00edad3-00012-of-00012`

## CHUNK Notes: `sources/desktop/gtk/demos/gtk-demo/color.names.txt` (chunk-34f7e00edad3-00012-of-00012)

### Purpose
This chunk is the tail of a large color reference dataset used by the GTK demo. It enumerates named colors and rich metadata for lookup, matching, and related-name discovery.

### Observed record structure
Most lines follow a dense, fixed-ish schema:

1. Numeric ID (e.g., `8643`)
2. Canonical color name (e.g., `uluru`)
3. Core color spaces/values:
   - `rgb R G B`
   - `hex #RRGGBB`
   - `hsv ...`
   - `xyz ...`
   - `lab ...`
   - `lch ...`
   - `cmyk ...`
4. Nearest/related color aliases with:
   - internal index in brackets
   - RGB triplet
   - distance score in parentheses
5. A trailing token count / tag block and colon-separated searchable terms.

### Important symbols/configuration patterns
- Heavy use of normalized lowercase snake-case color keys (`very_light_*`, `vivid_*`, `web_*`, etc.).
- Multiple entries share the same base name with different RGB values (`violet`, `yellow`, `wisteria`, etc.), so name is not unique.
- External palette references appear inline (`PMS####`, `PMS###_2X`), suggesting cross-standard mapping.
- Several exact aliases are represented as separate names (`grey/gray variants`, `misty_rose` vs `mistyrose`, etc.).

### Dependencies and integration role
- This file is self-contained data (no code in chunk), but it is clearly shaped for parser consumption by a demo/browser/search feature.
- Integration likely depends on:
  - stable field ordering
  - bracket/parenthesis token syntax
  - colon-delimited keyword tail for search indexing/fuzzy matching.

### Risks / quality concerns
- Chunk starts mid-record (`0][76,20,94]...`), confirming boundary-splitting risk if chunked processing is naive.
- Format is dense and only semi-delimited (mixed spaces, brackets, colons), making brittle parsing likely.
- Duplicate color names and near-duplicates can cause ambiguous lookup unless ID-first logic is used.
- Inconsistent synonym formatting (`name_with_underscore`, `name/name`, apostrophes like `robin's_egg_blue`) may complicate tokenization/search normalization.

### Study notes
- For tooling: derive a formal parser grammar before transformations.
- Use line ID as primary key; treat display name as non-unique.
- Normalize synonym tokens early (case, punctuation, separators) for robust querying.
- If validating data, include checks for:
  - parseability of each numeric/color-space segment
  - duplicate-name handling policy
  - integrity of related-color references and distance values.
