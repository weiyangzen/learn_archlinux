## CHUNK Notes: `sources/base-system/glibc/localedata/locales/cns11643_stroke` (bytes 786432–1048576)

- **Purpose**
  - This chunk is part of a large glibc locale collation table for CJK characters using a **CNS11643 stroke-based ordering** scheme.
  - It maps many Unicode code points (BMP + supplementary planes) into a deterministic sort order.

- **Important symbols / configuration patterns**
  - Dominant entry form:  
    - ``<UXXXX> <UXXXX>;IGNORE;IGNORE;IGNORE # <numeric-key>``
  - Left token is the character being defined; first weight repeats the character token; secondary/tertiary/quaternary are `IGNORE`.
  - Trailing numeric comments (for example `# 2523411234`) appear to encode the stroke/radical ordering key used to maintain ordering.
  - Contains broad CJK coverage: common Han, extension blocks, compatibility ideographs (`<U2F...>`), and some PUA/compatibility code points (`<UF...>`).

- **Dependencies**
  - Parsed by glibc `localedef`/locale collation tooling (POSIX locale source syntax).
  - Depends on Unicode code point naming conventions (`<U...>` tokens) and glibc collation rule semantics for multi-level weights.

- **Integration role**
  - Acts as a reusable collation source fragment in locale generation, enabling stroke-order sorting behavior in locales that include/copy this table.
  - Provides stable ordering for dictionaries/indexing/search where stroke order is expected.

- **Risks / maintenance concerns**
  - Chunk begins/ends mid-content (starts with a truncated token and ends with a truncated line), so local reasoning must treat it as partial context.
  - Manual edits are high-risk: small ordering mistakes can silently alter sorting behavior across thousands of characters.
  - `IGNORE` on all non-primary levels reduces distinctions; behavior may differ from users expecting variant-sensitive collation.
  - Presence of compatibility/PUA code points can create interoperability edge cases across systems/fonts.

- **Study notes**
  - Validate meaning of the numeric comment key against other chunks or generator docs before changing ordering.
  - When auditing, check for:
    - duplicate keys with unintended tie behavior,
    - missing code points in expected ranges,
    - ordering continuity across chunk boundaries.
  - If changes are required, regenerate via upstream tooling (if available) rather than hand-editing rows.
