# Research: sources/base-system/acl/man/man5/acl.5

## Purpose
Authoritative section-5 manual for Linux/POSIX.1e-style Access Control Lists (ACLs). It defines ACL model, validity constraints, permission mapping with mode bits, object-creation behavior, access-check algorithm, text forms, standards notes, and related APIs/utilities.

## Important symbols/config
- ACL entry/tag types documented:
  - `ACL_USER_OBJ`, `ACL_USER`, `ACL_GROUP_OBJ`, `ACL_GROUP`, `ACL_MASK`, `ACL_OTHER`.
- ACL validity rules:
  - Exactly one each of `ACL_USER_OBJ`, `ACL_GROUP_OBJ`, `ACL_OTHER`.
  - `ACL_USER`/`ACL_GROUP` optional but require exactly one `ACL_MASK` if present.
  - User/group qualifiers must be unique within their tag class.
- Creation semantics:
  - New object ACL derives from parent default ACL + requested `mode`, or from `mode`+`umask` if no default ACL exists.
- Access-check algorithm order:
  - Owner (`ACL_USER_OBJ`) -> named user (`ACL_USER` + `ACL_MASK`) -> group path (`ACL_GROUP_OBJ`/`ACL_GROUP`, with `ACL_MASK` logic) -> `ACL_OTHER` -> deny.
- Text formats:
  - Long form supports comments/effective-rights annotations.
  - Short form (comma-separated) supports abbreviated tags (`u/g/m/o`) and rwx permutations.

## Dependencies
- Documented APIs and headers:
  - POSIX interfaces in `<sys/acl.h>`; Linux extensions in `<acl/libacl.h>`.
  - Library dependency: `libacl` (`-lacl`).
- Runtime/system interactions:
  - File utilities (`ls`, `cp`, `mv`, `chmod`) behavior under ACL presence.
  - Kernel/userland permission checks with effective UID/GIDs and supplementary groups.

## Integration role
- Serves as normative behavior reference for ACL-aware tools (`getfacl`, `setfacl`, `chmod`, file managers, installers).
- Bridges conceptual model and concrete interfaces (C APIs + CLI behavior), enabling consistent implementation/testing.
- Provides portability framing (POSIX.1e draft 17 baseline plus Linux-specific extensions).

## Risks
- Standards caveat: POSIX.1e was abandoned; portability assumptions can fail across non-Linux systems despite similar terminology.
- Security-operational note: group-based deny patterns are brittle with Linux user namespaces (`setgroups` interactions via privileged helpers).
- Common implementation pitfall: incorrect handling of `ACL_MASK` can produce confusing effective permissions and policy drift.

## Study notes
- Treat this file as the semantic contract when validating ACL transformations (text parsing, chmod coupling, inheritance).
- For debugging permission mismatches, follow the manual’s explicit access-check sequence before inspecting tool behavior.
- Manual includes categorized API inventories:
  - storage management,
  - entry manipulation,
  - object manipulation,
  - format translation,
  - Linux-only extensions.
