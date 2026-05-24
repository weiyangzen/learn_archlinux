## CHUNK Notes: `sources/base-system/glibc/localedata/locales/cns11643_stroke` (bytes `3407872-3670016`)

- **Purpose:** This chunk is a dense collation data table for CNS11643-related CJK characters in glibc locale data. It maps many Unicode code points (`<U...>`) into a stroke-based ordering table.

- **Important symbols/configuration:** Entries follow a repeated schema like  
  ``<UXXXX> <UXXXX>;IGNORE;IGNORE;IGNORE # <numeric-stroke-key>``.  
  Key parts visible here:
  - `<U...>` tokens: Unicode code points (BMP and many supplementary-plane ideographs).
  - `;IGNORE;IGNORE;IGNORE`: secondary/tertiary/etc. collation levels are suppressed in this dataset segment.
  - `# ...` numeric suffix: stroke-sequence key used for ordering (human-readable/maintainer-facing metadata; ordering appears driven by this dataset layout).

- **Dependencies:** By location/format, this file is part of glibc `localedata` and is consumed by locale compilation tooling (`localedef`) via locale definitions. The exact include/copy chain is not shown in this chunk.

- **Integration role:** Acts as foundational collation source data for locales that need CNS11643 stroke ordering. This is not executable logic; it is canonical static lookup/order content used at locale build/runtime for sort behavior.

- **Risks:**  
  - Manual edits can silently corrupt sort order.  
  - Duplicate/near-duplicate stroke keys across different code points can be intentional; accidental dedup/removal is dangerous.  
  - Very large surface area and rare code points make regression detection hard without collation tests.  
  - Commented stroke keys and actual locale behavior can drift if tooling or format expectations change.

- **Study notes:**  
  - Treat this as a data-driven collation table, not a transliteration map.  
  - Verify localedef grammar expectations before changing delimiters/fields.  
  - If auditing quality, focus on: ordering stability, duplicate handling, supplementary-plane coverage, and round-trip collation tests against known Chinese stroke-order cases.
