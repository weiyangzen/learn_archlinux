### CHUNK Notes: `cns11643_stroke` (partial view)

**Source file:** [sources/base-system/glibc/localedata/locales/cns11643_stroke](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/localedata/locales/cns11643_stroke)

- **Purpose**
  - This is a large `LC_COLLATE` dataset for Han ideograph sorting by component/stroke order (per file header), used to define deterministic collation order for CJK characters, including many Extension-plane code points.

- **What this chunk contains**
  - A dense run of collation entries in the form:
    - `<U...> <U...>;IGNORE;IGNORE;IGNORE # <numeric-sequence>`
  - The numeric comment suffixes are structured stroke/component keys (e.g., long digit strings), and this chunk is clearly deep in the table where many rare/complex ideographs are listed.
  - The chunk starts/ends mid-stream (first line is truncated), so it is not standalone-parseable by itself.

- **Important symbols/configuration (file-level context confirmed)**
  - `LC_COLLATE ... END LC_COLLATE`
  - `copy "iso14651_t1_common"`
  - `reorder-after <BEFORE-LATIN>`
  - Per-entry pattern uses `IGNORE` for later weight levels, with ordering effectively driven by the explicit sequence of entries and primary element.

- **Dependencies and integration role**
  - Base collation behavior is inherited from `iso14651_t1_common`.
  - In this repo, [sources/base-system/glibc/localedata/locales/cmn_TW:61](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/localedata/locales/cmn_TW:61) does `copy "cns11643_stroke"`, so this table is a direct collation provider for that locale.
  - Consumed by glibc locale build tooling (`localedef`) during locale generation.

- **Risks**
  - High-maintenance data file: manual edits are error-prone due to strict syntax and very large scale.
  - Chunk boundaries can obscure syntax issues (as seen by truncated boundary lines); full-file validation is required after edits.
  - Any reordering/regeneration can cause broad user-visible sort-order changes for Traditional Chinese text.

- **Study notes**
  - Treat this as generated/curated data rather than hand-authored logic.
  - When auditing behavior, verify via `cmn_TW` sort tests (sample lexicographic comparisons) instead of spot-reading table rows.
  - For change tracking, compare against upstream CNS11643 data source and glibc locale updates rather than ad hoc local edits.
