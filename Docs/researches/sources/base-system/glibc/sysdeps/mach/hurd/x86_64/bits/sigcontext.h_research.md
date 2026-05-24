# Research: sources/base-system/glibc/sysdeps/mach/hurd/x86_64/bits/sigcontext.h

Source group: `group-002805-d0395d9d6e36`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/x86_64/bits/sigcontext.h`

### Purpose
Defines GNU Hurd x86_64 machine-dependent `struct sigcontext`, the saved/restored thread state used by signal delivery/return paths. It also exposes legacy non-POSIX signal “code” constants (deprecated in favor of `SA_SIGINFO`).

### Important symbols and configuration
- Include guard: `_BITS_SIGCONTEXT_H`.
- Direct-include protection:
  - Errors unless included via `<signal.h>` or `<sys/ucontext.h>`.
- Core type:
  - `struct sigcontext` with:
    - Machine-independent fields: `sc_onstack`, `sc_mask`, reply/interrupt Mach ports, `sc_error`.
    - Register image fields (`sc_r8`..`sc_rip`, `sc_cs`, `sc_rfl`, `sc_ursp`, `sc_ss`) arranged to match Mach thread state ABI.
    - FPU/X87 state fields (`sc_fpkind`, `sc_fpused`, `sc_fpsave`, `sc_fpregs`, `sc_fpexcsr`) and extended state pointer/size (`xstate`, `xstate_size`).
- ABI correspondence aliases:
  - `#define sc_i386_thread_state sc_r8`
  - `#define sc_i386_float_state sc_fpkind`
- BSD compatibility aliases:
  - `sc_sp`, `sc_fp`, `sc_pc`, `sc_ps`.
- Legacy signal code macros:
  - `FPE_*`, `ILL_*`, `DBG_*` (explicitly marked deprecated/non-portable).

### Dependencies
- `<bits/types/__sigset_t.h>` for `__sigset_t`.
- `<mach/machine/fp_reg.h>` for FP structs/types (`i386_fp_save`, `i386_fp_regs`, `i386_xfloat_state`).
- Implicit ABI dependency on Mach/Hurd thread-state layouts (`i386_thread_state`, `i386_float_state`) and trampoline logic.

### Integration role
- Serves as the ABI contract between Hurd signal trampolines/kernel interfaces and user-space handlers.
- Comment notes `trampoline.c` relies on exact layout equivalence; this header is part of that coupling.
- Bridges POSIX signal handling API with Mach-specific state and RPC interruption metadata (`sc_reply_port`, `sc_intr_port`).

### Risks / fragility
- **Layout fragility:** padding fields (`sc_pad1`, `sc_pad2`) and field order are critical; accidental reordering/packing breaks ABI and signal unwinding.
- **Cross-arch naming debt:** x86_64 struct intentionally mirrors `i386_*` state names; easy to misread and “clean up” incorrectly.
- **Legacy handler interface risk:** 3-arg handler code values are non-portable; consumers using `FPE_*`/`ILL_*`/`DBG_*` may be incompatible with modern POSIX expectations.
- **State pointer safety:** `xstate`/`xstate_size` correctness is required for extended FP state handling; misuse could corrupt restore paths.

### Study notes
- Treat this file as ABI-locked: verify offsets/sizes before any modification.
- If studying signal flow, read alongside Hurd signal trampoline implementation and Mach thread-state definitions to confirm exact binary mapping assumptions.
- Prefer `SA_SIGINFO`-based semantics in higher-level code; legacy code constants are compatibility artifacts.

