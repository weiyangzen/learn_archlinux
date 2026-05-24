# Research: sources/base-system/e2fsprogs/tests/f_bad_local_jnl/expect.1

Source group: `group-001608-3db7cdeef845`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/e2fsprogs/tests/f_bad_local_jnl/expect.1](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/f_bad_local_jnl/expect.1)
- **Purpose**: Golden output for the first `e2fsck` pass on a corrupted local-journal image.
- **Important symbols/config**:
  - Detects: `Found invalid V2 journal superblock fields (from V1 journal).`
  - Repair action: clears incompatible fields and backs up journal inode block info.
  - Ends with `FILE SYSTEM WAS MODIFIED` and `Exit status is 1` (errors found and corrected).
  - Uses filesystem label `test_filesys` (set by harness `-N test_filesys`).
- **Dependencies**: Driven by `run_e2fsck` defaults (`FSCK_OPT=-yf`), `filter.sed` normalization, and the specific fixture image content.
- **Integration role**: Compared against first-run log (`OUT1`) to verify repair behavior is triggered and reported.
- **Risks**: Highly text-sensitive; minor upstream message wording/order changes can fail the test even if behavior is correct.
- **Study notes**: Matches test-suite contract in `tests/README`: first run should typically return `1`.

### [sources/base-system/e2fsprogs/tests/f_bad_local_jnl/expect.2](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/f_bad_local_jnl/expect.2)
- **Purpose**: Golden output for the second `e2fsck` pass after repairs.
- **Important symbols/config**:
  - Only standard pass 1-5 checks remain.
  - No modification banner.
  - Ends with `Exit status is 0` (clean filesystem).
- **Dependencies**: Same harness path as pass 1, but uses `SECOND_FSCK_OPT` (default `-yf`) and the already-repaired temp image.
- **Integration role**: Confirms first-pass fixes were sufficient and persistent.
- **Risks**: Same brittleness to output format/version drift; also sensitive to any non-idempotent repair behavior.
- **Study notes**: Encodes the key regression invariant: corrupt-once, clean-on-second-pass.

### [sources/base-system/e2fsprogs/tests/f_bad_local_jnl/image.gz](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/f_bad_local_jnl/image.gz)
- **Purpose**: Compressed ext filesystem fixture containing the targeted journal corruption scenario.
- **Important symbols/config**:
  - Binary gzip payload; no in-file textual symbols.
  - Selected by default via `IMAGE=$test_dir/image.gz` in `run_e2fsck`.
- **Dependencies**: Requires `gunzip` during test setup (unless `SKIP_GUNZIP=true`); consumed by `e2fsck`.
- **Integration role**: Primary test input that drives both expected outputs.
- **Risks**: Fixture regeneration/compression changes can alter expected logs; binary corruption makes test fail before semantic checks.
- **Study notes**: Keep fixture and expect files in sync; treat as canonical repro artifact for this bug class.

### [sources/base-system/e2fsprogs/tests/f_bad_local_jnl/name](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/f_bad_local_jnl/name)
- **Purpose**: Human-readable test description: “test for corrupt local journal (bad V1->V2 journal upgrade)”.
- **Important symbols/config**: Single-line metadata consumed by harness.
- **Dependencies**: Read by `test_one.in`; included in pass/fail reporting output.
- **Integration role**: Improves test report clarity; no runtime effect on fsck behavior.
- **Risks**: Description can become stale if fixture semantics evolve.
- **Study notes**: Good shorthand for the scenario focus: V1-to-V2 local journal superblock upgrade edge case.

