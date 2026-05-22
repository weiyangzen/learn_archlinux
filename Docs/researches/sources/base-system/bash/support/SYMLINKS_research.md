# Research: sources/base-system/bash/support/SYMLINKS

## Purpose
Static map of symlink relationships used to deduplicate shared source/header files within the bash tree.

## Important symbols/config
- Format: `<link name> <link target>`.
- Active mappings include:
  - `lib/readline/tilde.c -> ../tilde/tilde.c`
  - `lib/readline/tilde.h -> ../tilde/tilde.h`
  - `lib/readline/*posix*.h -> ../../include/*`
- Commented-out lines preserve historical/optional link candidates.

## Dependencies
- Consumed by `support/fixlinks` (default linkmap path).
- Assumes relative paths valid from repository root layout.

## Integration role
Defines canonical source-tree aliasing so readline and other components reference single file copies instead of duplicated content.

## Risks
- Relative paths are fragile if directory structure changes.
- Commented entries may indicate past transitions; re-enabling without context can create conflicting ownership of headers.

## Study notes
- Treat as data file, not executable logic.
- Useful when auditing why a file appears in multiple directories but should remain single-source.
