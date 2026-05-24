## Chunk `chunk-74c609f2ad75-00011-of-00013` — `sources/base-system/glibc/localedata/locales/iso14651_t1_common`

### Purpose
This chunk is a large middle segment of the ISO 14651 collation source used by glibc locale data. It assigns collation keys/weights for many Unicode scripts so locale collation can compare/sort consistently beyond ASCII/Latin.

### Important symbols and configuration patterns
- Core entry shape is mostly:
  - `<Uxxxx> <Sxxxx>;<BASE>;<MIN>;<Uxxxx> % COMMENT`
- First field: code point being defined.
- Second field (`<S...>`): collation symbol/group anchor.
- Middle weight fields encode behavior classes such as:
  - `<BASE>`, `<MIN>`, `<CAP>`, `<COMPAT>`, `<COMPATCAP>`
  - script/style distinctions like `<HIRA>`, `<KATA>`, `<SMALL>`, `<NARROW>`, `<CIRCLE>`, `<SQUARED>`
  - variant markers like `<VRNT1>`, `<VRNT2>`, etc.
- Multi-codepoint/composite mappings appear as quoted symbol sequences, especially for:
  - compatibility/enclosed forms (circled, squared, parenthesized)
  - script-specific symbolic forms (e.g., Runic symbols, Vai symbols).

### Script/data coverage in this chunk
This segment spans a very broad range, including:
- Canadian Aboriginal Syllabics (plus Cree/Naskapi/Carrier/etc. variants)
- Ogham, Runic
- Old Hungarian (with case mapping behavior), Old Turkic
- Vai, Bamum (including multiple Bamum phases), Bassa Vah, Mende Kikakui, Adlam
- Hangul Jamo + compatibility/halfwidth/enclosed forms
- Hiragana/Katakana + halfwidth/circled/squared/archaic/small variants
- Bopomofo + finals/variant letters
- Yi syllables (large contiguous block).

### Dependencies and integration role
- Depends on symbol semantics defined elsewhere in the same collation framework (`<BASE>`, `<MIN>`, `<CAP>`, variant tags, etc.).
- Feeds glibc locale collation generation (`localedef`) as shared/common collation data.
- This is a partial chunk of one monolithic table; correctness relies on surrounding chunks for full ordering continuity.

### Risks
- Chunk starts/ends mid-stream (`LLABICS MWA` at start, truncated `UA304` entry at end), so local interpretation is incomplete without adjacent chunks.
- Small edits can silently break ordering invariants (especially variant/compatibility equivalence classes).
- Multi-symbol decompositions are easy to mis-key and can alter sort behavior for enclosed/compatibility characters.
- Mixed case/compatibility handling (`<MIN>/<CAP>/<COMPAT*>`) is sensitive; inconsistent tagging can cause cross-locale regressions.

### Study notes
- Treat this as declarative collation data, not algorithmic code.
- For analysis, group by script block and compare:
  - base letter entries
  - variant entries (`<VRNTn>`)
  - compatibility/enclosed expansions.
- Validate any future changes with collation tests across representative locales/scripts, not just codepoint presence checks.
