# Research: sources/base-system/attr/xattr.conf

## Purpose
Default runtime policy file (installed under `/etc/xattr.conf`) controlling attribute-copy behavior by xattr name pattern.

## Important Symbols / Config
- Format rule: `<pattern> <action>`.
- Supported actions documented in-file:
  - `permissions`: copy when preserving permissions.
  - `skip`: do not copy.
- Key pattern policies:
  - Permission-related attrs copied: `system.nfs4_acl`, `system.nfs4acl`, `system.posix_acl_access`, `system.posix_acl_default`.
  - XFS/SGI-specific attrs skipped: `trusted.SGI_*`, `xfsroot.*`.
  - Indexing/security/AFS attrs skipped: `user.Beagle.*`, `security.evm`, `afs.*`.

## Dependencies
- Consumed by attr tools/library routines that implement attribute copy operations and consult this policy file.
- Installed via automake `dist_sysconf_DATA = xattr.conf`.

## Integration Role
Provides a system-level guardrail for safe/expected extended-attribute propagation during file copy/backup operations.

## Risks
- Static defaults can become outdated for newer filesystems or security namespaces.
- Overly broad `skip` rules may drop metadata needed by niche workloads.
- Incorrect local modifications can copy kernel-managed attrs and trigger failures.

## Study Notes
- Policy balances interoperability and safety by preserving ACL semantics while avoiding privileged/kernel-managed metadata copying.
- Comments identify legacy XFS entries as obsolete but retained for compatibility.
