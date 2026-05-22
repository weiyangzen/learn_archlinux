# Research: sources/base-system/acl/test/root/permissions.test

## Purpose
Comprehensive root-only behavioral test of Linux DAC + POSIX ACL permission resolution across users, groups, masks, file types, symlink following, and a historical CAP_FOWNER/XFS corner case.

## Important Symbols / Config
- `require_root` and repeated `su <user>` context switches (`root`, `bin`, `daemon`).
- Baseline perms: `umask 027`, file `f` starts as `-rw-r-----`.
- ACL mutation primitives:
  - `setfacl -m u:daemon:rw f`, `setfacl -x u:daemon f`
  - mask interactions via `chmod g-w f` and explicit group ACLs.
- Precedence checks:
  - named user ACL overrides group ACL participation for same user.
  - multiple matching group entries do not accumulate permissions.
- Directory ACL checks: `setfacl -m u:bin:rx/rwx e` for traversal vs write.
- Symlink behavior check: `setfacl ... l` affects target `g` permissions.
- Special files: block/char/fifo ACL enforcement before device-existence checks.
- Regression tail: CAP_FOWNER behavior in restrictive directory (`x`) tied to known XFS bug narrative.

## Dependencies
- ACL tools: `setfacl`, `getfacl`.
- Core utils: `chmod`, `chown`, `chgrp`, `ln`, `mknod`, `mkfifo`, `cat`, `ls`, `awk`, `sed`.
- Shell features: redirections (`: <`, `: >`, `: <>`), background FIFO writer, `nullglob`.
- Existing system identities/groups (`bin`, `daemon`) with expected memberships.

## Integration Role
Acts as the suite’s main end-to-end semantics test, verifying that ACL evaluation and effective permissions align with kernel access rules across common and edge objects.

## Risks
- High environment coupling: requires root, specific users/groups, ACL-enabled FS, and permission to create special files.
- Potentially brittle expected stderr text (`Permission denied`, `No such device or address`).
- Assumes shell/system behavior compatible with historical test authoring.

## Study Notes
- Test is intentionally scenario-driven, building state incrementally and validating each transition.
- Comments document expected invariants and historical bug context, useful for regression triage.
