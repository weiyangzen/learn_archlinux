## CHUNK Notes — `sources/gaming/proton/fonts/source-han-sans/UniSourceHanSansCN-UTF32-H` (bytes `0-262144`)

### Purpose
- This is an Adobe PostScript **CMap resource** that maps UTF-32 Unicode code points to **CID glyph IDs** for `UniSourceHanSansCN` (Source Han Sans CN).
- It is the Unicode-to-CID bridge used by CID-keyed font workflows (especially Adobe/CJK font stacks).

### Important symbols/configuration in this chunk
- Header/type:
  - `%!PS-Adobe-3.0 Resource-CMap`
  - `%%IncludeResource: ProcSet (CIDInit)`
- Identity/config:
  - `/CMapName /UniSourceHanSansCN-UTF32-H`
  - `/CMapVersion 2.004`
  - `/CMapType 1`
  - `/WMode 0` (horizontal writing mode)
- Unicode coverage:
  - `begincodespacerange` with `<00000000> <0010FFFF>` indicates full Unicode scalar range in UTF-32 form.
- Mapping tables:
  - Extensive `begincidchar` and `begincidrange` blocks map code points (BMP + supplementary planes) to numeric CIDs.
  - Includes compatibility ideographs (e.g. `F900` block), fullwidth forms, symbols, radicals, and many CJK extensions.

### Dependencies
- Requires PostScript `CIDInit` procset and a matching CID-keyed font whose glyph order matches these CID values.
- Operationally tied to Source Han Sans CN font assets and whatever renderer loads Adobe-style CMaps.

### Integration role
- In this repo path (`proton/fonts/...`), this file likely supports CJK text rendering correctness for environments using Adobe/CID mapping logic.
- It ensures Unicode input resolves to the intended glyph IDs for this CN variant.

### Risks / maintenance concerns
- This is large generated mapping data; **manual edits are high-risk**.
- Structural integrity matters: block counts (`100 begincidchar`, etc.) and syntax must remain exact.
- Licensing is permissive but requires preserving copyright/conditions.
- Chunk is partial and ends mid-entry (`<00006ef0...`), so end-of-file constructs (`endcmap`, `defineresource`, final `end`) are not visible here.

### Study notes
- Treat as data, not logic; update from upstream font/CMap sources rather than hand-patching.
- Verify non-BMP support via 32-bit hex code space and mappings above `U+10000`.
- If debugging glyph mismatches, inspect whether target codepoint maps here and whether mapped CID exists in the paired CIDFont.
