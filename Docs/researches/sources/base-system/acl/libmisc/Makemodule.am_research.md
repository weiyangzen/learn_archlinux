# Research: sources/base-system/acl/libmisc/Makemodule.am

## Purpose
Defines the Automake fragment that builds `libmisc.la` as a non-installed convenience library and enumerates its source files.

## Important symbols/config
- `noinst_LTLIBRARIES += libmisc.la`: builds `libmisc.la` only for internal use during ACL package build.
- `libmisc_la_SOURCES`: includes:
  - `libmisc/uid_gid_lookup.c`
  - `libmisc/high_water_alloc.c`
  - `libmisc/next_line.c`
  - `libmisc/quote.c`
  - `libmisc/unquote.c`
  - `libmisc/walk_tree.c`

## Dependencies
- Automake/libtool variables and the surrounding top-level build system where this module is included.
- Implicit dependency on each listed `.c` file being available and compiling in the same project.

## Integration role
Acts as the source-of-truth wiring for this helper library; any missing/extra source here changes what utility functions are linked into ACL userland tools.

## Risks
- Source list drift: adding new helper implementation without updating this file can cause unresolved symbols or dead code.
- Build portability depends on consistent inclusion path assumptions (`libmisc/...`).

## Study notes
- This file is minimal and declarative; behavior changes happen mostly in listed C files.
- Useful first checkpoint when tracing where a helper symbol is expected to come from.
