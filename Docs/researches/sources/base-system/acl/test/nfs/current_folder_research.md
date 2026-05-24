# Folder Research: sources/base-system/acl/test/nfs

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 2
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/acl/test/nfs/nfs-dir.test`

- Status: `OK`
- Manual regression test for an NFS + POSIX ACL bug observed on Linux 2.4-era kernels. It validates that ACL-mediated directory access on a root-squashed NFS export does not trigger stale file handle or I/O failures dur...
- - `EXPORT_PATH` (required env var): absolute export path mounted at current working directory.

### `sources/base-system/acl/test/nfs/nfsacl.test`

- Status: `OK`
- Manual regression test for NFS ACL protocol extension behavior (`nfsacl`). It checks whether recursive copy operations preserve and reflect access/default ACL metadata on directories and ACL-updated file modes on copi...
- - Preconditions:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
