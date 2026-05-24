### `sources/base-system/glibc/localedata/locales/cns11643_stroke` (CHUNK `chunk-bc36a719c1bc-00008-of-00018`)

**Purpose**
- This chunk is part of a large `LC_COLLATE`-style mapping table for CNS 11643 stroke-based ordering in glibc locale data.
- It assigns collation entries to many CJK code points (BMP + supplementary planes), including rare/extension ideographs.

**Important symbols/configuration in this chunk**
- Entry pattern is consistently:
  - ``<UXXXXXXXX> <UXXXXXXXX>;IGNORE;IGNORE;IGNORE # <numeric-code>``
- `IGNORE` in later collation levels indicates only the primary key is relevant here (secondary/tertiary/quaternary distinctions suppressed in this table section).
- The trailing numeric comment looks like a stroke-sequence/index key (inference from repeated digit patterns and radical clustering).
- The chunk is heavily grouped by shared numeric prefixes, suggesting ordering by radical/stroke pattern families.

**Dependencies and integration role**
- Parsed by glibc `localedef` as part of locale compilation.
- Likely referenced by one or more zh/collation locale sources via `copy`/include-style composition (exact caller not visible in this chunk).
- Acts as a foundational ordering table so user-visible sort order for Traditional-Chinese/CNS-related locales is deterministic.

**Risks / maintenance concerns**
- Any malformed line, bad code point token, or delimiter break can fail locale compilation.
- Duplicate or inconsistent stroke keys can produce unstable or linguistically incorrect sort order.
- Because many entries collapse non-primary levels to `IGNORE`, subtle distinctions depend entirely on primary weight correctness.
- Large surface area and dense numeric annotations make manual edits error-prone.

**Study notes**
- This segment contains many semantic clusters (e.g., speech, water, grass, wood, stone, vehicle-related components), consistent with stroke/radical-driven ordering.
- Includes many supplementary-plane code points (`<U0002....>`), so Unicode coverage is broad, not limited to common BMP Han.
- For deeper validation, next useful step is to inspect how this table is included by concrete locale definitions and whether tests compare expected sort order for representative CNS characters.
