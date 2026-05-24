# Research: sources/base-system/e2fsprogs/tests/r_32to64bit_expand_full/expect

Source group: `group-001904-f19a0a742017`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/r_32to64bit_expand_full/expect`

**Purpose**
- Golden output for a regression test that converts an ext4 image from 32-bit to 64-bit (`resize2fs -b`) and then expands it to a larger size.
- Captures both command-level success (`Exit status is 0`) and structural metadata changes (group descriptor/block layout diff).

**Important symbols / configuration visible in output**
- Initial filesystem: `786432` 1k blocks, then resized to `1179648` 1k blocks.
- Conversion marker: `Converting the filesystem to 64-bit.`
- Metadata snapshot format from `dumpe2fs -g`: `group:block:super:gdt:bbitmap:ibitmap:itable`.
- Key expected behavior in diff:
  - GDT ranges expand in groups with backup superblocks (e.g., `2-7` -> `2-10` style growth).
  - Bitmap/inode table locations shift after 64-bit conversion.
  - New block groups `96..143` appear after full expansion.
- Final fsck passes 1..5 and exits `0`.

**Dependencies / integration role**
- Consumed by test harness script via `cmp` against filtered runtime log.
- Tightly coupled to exact output wording/order from `mke2fs`, `resize2fs`, `fsck`, and `dumpe2fs`.

**Risks**
- Highly brittle to benign output changes (tool message wording, progress formatting, diff ordering).
- Any metadata layout policy change in e2fsprogs may fail test even if behavior is valid.
- Progress-control characters in output can vary by environment.

**Study notes**
- This is a behavior-lock test, not just a pass/fail test: it asserts precise on-disk layout transitions.
- The metadata diff section is the core signal for correctness of 32->64 conversion + growth path.

---

### `sources/base-system/e2fsprogs/tests/r_32to64bit_expand_full/name`

**Purpose**
- Human-readable test descriptor: `convert+expand full fs to 64bit`.

**Integration role**
- Used by the test framework for labeling/reporting alongside `$test_name`.

**Risks**
- Minimal technical risk; mainly clarity/maintenance (name should continue to match script intent).

**Study notes**
- Confirms this test is specifically about combined operations (convert then expand), not either operation alone.

---

### `sources/base-system/e2fsprogs/tests/r_32to64bit_expand_full/script`

**Purpose**
- End-to-end test driver that:
  1. Builds a near-full ext4 filesystem with huge files.
  2. Runs fsck sanity check.
  3. Converts to 64-bit (`resize2fs -b -f`).
  4. Expands backing image and runs resize.
  5. Diffs pre/post `dumpe2fs -g` metadata and verifies against `expect`.

**Important symbols / configuration**
- Tool gating: skips unless `$RESIZE2FS_EXE` and `$DEBUGFS_EXE` are executable.
- `FSCK_OPT=-fn`: read-only fsck-style verification.
- Custom `mke2fs` profile (`ext4h`) written to temp config:
  - Features include journal/extent/huge_file/uninit_bg/etc.
  - Explicitly disables: `^resize_inode,^meta_bg,^flex_bg`.
  - `blocksize=1024`, `inode_size=256`.
  - Hugefile generation enabled with `hugefiles_size=1M`, slack `0`, not zeroed (`zero_hugefiles=false`).
- Filesystem creation: `MKE2FS_CONFIG=$CONF $MKE2FS -F -T ext4h $TMPFILE 786432`.
- Expansion mechanism: extend image by writing one byte at offset `1207959552` via `dd ... seek=1207959552`.
- Metadata comparison:
  - `dumpe2fs -g` before/after into side logs.
  - `diff -u ... | tail -n +3` appended to main output.
- Output normalization:
  - `filter.sed`
  - replace temp path with `test.img`
  - strip `test_filesys:` lines
- Final verdict by `cmp -s $OUT $EXP`; emits `.ok` or `.failed`.

**Dependencies**
- External binaries/env: `mke2fs`, `resize2fs`, `debugfs`, `dumpe2fs`, `fsck`, `dd`, `diff`, `sed`, `cmp`.
- Harness vars: `$test_name`, `$test_description`, `$test_dir`, `$cmd_dir`, `$TMPFILE`, `$DIFF_OPTS`, etc.
- Expected file: sibling `expect`.

**Integration role**
- Regression coverage for a high-risk ext4 transition path: full-ish 32-bit filesystem -> 64-bit conversion -> online size growth semantics (offline tool flow here).
- Validates both command success and low-level group metadata placement.

**Risks**
- Environment-sensitive output can cause false negatives (version differences, localization, formatting).
- Hard-coded `dd seek` assumes specific target size math; fragile if base assumptions change.
- Strict byte-for-byte expected log comparison increases maintenance burden when upstream output evolves.
- Uses `-f` force options and near-full layout conditions; failures can be noisy and hard to triage without metadata context.

**Study notes**
- The crafted ext4 feature set is deliberate: disabling `meta_bg/flex_bg/resize_inode` stresses classic group descriptor relocation behavior during 64-bit conversion.
- Huge files + tight space amplify allocator/layout edge cases, making this test valuable for regression detection.

