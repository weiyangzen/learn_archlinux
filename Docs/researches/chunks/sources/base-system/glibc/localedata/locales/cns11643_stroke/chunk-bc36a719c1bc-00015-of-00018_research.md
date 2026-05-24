### `sources/base-system/glibc/localedata/locales/cns11643_stroke` (chunk `00015/00018`)

- **Purpose (in this chunk):** Dense `LC_COLLATE` mapping data for CJK ideographs, assigning stroke-based collation keys to many Unicode code points (including BMP, Extension blocks, and compatibility forms).
- **Observed record shape:** Lines mostly follow  
  ``<Uxxxx> <Uxxxx>;IGNORE;IGNORE;IGNORE # <numeric-stroke-key>``  
  where the trailing numeric sequence appears to encode primary stroke/radical ordering.
- **Important symbols/configuration:**
  - `IGNORE;IGNORE;IGNORE` is consistent in this slice, implying secondary/tertiary/quaternary differences are suppressed here.
  - Repeated/parallel mappings exist for related forms (e.g., compatibility ideographs like `U2F9xx` alongside base forms).
  - Numeric keys vary in length and prefix, indicating broad ordering buckets.
- **Dependencies:** Consumed by glibc locale tooling (`localedef`) and runtime collation APIs (`strcoll`, `wcscoll`, sort behavior under matching locale). Also implicitly tied to Unicode code point inventory and locale source conventions.
- **Integration role:** Provides the bulk collation table entries used by the CNS11643 stroke-order locale definition; this directly affects system/userland sorting for Traditional Chinese text under that locale.
- **Risks / quality concerns:**
  - Chunk starts/ends mid-stream (first line appears truncated), so local validation must be done on full file.
  - High-volume manual table: typo risk in code points or stroke keys.
  - Duplicate or near-duplicate stroke keys can create unintuitive ties unless resolved elsewhere in file.
  - Unicode evolution risk: newly added ideographs may be missing or inconsistently weighted.
- **Study notes:**
  - Verify where this slice sits relative to `LC_COLLATE` headers, `order_start/order_end`, and any tie-break rules.
  - Cross-check representative pairs (base vs compatibility forms) to confirm intended equivalence behavior.
  - Run `localedef`/collation regression tests on full file after edits; chunk-only inspection is insufficient for semantic correctness.
