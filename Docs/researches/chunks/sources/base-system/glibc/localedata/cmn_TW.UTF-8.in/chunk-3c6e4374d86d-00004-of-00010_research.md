## CHUNK: `sources/base-system/glibc/localedata/cmn_TW.UTF-8.in` (bytes `786432-1048576`)

### Purpose
This chunk is a **collation-order table segment**: each line maps a Han (and related) character to a Unicode codepoint token (`<U...>`) plus a numeric key in a trailing comment.  
Inference: from filename (`cmn_TW.UTF-8.in`) and structure, this is part of Traditional Chinese locale collation data for glibc.

### Important symbols / configuration seen in chunk
- Line format is consistently:
  - `字形 ; <UXXXXXXXX> # 数字键`
- Key elements:
  - Literal character (often CJK, incl. Ext-B/compatibility forms).
  - Unicode token like `<U8CB8>`, `<U000245C8>`.
  - Numeric comment key like `321541511134`, with longer composite keys near the end.
- No section headers are visible in this slice; it is pure ordered data.
- This region includes many grouped blocks by shared numeric prefixes (example-heavy around `32*`, `34*`, `41*`, `44*`, `55*`, etc.), suggesting structured sort-key families.

### Dependencies
- Depends on glibc locale-source consumption (`localedef` pipeline) for final locale build.
- Depends on Unicode codepoint identity and valid UTF-8 source encoding.
- The numeric `# ...` field appears maintainer-facing; any downstream tools that parse these comments would also depend on their stability.

### Integration role
- This chunk is a **middle portion** of a very large ordered list (~75k lines total file).
- It contributes many concrete ordering entries (including Traditional/Simplified variants, compatibility and extension characters), so it directly impacts lexical/collation behavior for `cmn_TW.UTF-8`.

### Risks
- High regression risk from small edits:
  - Reordering a line changes relative collation position.
  - Wrong codepoint token mismaps a character.
  - Duplicate/missing entries can create ambiguous or incomplete ordering.
- Non-BMP and compatibility glyphs increase risk of encoding/editor corruption.
- If external scripts rely on the numeric comment key, changing those values can silently break tooling even if glibc parsing still succeeds.

### Study notes
- Treat this file as **data, not prose/config logic**: preserve line order and exact syntax.
- Useful validation checks for this chunk:
  - Regex conformance per line.
  - Duplicate `<U...>` detection.
  - Duplicate head character detection.
  - UTF-8 / normalization sanity checks (do not auto-normalize).
- When researching semantics, compare neighboring ranges by numeric-prefix families; this chunk shows clear family clustering useful for understanding intended sort structure.
