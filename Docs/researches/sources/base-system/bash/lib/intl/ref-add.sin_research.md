# Research: sources/base-system/bash/lib/intl/ref-add.sin

## Purpose
Sed script template that adds `@PACKAGE@` into a "Packages using this file" reference line.

## Important Symbols / Config
- Matches line prefix: `# Packages using this file:`.
- Uses sed labels/branches to avoid duplicate insertion and append when missing.
- Placeholder token: `@PACKAGE@` (substituted by build tooling).

## Dependencies
- Requires sed-compatible execution and autotools-style substitution of `@PACKAGE@`.

## Integration Role
Maintenance helper for shared file provenance/reference tracking in gettext build system.

## Risks / Edge Cases
- Logic assumes a specific comment-line format.
- Duplicate spacing/pattern variants outside expected template may bypass edits.

## Study Notes
- Paired operationally with `ref-del.sin` for reversible reference list updates.
