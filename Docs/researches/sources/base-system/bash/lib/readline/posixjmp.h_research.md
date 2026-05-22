# Research: sources/base-system/bash/lib/readline/posixjmp.h

## Purpose
Abstracts jump-buffer and longjmp APIs so Readline can choose signal-mask-preserving vs classic jump behavior.

## Important Symbols / Config
- `procenv_t`: alias to `sigjmp_buf` or `jmp_buf`.
- `setjmp_nosigs` / `setjmp_sigs`: normalized setup macros.
- `_rl_longjmp`, `sh_longjmp`: normalized non-local jump macros.
- Gate macro: `HAVE_POSIX_SIGSETJMP`.

## Dependencies
- `<setjmp.h>` and feature macros from `config.h`.

## Integration Role
Used by line-reading top-level loops (e.g., `readline.c`) for robust abort/timeout/signal unwinding.

## Risks
- Semantics differ if signal masks are not preserved (non-POSIX path), affecting tricky signal timing bugs.

## Study Notes
- Keep this included after `config.h`; behavior is compile-time selected.
