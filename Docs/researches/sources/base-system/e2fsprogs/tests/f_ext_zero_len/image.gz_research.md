# Research: sources/base-system/e2fsprogs/tests/f_ext_zero_len/image.gz

Source group: `group-001686-592510f7b39b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/e2fsprogs/tests/f_ext_zero_len/expect.1`

- **Purpose**: Golden output for the first `e2fsck` run on a crafted filesystem containing an invalid zero-length extent.
- **Important symbols/config**:
  - `Inode 12 has zero length extent`
  - `(invalid logical block 0, physical block 37)`
  - `Clear? yes` (interactive repair decision captured in expected transcript)
  - `FILE SYSTEM WAS MODIFIED` and `Exit status is 1` (changed filesystem => non-zero status)
- **Dependencies**: Depends on `e2fsck` message formatting, pass ordering (Pass 1..5), and test harness output comparison.
- **Integration role**: Verifies detection + repair path for corrupted extent metadata and confirms first-pass repair behavior.
- **Risks**: Highly brittle to wording/format changes across `e2fsprogs` versions, localization differences, or prompt behavior changes.
- **Study notes**: Exit code semantics are important here: status `1` indicates fixed errors, not test failure.

## `sources/base-system/e2fsprogs/tests/f_ext_zero_len/expect.2`

- **Purpose**: Golden output for a second `e2fsck` run after repair, proving filesystem consistency.
- **Important symbols/config**:
  - No corruption diagnostics present.
  - `Exit status is 0` (clean filesystem)
  - Same pass progression and final usage summary retained.
- **Dependencies**: Requires prior mutation from first run (or pre-repaired image state in harness flow).
- **Integration role**: Confirms idempotence/stability after fix: rerun should be clean and non-modifying.
- **Risks**: Same string-fragility as `expect.1`; any changed summary formatting may break test even if behavior is correct.
- **Study notes**: Together with `expect.1`, this forms a two-phase regression test: detect/fix then verify-clean.

## `sources/base-system/e2fsprogs/tests/f_ext_zero_len/image.gz`

- **Purpose**: Compressed binary fixture used as test input image.
- **Important symbols/config**: Opaque gzip payload; no human-readable symbols in provided view.
- **Dependencies**: Consumed by test harness/tools that decompress and run `e2fsck` against it.
- **Integration role**: Encodes the specific on-disk corruption scenario (`zero length extent`) that triggers `expect.1` behavior.
- **Risks**: Binary fixtures are hard to audit/review; accidental regeneration can silently alter test intent.
- **Study notes**: To study deeply, decompress and inspect filesystem metadata layout (outside this provided snippet).

## `sources/base-system/e2fsprogs/tests/f_ext_zero_len/name`

- **Purpose**: Human-readable test descriptor: `extent with zero length`.
- **Important symbols/config**: Single-line case title used by harness/reporting.
- **Dependencies**: Likely consumed by test runner for labeling output.
- **Integration role**: Documents scenario intent and improves test report readability.
- **Risks**: Minimal technical risk; mismatch between label and fixture behavior could mislead maintainers.
- **Study notes**: Useful anchor when mapping regression coverage across extent-corruption test cases.

