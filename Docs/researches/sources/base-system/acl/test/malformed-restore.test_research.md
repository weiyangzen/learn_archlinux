# Research: sources/base-system/acl/test/malformed-restore.test

## Purpose
Regression tests malformed `setfacl --restore` inputs, including known bug reference path, and validates rejection with `Invalid argument`.

## Important Symbols / Config
- Uses fixture copy: `%TESTDIR/malformed-restore-double-owner.acl`.
- Substitutes placeholders with `%TUSER` and `%TGROUP`.
- Second case mutates sticky bit text (`--t` to `--x`) in captured ACL before restore.
- Expected failure line: `setfacl: <file>: Invalid argument`.

## Dependencies
- `cp`, `sed -i`, `getfacl`, `setfacl`, filesystem object creation.

## Integration Role
Protects parser/restore robustness and prevents acceptance of structurally invalid ACL restore streams.

## Risks
- `sed -i` behavior can vary across BSD/GNU variants; harness assumes compatible in-place editing syntax.

## Study Notes
- References Savannah bug `#28185`, signaling this is explicitly regression-driven.
