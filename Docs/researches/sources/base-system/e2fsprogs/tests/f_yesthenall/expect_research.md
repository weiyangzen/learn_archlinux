# Research: sources/base-system/e2fsprogs/tests/f_yesthenall/expect

Source group: `group-001818-4de0ee27c238`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/f_yesthenall/expect`

**Purpose**
- Golden output for a regression test of `e2fsck` interactive behavior when user answers some prompts with `yes` and later enables `yes-to-all`.
- Validates that corruption across inode extents, orphan list, xattr blocks, refcounts, and group summaries is detected and fixed in expected sequence.

**Important symbols / configuration**
- Prompt/response transcript includes mixed forms:
  - `Fix<y>? yes`, `Clear<y>? yes`
  - `"('a' enables 'yes' to all)"` then `yes to all`
  - Later shortened `Clear? yes` indicating mode transition already applied.
- Expected terminal summary:
  - `FILE SYSTEM WAS MODIFIED`
  - final fs stats line
  - `Exit status is 1` (non-zero expected for modified fsck run).

**Dependencies**
- Coupled to `script` behavior that filters runtime output before compare.
- Coupled to a specific corrupted filesystem image (reused from `f_yesall/image.gz` in script).
- Sensitive to exact wording/order from `e2fsck` output after `filter.sed` normalization.

**Integration role**
- Acts as assertion artifact for `cmp` in the shell test harness.
- Ensures interactive input stream handling (`yes` then `yes-to-all`) yields deterministic repair path and exit code.

**Risks**
- Brittle against upstream message text changes, prompt formatting changes, or pass-order changes in `e2fsck`.
- Large numeric corruption values are useful stressors but could expose architecture/formatting differences if output normalization is incomplete.
- If `filter.sed` changes, this expected file may drift out of sync.

**Study notes**
- Good specimen for understanding how e2fsck reports multi-pass repair progression.
- Shows intentional expectation that “fixed problems” can still return status `1` (modified filesystem).


### `sources/base-system/e2fsprogs/tests/f_yesthenall/script`

**Purpose**
- Test driver for `f_yesthenall`: runs `e2fsck` interactively with scripted answers, filters output, compares against `expect`, and marks pass/fail.

**Important symbols / configuration**
- `test_description="e2fsck with yes then yes-to-all"`.
- `FSCK_OPT=-f`: force check.
- `gunzip < .../f_yesall/image.gz > $TMPFILE`: test image setup.
- Input stream:
  - `echo "yyyy...annnn..." | E2FSCK_FORCE_INTERACTIVE=y $FSCK ...`
  - Early `y` answers followed by `a` (`yes-to-all` trigger), then trailing `n` (should mostly be ignored once all-yes mode active).
- `-N test_filesys`: labels filesystem name in output.
- Captures exit status, appends `Exit status is $status`, then normalizes via `sed -f $cmd_dir/filter.sed`.
- `cmp -s $OUT $EXP` for strict equality; on failure writes diff to `$test_name.failed`.

**Dependencies**
- Harness variables/tools: `$FSCK`, `$TMPFILE`, `$test_name`, `$test_dir`, `$cmd_dir`, `$DIFF_OPTS`.
- External tools: `gunzip`, `sed`, `cmp`, `diff`, shell environment.
- Reuses image from sibling test data (`../f_yesall/image.gz`).

**Integration role**
- Part of e2fsprogs test suite convention (`*.ok` marker, `*.failed` diff file).
- Verifies not just repair logic but interactive response state machine (`single yes` to `yes-all` transition).

**Risks**
- Highly timing/format sensitive if interactive mode semantics or prompt text changes.
- Depends on `E2FSCK_FORCE_INTERACTIVE=y`; if behavior changes, test may silently stop exercising intended path.
- Long hardcoded response string is opaque; maintenance risk if prompt count/order changes.

**Study notes**
- Useful reference for building deterministic tests around interactive CLI tools.
- The explicit status append + output filtering pattern is key to stable golden-file comparisons.

