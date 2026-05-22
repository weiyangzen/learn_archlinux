# Research: `sources/base-system/bash/bashjmp.h`

## Purpose
Wraps jump-buffer types and declares shell-wide longjmp environments plus jump reason codes.

## Important symbols/config
- Global jump environments: `top_level`, `subshell_top_level`, `return_catch`, `wait_intr_buf`.
- Control flag: `no_longjmp_on_fatal_error`.
- Macros: `SHFUNC_RETURN()`, `COPY_PROCENV(...)`.
- Jump reason constants: `NOT_JUMPED`, `FORCE_EOF`, `DISCARD`, `EXITPROG`, `ERREXIT`, `SIGEXIT`, `EXITBLTIN`.

## Dependencies
- `posixjmp.h` abstraction and underlying `sh_longjmp`/`procenv_t` types.

## Integration role
Defines non-local control-flow protocol used by parser/evaluator/builtins for error unwinding and command termination.

## Risks
- Non-local jumps bypass normal stack cleanup; misuse can leak resources or violate invariants.
- Jump reason contract must stay synchronized with callers and handlers.

## Study notes
- Trace `jump_to_top_level` call sites with these constants when debugging abrupt control transfers.
