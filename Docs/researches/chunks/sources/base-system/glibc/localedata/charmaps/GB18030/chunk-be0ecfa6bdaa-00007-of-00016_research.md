### `sources/base-system/glibc/localedata/charmaps/GB18030` (chunk `00007/00016`)

**Purpose**
- This chunk is part of glibc’s GB18030 charmap table, mapping Unicode code points (`<UXXXX>`) to GB18030 byte sequences (`/x..`), used for encoding/decoding in locale and conversion tooling.

**Important symbols / structure**
- Record format is consistent: `Unicode code point -> encoded bytes -> annotation`.
- Annotations in this chunk include `<CJK>`, `<UNASSIGNED>`, and explicit Unicode names (for many non-CJK blocks).
- Mixed mapping styles are visible:
  - 2-byte legacy-style mappings (e.g., `/xd6/xd3`).
  - 4-byte GB18030 mappings (e.g., `/x82/x35/x8f/x33`), especially for extended Unicode coverage.
- Large contiguous CJK ranges appear first (U+93xx onward), then many named blocks (Yi, Lisu, Vai, Cyrillic Extended, Bamum, Syloti Nagri, Phags-pa, Saurashtra, Kayah Li, Rejang, Javanese, Cham, Tai Viet, Meetei Mayek), ending at early Hangul syllables.

**Dependencies / integration role**
- Consumed by glibc locale/charmap generation (e.g., `localedef`) and conversion logic (`iconv`/gconv GB18030 paths).
- Acts as canonical mapping data for GB18030 round-trip behavior between Unicode and encoded byte streams.
- Must align with Unicode block allocations and GB18030 standard mapping requirements.

**Risks**
- Any wrong byte mapping causes silent mojibake, failed round-trip conversion, or standards non-compliance.
- `<UNASSIGNED>` regions are correctness-sensitive: treating them incorrectly can create invalid encodings or accidental acceptance/rejection drift.
- Dense contiguous ranges make off-by-one and copy-shift mistakes likely during manual edits.
- Mixed 2-byte and 4-byte areas are easy to mis-handle in parser/validator tooling.

**Study notes**
- This chunk is data-only (no logic), but high impact: correctness here directly determines conversion fidelity.
- Practical validation focus for this region:
  - spot-check contiguous runs at range boundaries,
  - verify transitions between legacy 2-byte and 4-byte mappings,
  - confirm `<UNASSIGNED>` entries remain intentionally unmapped,
  - run round-trip tests on representative scripts shown in this chunk.
