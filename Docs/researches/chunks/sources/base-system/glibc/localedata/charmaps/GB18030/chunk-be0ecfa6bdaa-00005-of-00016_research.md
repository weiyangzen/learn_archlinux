## CHUNK Notes: `sources/base-system/glibc/localedata/charmaps/GB18030` (bytes `1048576-1310720`)

### Purpose
This chunk is a dense mapping table from Unicode code points (`<Uxxxx>`) to GB18030 encoded byte sequences (shown as `/xHH/...`), used for charset conversion in glibc locale/iconv workflows.

### Important Symbols / Structure
- Entry pattern: `<UXXXX>     /xHH[/xHH...]     <CJK>`
- `<UXXXX>`: Unicode scalar value key.
- `/xHH...`: GB18030 byte sequence value (mostly 2-byte codes in this chunk).
- `<CJK>`: classification/comment tag for CJK ideographs.
- The data is mostly sorted by ascending Unicode code point.
- Visible byte-lane rollover patterns like `/x89/xfe -> /x8a/x40`, `/x8b/xfe -> /x8c/x40`, etc., showing structured code-space progression.

### Dependencies
- Depends on GB18030 standard mapping definitions and Unicode code point assignments.
- Consumed by glibc localedata/charmap tooling (not executable code itself), then used by locale generation and charset conversion paths.

### Integration Role
- Acts as authoritative table data for GB18030 encode/decode behavior in the libc stack.
- Supports round-trip conversion correctness between Unicode and GB18030 for CJK-heavy text.
- This chunk specifically covers a large CJK block area (e.g., ranges including many characters around `U58xx` through `U76xx`).

### Risks / Maintenance Concerns
- High risk of silent corruption from single-byte typos (wrong mapping, broken round-trip).
- Boundary transitions (`.../xfe` to next lead-byte `/x40`) are easy to break when editing manually.
- Missing/duplicate code points would be hard to spot without automated validation.
- Chunk ends mid-record (`<U76...`), so this is a partial view; full-file consistency cannot be judged from this slice alone.

### Study Notes
- Treat this as declarative mapping data, not algorithmic logic.
- Validate by tooling rather than visual inspection: check ordering, uniqueness, and encode/decode round-trip tests.
- When researching adjacent chunks, focus on:
  1. where 4-byte GB18030 mappings are declared,
  2. any comments/header rules defining allowed byte ranges,
  3. consistency across rollover boundaries and unmapped gaps.
