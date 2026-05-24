# Research: sources/base-system/e2fsprogs/tests/t_dangerous/expect

Source group: `group-001932-14b392c992d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/tests/t_dangerous/expect`

**Purpose**
- Golden output for the `t_dangerous` test, validating `tune2fs` safety prompts and exit behavior for potentially destructive operations.

**Important symbols / configuration reflected**
- Operations under test: `tune2fs -O metadata_csum`, `tune2fs -I 512`, `tune2fs -U <uuid|random>`.
- Prompt gating text: `Proceed anyway (or wait 5 seconds to proceed) ? (y,N)`.
- Fresh-check requirements:
  - `Please run e2fsck -f on the filesystem.`
  - `Please run e2fsck -fD on the filesystem.`
- Expected metadata diff shows:
  - UUID change to fixed `f0f0...`
  - feature addition `metadata_csum`
  - inode size change `256 -> 512`.

**Dependencies**
- Output format of `mke2fs`, `e2fsck`, `tune2fs`, `dumpe2fs`, and filtering behavior used by the script.
- Stable phrasing of diagnostic/prompt strings and exit-status lines.

**Integration role**
- Acts as the assertion target for `cmp` in the test harness; any divergence fails the test and emits a `.failed` diff.

**Risks**
- Fragile against upstream wording/progress-output changes.
- Exit-status expectations are strict; semantic changes in `tune2fs` prompt policy can break test even if behavior is acceptable.
- Locale or formatting variation would cause false failures.

**Study notes**
- The file encodes a policy matrix:
  - unsafe op without fresh fsck => blocked/fails;
  - prompt declined (`n`) => fails;
  - prompt accepted (`y`) with proper preconditions => succeeds.
- Includes a second scenario with `metadata_csum` already enabled to verify UUID-change prompt behavior.

---

## FILE: `sources/base-system/e2fsprogs/tests/t_dangerous/name`

**Purpose**
- Human-readable test description: `dangerous tune2fs operation prompts`.

**Important symbols / configuration**
- Single-line descriptor consumed by harness reporting (`$test_description` style usage in script output).

**Dependencies**
- Test framework convention for `name` files.

**Integration role**
- Labels pass/fail status lines for this specific test case.

**Risks**
- Minimal; only affects reporting clarity, not test logic.

**Study notes**
- Confirms test intent is prompt/safety behavior, not general feature correctness.

---

## FILE: `sources/base-system/e2fsprogs/tests/t_dangerous/script`

**Purpose**
- End-to-end shell test that creates controlled ext4 images and verifies `tune2fs` dangerous-operation prompt/guard behavior against expected output.

**Important symbols / configuration**
- `FSCK_OPT=-fn`: non-destructive fsck check mode for validation phases.
- Generated config `CONF` defines two fs types:
  - `ext4h` (no `metadata_csum`)
  - `ext4m` (with `metadata_csum`)
  - both set 1K block size, inode size 256, and hugefile settings to shape filesystem layout.
- `TUNE2FS_FORCE_PROMPT=1`: forces interactive confirmation path for deterministic prompt testing.
- `debugfs` mutations (`mtime`, `lastcheck`, `features dir_index`) intentionally dirty/check-trigger the FS.
- Output normalization:
  - `sed -f filter.sed`
  - strip `test_filesys:` prefixes
  - compare final log with `expect`.

**Dependencies**
- External tools/vars from e2fsprogs test harness: `$MKE2FS`, `$TUNE2FS`, `$FSCK`, `$DEBUGFS`, `$DUMPE2FS`, `$EGREP`, `$cmd_dir/filter.sed`, `$TMPFILE`, `$test_name`, `$test_dir`.
- Shell utilities: `diff`, `cmp`, `sed`, `grep`, `tail`, `cp`, `rm`.

**Integration role**
- Produces canonical behavioral regression signal for dangerous `tune2fs` operations.
- Verifies both negative paths (blocked/declined) and positive paths (accepted + required fsck sequence).

**Risks**
- Heavily output-driven; minor message/progress formatting changes can break test.
- Uses `/tmp/script.img` copy that appears unused later; potential leftover/debug artifact.
- Interactive prompt emulation via piped `y/n` can be timing/behavior sensitive if CLI prompt logic changes.

**Study notes**
- Test flow is staged:
  1. Build non-checksummed FS, prove fresh-fsck guard.
  2. Force prompt and reject (`n`) for `-O` and `-I`.
  3. Accept (`y`) for `-O`, `-I`, and fixed UUID, then verify metadata diff + fsck clean.
  4. Recreate with checksums enabled and confirm UUID randomization still prompts and respects rejection.
- Final `cmp` against `expect` makes this a strict transcript test, not just status-code checking.

