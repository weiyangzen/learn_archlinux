# Research: sources/base-system/acl/man/man3/Makemodule.am

## Purpose
Automake fragment that declares the distributable ACL section-3 manpages for the `acl` package.

## Important symbols/config
- `dist_man_MANS += ...`: appends the full list of man3 pages to distribution artifacts.
- Includes both core POSIX.1e-style APIs and Linux-specific extensions (for example `acl_check`, `acl_extended_*`, `acl_to_any_text`).

## Dependencies
- Automake build system conventions.
- Paths under `man/man3/*.3` must exist and be maintained consistently.

## Integration role
Acts as the packaging/index source for manpage installation and tarball content completeness.

## Risks
- Missing/extra entries can silently drop docs from release artifacts.
- Ordering drift is low risk functionally but can complicate review diffs.

## Study notes
Use this file as the authoritative manifest for ACL API documentation coverage in this subtree.
