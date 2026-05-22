# Research: sources/base-system/acl/test/make-tree

## Purpose
Utility shell script for generating a multi-level directory/file tree, likely for stress/performance or manual ACL experiments.

## Important Symbols / Config
- Parameters with defaults: `LEVELS=3`, `DIRS=10`, `FILES=10`, `NUMBER_OF_ACLS=50`.
- Recursive function `create()` descends directories and creates files at leaf level.
- Commented-out `setfacl` lines indicate intended randomized ACL assignment hooks.

## Dependencies
- POSIX shell utilities: `mkdir`, `cd`, `touch`, arithmetic expansions.

## Integration Role
Ancillary generator script included in distribution (`EXTRA_DIST`), not part of normal automated assertions.

## Risks
- Argument index checks are slightly inconsistent (`FILES` and `NUMBER_OF_ACLS` conditions test wrong positional emptiness), which can produce unexpected defaults.
- Not robust against whitespace in paths (no quoting).

## Study Notes
- Emits progress dots for leaf creation; ends by creating/using `tree/` root.
