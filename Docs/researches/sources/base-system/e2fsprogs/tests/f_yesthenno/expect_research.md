# Research: sources/base-system/e2fsprogs/tests/f_yesthenno/expect

Source group: `group-001819-67df2f9bbea7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/tests/f_yesthenno/expect`

- **Purpose**: Golden expected output for an interactive `e2fsck` regression test where early prompts are answered “yes” and later prompts are answered “no”.
- **Important content/symbols**:
  - Shows full `e2fsck` pass flow (Pass 1..5).
  - Encodes specific corruption cases: invalid extents, orphan inode list repair, bad extended attribute blocks, wrong ref counts, block/inode summary mismatches.
  - Captures decision effects from mixed answers:
    - Early fixes accepted (`Fix<y>? yes`, `Clear<y>? yes`).
    - Later fixes refused (`... <y>? no`), leaving remaining errors.
  - Asserts final state markers:
    - `***** FILE SYSTEM WAS MODIFIED *****`
    - `WARNING: Filesystem still has errors`
    - `Exit status is 4`
- **Dependencies**: Consumed by `cmp` in the paired test script after output filtering.
- **Integration role**: Behavioral contract for prompt sequencing and exit semantics in interactive mode; detects regressions in both messaging and repair logic.
- **Risks**:
  - Highly brittle to output text changes (wording, punctuation, prompt format, ordering).
  - Numeric values and inode/block details are image-specific; any fixture drift breaks expectation.
  - Exit-code expectation (`4`) may change if error classification logic changes upstream.
- **Study notes**:
  - This file is effectively the oracle for “yes-then-no” prompt progression.
  - Useful for understanding which fixes are considered applied vs deferred under mixed operator responses.

## FILE: `sources/base-system/e2fsprogs/tests/f_yesthenno/script`

- **Purpose**: Executes the `f_yesthenno` test by replaying scripted interactive answers into `e2fsck`, normalizing output, and comparing against the `expect` file.
- **Important symbols/configuration**:
  - `test_description="e2fsck with yes then no"`: human-readable test label.
  - `FSCK_OPT=-f`: forces checking.
  - `EXP=$test_dir/expect`, `OUT=$test_name.log`: expected/result paths.
  - `gunzip < .../f_yesall/image.gz > $TMPFILE`: reuses a compressed filesystem fixture from sibling test data.
  - Answer stream:  
    `echo "yyyyyyyyyynnnnnnn..." | E2FSCK_FORCE_INTERACTIVE=y $FSCK $FSCK_OPT -N test_filesys $TMPFILE`
  - `E2FSCK_FORCE_INTERACTIVE=y`: forces prompt-driven behavior even in non-tty pipeline mode.
  - Appends and verifies exit status, then filters with `sed -f $cmd_dir/filter.sed` before compare.
- **Dependencies**:
  - External tools: `gunzip`, `sed`, `cmp`, `diff`, shell.
  - Harness/env vars: `$test_name`, `$test_dir`, `$TMPFILE`, `$cmd_dir`, `$FSCK`, `$DIFF_OPTS`.
  - Fixture and oracle: `../f_yesall/image.gz` and local `expect`.
- **Integration role**: Part of e2fsprogs test harness; produces `.ok` on pass or `.failed` diff artifact on mismatch.
- **Risks**:
  - Prompt-count coupling: fixed `y/n` string must match exact prompt count/order.
  - Output normalization depends on `filter.sed`; insufficient filtering causes false failures.
  - Shared fixture dependency (`../f_yesall/image.gz`) creates cross-test coupling.
- **Study notes**:
  - Test intentionally validates partial-repair path, not full clean repair.
  - Good reference for writing deterministic interactive fsck tests: force-interactive, scripted stdin, filtered output, strict compare.

