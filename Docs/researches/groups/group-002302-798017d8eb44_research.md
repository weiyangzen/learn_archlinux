## FILE: `sources/base-system/glibc/iconvdata/cns11643l1.c`

**Purpose**
- Static mapping data for CNS 11643 Plane 1 in glibc iconv.
- Provides both directions: CNS plane-1 codepoint to UCS-4, and UCS-4 back to CNS two-byte sequences.
- Encodes a Unicode 3.2-era mapping baseline, with explicit manual additions noted in comments.

**Important Symbols / Configuration**
- `const uint16_t __cns11643l1_to_ucs4_tab[]`
  - Main forward table (CNS L1 -> Unicode BMP codepoint values).
  - Uses designated sparse indices; comments note deliberate “holes” for speed (avoid loop/search).
- `const char __cns11643l1_from_ucs4_tab1..tab14[][2]`
  - Reverse tables split by Unicode blocks/ranges (Latin-1 subset, Greek, punctuation, math ops, CJK ideographs, fullwidth forms, FE vertical variants, etc.).
  - Each entry stores a 2-byte CNS sequence as raw bytes (`"\xHH\xHH"`).
- Embedded generation recipes (`grep`/`awk`/`perl tab.pl`) document reproducible table build logic and offset formulas.
- Comments explicitly pin some data expectations to Unicode 3.2 + UNIHAN additions.

**Dependencies**
- Direct code dependency: `<stdint.h>` (`uint16_t` usage).
- Data dependency: external CNS11643 mapping source (`CNS11643.TXT`) and historical Unicode/UNIHAN data as documented in comments.

**Integration Role**
- Acts as a pure data module consumed by CNS11643 iconv conversion logic in glibc `iconvdata`.
- Naming convention (`__cns11643l1_*`) suggests internal linkage contract with companion converter implementation files.

**Risks / Maintenance Concerns**
- Unicode/version drift risk: table is tied to an older mapping baseline and manual exceptions.
- Sparse designated-index tables are fast but large; edits are error-prone if offsets are misunderstood.
- Reverse mappings are range-sharded across many small arrays; missing/incorrect shard lookup in caller would silently break conversions.
- Manual regeneration without reproducing exact scripts/offset assumptions can introduce subtle misalignment bugs.

**Study Notes**
- Key indexing pattern in comments: CNS codepoint normalized then remapped by 94-cell row math before storage.
- Reverse tables use per-range base offsets (example style: `U+2215` base for math table) to keep arrays compact.
- For auditing correctness, first verify:
  - Base offset math per table,
  - Presence of documented manual UNIHAN additions,
  - Consistency between forward table entries and reverse table shards for round-trip safety.
