## CHUNK Notes: `sources/base-system/glibc/localedata/locales/cns11643_stroke` (bytes `2097152-2359296`)

### Purpose
This chunk is a large collation table segment for CNS 11643 stroke-based ordering in glibc locale data.  
It enumerates Unicode code points (`<U....>`) with stroke-sequence metadata (in comments) used to define sort order for CJK characters.

### Important symbols / configuration patterns
- Entry shape is consistently:
  - `<Uxxxx> <Uxxxx>;IGNORE;IGNORE;IGNORE # <digit-sequence>`
- `IGNORE;IGNORE;IGNORE` indicates higher collation levels are suppressed here; ordering signal is effectively carried by the primary token sequence/position.
- Comment suffixes are long digit strings (mostly `1..5`), likely encoded stroke-shape sequences.
- There is a leading scalar `55215` at chunk start; likely a table marker/count/checkpoint in this source context.
- Character coverage in this chunk includes:
  - BMP CJK, Extension code points (`U+2xxxx` etc.),
  - compatibility forms (`U+F9xx`, `U+FAxx`),
  - many rare/variant Han forms.

### Dependencies
- Depends on glibc localedef/locale parser semantics for collation definitions.
- Depends on Unicode code point stability and CNS 11643 stroke classification conventions.
- Practically tied to other locale definition files that import/copy/use this collation data.

### Integration role
- Feeds generated locale collation data used by libc string collation APIs (e.g., locale-aware compare/transform) for Traditional Chinese stroke ordering variants.
- Acts as a canonical data table rather than algorithmic logic; correctness is data-quality driven.

### Risks
- High-volume hand-maintained table risk: silent ordering regressions from single-line edits.
- Duplicate/near-duplicate mappings and rare compatibility characters can cause hard-to-detect sort anomalies.
- `IGNORE` for multiple levels may collapse distinctions some consumers expect.
- Partial-chunk review cannot confirm global monotonicity/completeness or cross-chunk dedup consistency.

### Study notes
- Treat as declarative collation data, not executable logic.
- For deeper validation, script checks for:
  - duplicate code points,
  - ordering monotonicity by stroke-code comment,
  - unexpected gaps in related radical/stroke families,
  - consistency between base and compatibility ideographs.
- If modifying, use generated diffs plus locale collation regression tests (round-trip `strxfrm/strcoll` comparisons on representative CJK sets).
