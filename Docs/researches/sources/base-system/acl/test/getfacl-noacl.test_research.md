# Research: sources/base-system/acl/test/getfacl-noacl.test

## Purpose
Validates `getfacl` option parsing and traversal behavior on systems with or without ACL support.

## Important Symbols / Config
- Exercises flags: `--omit-header`, `--access`, `-d`, `--skip-base`, `--all-effective`, `--no-effective`, `-dR`, `-dLR`.
- Includes absolute path warning check: removal of leading `/` in output.
- Symlink recursion checks using `l` and `ll` link chain.

## Dependencies
- `getfacl`, `grep`, `sort`, `ln`, standard shell utils.

## Integration Role
Covers CLI surface and traversal/link-resolution semantics without requiring extended ACL entries.

## Risks
- Relies on exact warning text and header formatting.
- Filesystem/path handling differences can alter order if sorting assumptions break.

## Study Notes
- Useful baseline test when ACL feature availability is uncertain.
