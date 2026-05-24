# Folder Research: sources/base-system/acl/man/man1

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 4
- Recursive files: 4
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/acl/man/man1/Makemodule.am`

- Status: `OK`
- Automake fragment that declares which section-1 manpages are distributed for the ACL utilities package.
- - `dist_man_MANS += ...`: appends manpage paths to the distribution manpage list.

### `sources/base-system/acl/man/man1/chacl.1`

- Status: `OK`
- Manual page for `chacl`, an IRIX/XFS compatibility command for changing ACLs on files/directories.
- - Command modes in synopsis:

### `sources/base-system/acl/man/man1/getfacl.1`

- Status: `OK`
- Manual page for `getfacl`, which reads and prints access/default ACLs for files and directories.
- - Core CLI shape: `getfacl [options] file ...` and stdin file-list mode via `-`.

### `sources/base-system/acl/man/man1/setfacl.1`

- Status: `OK`
- Manual page for `setfacl`, the primary utility for setting/modifying/removing/restoring ACLs.
- - Main operation families:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
