# Research: sources/base-system/exfatprogs/tests/test_fsck.sh

Source group: `group-002027-e564ff5ec1da`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/exfatprogs/tests/test_fsck.sh](/home/sansha/Github/learn_archlinux/sources/base-system/exfatprogs/tests/test_fsck.sh)

**Purpose**
- End-to-end test harness for `fsck.exfat` behavior on intentionally corrupted images.
- Verifies three stages per testcase: corruption detection, repair attempt, and clean re-check.

**Important symbols / configuration**
- `IMAGE_FILE=exfat.img`: expected working image filename.
- `FSCK_PROG`, `FSCK_PROG_2`: overridable via `FSCK1`/`FSCK2` to compare different fsck binaries.
- `FSCK_OPTS="-y -s"`: auto-repair + silent-ish mode for repair pass.
- `NEED_LOOPDEV`: toggles loop device setup (`losetup`) vs direct file access.
- `TESTCASE_LIST`: auto-discovered from `exfat.img.tar.xz` dirs and `[0-9]*.sh` scripts when no args are passed.

**Dependencies**
- Shell/tools: `bash`, `find`, `dirname`, `sort`, `tar`, `grep`, `losetup`, `rm`.
- External program under test: `fsck.exfat` (or env-overridden binaries).
- Test assets/scripts: per-test `exfat.img.tar.xz` or generator script.

**Integration role**
- Acts as a reusable regression runner for filesystem repair logic in `exfatprogs/tests`.
- Supports A/B verification by running repaired image with a second fsck binary (`FSCK_PROG_2`), useful for cross-version checks.

**Risks / edge cases**
- Exit-code check bug in repair step:
  - `if [ $? -ne 1 ] && [ $? -ne 0 ]; then` reuses `$?` after a test command, not reliably the fsck exit code; non-`0/1` failures can be missed.
- Truthiness of `NEED_LOOPDEV`:
  - `if [ $NEED_LOOPDEV ]; then` treats any non-empty string (including `"0"`) as true.
- Word-splitting risks:
  - Unquoted array expansions and command-substitution list building can break paths with spaces.
- No global `trap` cleanup:
  - abrupt termination can leave loop devices attached.

**Study notes**
- The script’s pass/fail contract is strict: any failed phase calls `cleanup` and exits non-zero.
- Expected fsck semantics here: detection pass prints `ERROR:`/`corrupted`; repair pass allows exit `0` or `1`; final pass must be `0`.
- Good candidate for hardening: store fsck exit code once (`rc=$?`) before condition checks and normalize loopdev boolean parsing.

