# Research: sources/base-system/attr/Makefile.am

## Purpose
Top-level automake manifest controlling build flags, distributed files, install targets, and submodule includes.

## Important Symbols / Config
- `ACLOCAL_AMFLAGS = -I m4` ensures aclocal scans local macro directory.
- `EXTRA_DIST = exports` includes symbol-version script in distribution tarballs.
- `SUBDIRS = po` initializes translation subtree handling.
- `AM_CPPFLAGS` injects include paths and compile-time constants:
  - `-DLOCALEDIR="$(localedir)"`
  - `-DSYSCONFDIR="$(sysconfdir)"`
- Installs pkg-config file: `pkgconf_DATA = libattr.pc` into `$(libdir)/pkgconfig`.
- Installs config file: `dist_sysconf_DATA = xattr.conf`.
- Includes modular build fragments:
  - `doc/Makemodule.am`, `examples/Makemodule.am`, `include/Makemodule.am`, `libattr/Makemodule.am`, `libmisc/Makemodule.am`, `man/Makemodule.am`, `test/Makemodule.am`, `tools/Makemodule.am`.

## Dependencies
- Requires automake/autoconf substitution variables and generated `Makefile`.
- Depends on per-directory `Makemodule.am` fragments for actual targets/libraries/programs.
- Translation updates delegated via `update-po` target into `po` directory.

## Integration Role
Acts as build orchestration hub for all major attr components, while keeping target declarations modularized by subdirectory.

## Risks
- Submodule include list is hard-coded; missing/renamed `Makemodule.am` files break configure/make.
- Compile-time path macros can diverge from runtime expectations if packager overrides installation prefixes improperly.

## Study Notes
- This file is intentionally minimal at top level; real build surface is spread across included `Makemodule.am` files.
- The explicit `xattr.conf` install highlights runtime policy coupling between binaries/library and system config.
