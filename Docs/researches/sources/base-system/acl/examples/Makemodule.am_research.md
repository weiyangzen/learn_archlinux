# Research: sources/base-system/acl/examples/Makemodule.am

## Purpose
Autotools distribution fragment that ensures example sources and docs are included in release archives.

## Important Symbols/Config
- `EXTRA_DIST += ...`: appends six example files to distribution payload.
- Included files: `copy-acl.c`, `copyperm.c`, `get-acl.c`, `Makefile`, `README`, `set-acl.c`.

## Dependencies
- GNU Automake processing of module fragments.
- Top-level build system must include this fragment for `make dist` behavior.

## Integration Role
Provides packaging-level integration only; it does not define build targets. It ensures examples ship with source distributions for documentation and learning.

## Risks
- If new example files are added but not appended here, release tarballs can become incomplete.
- The fragment includes `Makefile` (handwritten) rather than generated make rules, so distribution and build conventions diverge slightly.

## Study Notes
- `EXTRA_DIST` usage indicates examples are treated as supplemental artifacts, not first-class installed binaries.
