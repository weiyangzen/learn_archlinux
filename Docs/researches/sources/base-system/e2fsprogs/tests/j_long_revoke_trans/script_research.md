# Research: sources/base-system/e2fsprogs/tests/j_long_revoke_trans/script

Source group: `group-001845-cb027174d9cf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/e2fsprogs/tests/j_long_revoke_trans/expect`

**Purpose**
- Golden output for a journal regression test: validates that a long revoke transaction is recorded and replayed correctly, and that `fsck` exits cleanly before and after journal recovery.

**Important symbols / configuration reflected in output**
- Filesystem shape: `262144` 1k blocks, `16384` inodes, journal size `8192` blocks.
- Journal inspection (`debugfs logdump -c`) expects:
  - Many transaction `1` descriptor blocks (`type 1`) across a large span.
  - Transaction `1` commit (`type 2`) at block `4133`.
  - Transaction `2` revoke table blocks (`type 5`) from `4134` to `4150`.
  - Transaction `2` commit at `4151`.
  - End-of-journal marker at `4152` (“No magic number…”).
- `fsck` pass sequence and `Exit status is 0` are part of expected correctness.

**Dependencies**
- Output format stability of `mke2fs`, `e2fsck/fsck`, and `debugfs logdump`.

**Integration role**
- Used by `cmp` in the test script as the pass/fail oracle after filtering transient paths.

**Risks**
- Fragile to formatting/text changes in tool output (progress lines, wording, block reporting).
- Journal layout assumptions are tight; upstream behavioral changes can fail test even if behavior is still acceptable.

**Study notes**
- This test is specifically about ordering/boundary behavior between a large descriptor transaction and a following revoke-heavy transaction.

---

### FILE: `sources/base-system/e2fsprogs/tests/j_long_revoke_trans/name`

**Purpose**
- Human-readable test description: `revoked transaction nuking free space`.

**Important symbols / configuration**
- Single-line label consumed by harness/UI output.

**Dependencies**
- Test harness conventions that read `name` files.

**Integration role**
- Provides descriptive context in pass/fail lines (`$test_description`).

**Risks**
- Minimal; only risk is ambiguity if wording doesn’t match actual coverage.

**Study notes**
- Signals regression intent: prevent free-space corruption from revoke transaction handling.

---

### FILE: `sources/base-system/e2fsprogs/tests/j_long_revoke_trans/script`

**Purpose**
- End-to-end test driver that:
  1. Creates an ext4 image with journal.
  2. Runs `fsck` baseline.
  3. Uses `debugfs` journal commands to write then revoke a large block range.
  4. Dumps journal (`logdump -c`) and re-runs `fsck`.
  5. Normalizes output and compares against `expect`.

**Important symbols / configuration**
- Tool/env vars: `DEBUGFS_EXE`, `MKE2FS`, `FSCK`, `DEBUGFS`, `TMPFILE`, `test_name`, `test_description`, `cmd_dir`.
- FS creation flags: `-b 1024 -O has_journal -T ext4`.
- Journal mutation commands:
  - `jo` (open transaction), `jw -b 259-4356 /dev/zero` (write),
  - `jc` (close/commit),
  - `jo`, `jw -r 259-4356` (revoke range), `jc`.
- Optional artifact capture: `JOURNAL_DUMP_DIR`.
- Output normalization: `sed -f .../filter.sed -e "s;$TMPFILE;test.img;"`.

**Dependencies**
- External binaries: `mke2fs`, `fsck/e2fsck`, `debugfs`, `sed`, `cmp`, `diff`, `gunzip`, `cp`.
- Test harness variables and shared filter script.

**Integration role**
- Core executable for this test case in e2fsprogs test suite; paired with `name` and `expect` for reporting and validation.

**Risks**
- Potential typo/bug: `gunzip < ... > $EXP1` while `EXP=$test_name.tmp`; if `$EXP1` is unset, compressed expect handling may break.
- Output-based assertions are brittle across tool output changes.
- Hardcoded block range (`259-4356`) assumes current journal/block geometry.

**Study notes**
- Useful example of low-level `debugfs` journal transaction crafting to force specific recovery/revoke patterns.
- `FSCK_OPT=-fy` is set but not directly used later (script calls `-fy` inline), suggesting legacy/shared-pattern residue.

