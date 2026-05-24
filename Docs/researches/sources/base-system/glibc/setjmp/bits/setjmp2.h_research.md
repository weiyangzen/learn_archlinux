# Research: sources/base-system/glibc/setjmp/bits/setjmp2.h

Source group: `group-002577-450c61ecc641`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/setjmp/bits/setjmp2.h`

### Purpose
Provides fortified/checking declarations for `longjmp`-family functions in glibc internals, ensuring calls are routed to `__longjmp_chk` (a sanity-checking implementation) rather than unchecked variants.

### Important symbols and configuration
- Include gate:
  - Requires `_SETJMP_H`; otherwise hard error (`Never include <bits/setjmp2.h> directly`).
- Redirect path (`#ifdef __REDIRECT_NTH`):
  - Declares redirected `longjmp`, `_longjmp`, `siglongjmp` to `__longjmp_chk` using `__REDIRECT_NTHNL(...)`.
  - All marked `__attribute__((__noreturn__))`.
- Fallback path (`#else`):
  - Declares `__longjmp_chk(...)` with `__THROWNL` and `__noreturn__`.
  - Macro aliases:
    - `#define longjmp __longjmp_chk`
    - `#define _longjmp __longjmp_chk`
    - `#define siglongjmp __longjmp_chk`

### Dependencies
- Relies on prior inclusion of `<setjmp.h>` for:
  - `_SETJMP_H`
  - `struct __jmp_buf_tag`
  - redirect/throw macros like `__REDIRECT_NTH`, `__REDIRECT_NTHNL`, `__THROWNL`.
- Depends on compiler support for GNU attributes and glibc macro infrastructure.

### Integration role
- Sits in glibc `bits/` layering as an internal architecture/config-specific helper included via public `<setjmp.h>`.
- Ensures consistent API surface (`longjmp` names) while enforcing checked runtime behavior through symbol redirection or macro substitution.

### Risks and caveats
- Macro remapping in fallback mode can affect debugging/symbol expectations.
- Incorrect direct inclusion (without `<setjmp.h>`) fails compilation by design.
- Behavior depends on whether redirect macros are available, so declaration style differs by toolchain/config.

### Study notes
- Compare with corresponding `setjmp.h` inclusion flow to see when this header is activated.
- Track where `__longjmp_chk` is implemented to understand what sanity checks are enforced.
- Review how fortify/hardening build options influence use of this header in libc consumers.

