## Chunk Notes: `sources/base-system/glibc/localedata/locales/cns11643_stroke` (chunk 12/18)

### Purpose
This chunk is part of a very large locale collation table for **CNS 11643 stroke-based ordering** in glibc localedata.  
It maps many CJK code points (BMP + extensions/compatibility ideographs) into a deterministic sort order.

### Important symbols / configuration patterns
- Record shape is consistently like:  
  ``<UXXXX> <UXXXX>;IGNORE;IGNORE;IGNORE # <numeric-key>``
- `;IGNORE;IGNORE;IGNORE` indicates only the primary collation element is effectively used here, with later levels suppressed.
- The `#` numeric suffix appears to encode stroke/shape ordering metadata (likely maintainers’ key), and ordering in this file follows those keys.
- This chunk begins and ends mid-record (`ORE;...` at start, truncated `<U0002922E...` at end), confirming it is a partial view.

### Dependencies
- Parsed by glibc locale tooling (`localedef`/locale source parser).
- Depends on Unicode code point coverage (many Extension code points like `U+2xxxx` and compatibility forms).
- Consumed at runtime by locale-aware collation APIs (`strcoll`, `strxfrm`, wide-char equivalents) when this locale is active.

### Integration role
- Acts as raw collation data, not executable logic.
- Provides the stroke-order sort behavior for Traditional Chinese-related locale workflows in libc.
- Must remain globally consistent with adjacent chunks because ordering correctness is cross-file and sequential.

### Risks / maintenance concerns
- Chunk boundary truncation means local edits here can easily introduce malformed lines if not validated on full file.
- High density of near-duplicate forms and variant code points increases risk of accidental omission/duplication.
- If numeric comment keys are used as human-maintained ordering aids, silent drift between keys and actual line order is possible.
- Large inclusion of rare/extension ideographs makes regression hard to detect without automated checks.

### Study notes
- Treat this as data-model maintenance: validate with full-file parsing and collation tests, not spot edits.
- Useful checks: format linting, duplicate code point detection, monotonic key/order validation, and locale compile smoke test.
- This section heavily clusters by repeated numeric-key prefixes, which likely correspond to shared radicals/stroke families.
