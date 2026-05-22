# Research: sources/base-system/acl/test/nfs/nfsacl.test

## Purpose
Manual regression test for NFS ACL protocol extension behavior (`nfsacl`). It checks whether recursive copy operations preserve and reflect access/default ACL metadata on directories and ACL-updated file modes on copied content.

## Important Symbols / Config
- Preconditions:
- Run on NFS export mount with ACL support enabled.
- Test workflow:
- Build `test/sub` with file `blah`.
- Baseline copy (`cp -rp`) to `test/sub2` and verify standard modes.
- Apply directory access ACL (`setfacl -m u:daemon:rwx`) and default ACL (`setfacl -dm ...`) on `test/sub`.
- Confirm extended attributes via `getfattr -m-` expecting `system.posix_acl_access` and `system.posix_acl_default`.
- Re-copy and verify directory mode includes ACL marker `+` and group write (`drwxrwxr-x+`).
- Apply file ACL (`setfacl -m u:daemon:rw test/sub/blah`), copy again, verify file mode transitions to ACL-affected writable group + ACL marker (`-rw-rw-r--+`).

## Dependencies
- Utilities: `umask`, `mkdir`, `echo`, `cp`, `find`, `sort`, `xargs`, `ls`, `awk`, `rm`, `setfacl`, `getfattr`.
- Accounts: `daemon` user entry expected for named-user ACL operations.
- System: NFS mount and server support for POSIX ACL xattrs over protocol extension.

## Integration Role
- Validates that ACL metadata is not lost or corrupted across NFS operations commonly used in packaging/deployment (`cp -rp`).
- Acts as regression coverage for server/client interop around ACL xattrs and inherited defaults.

## Risks / Failure Modes
- Depends on mount/export options and kernel/userland ACL tooling; incompatibilities can mimic regressions.
- Mode-string assertions (`ls -dl`) can vary with platform behavior and umask/preservation nuances.
- Manual steps are susceptible to operator drift unless scripted.

## Study Notes
- This test intentionally probes three ACL layers: no ACL baseline, directory ACL/default ACL inheritance, then file-specific ACL.
- Presence of `+` in mode output is used as coarse ACL indicator; deeper ACL equality is not asserted.
- Repeated create-copy-remove cycles isolate each ACL state transition and reduce cross-step contamination.
