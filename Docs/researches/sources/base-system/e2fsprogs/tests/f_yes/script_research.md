# Research: sources/base-system/e2fsprogs/tests/f_yes/script

Source group: `group-001816-968284beaab7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/e2fsprogs/tests/f_yes/expect`

**Purpose**
- Golden-output fixture for the `f_yes` test case.
- Captures expected `e2fsck` interactive repair transcript when repeatedly answering prompts with `yes`.

**Important Symbols / Configuration**
- Contains full pass-by-pass fsck output (`Pass 1` through `Pass 5`).
- Verifies specific corruption classes are detected and repaired:
  - Invalid extents
  - Bad `dtime` on in-use inode
  - Corrupted orphan list recovery
  - Incorrect `i_blocks`
  - Invalid extended attribute blocks
  - Refcount mismatches
  - Block bitmap/free count inconsistencies
- Ends with expected summary and `Exit status is 1`.

**Dependencies**
- Consumed by `cmp`/`diff` in the companion test script.
- Depends on output normalization done by `filter.sed` (script side) so text matches deterministically.

**Integration Role**
- Acts as strict regression oracle for fsck prompt flow and repair behavior under repeated yes-input mode.

**Risks**
- Highly brittle to wording/format changes in `e2fsck` output.
- Any upstream message tweak can fail the test even if behavior is functionally correct.
- Numeric values are hard-coded; changes in corruption image/tool behavior may require fixture updates.

**Study Notes**
- Useful for understanding exactly which checks are exercised by this test image.
- Confirms expected non-zero exit (`1`) after modifications, which is important semantic behavior.


### FILE: `sources/base-system/e2fsprogs/tests/f_yes/script`

**Purpose**
- Test driver for “e2fsck with repeated yes”.
- Runs fsck interactively with a long stream of `y` responses, then compares filtered output to `expect`.

**Important Symbols / Configuration**
- `test_description="e2fsck with repeated yes"`
- `FSCK_OPT=-f`: force check.
- `OUT`, `EXP`: output and expected paths.
- Input image setup: `gunzip .../f_yesall/image.gz > $TMPFILE`.
- Core execution:
  - `echo "yyyy..." | E2FSCK_FORCE_INTERACTIVE=y $FSCK $FSCK_OPT -N test_filesys $TMPFILE`
- Appends `Exit status is $status` to output before filtering/comparison.
- Uses `sed -f $cmd_dir/filter.sed` to normalize output.
- `cmp -s` decides pass/fail; on fail writes diff to `$test_name.failed`.

**Dependencies**
- External tools: `gunzip`, `sed`, `cmp`, `diff`, shell utilities.
- Harness-provided vars/tools: `$test_name`, `$test_dir`, `$cmd_dir`, `$FSCK`, `$TMPFILE`, `$DIFF_OPTS`.
- Shared corruption image from sibling test (`../f_yesall/image.gz`).

**Integration Role**
- Part of e2fsprogs test harness validating interactive fsck behavior in forced-interactive mode with repeated confirmation input.
- Produces `.ok` / `.failed` artifacts for harness consumption.

**Risks**
- Fixed-length `y...` stream could underflow if prompt count increases substantially.
- Relies on exact text matching after `filter.sed`; fragile across message format changes.
- Implicit coupling to another test’s image (`f_yesall`) can break if that fixture changes.

**Study Notes**
- `E2FSCK_FORCE_INTERACTIVE=y` is key: forces prompt behavior even in scripted runs.
- Exit code handling is explicit and part of the expected transcript, not just process control.

