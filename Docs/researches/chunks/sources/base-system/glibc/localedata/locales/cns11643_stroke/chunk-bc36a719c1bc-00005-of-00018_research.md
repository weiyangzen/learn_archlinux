## `sources/base-system/glibc/localedata/locales/cns11643_stroke` (chunk `bc36a719c1bc-00005-of-00018`)

- **Purpose (in this chunk):** Large collation mapping segment for CNS11643 stroke-based ordering in glibc locale data. Each entry binds a Unicode code point to a stroke-order key (in trailing `# ...` comment) and collation weight fields.
- **Observed record format:**  
  `<Uxxxx> <Uxxxx>;IGNORE;IGNORE;IGNORE # <numeric-stroke-key>`  
  with both BMP and supplementary code points (`<U0002....>` etc.). This chunk starts mid-stream (`GNORE # ...`), indicating byte-sliced extraction rather than a clean line boundary.
- **Important symbols/configuration:**
  - `"<U...>"` tokens: Unicode scalar references used by localedef syntax.
  - Repeated `;IGNORE;IGNORE;IGNORE`: secondary/tertiary/etc. levels suppressed for these entries; ordering is primarily driven by the lead weight + stroke key grouping in comments.
  - Trailing numeric keys: stroke-sequence codes (variable length), used as the stroke collation backbone.
  - High density of CJK ideographs, compatibility forms, extension planes, and variant-heavy clusters.
- **Dependencies:**
  - Parsed by glibc `localedef` as part of locale source compilation.
  - Depends on surrounding file context (section headers/rules not present in this chunk), likely `LC_COLLATE` scaffolding and related include/copy behavior elsewhere in the file.
  - Semantics rely on stable Unicode code point naming and glibc locale grammar.
- **Integration role:**
  - Acts as a data table segment within the full `cns11643_stroke` collation definition.
  - Supplies deterministic ordering for Traditional Chinese/CNS-oriented stroke sorting in libc-aware tools (`sort`, string collation APIs) once locale is generated.
- **Risks and maintenance concerns:**
  - **Boundary risk in chunked processing:** first token truncation (`GNORE`) shows why per-chunk validation can misread syntax unless reassembled.
  - **Data-entry fragility:** this is hand-maintained, high-volume mapping; single-digit/key mistakes can silently change sort order.
  - **Collision density:** many characters share similar stroke keys; correctness depends on consistent tie-breaking and full-table coherence.
  - **Coverage drift:** supplementary/rare ideographs are present; missing newer mappings elsewhere could create ordering gaps.
- **Study notes:**
  - Treat this as authoritative collation data, not algorithmic code.
  - For review, focus on pattern integrity (token grammar, key shape, monotonic grouping expectations) and compile-time validation (`localedef`) rather than manual semantic interpretation of individual ideographs.
  - Cross-check adjacent chunks for section boundaries and any non-`IGNORE` weight exceptions that alter comparison behavior.
