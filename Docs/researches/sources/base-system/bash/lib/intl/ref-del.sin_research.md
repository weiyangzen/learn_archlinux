# Research: sources/base-system/bash/lib/intl/ref-del.sin

## Purpose
Sed script template that removes `@PACKAGE@` from a "Packages using this file" reference line.

## Important Symbols / Config
- Matches line prefix: `# Packages using this file:`.
- Performs in-line token removal: `s/ @PACKAGE@ / /`.
- Placeholder token: `@PACKAGE@` to be substituted during build tooling.

## Dependencies
- Depends on sed execution and autotools placeholder expansion.

## Integration Role
Companion cleanup script to `ref-add.sin` for de-registering package references.

## Risks / Edge Cases
- Pattern expects surrounding spaces; non-standard formatting can miss removals.
- Only targets designated reference-comment line.

## Study Notes
- Simple but format-sensitive; useful for generated/shared artifact bookkeeping.
