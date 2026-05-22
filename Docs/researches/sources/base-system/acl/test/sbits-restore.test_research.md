# Research: sources/base-system/acl/test/sbits-restore.test

## Purpose
Validates that `setfacl --restore` reapplies special permission bits (SUID, SGID, sticky) along with ACL metadata.

## Important Symbols / Config
- Sets special bits using `chmod u+s`, `chmod g+s`, and `chmod +t`.
- Captures ACL+mode with `getfacl -R d > d.acl`, recreates tree, restores via `setfacl --restore d.acl`.
- Asserts permission strings:
  - dir sticky: `drwxr-xr-t`
  - file suid without execute: `-rwSr--r--`
  - file sgid without execute: `-rw-r-Sr--`

## Dependencies
- `chmod`, `getfacl`, `setfacl`, `ls`, `awk`, `sed`.

## Integration Role
Regression guard for mode-bit restoration path, ensuring restore covers both ACL entries and special mode metadata.

## Risks
- Filesystem mount options or security settings may suppress suid/sgid semantics in some test environments.

## Study Notes
- Explicitly checks capital `S` form, confirming no execute bit while suid/sgid remains set.
