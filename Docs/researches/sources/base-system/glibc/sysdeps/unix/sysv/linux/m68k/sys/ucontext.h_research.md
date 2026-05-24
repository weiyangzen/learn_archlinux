# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/m68k/sys/ucontext.h

Source group: `group-003108-a4515581ed8f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/m68k/sys/reg.h`

- **Purpose**: Defines m68k `ptrace` register index constants (`PT_*`) for accessing saved user registers as a 4-byte-word array.
- **Important symbols/configuration**:
  - General register slots: `PT_D1..PT_D7`, `PT_A0..PT_A6`, `PT_D0`, `PT_USP`, `PT_ORIG_D0`, `PT_SR`, `PT_PC`.
  - FPU slots: `PT_FP0..PT_FP7`, `PT_FPCR`, `PT_FPSR`, `PT_FPIAR`.
  - `__mcoldfire__` changes FPU register spacing (`PT_FPn` indices differ from non-ColdFire layout).
  - Enum values are mirrored with `#define PT_* PT_*` macros for preprocessor-level consumers.
- **Dependencies**: No includes; architecture/compiler macros (`__mcoldfire__`) and Linux m68k ptrace ABI expectations.
- **Integration role**: ABI contract header for debuggers/tracers and low-level tools that index kernel-exposed register sets.
- **Risks**:
  - Hard-coded indices are ABI-sensitive; mismatch with kernel layout breaks debugging/tracing correctness.
  - ColdFire/non-ColdFire split is easy to misuse if build target macro is wrong.
- **Study notes**:
  - Compare these indices with `sys/user.h` struct field order and kernel `pt_regs`/FPU context definitions when validating tooling.
  - The comment explicitly frames 4-byte integer indexing; consumers must not reinterpret as byte offsets without conversion.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/m68k/sys/ucontext.h`

- **Purpose**: Defines System V ABI-style user context types for m68k (`gregset_t`, `fpregset_t`, `mcontext_t`, `ucontext_t`) used by signal/context-switch APIs.
- **Important symbols/configuration**:
  - `greg_t` is `int`; `__NGREG` is `18`; `gregset_t` is fixed-size register array.
  - Under `__USE_MISC`, register indices `R_D0..R_D7`, `R_A0..R_A7`, aliases `R_SP = 15`, plus `R_PC`, `R_PS`.
  - `__ctx` macro controls public vs internal field naming (`fld` vs `__fld`) based on `__USE_MISC`.
  - `fpregset_t` contains control fields (`f_pcr`, `f_psr`, `f_fpiaddr`) and `f_fpregs[8][2]` for ColdFire vs `[8][3]` otherwise.
  - `mcontext_t` carries `version`, `gregs`, `fpregs`; `MCONTEXT_VERSION` is `2` (`__USE_MISC` only).
  - `ucontext_t` includes flags, link, stack, machine context, large reserved area, and signal mask.
- **Dependencies**:
  - `<features.h>`, `<bits/types/sigset_t.h>`, `<bits/types/stack_t.h>`.
  - Feature-test macro behavior (`__USE_MISC`) and target macro (`__mcoldfire__`).
- **Integration role**: Core libc/kernel boundary type definitions for signal delivery, `getcontext`/`setcontext`-style operations, and unwinding/runtime state capture.
- **Risks**:
  - Layout/size changes are ABI-breaking; reserved region and versioning imply strict backward compatibility constraints.
  - `__USE_MISC` alters exposed names; code mixing feature-test macro settings can hit naming/portability issues.
  - ColdFire FPU array shape difference can cause serialization or copy bugs if assumed uniform.
- **Study notes**:
  - Track exact register ordering when mapping between `gregset_t` indices and ptrace/user structs.
  - `R_A7` and `R_SP` alias is intentional and important for stack-pointer handling across codebases.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/m68k/sys/user.h`

- **Purpose**: Defines legacy/user-struct views (`struct user`, register/FPU structs) mainly for debugger integration; file explicitly warns it is for GDB-oriented use.
- **Important symbols/configuration**:
  - `struct user_regs_struct`: ordered scalar register snapshot including data/address regs, `usp`, `orig_d0`, status/program counter, and format/vector fields.
  - `struct user_m68kfp_struct`: FPU registers (`fpregs[8*3]`) plus control words (`fpcntl[3]`).
  - `struct user`: wraps register state plus process layout metadata (`u_tsize`, `u_dsize`, `u_ssize`, `start_code`, `start_stack`, etc.).
  - Constants/macros: `NBPG 4096`, `UPAGES 1`, `HOST_TEXT_START_ADDR`, `HOST_STACK_END_ADDR`.
- **Dependencies**: Standalone definitions; implicitly tied to m68k Linux debug ABI and debugger expectations.
- **Integration role**: Compatibility interface for debugger tooling (not general application ABI), likely used with ptrace/core-file style workflows.
- **Risks**:
  - Header itself cautions against general use; treating it as stable app-facing ABI is unsafe.
  - Mixed-width fields (`short`, `long`, pointer-like integers) are layout-sensitive; cross-toolchain assumptions can corrupt interpretation.
  - Potential divergence risk versus modern kernel internals if consumers assume strict identity.
- **Study notes**:
  - Use this with debugger-focused code paths; prefer modern kernel/libc tracing interfaces elsewhere.
  - Validate `HOST_STACK_END_ADDR` math assumptions (`u_ssize * NBPG`) when interpreting memory maps.

