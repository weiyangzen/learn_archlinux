# Research: sources/base-system/e2fsprogs/tests/f_quota_invalid_inum/expect.2

Source group: `group-001775-133444f864d8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/e2fsprogs/tests/f_quota_invalid_inum/expect.1](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/f_quota_invalid_inum/expect.1)
- **Purpose**: Golden output for the first `e2fsck` pass on a deliberately corrupted FS image; verifies detection and repair of invalid quota inode references.
- **Important symbols/configuration**: Contains three prompts/fixes for user/group/project quota inode `808464432`, then full Pass 1-5 output, `FILE SYSTEM WAS MODIFIED`, and `Exit status is 1`.
- **Dependencies**: Compared by `run_e2fsck` (`cmp`/`diff`) against generated `OUT1`; output is filtered through `tests/filter.sed` before comparison.
- **Integration role**: Used automatically via `test_one -> defaults/f_script -> run_e2fsck` (no local `script` in this test dir), with default `FSCK_OPT=-yf` so fixes are auto-accepted.
- **Risks**: Brittle against output wording/order/status changes in `e2fsck`; hardcoded inode number means metadata/reporting changes can fail test even if behavior is acceptable.
- **Study notes**: This file encodes the regression’s key contract: first run must detect+repair invalid quota inode pointers and return nonzero (`1`) due to modification.

### [sources/base-system/e2fsprogs/tests/f_quota_invalid_inum/expect.2](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/f_quota_invalid_inum/expect.2)
- **Purpose**: Golden output for second `e2fsck` pass after repairs; validates post-fix cleanliness/idempotence.
- **Important symbols/configuration**: Pass 1-5 output only, no quota warnings, no “modified” banner, and `Exit status is 0`.
- **Dependencies**: Compared to `OUT2` in `run_e2fsck`; second pass uses `SECOND_FSCK_OPT=-yf` by default.
- **Integration role**: Confirms first-pass fixes were complete and persistent on the same temp image.
- **Risks**: Sensitive to textual output churn and exit-code policy changes across e2fsprogs versions.
- **Study notes**: Pairing with `expect.1` gives a two-phase invariant: “repair happened” then “no further repair needed.”

### [sources/base-system/e2fsprogs/tests/f_quota_invalid_inum/image.gz](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/f_quota_invalid_inum/image.gz)
- **Purpose**: Compressed seed filesystem for this regression scenario.
- **Important symbols/configuration**: Gzip payload expands to a ~100 KiB Linux ext filesystem image (`extents`, `64bit`, `large files`, `huge files` reported by `file`).
- **Dependencies**: Decompressed by `gunzip` in `run_e2fsck` into `$TMPFILE`; then checked by `$FSCK` (from `test_config`).
- **Integration role**: Provides deterministic on-disk corruption state that triggers invalid quota inode checks.
- **Risks**: Binary fixture is opaque in review; if regenerated with different tooling/feature flags, expected inode values/messages may drift.
- **Study notes**: Exact corruption layout is not visible from this artifact alone; behavior must be inferred from `expect.1/.2` unless deeper forensic inspection is done.

### [sources/base-system/e2fsprogs/tests/f_quota_invalid_inum/name](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/f_quota_invalid_inum/name)
- **Purpose**: Human-readable test description (`invalid quota inode numbers`).
- **Important symbols/configuration**: Single-line label consumed by `test_one` as `test_description`.
- **Dependencies**: Printed in pass/fail summary output; does not affect fsck logic.
- **Integration role**: Improves test suite diagnostics and reporting clarity.
- **Risks**: Low technical risk; stale wording can mislead triage if behavior evolves.
- **Study notes**: Keep aligned with actual regression target (all three quota classes are covered, not only one).

