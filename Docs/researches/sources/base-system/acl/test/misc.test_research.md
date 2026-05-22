# Research: sources/base-system/acl/test/misc.test

## Purpose
Large end-to-end ACL behavior suite covering base ACLs, named users/groups, default ACL inheritance, mask semantics, chmod interplay, symlink/dangling link handling, escaped identity names, and malformed restore input.

## Important Symbols / Config
- Requires ACL filesystem and test identities (`bin`, `daemon`, group `daemon`, plus `users`).
- High-coverage commands: `chacl`, `setfacl` (`-m/-x/-b/-k/-R/-L/-n`), `getfacl`, `chmod`, `ln`, `umask`.
- Uses `%TUSER`/`%TGROUP` in expected output and tests literal-escape cases:
  - `domain\\12345`, `domain\\user`, octal escapes `\142\151\156`.
- Includes dangling symlink regression (`bugs/?28131`) and malformed restore check (`No filename found in line 0`).

## Dependencies
- ACL toolchain (`setfacl`, `getfacl`, `chacl`) and common coreutils.
- Harness comparator with strict line matching.

## Integration Role
Core behavioral confidence suite for ACL implementation semantics and historical bug regressions.

## Risks
- Very sensitive to permission-string formatting, locale, and subtle platform ACL semantics.
- Long script with many stateful steps; a prior failure can cascade into later mismatches.

## Study Notes
- Especially valuable for understanding effective permissions (`#effective:`) and mask recalculation expectations across chmod/setfacl sequences.
