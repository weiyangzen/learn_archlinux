# Research: sources/base-system/sudo/lib/eventlog/regress/parse_json/check_parse_json.c

Source group: `group-008254-30d6541b8a6e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/sudo/lib/eventlog/regress/parse_json/check_parse_json.c`
- **Purpose**: Regression test driver for eventlog JSON parsing/formatting. It parses `.in` JSON, re-emits canonical pretty JSON, and compares against expected output (`.out.ok` if present, otherwise the input file).
- **Important symbols/config**:
  - `json_print_object(...)`: recursive tree-to-JSON serializer over `struct eventlog_json_object` / `struct json_item`.
  - `json_format(...)`: enforces that parsed root’s first entry is a `JSON_OBJECT`, then serializes children.
  - `compare(...)`: line-wise comparison with normalization (ignores outer braces and output newlines).
  - `main(...)`: CLI flags `-c` (print canonical output), `-v` (ignored), runs tests and reports success rate.
  - `SUDO_ERROR_WRAP 0`: disables wrapped error behavior in this test binary.
- **Dependencies**:
  - Internal sudo/eventlog APIs: `eventlog_json_read`, `eventlog_json_free`, `sudo_json_*`, `sudo_warn*`, `initprogname/getprogname`.
  - Queue traversal via `TAILQ_FOREACH`.
- **Integration role**: Validates parser correctness and canonical formatting stability in `lib/eventlog` regression suite; especially useful for whitespace/escape normalization checks.
- **Risks / edge cases**:
  - `compare()` returns early on mismatch without freeing `line` (small leak in failing paths).
  - `json_format()` assumes `TAILQ_FIRST(&object->items)` is non-null before dereference.
  - Comparison is prefix-style per line (`strncmp(line, cp, len)`), so some trailing-content mismatches may be less explicit.
- **Study notes**: This tool effectively tests parse+reformat idempotence, not full semantic equivalence tooling. Its behavior around `.out.ok` enables “input style differs, canonical output fixed” test patterns.

### `sources/base-system/sudo/lib/eventlog/regress/parse_json/test1.in`
- **Purpose**: Baseline real-world eventlog JSON fixture already in pretty/canonical style.
- **Important content**: Nested object (`timestamp`), scalar fields, arrays (`runargv`, `runenv`), and a tricky escaped string entry (`A__z=\"*SHLVL`).
- **Dependencies/integration**: Consumed directly by `check_parse_json`; since no paired `.out.ok` is shown, expected output defaults to this file.
- **Risks**: If canonical emitter changes field ordering/escaping policy, this test can fail even if parser remains semantically valid.
- **Study notes**: Good reference for expected canonical formatting shape used by this test harness.

### `sources/base-system/sudo/lib/eventlog/regress/parse_json/test2.in`
- **Purpose**: Same semantic payload as `test1.in` but compact/inline JSON formatting.
- **Important content**: Mixed inline object/array formatting to stress whitespace-insensitive parsing.
- **Integration role**: Paired with `test2.out.ok` to verify canonical pretty-print normalization.
- **Risks**: Primarily formatting-focused; limited additional semantic coverage beyond `test1`.
- **Study notes**: Confirms parser ignores source layout and serializer emits stable canonical indentation/newlines.

### `sources/base-system/sudo/lib/eventlog/regress/parse_json/test2.out.ok`
- **Purpose**: Expected canonical output for `test2.in`.
- **Important content**: Pretty-printed normalized form matching `test1` layout.
- **Integration role**: Enables explicit expected-output comparison instead of fallback to `.in`.
- **Risks**: Any intentional canonical format changes require synchronized fixture updates.
- **Study notes**: Use this as the normalization gold file when adjusting JSON output formatting logic.

### `sources/base-system/sudo/lib/eventlog/regress/parse_json/test3.in`
- **Purpose**: Type/escape edge-case fixture.
- **Important content**:
  - Booleans with misleading keys (`"true": false`, `"false": true`).
  - Number, `null`, nested object, nested arrays.
  - Unicode escape in string: `"non\u0073ense"`.
- **Integration role**: Exercises parser handling across JSON scalar/container types and escape decoding.
- **Risks**: No extreme numeric boundaries or invalid UTF escape cases; coverage is broad but not exhaustive.
- **Study notes**: Strong signal test for semantic decode correctness, not just formatting.

### `sources/base-system/sudo/lib/eventlog/regress/parse_json/test3.out.ok`
- **Purpose**: Canonical expected output for `test3.in`.
- **Important content**: Verifies `\u0073` is emitted as decoded `"s"` (`"nonsense"`), while preserving structure/types.
- **Integration role**: Confirms parse-time unescaping + canonical re-emission behavior.
- **Risks**: Locks in a specific escaping policy (decoded character output rather than retaining original escape form).
- **Study notes**: Key fixture for detecting regressions in string escape normalization logic.

