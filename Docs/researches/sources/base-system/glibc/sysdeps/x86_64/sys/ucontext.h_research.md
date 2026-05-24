# Research: sources/base-system/glibc/sysdeps/x86_64/sys/ucontext.h

Source group: `group-003262-044d2f2c5b04`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/sys/ucontext.h`

### Purpose
Defines the x86_64 glibc user-context ABI types used for capturing/restoring execution state in signal handling and user-level context switching (`ucontext_t`, `mcontext_t`, FP state layout, and general-register indexing).

### Important symbols and configuration
- Feature-test gating:
  - `__USE_MISC` controls field naming via `__ctx(fld)` (`fld` vs `__fld`).
  - `__USE_GNU` enables `gregset_t` register index enum (`REG_R8` … `REG_CR2`).
- Core types/constants:
  - `greg_t` (`long long`) and `gregset_t[__NGREG]` with `__NGREG = 23` (`NGREG` under `__USE_MISC`).
  - `fpregset_t` is a pointer to `_libc_fpstate` (not embedded in `mcontext_t` directly).
- Register layout contracts:
  - `enum` register positions define stable array indices into `gregset_t` (e.g., `REG_RIP`, `REG_RSP`, `REG_RAX`).
- Floating-point/SIMD state:
  - `_libc_fpstate` matches 64-bit `FXSAVE`-style structure (`cwd/swd/...`, `_st[8]`, `_xmm[16]`, reserved tail).
- High-level context:
  - `mcontext_t`: general regs, fpregs pointer, reserved words.
  - `ucontext_t`: flags/link/stack, machine context, signal mask, inline `__fpregs_mem`, and `__ssp[4]`.

### Dependencies
- `<features.h>` for feature-test macros.
- `<bits/types.h>`, `<bits/types/sigset_t.h>`, `<bits/types/stack_t.h>` for fixed ABI scalar and POSIX type definitions.
- Implicitly coupled to kernel/userspace signal frame conventions and glibc sysdeps ABI rules for x86_64.

### Integration role
Acts as the architecture-specific definition behind `sys/ucontext.h` on x86_64, enabling:
- Signal handlers (especially `SA_SIGINFO`) to inspect machine state.
- Runtime/unwinder/debug tooling to interpret saved register/FP context.
- Userland context APIs (`getcontext`/`setcontext`/`makecontext` family where present/used) to exchange execution contexts.

### Risks / pitfalls
- ABI fragility: field order, sizes, and enum indices are externally consumed; changes can break debuggers, unwinders, and low-level runtimes.
- Feature macro mismatch can change visible member names (`gregs` vs `__gregs`), causing source-level incompatibilities.
- `fpregs` pointer semantics can mislead consumers into assuming by-value storage; actual inline backup is `__fpregs_mem` in `ucontext_t`.
- FP state reflects legacy `FXSAVE` layout; modern extended states (e.g., AVX-512 via XSAVE areas) are not modeled here directly.

### Study notes
- Treat this header as ABI contract, not just internal struct declarations.
- When reading signal-context code, map accesses through `REG_*` indices rather than hardcoded offsets.
- Compare with other arch `sysdeps/*/sys/ucontext.h` files to understand portability boundaries and per-arch register-set differences.


