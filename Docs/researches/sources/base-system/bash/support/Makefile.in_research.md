# Research: sources/base-system/bash/support/Makefile.in

## Purpose
Template makefile for the `support/` subtree. It primarily builds `man2html` using build-host compiler settings, and provides cleanup targets for generated helper artifacts.

## Important symbols/config
- Autoconf substitutions: `@top_srcdir@`, `@srcdir@`, `@BUILD_DIR@`, `@CC_FOR_BUILD@`, `@CFLAGS_FOR_BUILD@`, `@LDFLAGS_FOR_BUILD@`, `@EXEEXT@`.
- Build variables: `BASE_CCFLAGS`, `CCFLAGS_FOR_BUILD`, `LDFLAGS_FOR_BUILD`, `LIBS_FOR_BUILD`.
- Main target: `all: man2html$(EXEEXT)`.
- Object/source mapping: `SRC1=man2html.c`, `OBJ1=man2html.o`.
- Cleanup: `clean` removes binary and object; `distclean/maintainer-clean/mostlyclean` also remove `bash.pc` and `bashbug.sh`.

## Dependencies
- Requires a working C compiler for build machine (`CC_FOR_BUILD`).
- Includes from build and top source dirs (`-I${BUILD_DIR} -I${topdir}`).
- Links with `${LIBS_FOR_BUILD}`.

## Integration role
Acts as local build orchestration for support tooling invoked from top-level build. It ensures `man2html` exists for documentation transformations and cleans generated packaging/helper files.

## Risks
- Cross-build subtlety: uses build-compiler path, but include/lib substitutions must remain consistent with top-level configure output.
- `LIBS_FOR_BUILD = ${LIBS}` comment `# XXX` suggests potential over-linking or host/build mixing if configure is mis-set.

## Study notes
- Minimal target scope is intentional: comments note many support files exist but only `man2html` is built here.
- Good file to read first for understanding what in `support/` is active vs archival.
