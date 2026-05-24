# Research: sources/base-system/glibc/sysdeps/i386/sys/ucontext.h

Source group: `group-002725-f92ceecb9914`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/i386/sys/ucontext.h`

### Purpose
Defines the i386 System V ABI-compatible user context types used for context capture/switching and signal frame state representation (`ucontext_t`, `mcontext_t`, register/FPU layouts). This is architecture-specific ABI surface for libc/kernel/user-space interop.

### Important Symbols / Configuration
- `greg_t` and `gregset_t[__NGREG]`: integer general-register type and register array container.
- `__NGREG` (`NGREG` when `__USE_MISC`): fixed register count (`19`).
- `enum REG_*` (under `__USE_MISC`): stable indices into `gregset_t`, including segment regs, GPRs, trap/error, `EIP`, `EFL`, user `ESP`, etc.
- `fpregset_t`: FPU state container with unioned views:
  - `fpchip_state` (`state[27]`, `status`)
  - `fp_emul_space` (`fp_emul[246]`, `fp_epad[2]`)
  - raw `f_fpregs[62]`
  - plus `f_wregs[33]`
- `mcontext_t`: full machine context (`gregs` + `fpregs`).
- `ucontext_t`: user context record:
  - `uc_flags`, `uc_link`, `uc_sigmask`, `uc_stack`, `uc_mcontext`, `__glibc_reserved1[5]`.
- Feature-test macro behavior:
  - `__USE_MISC` controls public naming of fields/tags via `__ctx` / `__ctxt` and exposes `REG_*`, `NGREG`.

### Dependencies
- `<features.h>` for feature-test macros.
- `<bits/types/sigset_t.h>` for `sigset_t`.
- `<bits/types/stack_t.h>` for `stack_t`.
- Implicit dependency on i386 ABI/kernel signal frame expectations (layout stability critical).

### Integration Role
- Consumed by APIs and mechanisms that operate on execution contexts/signals (e.g., signal handlers receiving `ucontext_t`, and context-manipulation facilities).
- Bridges architecture register layout to higher-level libc interfaces while preserving binary compatibility.
- Part of `sysdeps/i386`, so selected only for 32-bit x86 builds.

### Risks / Fragility
- **ABI break risk**: field order/size/index constants must remain stable.
- **Arch lock-in**: semantics/layout are i386-specific; incorrect cross-arch assumptions cause bugs.
- **Feature-macro variance**: code relying on exact field names may break if compiled with different feature-test settings.
- **Low-level correctness**: register index misuse (`REG_*`) can silently corrupt state handling.

### Study Notes
- Treat this header as ABI contract, not a refactor target.
- When reading signal/context code, map accesses through `REG_*` indices rather than hardcoded numbers.
- Compare with other arch `sys/ucontext.h` files to understand portability boundaries and why arch-conditional handling is required.

