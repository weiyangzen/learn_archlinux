# Research: sources/base-system/acl/examples/Makefile

## Purpose
Local build script for ACL example programs. It compiles small demonstration binaries against `libacl` without requiring the full project build system.

## Important Symbols/Config
- `CFLAGS = -g -Wall -I../include`: enables debug symbols, warnings, and includes ACL headers from the adjacent include tree.
- `LDFLAGS = -lacl`: links executables to ACL library.
- `PROGS = get-acl copy-acl set-acl copyperm`: explicit example targets.
- `all` target builds all programs.
- `clean` removes generated binaries only.

## Dependencies
- System C compiler and `make`.
- ACL development headers and shared/static library (`libacl`).
- Relative include directory `../include` expected to exist in source layout.

## Integration Role
Acts as a standalone developer/testing convenience for example code under `sources/base-system/acl/examples`, independent of autotools packaging.

## Risks
- Hardcoded include path may fail when examples are moved or built from different working contexts.
- Uses `LDFLAGS` for library linkage; some toolchains expect libraries in `LDLIBS`, which can reduce portability.
- No install/test targets, so behavior verification is manual.

## Study Notes
- Minimal build logic intentionally avoids complexity.
- Program list matches the example C files and can be used as a quick map of sample capabilities.
