# Research: `sources/base-system/bash/bashansi.h`

## Purpose
Compatibility header that normalizes basic ANSI/C environment assumptions across compilers and platforms.

## Important symbols/config
- Conditional includes for `string.h`, `strings.h`, `stdlib.h` (or fallback `ansi_stdlib.h`).
- `bool` compatibility fallback when compiler/headers lack C bool support.
- `NULL` and `offsetof` fallback definitions.

## Dependencies
- Build probes from `config.h` (`HAVE_*` feature macros).

## Integration role
Widely included low-level header to keep Bash source portable across older or nonconforming toolchains.

## Risks
- Global macro/type fallbacks can conflict with unusual system headers if include order is changed.

## Study notes
- Verify this header is included after `config.h` in units that depend on probe-driven includes.
