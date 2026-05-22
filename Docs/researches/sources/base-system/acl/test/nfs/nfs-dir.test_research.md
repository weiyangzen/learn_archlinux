# Research: sources/base-system/acl/test/nfs/nfs-dir.test

## Purpose
Manual regression test for an NFS + POSIX ACL bug observed on Linux 2.4-era kernels. It validates that ACL-mediated directory access on a root-squashed NFS export does not trigger stale file handle or I/O failures during repeated file reads.

## Important Symbols / Config
- `EXPORT_PATH` (required env var): absolute export path mounted at current working directory.
- Preconditions:
- Run as `root`.
- Execute from NFS mount root.
- NFS export must enable root squashing.
- Key command sequence:
- `chmod go-rwx` on test directory.
- `setfacl -m u:bin:rx` to grant explicit ACL traverse/read.
- Verification with `ls -dl` and `getfacl --omit-header`.
- Repeated `cat test/blah` as user `bin` (with a `sleep 3` gap) to catch transient handle invalidation.

## Dependencies
- Users/tools: `root`, `bin`, `su`.
- Utilities: `mkdir`, `echo`, `cat`, `chmod`, `setfacl`, `getfacl`, `ls`, `awk`, `sleep`, `rm`.
- System: NFS client mount backed by loopback-exported NFS server, ACL-capable filesystem/export.

## Integration Role
- Serves as a regression spec in ACL test coverage for NFS behavior under permission narrowing plus ACL exceptions.
- Complements broader ACL suite by targeting protocol/filesystem interaction (NFS handle stability), not just local permission semantics.

## Risks / Failure Modes
- Environment-sensitive: will produce false failures if root squash/export topology is wrong.
- User assumptions: requires `bin` account and `su` behavior.
- Manual/non-automated format can drift from CI unless wrapped externally.
- Error signatures are historical and may vary by kernel/NFS stack implementation.

## Study Notes
- The test encodes a subtle access pattern: DAC denies group/other, ACL re-allows one user; this stresses server/client cache and handle validation.
- The explicit repeated reads (including delayed read) indicate the original bug may have timing/cache invalidation characteristics.
- Cleanup is destructive (`rm -rf %{EXPORT_PATH}/test`) and assumes isolated test path.
