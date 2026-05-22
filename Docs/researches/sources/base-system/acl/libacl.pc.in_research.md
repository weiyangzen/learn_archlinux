# Research: sources/base-system/acl/libacl.pc.in

## Purpose
Template for generating `pkg-config` metadata (`libacl.pc`) so downstream projects can discover include/link flags and package metadata for `libacl`.

## Important Symbols / Config
- Variable substitutions from `configure`:
  - `@prefix@`, `@exec_prefix@`, `@libdir@`, `@includedir@`, `@PACKAGE_VERSION@`.
- Package metadata:
  - `Name: libacl`
  - `Description: A library for POSIX Access Control Lists`
  - `License: LGPL-2.1-or-later`
- Build integration flags:
  - `Cflags: -I${includedir}`
  - `Libs: -L${libdir} -lacl`

## Dependencies
- Generated via `AC_CONFIG_FILES([libacl.pc ...])` in `configure.ac`.
- Installed by `pkgconf_DATA = libacl.pc` from `Makefile.am`.

## Integration Role
- Standard discovery interface for consumers compiling against ACL.
- Keeps ABI consumers decoupled from hardcoded include/library paths.

## Risks
- Incorrect substitution values from configure/install prefixes can mislead downstream build systems.
- Lacks explicit `Requires`/`Libs.private`; may need updates if transitive link requirements change.

## Study Notes
- Minimal and conventional `.pc` structure suitable for C library packaging.
