# Research: sources/base-system/e2fsprogs/tests/f_no/expect

Source group: `group-001756-6705599fd791`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/tests/f_no/expect`

**Purpose**
- Golden expected output for the `f_no` test case: verifies `e2fsck` behavior when the operator repeatedly answers `no` to repair prompts.
- Confirms that corruption is detected across multiple passes but left unfixed, ending with a warning and non-zero exit status (`4`).

**Important symbols / configuration surfaced by output**
- `Pass 1..5` sequence reflects full `e2fsck` check lifecycle (inode/extents, dirs, connectivity, refcounts, group summary).
- Repeated `Fix<y>? no` / `Clear<y>? no` lines are the core behavioral contract.
- Corruption patterns include invalid extents, bad dtime on in-use inodes, bad EA blocks, wrong ref counts, bitmap/free-count mismatches.
- Final invariants: filesystem still has errors, summary line, `Exit status is 4`.

**Dependencies**
- Coupled to `e2fsck` output format and wording after filtering (see script’s `filter.sed` stage).
- Depends on deterministic test image contents (shared with `f_yesall/image.gz` source image used by script).

**Integration role**
- Used as baseline for `cmp -s` exact match in test harness.
- Acts as regression guard for interactive “decline all repairs” path, including exit code semantics.

**Risks**
- Fragile to upstream message text/order changes in `e2fsck` (even if behavior is functionally unchanged).
- Large numeric values and specific inode/block ids make this highly fixture-specific.
- Any filter changes (`filter.sed`) can invalidate match expectations.

**Study notes**
- This is a strict text snapshot test, not semantic parsing.
- Exit status check is embedded in expected text, so both stderr/stdout content and status plumbing are validated together.

---

## FILE: `sources/base-system/e2fsprogs/tests/f_no/script`

**Purpose**
- Executes the `f_no` test: run `e2fsck` interactively with forced repeated `no` answers, normalize output, compare to expected transcript.

**Important symbols / configuration**
- `test_description="e2fsck with repeated no"`: test intent.
- `FSCK_OPT=-f`: force check even if filesystem appears clean.
- `EXP=$test_dir/expect`, `OUT=$test_name.log`: expected vs produced logs.
- Input stream: long `n...` string piped to `e2fsck`.
- `E2FSCK_FORCE_INTERACTIVE=y`: forces interactive prompts in test environment.
- `-N test_filesys`: sets filesystem label/name shown in output.
- `sed -f $cmd_dir/filter.sed`: output normalization step before comparison.
- Status handling:
  - Capture fsck exit status and append `Exit status is $status` to log.
  - Reuse `status` for `cmp` result to decide pass/fail.
  - On fail, write diff to `$test_name.failed`; on pass, touch `$test_name.ok`.

**Dependencies**
- External tools: `gunzip`, `sed`, `cmp`, `diff`, shell utilities.
- Harness-provided vars/binaries: `$FSCK`, `$TMPFILE`, `$test_dir`, `$cmd_dir`, `$DIFF_OPTS`, `$test_name`.
- Shared corrupted image input: `$test_dir/../f_yesall/image.gz`.
- Filter script dependency: `filter.sed` for stable output comparison.

**Integration role**
- Part of e2fsprogs test suite’s non-interactive automation for interactive fsck flows.
- Reuses fixture from `f_yesall`, but validates opposite decision path (`no` vs auto-fix/yes path).
- Produces canonical test artifacts (`.ok` / `.failed`) expected by suite runners.

**Risks**
- Pipe length of `n` answers is finite; if prompt count grows beyond provided characters, behavior may change.
- Exact-text comparison remains brittle despite filtering.
- `status` variable reuse is correct but easy to misread during maintenance.
- Relies on consistent prompt phrasing and pass ordering across fsck versions.

**Study notes**
- Key testing trick: force interactivity while still fully automating input/output.
- Appending exit status into the same output file ensures a single golden file captures both transcript and process result.

