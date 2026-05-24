# Research: sources/base-system/e2fsprogs/tests/r_64to32bit_meta/expect

Source group: `group-001909-d8a3ac7fb116`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/e2fsprogs/tests/r_64to32bit_meta/expect`

- **Purpose**: Golden output for the test case validating `resize2fs -s` conversion from a `64bit + meta_bg` ext4 image to 32-bit metadata layout.
- **Important symbols/configuration reflected**:
  - Initial FS has `64bit` feature; post-conversion feature line drops `64bit`.
  - Metadata shifts expected after conversion:
    - `Group descriptor size: 64` line disappears.
    - `Free blocks` changes (`852 -> 858` in this fixture).
    - Group descriptor dump rows show some `meta_bg`-related locations becoming `-1` or shifted.
  - Requires `fsck` pass 1-5 success before and after; both exit statuses must be `0`.
- **Dependencies**:
  - Output format from `mke2fs`, `resize2fs`, `dumpe2fs`, and `e2fsck`/`fsck`.
  - Filtering behavior from shared `filter.sed` (script applies this before compare).
- **Integration role**:
  - Acts as strict regression oracle for this test directory’s `script`.
  - Encodes both functional result (successful conversion) and structural metadata deltas.
- **Risks**:
  - Fragile against upstream output formatting/version changes (tool messages/order/spacing).
  - Numeric metadata expectations can drift if allocator/layout logic changes intentionally.
- **Study notes**:
  - Key assertion is not just success code; it is the exact expected metadata transformation pattern in `dumpe2fs -h/-g` diff.

---

### FILE: `sources/base-system/e2fsprogs/tests/r_64to32bit_meta/name`

- **Purpose**: Human-readable test description: “convert meta_bg 64bit fs to 32bit fs”.
- **Integration role**:
  - Used by harness reporting (`$test_description`) for skip/ok/fail lines.
- **Risks**:
  - Minimal; mostly labeling. Mislabeling could confuse triage but won’t change behavior.
- **Study notes**:
  - Confirms test intent is specifically `meta_bg` + `64bit` conversion path, not generic resize.

---

### FILE: `sources/base-system/e2fsprogs/tests/r_64to32bit_meta/script`

- **Purpose**: End-to-end test driver that creates a targeted ext4 image, converts with `resize2fs -s`, snapshots metadata before/after, and compares full log to `expect`.
- **Important symbols/configuration**:
  - **Tool gates**: skips if `$RESIZE2FS_EXE` or `$DEBUGFS_EXE` missing.
  - **FS profile (`ext4h`)** in temp `mke2fs` config:
    - Features include `meta_bg` and `64bit`, plus journaling/extent/flex_bg/uninit_bg/etc.
    - Explicit exclusions: `^dir_index`, `^resize_inode`.
    - `blocksize=1024`, `inode_size=256`.
    - Hugefile generation enabled (`make_hugefiles=true`, 1M files, slack 0, not zeroed) to stress metadata placement.
  - **Validation flow**:
    1. Create FS via `MKE2FS_CONFIG=$CONF $MKE2FS ...`.
    2. Dump metadata (`dumpe2fs -h/-g`) to `before`.
    3. Run `$FSCK -fn -N test_filesys`.
    4. Convert: `$RESIZE2FS -s -f`.
    5. Dump metadata to `after`, append unified diff (`tail -n +3` strips diff header path lines).
    6. Run fsck again and compare normalized log with `expect`.
  - **Normalization**: `filter.sed` + scrub `test_filesys:` path-specific text for deterministic comparisons.
- **Dependencies**:
  - Environment-provided binaries/vars: `$MKE2FS`, `$DUMPE2FS`, `$RESIZE2FS`, `$FSCK`, `$cmd_dir/filter.sed`, harness vars (`$TMPFILE`, `$test_name`, `$test_dir`, `$DIFF_OPTS`).
- **Integration role**:
  - Regression guard for a specific ext4 conversion scenario in e2fsprogs test suite.
  - Produces `.ok`/`.failed` artifacts for harness consumption.
- **Risks**:
  - High sensitivity to textual output drift across tool versions/locales.
  - Relies on exact behavior of `filter.sed`; mismatch there can cause false failures.
  - Uses forced conversion (`-f`), so behavior changes in safety checks can alter expected logs.
- **Study notes**:
  - The core contract is “convertibility + post-conversion fsck clean + expected `dumpe2fs` structural diff”.
  - Hugefile-heavy setup likely exists to exercise descriptor/metadata relocation edge cases, not data-path correctness alone.

