# Research: sources/base-system/acl/man/man3/acl_extended_file_nofollow.3

## Purpose
Stub manpage that aliases to `acl_extended_file(3)` documentation.

## Important symbols/config
- Content is a single roff include directive: `.so man3/acl_extended_file.3`.
- No independent API semantics are defined in this file.

## Dependencies
- Depends on presence of `man3/acl_extended_file.3` for rendered content.
- Manpage toolchain must resolve `.so` references.

## Integration role
Keeps a dedicated manpage entry point for `_nofollow` while centralizing maintenance in one canonical page.

## Risks
- Broken include path would make this entry unreadable in generated man output.

## Study notes
Treat as an alias/provenance file, not a standalone source of behavior details.
