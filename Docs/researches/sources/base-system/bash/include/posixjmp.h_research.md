# Research: sources/base-system/bash/include/posixjmp.h

## Purpose
Normalizes non-local jump APIs so Bash can switch between POSIX signal-preserving `sigsetjmp/siglongjmp` and classic `setjmp/longjmp`.

## Important Symbols / Config
- Include guard: `_POSIXJMP_H_`.
- Type alias:
  - `procenv_t` -> `sigjmp_buf` when `HAVE_POSIX_SIGSETJMP`.
  - `procenv_t` -> `jmp_buf` otherwise.
- Jump macros:
  - `setjmp_nosigs`, `setjmp_sigs`
  - `_rl_longjmp`, `sh_longjmp`

## Dependencies
- Includes `<setjmp.h>`.
- Requires `config.h` ordering discipline (commented explicitly).

## Integration Role
Shared jump abstraction for shell error unwinding and readline interaction without scattering conditional code.

## Risks
- Incorrect compile-time detection of `HAVE_POSIX_SIGSETJMP` could change signal-mask semantics and create subtle runtime bugs.

## Study Notes
- Macro indirection intentionally centralizes signal-mask behavior policy.
