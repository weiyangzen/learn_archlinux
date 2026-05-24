# Research: sources/base-system/e2fsprogs/tests/t_change_uuid_mounted/expect

Source group: `group-001931-2d1947729a0b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/t_change_uuid_mounted/expect`

- **Purpose**
  - Golden output for the test case `t_change_uuid_mounted`; validates observable behavior when changing an ext filesystem UUID on a *pretend-mounted* pre-`metadata_csum` filesystem.
- **Important symbols/configuration**
  - Fixed initial UUID: `6b33f586-a183-4383-921d-30da3fef2e5c`
  - Target UUID: `a61be2e0-b3b8-4fbc-b2cd-d84b306b9731`
  - Expected `fsck` exit: `0`
  - No `Checksum seed:` line appears, which is consistent with `^metadata_csum,^metadata_csum_seed`.
- **Dependencies**
  - Coupled to the exact log text emitted by the companion `script` (`echo` labels + filtered `dumpe2fs` output).
- **Integration role**
  - Acts as strict oracle for `cmp -s` in the script; any textual drift fails the test.
- **Risks**
  - Brittle to format/localization changes in `dumpe2fs` or test harness output.
  - Hard-coded UUID values make the test deterministic but tightly coupled to command sequence.
- **Study notes**
  - This file encodes the regression intent: UUID update must persist and remain fsck-clean on this legacy feature set.

---

### `sources/base-system/e2fsprogs/tests/t_change_uuid_mounted/script`

- **Purpose**
  - End-to-end regression test: create a small ext image without metadata checksums, change UUID while simulating RW-mounted state, run fsck, and verify resulting UUID/exit status.
- **Important symbols/configuration**
  - `test_description="change uuid on a mounted pre-metadata-csum"`
  - Image setup: `dd ... bs=1k count=512` (512 KiB file-backed fs).
  - Filesystem creation flags:
    - `-O ^metadata_csum,^metadata_csum_seed`
    - `-U <initial-uuid>`
    - `-F` force on regular file.
  - UUID change path:
    - `EXT2FS_PRETEND_RW_MOUNT=1 $TUNE2FS -U <new-uuid> $TMPFILE`
  - Validation extraction:
    - `$DUMPE2FS ... | $EGREP '(Checksum seed:|UUID)'`
  - Consistency check:
    - `$FSCK $FSCK_OPT -fy` then capture `fsck returns $?`
  - Pass/fail gate:
    - `cmp -s $OUT $EXP`, emits `.ok` or `.failed` diff.
- **Dependencies**
  - Harness-provided env vars/tools: `TMPFILE`, `test_name`, `test_dir`, `MKE2FS`, `DUMPE2FS`, `TUNE2FS`, `FSCK`, `FSCK_OPT`, `EGREP`, `DIFF_OPTS`.
  - Shell utilities: `dd`, `cmp`, `diff`, `trap`, `rm`, `touch`.
- **Integration role**
  - Part of e2fsprogs test suite verifying `tune2fs -U` behavior under mounted-state constraints, specifically for filesystems lacking modern checksum features.
- **Risks**
  - Depends on `EXT2FS_PRETEND_RW_MOUNT` semantics; if internals change, test intent may become stale.
  - Small image size may hide edge behaviors seen on larger fs layouts.
  - Output comparison is exact-text based; minor diagnostic formatting changes can cause false failures.
- **Study notes**
  - Key design: intentionally disables metadata checksum features to exercise legacy path.
  - The grep pattern includes `Checksum seed:` even though absent here, suggesting reuse across variants where that field may appear.

