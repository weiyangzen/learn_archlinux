## `sources/desktop/qtbase/util/unicode/data/UnicodeData.txt` (chunk 3/9)

- **Purpose**: This chunk is raw Unicode Character Database (UCD) data used to define per-codepoint properties. It is declarative input, not executable logic.
- **Chunk scope**: Covers a broad span from Dingbats/Arrows/Braille/math symbols through many script blocks and enclosed CJK symbols, into large Yi syllable ranges, then Lisu/Vai/Cyrillic/Latin Extended entries. The chunk starts and ends mid-stream (first and last lines are truncated relative to full file context).

- **Important symbols/configuration observed**
- Each record is semicolon-delimited UCD fields: code point, name, general category (`Lu/Ll/Lo/Sm/So/...`), combining class, bidi class (`L/ON/NSM/...`), decomposition mapping (including `<compat>`, `<circle>`, `<square>`, `<vertical>`, etc.), numeric values, mirrored flag (`Y/N`), legacy names/aliases, and case mappings.
- Range markers appear as synthetic first/last entries (for example CJK Extension A and unified ideographs), which parsers must treat specially.
- Case mapping-heavy blocks are present (Glagolitic, Coptic, Cyrillic extended, Latin extended), plus dense symbol blocks with bracket/mirroring semantics and compatibility decompositions.

- **Dependencies**
- Downstream Unicode table generators in `qtbase/util/unicode` depend on this schema being parsed exactly (field order, empty-field handling, decomposition tags, range semantics).
- Runtime text behavior elsewhere in Qt likely depends on generated outputs: casing, normalization, bidi/mirroring, numeric classification, and script/category lookups.

- **Integration role**
- Serves as canonical source for building internal Unicode property tables used by text rendering, parsing, collation-related helpers, identifier checks, and character APIs.
- This chunk specifically contributes symbol handling (math/arrows/braille), CJK compatibility/radicals/enclosed forms, and many non-Latin script classifications.

- **Risks**
- **Boundary truncation risk**: chunk starts/ends mid-file; standalone processing without neighboring chunks can corrupt first/last records.
- **Range handling risk**: `<... First>/<... Last>` records require expansion logic; naive per-line ingestion misclassifies large blocks.
- **Normalization risk**: compatibility decompositions (not canonical) can be misapplied if parser conflates decomposition types.
- **Bidi/bracket risk**: mirrored and bracket-like entries (`Ps/Pe`, `Y`) are numerous; parsing mistakes affect pairing and bidi rendering.
- **Case-mapping risk**: multiple scripts with explicit upper/lower mappings; off-by-one or field-index bugs break casing behavior.

- **Study notes**
- Verify parser robustness for many empty fields and variable-use fields.
- Validate decomposition parser with tagged mappings and multi-codepoint sequences.
- Confirm numeric parsing for decimals, integers, and fractions (e.g., `1/2`).
- Cross-check case mapping extraction on mixed-script blocks (Glagolitic/Coptic/Cyrillic/Latin).
- Ensure chunked processing reassembles records safely across byte boundaries before semantic parsing.
