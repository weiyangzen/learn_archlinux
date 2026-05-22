# Research: sources/base-system/acl/doc/old-acl.5

## Purpose
Legacy manpage source (`acl(5)`) describing Linux POSIX-style ACL semantics, entry taxonomy, access-check algorithm, default ACL inheritance, mode-bit mapping, and utility/NFS interactions.

## Important Symbols / Config / Interfaces
- ACL tag types: `ACL_USER_OBJ`, `ACL_USER`, `ACL_GROUP_OBJ`, `ACL_GROUP`, `ACL_MASK`, `ACL_OTHER`.
- Permission bit constants: `ACL_READ`, `ACL_WRITE`, `ACL_EXECUTE`.
- Normative flow sections:
  - Valid ACL structure requirements (base entries, mask conditions).
  - Two-step access decision logic (match entry, then mask check).
  - Default ACL behavior on file/dir creation and mode projection.
- Integration mentions: `getfacl(1)`, `setfacl(1)`, `chmod(1)`, `umask(1)`, `ls(1)`, `cp(1)`, `mv(1)`.

## Dependencies
- Relies on kernel ACL enforcement behavior and userspace toolchain for display/preservation.
- Discusses NFSv2/v3 compatibility limitations and mode-bit workarounds.

## Integration Role
Historical specification/reference for developers understanding Linux ACL semantics and their interaction with traditional mode bits and filesystem/network tooling.

## Risks / Watchpoints
- File is explicitly old (`old-acl.5`, dated 1999 context) and contains typos; treat as historical, not authoritative current spec.
- NFS behavior notes are kernel-version-era specific and may be obsolete on modern systems.
- Described default ACL creation details should be validated against current kernel/manpages for production decisions.

## Study Notes
- Useful for conceptual model of mask semantics and non-accumulation of group permissions.
- Cross-check against current `acl(5)` and source/tests when resolving behavior disputes.
