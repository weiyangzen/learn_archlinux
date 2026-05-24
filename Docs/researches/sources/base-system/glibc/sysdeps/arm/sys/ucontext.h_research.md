# Research: sources/base-system/glibc/sysdeps/arm/sys/ucontext.h

Source group: `group-002675-fa365d42112e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/arm/sys/ucontext.h`

### Purpose
Defines the ARM-specific `ucontext` ABI-facing types used to represent user-space execution context (register state, signal mask, stack, chaining link) for context switching/signal handling interfaces.

### Important symbols and configuration
- `greg_t` = `int`; general register scalar type.
- `__NGREG` (`16`) and optional `NGREG` (`__USE_MISC`): count of ARM general registers.
- `gregset_t`: fixed array of 16 general registers.
- Register index enum (`R0` ... `R15`) under `__USE_MISC`, mapping symbolic names to `gregset_t` indices.
- `fpregset_t`: currently empty struct in this header (no detailed FP register layout exposed here).
- `mcontext_t`:
  - `gregs`/`__gregs` (via `__ctx` macro)
  - `fpregs`/`__fpregs`
- `ucontext_t` fields:
  - `uc_flags`/`__uc_flags` (name depends on `__USE_MISC`)
  - `uc_link`, `uc_sigmask`, `uc_stack`, `uc_mcontext`
  - `__glibc_reserved1[5]` reserved ABI space
- `__ctx(fld)` macro: toggles public vs internal field names based on feature profile (`__USE_MISC`).

### Dependencies
- `<features.h>` for feature-test macro behavior (`__USE_MISC`).
- `<bits/types/sigset_t.h>` for `sigset_t`.
- `<bits/types/stack_t.h>` for `stack_t`.
- Tied to ARM sysdeps layout under glibc (`sysdeps/arm/...`).

### Integration role
- Provides architecture-specific structure layout expected by libc APIs and kernel/user signal-context interop paths.
- Consumed by code that inspects/restores machine context (`mcontext_t`/`ucontext_t`) in signal and user-level context-switch scenarios.
- Field naming compatibility layer (`__ctx`) helps preserve external API expectations while supporting internal naming rules.

### Risks / caveats
- ABI sensitivity: changing field order, sizes, or register indexing would break compatibility.
- `greg_t` as `int` and fixed 16-register model must match ARM ABI expectations; cross-arch assumptions are unsafe.
- Empty `fpregset_t` means FP state handling is not described here; users expecting FP register detail from this header may mis-handle context.
- Conditional naming (`__USE_MISC`) can cause source-level portability surprises if code relies on one naming form.

### Study notes
- Compare with other arch `sys/ucontext.h` variants to understand what is ARM-specific vs generic pattern.
- Track where `ucontext_t` is populated/restored in glibc signal/context code to confirm practical use of reserved fields and FP placeholder.
- Note distinction between API exposure (`__USE_MISC`) and ABI layout: names may vary, layout must remain stable.

