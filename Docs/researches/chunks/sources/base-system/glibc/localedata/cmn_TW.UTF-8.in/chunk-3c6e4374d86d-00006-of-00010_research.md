## Chunk Research Notes — `sources/base-system/glibc/localedata/cmn_TW.UTF-8.in` (bytes 1310720–1572864)

### Purpose
This chunk is part of a very large Han-character ordering table used for Traditional Chinese collation by CNS11643 stroke/component sequence.  
Each row maps a visible character to its Unicode code point and a numeric stroke/component key.

### Important symbols / configuration in this chunk
- Row pattern:
  - `字形 ; <UXXXXXXXX> # <numeric-sequence>`
- `<U...>` is the canonical Unicode scalar for the entry.
- `# <numeric-sequence>` is the ordering key (digits encode component/stroke path; long values for complex characters).
- This chunk is dense with high-complexity CJK entries (including many Extension/compatibility code points) and many near-neighbor keys, so relative ordering sensitivity is high here.
- The first shown line has replacement glyphs (`��� ; <U00027F1C> ...`), indicating display/encoding loss in the chunk view, while the code point field remains intact.

### Dependencies
- Locale integration path (outside this file but directly related):
  - `locales/cmn_TW` sets `LC_COLLATE` to `copy "cns11643_stroke"`.
  - `locales/cns11643_stroke` contains collation rules whose ordered body corresponds to this dataset.
- Build wiring exists in `localedata/Makefile` and `SUPPORTED` for `cmn_TW.UTF-8`.

### Integration role
This `.in` file acts as source data for Han ordering; the downstream collate locale (`cns11643_stroke`) materializes it into `LC_COLLATE` rules.  
So edits here can propagate to user-visible sorting behavior in `cmn_TW` (and any locale copying that collate definition).

### Risks
- Mis-keyed numeric sequence causes subtle but broad sort-order regressions.
- Duplicate/near-duplicate keys across variant forms can create difficult-to-diagnose tie behavior changes.
- Any encoding corruption of glyph column (especially non-BMP) can break generation/validation workflows if tooling depends on glyph text, even when `<U...>` stays correct.
- Because this chunk is deep in the table, local errors are hard to spot manually and easy to ship.

### Study notes
- Treat `<U...>` as authoritative identity; glyph rendering can be lossy in terminals/chunking.
- Validate changes with deterministic diff against generated `cns11643_stroke` ordering, not only visual inspection.
- For review, sample around changed keys plus immediate neighbors; ordering semantics are positional.
