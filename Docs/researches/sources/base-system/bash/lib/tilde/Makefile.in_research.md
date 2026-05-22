# Research: sources/base-system/bash/lib/tilde/Makefile.in

## Purpose
Autoconf template makefile for building GNU `libtilde.a` (tilde expansion support used by Readline/Bash). It defines compilation flags, archive creation, install behavior, cleanup targets, and minimal dependency rules.

## Important Symbols / Config
- `LIBRARY_NAME = libtilde.a`: static archive output.
- `CSOURCES = $(srcdir)/tilde.c`, `OBJECTS = tilde.o`: default build only compiles `tilde.c`.
- Toolchain/config placeholders: `@CC@`, `@AR@`, `@RANLIB@`, `@CFLAGS@`, `@DEFS@`, `@CPPFLAGS@`, `@top_srcdir@`, `@BUILD_DIR@`.
- `INCLUDES` points to Bash top-level include trees (`include`, `lib`, repo root), coupling this library to Bash tree layout.
- `install` target installs archive into `$(libdir)` and updates index via `ranlib -t` when available.
- `documentation` delegates to `doc/` subdir makefile.

## Dependencies
- Build-time: C compiler + archiver + ranlib; generated `config.h` in `$(BUILD_DIR)`.
- Source dependency rule declares `tilde.o: tilde.h $(BASHINCDIR)/ansi_stdlib.h` and `$(BUILD_DIR)/config.h`.
- Optional doc build depends on `doc/Makefile` and texinfo tooling (indirectly).

## Integration Role
This file wires libtilde into the larger Bash/Readline build system via autoconf substitutions and shared flags. It is the entrypoint for packaging/installing `libtilde.a` in environments that build components separately.

## Risks
- Strong path assumptions to Bash top-level include structure can break out-of-tree or standalone builds.
- `README` indicates standalone builds need manual `shell.c` inclusion; default makefile omits it, so symbol resolution may fail if not linked with Bash-provided sh_* helpers.
- Legacy pattern rules and custom variable layering (`LOCAL_*`, `STYLE_CFLAGS`) can hide flag precedence issues.

## Study Notes
- Confirm whether current project ever builds `libtilde` standalone; if yes, patch `CSOURCES/OBJECTS` logic or add configure option.
- Check generated `Makefile` in build artifacts for actual `BUILD_DIR` and `libdir` values used by this repository.
