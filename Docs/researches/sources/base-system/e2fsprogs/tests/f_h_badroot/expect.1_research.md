# Research: sources/base-system/e2fsprogs/tests/f_h_badroot/expect.1

Source group: `group-001707-dc97b820eec4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/f_h_badroot/expect.1`
- **Purpose**: Golden output for the **first** `e2fsck` pass on a corrupted HTREE test image, where fixes are applied.
- **Important symbols/config**:
  - Multiple HTREE corruption classes are exercised: invalid root node, unsupported hash version, excessive tree depth, incompatible root flag, unordered hash table, invalid `limit`, invalid `count`, bad min/max hash.
  - Interactive repair action is expected each time: `Clear HTree index? yes`.
  - Final state must show `FILE SYSTEM WAS MODIFIED` and `Exit status is 1`.
- **Dependencies**: `e2fsck` output format/prompts and test harness comparison logic.
- **Integration role**: Verifies detection + remediation behavior and that first-run exit semantics indicate modification.
- **Risks**: Very brittle to output wording/order changes across `e2fsprogs` versions, build options, or locale.
- **Study notes**: This file effectively documents expected recovery coverage for many HTREE root/index corruption modes in one test.

### `sources/base-system/e2fsprogs/tests/f_h_badroot/expect.2`
- **Purpose**: Golden output for the **second** `e2fsck` pass after repairs, expecting a clean filesystem.
- **Important symbols/config**:
  - Only normal pass banners appear (Pass 1–5), no HTREE errors/prompts.
  - Expected terminal condition: `Exit status is 0`.
- **Dependencies**: Correct first-pass repair effects and stable pass/output formatting.
- **Integration role**: Confirms idempotence/cleanliness after repair from `expect.1`.
- **Risks**: Same output brittleness; mismatch can occur if diagnostics become more/less verbose.
- **Study notes**: Paired with `expect.1`, this forms a two-phase regression: “repair happened” then “now clean”.

### `sources/base-system/e2fsprogs/tests/f_h_badroot/image.gz`
- **Purpose**: Compressed filesystem fixture containing crafted HTREE directory corruption cases.
- **Important symbols/config**: Binary `.gz` artifact; contents are not human-readable in provided chunk.
- **Dependencies**: `gzip` decompression in test flow, and `e2fsck` consuming the resulting filesystem image.
- **Integration role**: Primary input that triggers all expected HTREE failure paths asserted by `expect.1`.
- **Risks**: Opaque binary fixture is hard to review/maintain; corruption coverage can drift if regenerated without strict provenance.
- **Study notes**: If deeper analysis is needed, decompress and inspect with ext filesystem tools (`debugfs`, `dumpe2fs`, custom generator history).

### `sources/base-system/e2fsprogs/tests/f_h_badroot/name`
- **Purpose**: Human-readable test label: `bad htree root nodes`.
- **Important symbols/config**: Single-line descriptor used by harness/reporting.
- **Dependencies**: Test runner convention that reads `name`.
- **Integration role**: Improves discoverability/readability in test listings and logs.
- **Risks**: Minimal; only naming clarity.
- **Study notes**: Name matches scope of assertions in `expect.1`.

### `sources/base-system/e2fsprogs/tests/f_h_badroot/script`
- **Purpose**: Test entry script controlling whether this case runs.
- **Important symbols/config**:
  - Gate: `if test "$HTREE"x = yx ; then ... else skipped`.
  - Runs shared helper via `. $cmd_dir/run_e2fsck` when enabled.
  - On disable, emits standardized skip line using `$test_name` and `$test_description`.
- **Dependencies**: Environment variable `HTREE`, harness vars (`cmd_dir`, `test_name`, `test_description`), and helper script `run_e2fsck`.
- **Integration role**: Conditional execution to avoid running HTREE-specific test on unsupported builds/configs.
- **Risks**: Silent coverage loss if `HTREE` is unset/mis-set; skip may hide regressions in CI.
- **Study notes**: The `"$var"x = yx` idiom is a legacy shell-safe empty-string comparison pattern.

