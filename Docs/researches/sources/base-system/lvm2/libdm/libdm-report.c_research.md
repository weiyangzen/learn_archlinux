# Research: sources/base-system/lvm2/libdm/libdm-report.c

Source group: `group-003841-0b446adccbec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/lvm2/libdm/libdm-report.c`

- **Purpose:** Core userspace reporting engine for libdm/lvm2. It builds tabular report definitions, parses field/sort/selection expressions, evaluates row selection, sorts rows, and renders output in plain, basic grouped, JSON, and JSON-STD forms.
- **Key data structures:** `dm_report`, `row`, `dm_report_field`, `field_properties`, `selection`/`selection_node`/`field_selection`, and `dm_report_group`/`report_group_item`. The file is built around pool-backed lifetime management (`dm_pool`) and list-based containers (`dm_list`).
- **Important symbols/configuration:**
  - Internal report flags: `RH_SORT_REQUIRED`, `RH_FIELD_CALC_NEEDED`, `RH_HEADINGS_PRINTED`, `RH_ALREADY_REPORTED`.
  - Field flags: hidden/sort/compact flags plus comparison capability bits (`FLD_CMP_*`).
  - Implicit special fields/types: `selected`, `help`, `?`, and `SPECIAL_REPORT_TYPE`.
  - Selection grammar operators via `_op_cmp` and `_op_log`; supports logical grouping, regex, numeric/time comparisons, and list semantics (`[]` strict vs `{}` subset).
  - Output behavior flags from caller (aligned, buffered, headings, columns-as-rows, multiple-times) heavily alter execution path.
- **Major functional areas:**
  - Field materialization helpers: `dm_report_field_*` convert typed values into `report_string` + `sort_value`.
  - Field/sort parsing: `_parse_fields`, `_parse_keys`, canonicalization (`_canonicalize_field_ids`), implicit/all-field expansion.
  - Selection parser/evaluator: recursive descent (`_parse_or_ex`, `_parse_and_ex`, `_parse_ex`, `_parse_selection`) + runtime checks (`_check_selection`).
  - Reserved values framework: strict/fuzzy/dynamic reserved tokens with handler callbacks.
  - Rendering: headings, width recalculation, row sorting (`_row_compare`), plain/JSON serializers, string escaping, columns-as-rows mode.
  - Grouped output orchestration: single/basic/json/json_std push/pop lifecycle and indentation/closure tracking.
- **Dependencies:**
  - libdm infrastructure: memory pools, linked lists, hash tables, regex engine, logging, bitsets, unit parsing.
  - libc: `ctype`, `langinfo` (locale radix check for JSON_STD), `math`/`float` (double comparisons), `time`.
- **Integration role:** Shared reporting substrate used by higher-level LVM/device-mapper tools. Callers register object/field descriptors + callbacks, feed objects, and get standardized filtered/sorted output without reimplementing formatting/selection logic.
- **Risks and edge cases:**
  - Complexity is high; parser + renderer + grouping in one file increases maintenance risk.
  - Some token parsing temporarily mutates input buffers (e.g., transient `'\0'` insertion), so immutable-string misuse by callers could be dangerous.
  - Float comparison uses absolute `DBL_EPSILON`, which may be fragile across large magnitude values.
  - String-list encoding stores metadata after C-string payload; correct consumers must respect that internal layout.
  - JSON_STD depends on locale radix being `"."`; misconfigured locale causes hard failure.
  - Several TODO/FIXME notes remain (e.g., string-list optimization, missing comparisons for some reserved-type checks).
- **Study notes:**
  - Read in phases: init/field parsing -> selection parsing -> row lifecycle -> output/grouping.
  - Track two value channels per field: display (`report_string`) vs ordering/filter (`sort_value`).
  - For selection behavior, focus on operator flags and list-mode matrix (`AND/OR` x `strict/subset` x `regex/plain`).

