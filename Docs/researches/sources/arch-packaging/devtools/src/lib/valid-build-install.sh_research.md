# Research: sources/arch-packaging/devtools/src/lib/valid-build-install.sh

## Purpose
Defines allowed values for build-install mode selection.

## Important symbols/config
- `DEVTOOLS_VALID_BUILD_INSTALL=(none auto all)`.

## Dependencies
- None beyond shell array consumption by caller modules.

## Integration role
Validation constant file consumed by option parsers in build/install-related commands.

## Risks
- Not self-validating; callers must enforce membership checks.

## Study notes
Minimal static enum module pattern shared across `valid-*.sh` files.
