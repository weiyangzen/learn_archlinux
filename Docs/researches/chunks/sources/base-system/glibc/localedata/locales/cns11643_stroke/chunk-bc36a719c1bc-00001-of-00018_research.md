### CHUNK Notes: `chunk-bc36a719c1bc-00001-of-00018` ([cns11643_stroke](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/localedata/locales/cns11643_stroke))

**Purpose**
- Defines `LC_COLLATE` ordering for Han characters using CNS11643-derived component/stroke ordering.
- Provides a deterministic collation sequence for large CJK ranges (BMP + supplementary code points), not a small hand-tuned list.

**Important symbols/configuration**
- `LC_COLLATE` block starts the collation definition.
- `copy "iso14651_t1_common"` imports base ISO/IEC 14651 collation behavior.
- `reorder-after <BEFORE-LATIN>` places this tailored Han ordering after the `BEFORE-LATIN` anchor.
- Entry pattern is consistent:  
  `<UXXXX> <UXXXX>;IGNORE;IGNORE;IGNORE # <stroke-code>`
  - First weight uses the code point itself.
  - Secondary/tertiary/quaternary weights are ignored.
  - Trailing numeric comment appears to be the source stroke/component key used to group/sort entries.

**Dependencies**
- Depends on glibc locale source syntax and `localedef` compilation behavior.
- Depends on the referenced template `iso14651_t1_common`.
- Data provenance declared in header: CNS11643 open data + `chinese-opendesktop/cns11643-data` project.

**Integration role**
- Acts as a core collation data table that locale builds can reuse to get stroke-based Han sorting.
- Likely influences sort/search/comparison behavior for locales configured to use this collation definition.

**Risks / maintenance concerns**
- Extremely large static mapping: easy to introduce subtle ordering regressions with tiny edits.
- Chunk ends mid-table (partial view), so correctness must be assessed across full file.
- If upstream Unicode/CNS mappings evolve, stale ordering or missing code points becomes a long-term risk.
- Minimal per-entry metadata (only numeric comment) makes manual auditing difficult.

**Study notes**
- Treat this as generated/curated data, not algorithmic code; review strategy should be diff- and invariant-based.
- Useful validation checks for later chunks/full file:
  - duplicate code-point entries,
  - unexpected ordering inversions inside same stroke-key groups,
  - continuity/completeness for expected CNS/Unicode ranges,
  - stability against upstream source dataset revisions.
