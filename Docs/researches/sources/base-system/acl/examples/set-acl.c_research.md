# Research: sources/base-system/acl/examples/set-acl.c

## Purpose
Example CLI that parses ACL text and applies it as access ACL to one or more target files.

## Important Symbols/Config
- Parses ACL expression from `argv[1]` using `acl_from_text()`.
- Validates parsed ACL with `acl_valid()` before applying.
- Applies ACL to each target (`argv[2..]`) via `acl_set_file(path, ACL_TYPE_ACCESS, acl)`.
- Reports invalid/incomplete ACL syntax explicitly.

## Dependencies
- Standard C headers: `stdio.h`, `string.h`, `errno.h`, `libgen.h`.
- POSIX ACL API `sys/acl.h` and `libacl` linkage.

## Integration Role
Companion to `get-acl.c`: demonstrates reverse path from textual ACL specification to persisted file ACL state.

## Risks
- Only sets access ACL; does not handle default ACL updates for directories.
- No rollback if applying to multiple files and one fails.
- Input ACL text must follow expected syntax; user experience for syntax errors is minimal.

## Study Notes
- Clear minimal flow for parse -> validate -> apply.
- Useful baseline when building richer ACL-setting tools that need preflight checks and transactional behavior.
