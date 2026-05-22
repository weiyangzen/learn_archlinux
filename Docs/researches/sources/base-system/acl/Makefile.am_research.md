# Research: sources/base-system/acl/Makefile.am

## Purpose
Top-level Automake manifest that defines global build flags, distribution extras, major subdirectories, and inclusion of per-module `Makemodule.am` fragments.

## Important Symbols / Config
- `ACLOCAL_AMFLAGS = -I m4` to include local macro directory.
- `EXTRA_DIST = exports` ensures symbol version script is shipped in source tarballs.
- `SUBDIRS = po` explicitly manages translation subtree.
- `AM_CPPFLAGS` includes build/src include dirs and `LOCALEDIR` define.
- Installs `libacl.pc` via `pkgconf_DATA` into `${libdir}/pkgconfig`.
- Defines placeholder Automake variables (`bin_PROGRAMS`, `lib_LTLIBRARIES`, etc.) then extends through included module files.
- Includes module fragments from `doc`, `examples`, `include`, `libacl`, `libmisc`, `man`, `test`, `tools`.

## Dependencies
- Requires Autotools-generated `Makefile.in` and module fragment files.
- Cooperates with `configure.ac` outputs (`libacl.pc`, `Makefile`, headers config).

## Integration Role
- Acts as build graph root for compiling library, tools, tests, docs, and localization.
- Delegates detailed targets to submodule-specific `Makemodule.am` files while centralizing key global flags.

## Risks
- Global `AM_CPPFLAGS` affects all subcomponents; incorrect defines can propagate broadly.
- Missing/renamed module fragments break top-level make generation.

## Study Notes
- `update-po` convenience target forwards to `po/` making translation updates explicit.
- Structure favors modular maintenance while preserving one top-level assembly point.
