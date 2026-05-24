# Research: sources/base-system/e2fsprogs/tests/f_illitable/expect.2

Source group: `group-001722-cecc8429eba1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/f_illitable/expect.1`
- **Purpose**: Golden output for the **first** `e2fsck` pass on a deliberately corrupted filesystem where group 0’s inode table is invalid/out-of-group.
- **Important symbols/configuration**: Encodes interactive repair decisions (`Relocate? yes`, `Clear? yes`, `Allocate? yes`, `Create? yes`, `Fix? yes`) and expects `Exit status is 1` plus “FILE SYSTEM WAS MODIFIED”.
- **Dependencies**: Compared by `tests/run_e2fsck` against `$OUT1` after `filter.sed` normalization; produced from running `$FSCK $FSCK_OPT -N test_filesys`.
- **Integration role**: Verifies repair-path behavior (descriptor corruption handling, inode-table relocation, restart logic, metadata recount fixes) rather than just final cleanliness.
- **Risks**: Brittle to message wording/order changes in `e2fsck`; any prompt text or pass sequencing changes can fail test even if behavior is still correct.
- **Study notes**: Key semantic checkpoints are relocation to block `7`, forced restart, root inode recovery, and block/inode/group count reconciliation.

### `sources/base-system/e2fsprogs/tests/f_illitable/expect.2`
- **Purpose**: Golden output for the **second** `e2fsck` pass, confirming post-repair filesystem consistency.
- **Important symbols/configuration**: Expects clean 5-pass run and `Exit status is 0`; no repair prompts.
- **Dependencies**: Compared by `run_e2fsck` against `$OUT2` from `$FSCK $SECOND_FSCK_OPT -N test_filesys`.
- **Integration role**: Guards idempotence/completeness: first pass may modify, second pass must be clean.
- **Risks**: Any residual warning or non-zero exit after first-pass repair indicates regression in fix completeness.
- **Study notes**: Pair with `expect.1` as a two-phase contract: “repair happened” then “repair converged”.

### `sources/base-system/e2fsprogs/tests/f_illitable/image.gz`
- **Purpose**: Compressed test disk image seed (gzip member `image`, uncompressed size ~102400 bytes) containing the crafted corruption scenario.
- **Important symbols/configuration**: Default input consumed by `run_e2fsck` via `IMAGE=$test_dir/image.gz`, then `gunzip` into temp file unless `SKIP_GUNZIP=true`.
- **Dependencies**: Requires gzip tooling in harness path; interpreted by `e2fsck` binary under test.
- **Integration role**: Canonical fixture that makes this regression deterministic and reproducible across runs.
- **Risks**: Opaque binary fixture is hard to diff/review; accidental regeneration with different `mke2fs/e2fsck` versions can silently change scenario characteristics.
- **Study notes**: If expectations drift, regenerate intentionally via the test workflow (`make testend`) and review diffs in both expect files.

### `sources/base-system/e2fsprogs/tests/f_illitable/name`
- **Purpose**: Human-readable test description string: `illegal inode table`.
- **Important symbols/configuration**: Loaded by `tests/test_one.in` into `test_description` when present.
- **Dependencies**: Used only by harness reporting/log labels; not part of fsck semantic comparison.
- **Integration role**: Improves failure output discoverability in large suite runs.
- **Risks**: Minimal technical risk; stale/misleading wording can slow triage.
- **Study notes**: Keep aligned with the corruption focus (inode table placement illegality in group descriptor context).

