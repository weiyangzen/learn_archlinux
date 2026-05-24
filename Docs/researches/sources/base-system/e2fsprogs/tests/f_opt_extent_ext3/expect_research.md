# Research: sources/base-system/e2fsprogs/tests/f_opt_extent_ext3/expect

Source group: `group-001762-d682117d210d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/e2fsprogs/tests/f_opt_extent_ext3/expect`

**Purpose**
- Golden output for the test case that validates converting a non-extent ext3-like filesystem to using extents via fsck (`-E bmap2extent`).

**Important Symbols / Signals**
- Expected `mke2fs` warning: `Operation not supported for inodes containing extents while creating huge files`.
- Two clean fsck runs with `Exit status is 0` before and after conversion.
- Critical metadata diff:
  - `Filesystem features` line changes from no `extent` to including `extent`.
- Includes pass sequencing (`Pass 1..5`, plus `Pass 3A` during `-D` directory optimization).

**Dependencies**
- Depends on output normalization performed by `filter.sed` and sed stripping of `test_filesys:` prefixes in the script.
- Coupled to exact tool output formatting (`mke2fs`, `e2fsck`, `dumpe2fs`).

**Integration Role**
- Acts as strict regression oracle for the test harness `cmp -s $OUT $EXP`.

**Risks**
- Fragile against benign upstream output wording/order changes.
- Locale/version differences can break matching even if behavior is correct.

**Study Notes**
- The key behavioral assertion is feature-bit transition (`extent` added), not only fsck success.

---

### FILE: `sources/base-system/e2fsprogs/tests/f_opt_extent_ext3/name`

**Purpose**
- Human-readable test label: `convert ext3 to extent tree`.

**Integration Role**
- Used by harness output (`$test_description`) for pass/fail reporting clarity.

**Risks**
- None functionally; mostly metadata for test identification.

**Study Notes**
- Name aligns with the core assertion in `expect` and `script`: block-map to extent conversion.

---

### FILE: `sources/base-system/e2fsprogs/tests/f_opt_extent_ext3/script`

**Purpose**
- End-to-end test driver that:
  1. Builds a filesystem without `extent` feature.
  2. Runs baseline fsck.
  3. Runs fsck conversion `-E bmap2extent` (with `-fyD`).
  4. Diffs filtered `dumpe2fs` metadata before/after.
  5. Verifies exact output against `expect`.

**Important Symbols / Configuration**
- `FSCK_OPT=-fn`: baseline non-destructive check.
- Custom `mke2fs` profile `ext4h` in temp config:
  - `features = has_journal,^extent,...,^metadata_csum` (explicitly disables extent and metadata_csum).
  - `blocksize=1024`, `inode_size=256`.
  - Hugefile generation enabled (`make_hugefiles=true`, `num_hugefiles=100`, etc.).
- Conversion command:
  - `$FSCK -fyD -N test_filesys -E bmap2extent $TMPFILE`.
- Metadata capture:
  - `$DUMPE2FS ... | grep '^Group 0:' -B99 -A20 | sed -f $cmd_dir/filter.sed`.

**Dependencies**
- Harness-provided env vars/binaries: `$MKE2FS`, `$FSCK`, `$DUMPE2FS`, `$TMPFILE`, `$cmd_dir`, `$test_name`, `$test_description`, `$DIFF_OPTS`.
- External filter script: `filter.sed`.

**Integration Role**
- Regression test in e2fsprogs suite for fsck extent-conversion behavior on a crafted ext3-like image with huge files.

**Risks**
- Output-text coupling makes it brittle across tool output changes.
- Relies on specific mke2fs/fsck feature interactions (huge files + no extents) that may vary across versions.
- Cleanup removes temp artifacts; debugging failed runs may need harness adjustments to preserve files.

**Study Notes**
- The test validates both safety (clean fsck status) and state mutation (feature-bit diff).
- `-D` introduces directory optimization pass output (`Pass 3A`), which is part of expected transcript.

