## `sources/base-system/glibc/localedata/charmaps/GB18030` (chunk `be0ecfa6bdaa-00002-of-00016`)

### Purpose
This chunk is a large middle segment of the GB18030 charmap table, mapping Unicode code points (`<UXXXX>`) to GB18030 byte sequences (mostly 4-byte forms, with some 2-byte legacy forms). It defines conversion behavior for glibc `iconv`/locale processing.

### Important symbols and configuration patterns
- Entry format is consistent:  
  ``<Uxxxx> /x..[/x..../x..] NAME|<UNASSIGNED>``.
- Heavy coverage of multi-script Unicode blocks in this slice:
  - Ethiopic, Cherokee, Canadian Syllabics, Ogham, Runic
  - Tagalog/Hanunoo/Buhid/Tagbanwa
  - Khmer, Mongolian, Limbu, Tai Le/New Tai Lue, Buginese, Tai Tham
  - Balinese, Sundanese, Batak, Lepcha, Ol Chiki
  - Vedic marks, phonetic extensions, combining marks
  - General punctuation, arrows, math operators, technical symbols, OCR, enclosed alphanumerics, box-drawing/block elements, geometric shapes
- Many `<UNASSIGNED>` placeholders are explicitly preserved.
- Mixed-width mapping behavior appears:
  - Most entries here use 4-byte GB18030 sequences (`/x81/...`).
  - Some characters use shorter legacy-compatible mappings (e.g., `/xa1..`, `/xa2..`, `/xa8..`, `/xa9..`).

### Dependencies
- Consumed by glibc charmap tooling (`localedef`) and conversion paths (`iconv`) that rely on this mapping data.
- Semantically depends on Unicode code point naming/order and GB18030 encoding-space rules.

### Integration role
- Acts as canonical mapping data for GB18030 locales in glibc.
- Enables Unicode↔GB18030 round-trip conversion across broad script coverage, including rare scripts and symbol-heavy ranges.

### Risks / maintenance concerns
- Incorrect single-line mappings can silently break round-trip conversion for specific code points.
- `<UNASSIGNED>` regions must stay aligned with encoding standard/version expectations.
- Mixed 2-byte vs 4-byte mappings can introduce compatibility regressions if altered without conformance checks.
- This chunk alone is partial context; consistency with other chunks is critical.

### Study notes
- Byte sequences often progress in structured decimal-like tails (`x30`–`x39`), indicating GB18030’s patterned 4-byte allocation.
- The table is mostly monotonic by Unicode blocks, useful for targeted audits by script range.
- Good verification targets: rare-script samples, punctuation/math symbols with legacy 2-byte shortcuts, and boundary transitions around long `<UNASSIGNED>` runs.
