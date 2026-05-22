# Research: sources/base-system/acl/test/root/getfacl.test

## Purpose
A root-only regression test that validates `getfacl` output formatting when ACL entry names are long, specifically ensuring there is always whitespace separation before `#effective:` comments.

## Important Symbols / Config
- `require_root`: hard precondition for privileged ACL manipulation.
- `setfacl -dm group:<longgroup>:rwx d`: sets a default ACL entry with a very long group name.
- `getfacl -cde d`: emits ACL entries without headers and includes effective-rights comments for validation.
- Expected line shape: `group:<name>:rwx\t#effective:rwx` (at least one separating space/tab).

## Dependencies
- ACL userspace tools: `setfacl`, `getfacl`.
- POSIX shell utilities: `mkdir`, `rm`.
- Test harness semantics for command/output assertions (`$` and `>` blocks).

## Integration Role
Lives in the ACL root test suite as a format-stability check. It protects consumer parsing/readability expectations for `getfacl` output when field widths are stressed by long identifiers.

## Risks
- Assumes a filesystem with ACL support and standard `getfacl` formatting behavior.
- Sensitive to localization or output format changes in ACL tools.
- If long group names are unsupported in environment policy, test setup may fail.

## Study Notes
- Minimal setup/cleanup footprint (`d/` only) keeps failure scope narrow.
- Focuses on CLI output contract rather than permission semantics.
