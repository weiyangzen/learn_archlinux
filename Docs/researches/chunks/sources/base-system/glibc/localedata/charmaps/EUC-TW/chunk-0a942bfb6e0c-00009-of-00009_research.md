## `sources/base-system/glibc/localedata/charmaps/EUC-TW` (chunk `00009/00009`)

**Purpose**
- This tail chunk is the end of the EUC-TW charmap used by glibc locale/iconv tooling.
- It defines byte-to-Unicode mappings for high CJK planes and closes with `END CHARMAP`.
- It also defines display width rules (`WIDTH` section), mainly marking CJK ranges as width `2`.

**Important symbols/configuration in this chunk**
- Mapping records follow the form: `<UXXXXXXXX> /x.. /x.. /x.. /x.. <CJK>`.
- Most entries here use 4-byte EUC-TW sequences starting with `/x8e/xaf/...`, indicating an extended EUC-TW plane (non-primary plane).
- Includes many non-BMP ideographs (`U+20000+`), compatibility ideographs (`U+Fxxx`/`U+2Fxxx`), and BMP CJK points.
- Terminators present: `END CHARMAP`, then:
  - `<U3000>...<U7C72> 2`
  - `<U4E42>...<U00028C3D> 2`
  - `END WIDTH`

**Dependencies**
- Consumed by glibc locale build path (`localedef`) and char conversion runtime (`iconv`/gconv modules).
- Width table feeds libc wide-character width behavior (`wcwidth`/`wcswidth`) under locales using this charmap.

**Integration role**
- Provides canonical EUC-TW decoding/encoding coverage for legacy Traditional Chinese text interoperability.
- Ensures terminal/text-layout behavior stays consistent for double-width CJK code points.

**Risks / correctness concerns**
- High density of rare/extension ideographs increases risk of silent mis-maps (wrong code point but syntactically valid line).
- Extended-plane prefix handling (`/x8e/xaf/...`) must stay consistent with EUC-TW plane semantics; a single byte error shifts meaning.
- Width ranges are broad; if Unicode East Asian Width expectations evolve, legacy fixed width `2` may diverge in edge cases.
- Compatibility ideographs and variant forms can create normalization/search mismatches across systems.

**Study notes**
- This chunk is structurally important because it finalizes both mapping and width sections.
- For validation, focus on:
  - round-trip tests for `/x8e/xaf/*` sequences,
  - spot checks of `U+2xxxx` mappings against CNS/EUC-TW references,
  - `wcwidth` checks for boundary points near `<U7C72>`, `<U4E42>`, and `<U00028C3D>`.
