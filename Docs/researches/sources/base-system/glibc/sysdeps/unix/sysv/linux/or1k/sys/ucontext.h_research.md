# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/or1k/sys/ucontext.h

Source group: `group-003139-f9c7e28e287d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/or1k/sys/ucontext.h`

### Purpose
Defines OpenRISC (`or1k`) Linux user-context ABI types used for user-space context/signal state handling in glibc:
- `mcontext_t`: machine register snapshot
- `ucontext_t`: full user-level execution context (stack, signal mask, link, machine state)

This is architecture-specific support for System V-style context switching/signal frame representation.

### Important symbols and configuration
- `__NGREG` = `32`: count of general-purpose registers for OR1K.
- `NGREG`: exposed alias only when `__USE_MISC` is enabled (feature-test behavior).
- `mcontext_t` fields:
  - `__gprs[__NGREG]`: general registers
  - `__pc`: program counter
  - `__sr`: status register
  - `__fpcsr`: floating-point control/status register
- `ucontext_t` fields:
  - `__uc_flags`: context flags
  - `uc_link`: successor context pointer
  - `uc_stack`: `stack_t` for active stack metadata
  - `uc_mcontext`: embedded machine context
  - `uc_sigmask`: blocked-signal set (`sigset_t`)

### Dependencies
- `<features.h>` for feature-test macro gating (`__USE_MISC`).
- `<bits/types/sigset_t.h>` and `<bits/types/stack_t.h>` for ABI-consistent type definitions.

### Integration role
Serves as the OR1K-specific `sys/ucontext.h` contract consumed by code paths involving:
- signal handling context frames
- user-level context APIs (`getcontext`/`setcontext`/swap-like mechanisms where available)
- debuggers/runtime tooling expecting glibc-compatible context layouts

It must remain ABI-stable with kernel/userland expectations for this architecture.

### Risks
- Layout changes (field order/type width) would risk ABI breakage.
- `unsigned long int` width assumptions are architecture/ABI sensitive.
- `__USE_MISC` gating can hide `NGREG` unexpectedly if feature macros differ across builds.
- Any mismatch with kernel signal frame conventions could corrupt context restore behavior.

### Study notes
- This header is minimal and intentionally direct: it encodes register/state shape, not behavior.
- Compare with other arch `sys/ucontext.h` variants to understand cross-arch ABI differences.
- Verify how OR1K kernel signal frame maps onto `mcontext_t` when auditing low-level runtime behavior.

---

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/or1k/sys/user.h`

### Purpose
Stub placeholder file; explicitly states it is not needed functionally but exists because tools like GDB may attempt to include `sys/user.h`.

### Important symbols and configuration
- No types, macros, or declarations are defined.

### Dependencies
- None in this file.

### Integration role
Compatibility shim in header search paths to satisfy external tooling/include expectations without providing OR1K-specific `sys/user.h` content.

### Risks
- If consumers expect real definitions from `sys/user.h`, this stub will not satisfy them.
- Silent include success may mask missing architecture-specific debug/user structures until later compile/use points.

### Study notes
- Presence indicates pragmatic toolchain compatibility handling in glibc sysdeps.
- Useful to track when debugging include-resolution behavior for OR1K builds.

