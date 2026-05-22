# Research: `sources/base-system/attr/examples/Makefile`

## Purpose
Minimal standalone build script for the `attr` example program `copyattr`. It provides a quick local compile path independent of the main autotools pipeline.

## Important Symbols / Config
- `CFLAGS = -g -Wall -I../include`
- `LDLIBS = -lattr`
- `PROGS = copyattr`
- Targets:
- `all`: builds `$(PROGS)` using make implicit rules.
- `clean`: removes generated binaries with `rm -f $(PROGS)`.

## Dependencies
- Compiler toolchain supporting C implicit rules (`cc`/`gcc` via `make` defaults).
- Local header search path `../include`.
- Runtime/link dependency on `libattr` (`-lattr`).

## Integration Role
Acts as a developer-facing example build entrypoint in `sources/base-system/attr/examples/`. Complements distribution metadata in `Makemodule.am` and builds the sample source `copyattr.c`.

## Risks / Caveats
- Relies on implicit make rules; behavior can vary slightly across environments.
- Hardcoded `-I../include` assumes directory layout and may fail if invoked from a different working structure.
- No install/test targets; only build/clean lifecycle is represented.

## Study Notes
- This file is intentionally small and educational rather than production-grade.
- The example links directly against `libattr`, reinforcing that `copyattr.c` demonstrates library API usage, not shelling out to system tools.
