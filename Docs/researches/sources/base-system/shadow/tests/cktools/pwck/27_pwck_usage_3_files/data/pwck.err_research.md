# Research: sources/base-system/shadow/tests/cktools/pwck/27_pwck_usage_3_files/data/pwck.err

Source group: `group-005012-ac80ed0fb392`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/cktools/pwck/27_pwck_usage_3_files/data/pwck.err`

**Purpose**
- Golden stderr fixture capturing `pwck` usage/help text for a specific test case (`27_pwck_usage_3_files`).
- Used to verify CLI behavior when usage output is expected (likely invalid invocation or help path).

**Important symbols / configuration surfaced**
- Command signature: `pwck [options] [passwd [shadow]]`
- Documented options in this fixture:
  - `-h, --help`
  - `-q, --quiet`
  - `-r, --read-only`
  - `-R, --root CHROOT_DIR`
  - `-s, --sort`
- Positional args indicate optional alternate passwd/shadow file paths.

**Dependencies**
- Tied to `pwck` binary behavior from the Shadow suite.
- Test harness likely performs exact or near-exact text comparison against this file.
- Implicit dependency on output language/locale and formatting conventions.

**Integration role**
- Acts as expected-output data in the `shadow/tests/cktools/pwck/...` test flow.
- Guards command-line interface stability (flags, ordering, wrapped lines, wording).

**Risks / fragility**
- High brittleness to upstream help-text edits (wording, spacing, line wraps, option order).
- Locale differences can break assertions if tests are not forced to `C`/English locale.
- Terminal width or formatting behavior changes may alter wrapped description lines.

**Study notes**
- If this test fails, diff first for whitespace/wrapping vs semantic flag changes.
- Verify whether test compares exact bytes or normalized text.
- Cross-check related fixtures in neighboring `pwck` test cases for option-set evolution.

