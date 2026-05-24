# Research: sources/base-system/e2fsprogs/tests/f_del_dup_quota/image.bz2

Source group: `group-001644-3b7997389377`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/f_del_dup_quota/expect.1`
- **Purpose**: Golden output for the first `e2fsck` run on a deliberately corrupted ext filesystem image with quota enabled.
- **Important behaviors captured**: Detects multiply-claimed block `8129` in inodes `12` and `13`, chooses deletion path (`Clone... no`, `Delete file... yes`), then fixes directory entry cleanup, block bitmap/free-block counters, and both quota types (`0` and `1`).
- **Integration role**: Verifies that interactive repair flow and quota reconciliation happen in one pass and that exit status remains `0`.
- **Risks**: Highly brittle to output wording, inode/block numbering, timestamps, fsck prompt text, and quota warning formatting across e2fsprogs versions/locales.
- **Study notes**: This file is the core oracle for “delete duplicate-block file + repair quota metadata” behavior, not just generic fsck success.

### `sources/base-system/e2fsprogs/tests/f_del_dup_quota/expect.2`
- **Purpose**: Golden output for a second, read-only/no-modify verification run after repair.
- **Important behaviors captured**: Clean 5-pass check with no warnings/fixes, expected block/file summary, exit status `0`.
- **Integration role**: Confirms first run fully repaired structural and quota inconsistencies (idempotence check).
- **Risks**: Also format-sensitive; small reporting changes can fail test even if filesystem is healthy.
- **Study notes**: Paired with `expect.1` to enforce “fix once, then clean recheck” contract.

### `sources/base-system/e2fsprogs/tests/f_del_dup_quota/image.bz2`
- **Purpose**: Compressed test filesystem image used as deterministic input fixture.
- **Important symbols/configuration**: Decompressed by script into `$TMPFILE` before running fsck.
- **Dependencies**: Requires `bzip2` for decompression.
- **Integration role**: Encodes the specific corruption scenario (multiply-claimed blocks + quota inconsistency) that drives expected outputs.
- **Risks**: Binary fixture is opaque in review; corruption pattern provenance is not self-documenting here.

### `sources/base-system/e2fsprogs/tests/f_del_dup_quota/name`
- **Purpose**: Human-readable test description: “delete file containing multiply claimed blocks with quota”.
- **Integration role**: Metadata used by the harness/reporting (`$test_description` in script output).
- **Risks**: Minimal; mismatch with actual script intent would confuse result reporting.
- **Study notes**: Title aligns with key branch in `expect.1` (delete vs clone choice).

### `sources/base-system/e2fsprogs/tests/f_del_dup_quota/script`
- **Purpose**: End-to-end harness that decompresses fixture, runs `e2fsck` twice, and diffs logs against `expect.1`/`expect.2`.
- **Important symbols/configuration**:
  - `IMAGE=$test_dir/image.bz2`, `bzip2 -d < $IMAGE > $TMPFILE`
  - First run: `FSCK_OPT=-f`, forced interactive via `E2FSCK_FORCE_INTERACTIVE=y`, answers piped by `echo "nyyyyyyy"`.
  - `-N test_filesys` labels fsck output with `test_filesys`.
  - Output normalization: `head -n 1000 | tail -n +2` trims first line and caps log length.
  - Second run: `FSCK_OPT=-fn` (force check, no modify) for post-repair validation.
  - Pass/fail: `cmp -s` on both expected logs; on failure emits unified diffs into `$test_name.failed`.
- **Dependencies**: `bash`, `bzip2`, `cmp`, `diff`, `head`, `tail`, and harness-provided env (`$FSCK`, `$TMPFILE`, `$test_dir`, `$test_name`, `$test_description`).
- **Integration role**: Regression guard for a specific fsck decision path and quota correction completeness.
- **Risks**:
  - Piped answers are positional; any prompt-order change can alter behavior.
  - Text-based golden comparison is sensitive to harmless output drift.
  - `head/tail` filtering can hide unexpected extra context beyond first 1000 lines.
- **Study notes**: The test specifically proves quota updates are fixed during first repair run by requiring a clean second `-n` check.

