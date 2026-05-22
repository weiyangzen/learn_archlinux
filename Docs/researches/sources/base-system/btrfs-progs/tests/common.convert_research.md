# Research: sources/base-system/btrfs-progs/tests/common.convert

## Purpose
Shared helper library specific to conversion tests (ext*/reiserfs/ntfs to btrfs), including dataset population, checksum/metadata parity checks, conversion execution, and rollback validation.

## Important symbols/config
- Prep/mount helpers: `run_check_mount_convert_dev`, `convert_test_prep_fs`.
- Dataset workflow: `populate_fs`, `generate_dataset` integration.
- Validation helpers:
- `convert_test_gen_checksums`, `convert_test_perm`, `convert_test_acl`.
- `convert_test_post_check_*` and `convert_test_post_checks_all`.
- Conversion core: `convert_test_do_convert` with strict chunk alignment env var.
- Rollback/fsck: `convert_test_post_rollback`.
- High-level wrapper: `convert_test(...)` orchestrates full lifecycle.
- Feature compatibility gate: `convert_can_mount` checks sysfs feature files.

## Dependencies
- `common` functions (`run_check*`, device/mount helpers).
- System tools: `md5sum`, `getfacl`, `setfacl`, `getfattr`, `fsck`, `ntfs2btrfs` (for NTFS path).

## Integration role
Provides reusable, consistent convert test semantics so per-case scripts can focus on variant parameters rather than boilerplate validation logic.

## Risks
- Heavily shell/command dependent; inconsistent ACL/xattr tooling across distros can alter behavior.
- Uses checksum comparison files for permissions/ACL manifests; ordering assumptions must hold (script sorts file lists to mitigate).

## Study notes
- Includes module/load check helpers for reiserfs and ntfs support; tests can skip gracefully when unsupported.
