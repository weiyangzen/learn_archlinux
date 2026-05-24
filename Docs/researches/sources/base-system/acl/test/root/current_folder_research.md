# Folder Research: sources/base-system/acl/test/root

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 4
- Recursive files: 4
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/acl/test/root/getfacl.test`

- Status: `OK`
- A root-only regression test that validates `getfacl` output formatting when ACL entry names are long, specifically ensuring there is always whitespace separation before `#effective:` comments.
- - `require_root`: hard precondition for privileged ACL manipulation.

### `sources/base-system/acl/test/root/permissions.test`

- Status: `OK`
- Comprehensive root-only behavioral test of Linux DAC + POSIX ACL permission resolution across users, groups, masks, file types, symlink following, and a historical CAP_FOWNER/XFS corner case.
- - `require_root` and repeated `su <user>` context switches (`root`, `bin`, `daemon`).

### `sources/base-system/acl/test/root/restore.test`

- Status: `OK`
- Root-only regression test ensuring `setfacl --restore` correctly restores setuid file mode metadata after ownership changes.
- - Reference bug context: Red Hat Bugzilla #467936 comment trail.

### `sources/base-system/acl/test/root/setfacl.test`

- Status: `OK`
- Root-only functional test suite for `setfacl` operations, covering ACL entry add/remove/update behavior, mask recalculation rules, default ACL constraints, and representative error handling.
- - Preconditions: ACL-capable filesystem, `require_root`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
