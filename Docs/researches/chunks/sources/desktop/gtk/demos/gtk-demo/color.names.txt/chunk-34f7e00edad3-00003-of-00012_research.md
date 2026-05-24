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
