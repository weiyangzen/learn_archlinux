## `sources/base-system/glibc/localedata/locales/cns11643_stroke` (chunk `chunk-bc36a719c1bc-00007-of-00018`)

- **Purpose**
  - This chunk is part of the `LC_COLLATE` tailoring table for Traditional Chinese Han characters, using CNS 11643 component/stroke ordering rather than Unicode code-point order.

- **Important symbols/configuration in scope**
  - Entry pattern is consistently: `<Uxxxx> <Uxxxx>;IGNORE;IGNORE;IGNORE # ...`.
  - The visible `#` suffixes are long numeric stroke/component codes (metadata for humans/source provenance), while collation fields keep only primary weight and ignore secondary/tertiary/quaternary levels.
  - The file (verified from header) is under:
    - `LC_COLLATE`
    - `copy "iso14651_t1_common"`
    - `reorder-after <BEFORE-LATIN>`
  - This chunk includes dense BMP + supplementary code points (`<U0002....>`), indicating broad Han coverage.

- **Dependencies**
  - Depends on `iso14651_t1_common` as base collation.
  - Data provenance in file header points to CNS 11643 open data/project.
  - Consumed by locale definitions that `copy "cns11643_stroke"`; verified usage in `locales/cmn_TW` (`LC_COLLATE`).

- **Integration role**
  - Feeds `localedef` locale compilation and determines sort/compare behavior for `cmn_TW` collation.
  - Acts as a large override layer on top of ISO 14651 ordering to enforce stroke-based Han ordering.

- **Risks**
  - Extremely large hand-maintained list: high risk of accidental omission, duplication, or misordering during edits.
  - Syntax is fragile; one malformed line can break locale compilation.
  - Chunk boundaries show truncation (`ORE;...` at start, incomplete trailing line at end), so partial-chunk review cannot validate local continuity alone.
  - Since non-primary levels are `IGNORE`, subtle tie behavior depends on primary ordering defined here; mistakes can silently change user-visible sort order.

- **Study notes**
  - Treat this as generated/source-driven data, not a good target for manual edits.
  - For auditing, focus on: line validity, ordering continuity across chunk boundaries, and whether new Unicode/CNS additions are present.
  - If behavior changes are suspected, diff by codepoint sequence and test with `cmn_TW` collation output rather than relying on comments alone.
