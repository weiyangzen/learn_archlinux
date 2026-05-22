# Research: sources/base-system/bash/lib/malloc/Makefile.in

## Purpose
Autoconf-templated Makefile for building Bash's `libmalloc.a` either as full allocator (`malloc`) or stub variant (`stubmalloc`).

## Important Symbols / Config
- Substitutions: `@CC@`, `@CFLAGS@`, `@MALLOC_SRC@`, `@ALLOCA@`, `@BUILD_DIR@`.
- Targets: `malloc`, `stubmalloc`, `alloca`, cleaning targets.
- Object sets: `MALLOC_OBJS = malloc.o $(ALLOCA) trace.o stats.o table.o watch.o`.
- Includes debug/intl headers via `INCLUDES`, `LIBINTL_H`, `bashintl.h` dependencies.

## Dependencies
Depends on generated `config.h`, top-level include directories, and source modules `malloc.c`, `trace.c`, `stats.c`, `table.c`, `watch.c`, plus selected alloca implementation.

## Integration Role
Defines how this allocator library is assembled and whether Bash links real allocator logic or a stub, controlling runtime memory subsystem behavior.

## Risks
- Misconfigured `@ALLOCA@`/`@MALLOC_SRC@` can silently build wrong implementation.
- Broad compiler flag aggregation (`CCFLAGS`) can introduce platform-specific behavior differences.

## Study Notes
Good entry point for build wiring: follow this file to map allocator feature modules and conditional build paths.
