# Research: sources/base-system/bash/lib/glob/Makefile.in

## Purpose
`Makefile.in` defines how Bash’s glob library (`libglob.a`) is built, cleaned, and documented from autotools-substituted variables. It is the build integration layer between this sublibrary and the top-level Bash build.

## Important symbols/config
- `LIBRARY_NAME = libglob.a` is the build artifact.
- `CSOURCES` includes `glob.c`, `strmatch.c`, `smatch.c`, `gmisc.c`, `xmbsrtowcs.c`.
- `LOOP_FILES` lists template-included C fragments: `glob_loop.c`, `gm_loop.c`, `sm_loop.c`.
- `CCFLAGS` aggregates profile flags, preprocessor defines, include paths, style/local/compiler flags.
- `BUILD_DIR`-based dependencies (`config.h`, `pathnames.h`) tie this directory to generated top-level configuration.

## Dependencies
- Toolchain: `CC`, `AR`, `RANLIB`, `MAKE`, shell utilities (`rm`, `cp`, `mv`).
- Bash include roots: `include/`, top-level headers (`shell.h`, `xmalloc.h`, etc.).
- Doc subdir makefile for `documentation`/`clean` cascades.

## Integration role
- Produces reusable static library consumed by the Bash executable build.
- Encodes explicit object dependencies, including generated headers and template-include relationships.
- Preserves portability via generic `.c.o` rule and fallback dependency rules for deficient `make` implementations.

## Risks
- Template inclusion (`*.c` included into other `.c`) can confuse tooling and dependency generation.
- Build correctness depends on generated files in `${BUILD_DIR}`; stale generated headers can cause subtle ABI/behavior drift.
- Portability branches increase maintenance surface across platforms.

## Study notes
- The `glob.o: glob_loop.c`, `gmisc.o: gm_loop.c`, `smatch.o: sm_loop.c` dependency lines are key: these are compile-time code-generation patterns, not standalone translation units.
- `GX_*` and `FNM_*` behavior is distributed across several source files; this Makefile is the map of that split.
