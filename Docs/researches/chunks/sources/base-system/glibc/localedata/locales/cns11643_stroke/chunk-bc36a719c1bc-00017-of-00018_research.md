## `sources/base-system/glibc/localedata/locales/cns11643_stroke` (chunk `00017/00018`)

### Purpose
This chunk is a **data-heavy collation table segment** for CNS 11643 stroke-based ordering in glibc locale data.  
It enumerates many CJK code points (BMP + supplementary planes) in a specific sequence that encodes sort order.

### Important Symbols / Configuration
- Entry pattern is consistently:
  - ``<UXXXXXXXX> <UXXXXXXXX>;IGNORE;IGNORE;IGNORE # <numeric stroke code>``
- `IGNORE;IGNORE;IGNORE` indicates non-primary collation levels are suppressed here; ordering is effectively driven by table position / primary mapping context.
- Trailing numeric comments (e.g. `# 352512...`) appear to be **stroke-sequence annotations** used for maintainability/verification, not executable logic.
- Includes many compatibility/extension code points (`U2xxxx`, `UFAxx`, etc.), showing broad Han coverage.

### Dependencies
- Consumed by glibc locale tooling (`localedef` + locale source parser) as part of `LC_COLLATE` construction.
- Depends on surrounding locale file structure (outside this chunk) for collation directives and section boundaries.

### Integration Role
- Serves as a **canonical sort-order dataset** for stroke-based Han collation in the glibc locale pipeline.
- Affects string sorting/comparison behavior for locale-aware operations (e.g., libc collation APIs and software relying on them).

### Risks
- High fragility: a single misplaced line changes effective collation order.
- Very large manual table raises risk of silent ordering regressions.
- Duplicate/near-duplicate ideograph variants can introduce subtle user-visible sort anomalies.
- This chunk ends mid-entry (`...;IGN`), which is expected for a chunked extract but must not be mistaken for file corruption.

### Study Notes
- Treat as **ordered data**, not algorithmic code.
- Validate changes with deterministic collation tests rather than visual inspection.
- If researching behavior differences, diff by line position and code point, then map to affected Han ranges/variants.
