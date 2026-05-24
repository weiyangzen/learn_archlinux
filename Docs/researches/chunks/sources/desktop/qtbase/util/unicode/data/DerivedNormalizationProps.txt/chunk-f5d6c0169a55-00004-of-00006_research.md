### CHUNK: `DerivedNormalizationProps.txt` (chunk-f5d6c0169a55-00004-of-00006)

**Purpose**
- This chunk is a large segment of `NFKC_SCF` mappings in Unicode derived normalization data.
- It defines how many compatibility/presentation/case variants normalize into canonicalized sequences (often lowercase/base forms, sometimes multi-codepoint expansions).

**Important symbols / data format**
- Record shape: `source ; NFKC_SCF; target # category name`.
- `source` can be a single code point or range (`XXXX..YYYY`).
- `target` can be empty, one code point, or multi-codepoint sequence.
- Comments embed general category tags (`L&`, `Lo`, `Cf`, `So`, etc.) and Unicode character names.

**What this chunk covers**
- Extensive script case/compat mappings: Cyrillic, Armenian, Georgian (incl. Mtavruli), Greek, Latin extended, Glagolitic, Coptic, Cherokee.
- Compatibility symbols and enclosed forms: superscripts/subscripts, circled/parenthesized numbers/letters, Roman numerals, unit squares, telegraph/date/time symbols.
- East Asian compatibility blocks: Kangxi radicals, CJK compatibility ideographs (`F900+`), Hangul compatibility jamo and enclosed Hangul/ideographic forms.
- Arabic presentation forms (`FB50` onward): isolated/final/initial/medial forms and ligatures mapped to base Arabic sequences.
- Punctuation/space compatibility normalizations (e.g., variant spaces -> `0020`, ellipsis -> repeated `002E`).

**Dependencies / integration role**
- Depends on Unicode normalization + casefold semantics and strict UCD text parsing.
- In Qt context, this file is typically consumed by Unicode table-generation tooling under `qtbase/util/unicode`, then used by runtime text normalization/case-insensitive processing paths.

**Risks and edge cases**
- Multi-codepoint expansions change string length and indexing assumptions.
- Empty targets and control/format characters (`Cf`) can be mishandled if parser treats missing target incorrectly.
- Some mappings prepend space + combining marks (e.g., certain Greek marks), easy to lose in naive trimming.
- Non-BMP targets exist (`242EE`, `2284A`, etc.); parser/storage must handle full Unicode range.
- This is a partial chunk: first/last entries are boundary-cut, and the tail is truncated (`FDB7 ... WITH Y`), so no completeness assumptions for this segment alone.

**Study notes**
- Validate parser behavior for: ranges, empty targets, multi-codepoint targets, and comments.
- Compare this chunk with adjacent chunks before deriving any per-block completeness metrics.
- If generating tables, add tests for Arabic presentation ligatures, CJK compatibility ideographs, and enclosed/squared symbol decompositions.
