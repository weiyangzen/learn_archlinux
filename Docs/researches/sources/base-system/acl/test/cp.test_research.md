# Research: sources/base-system/acl/test/cp.test

## Purpose
Verifies `cp` ACL-preservation behavior: ACLs should not copy by default, but should copy when preservation flags (`-p`, `-rp`) are used.

## Important Symbols / Config
- Uses `umask 022` baseline.
- Critical operations: `setfacl -m`, `cp`, `cp -p`, `cp -rp`, `getfacl --omit-header`.
- Expected marker: trailing `+` in `ls -l` permissions indicates ACL presence.

## Dependencies
- External utilities: `cp`, `setfacl`, `getfacl`, `ls`, `awk`, `sed`.
- Requires ACL-capable filesystem.

## Integration Role
Functional regression test around interaction between coreutils copy semantics and ACL metadata propagation.

## Risks
- Behavior may vary if system `cp` implementation differs from expected GNU semantics.
- Locale/output format drift can break exact match lines.

## Study Notes
- Includes both file and recursive directory copy scenarios, validating ACL propagation depth.
