# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/sys/ucontext.h

Source group: `group-003083-633d0f77f491`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/sys/elf.h`
- **Purpose**: ARM/Linux `sys/elf.h` compatibility shim in glibc; explicitly marked obsolete.
- **Important symbols/configuration**:
  - Include guard `_SYS_ELF_H`.
  - Compile-time `#warning`: “This header is obsolete; use `<sys/procfs.h>` instead.”
  - Sole functional action: `#include <sys/procfs.h>`.
- **Dependencies**: Direct dependency on `<sys/procfs.h>`; no local types/macros defined.
- **Integration role**: Backward-compatibility include path for old consumers that still include `<sys/elf.h>`.
- **Risks**:
  - Warning noise can break strict `-Werror` builds.
  - Any legacy code relying on this path may hide needed migration to `<sys/procfs.h>`.
- **Study notes**:
  - Treat as deprecation bridge, not API surface.
  - Follow usage sites to migrate includes and reduce warning exposure.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/sys/ptrace.h`
- **Purpose**: ARM-specific `ptrace` request constants and aliases for debugger/tracer interaction on Linux.
- **Important symbols/configuration**:
  - `enum __ptrace_request` defines request codes (classic ops like `PTRACE_TRACEME`, `PTRACE_PEEK*`, attach/detach, reg access, syscall-stop control, seccomp and rseq-related ops).
  - Legacy `PT_*` aliases mapped to `PTRACE_*` values for compatibility.
  - Newer event/configuration opcodes in `0x4200+` range (`PTRACE_SETOPTIONS`, `PTRACE_GETSIGINFO`, `PTRACE_GETREGSET`, `PTRACE_SEIZE`, etc.).
  - Self-referential `#define PTRACE_FOO PTRACE_FOO` macros appear to ensure macro visibility even when enum constants exist.
- **Dependencies**:
  - `<features.h>`, `<bits/types.h>`, and shared definitions from `<bits/ptrace-shared.h>`.
  - C linkage wrappers via `__BEGIN_DECLS` / `__END_DECLS`.
- **Integration role**:
  - Arch ABI binding layer between user-space debuggers/tools (gdb/strace-like) and Linux ARM kernel ptrace ABI.
  - Complements shared ptrace bits with ARM-specific request coverage.
- **Risks**:
  - ABI fragility: numeric request codes must exactly match kernel ABI.
  - Tooling portability issues: some requests are ARM-legacy/specialized (WMMX/Crunch/VFP/HBP/FDPIC) and may be unavailable on many systems.
  - Potential confusion from identity macros and duplicate-looking names.
- **Study notes**:
  - Cross-check with kernel UAPI `ptrace.h` for value alignment.
  - Separate “generic Linux ptrace” from ARM-historic extensions when documenting supported features.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/sys/ucontext.h`
- **Purpose**: Defines ARM System V user context structures for signal handling and user-level context switching (`ucontext_t`/`mcontext_t`).
- **Important symbols/configuration**:
  - Feature-gated field naming via `__ctx(fld)`:
    - `__USE_MISC`: public field names.
    - otherwise prefixed internal names (`__fld`).
  - Under `__USE_MISC`:
    - `greg_t`, `NGREG` (`18`), `gregset_t`, register indices `REG_R0..REG_R15`.
    - `_libc_fpstate` / `fpregset_t` legacy FPU layout.
  - `mcontext_t` stores core ARM registers and fault metadata.
  - `ucontext_t` contains flags, link, stack, machine context, signal mask, and aligned `uc_regspace[128]` for extra register storage.
- **Dependencies**:
  - `<features.h>`, `<bits/types/sigset_t.h>`, `<bits/types/stack_t.h>`.
  - Relies on libc feature-test macro configuration.
- **Integration role**:
  - Core ABI contract for signal frame/context APIs (`getcontext`/`setcontext` family, signal handlers with `ucontext`).
  - Bridges kernel-delivered machine state to user-space runtime and debugging/unwinding logic.
- **Risks**:
  - Layout/packing/alignment are ABI-critical; any mismatch breaks signal/context restoration.
  - Coprocessor register handling is intentionally partial/indirect (`uc_regspace` or stack), so consumers must not assume full FP/SIMD state in `mcontext_t`.
  - Feature-test macro differences can change visible field names and break source compatibility.
- **Study notes**:
  - Map `mcontext_t` members against kernel signal frame definitions for exact correspondence.
  - Document which register state is guaranteed vs best-effort/auxiliary.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/sys/user.h`
- **Purpose**: Legacy ARM `sys/user.h` structures primarily for GDB/core-file interactions, explicitly not general-purpose API.
- **Important symbols/configuration**:
  - Prominent comment restricts intended use to GDB.
  - `struct user_fpregs`: legacy FP register bitfield representation.
  - `struct user_regs`: `uregs[18]` general register array.
  - `struct user`: aggregate with register state, segment sizes, code/stack starts, signal/core metadata, debug regs, and helper pointers (`u_ar0`, `u_fp0`) for debugger location logic.
- **Dependencies**: Self-contained type declarations; no includes in this header.
- **Integration role**:
  - Historical debugger/core-dump compatibility ABI surface.
  - Enables tools expecting old Linux ARM user/core structures to parse/register-map state.
- **Risks**:
  - Not stable for application logic; comments warn against non-debugger use.
  - Contains legacy fields/pointers that may not map cleanly to modern kernels/toolchains.
  - Bitfield-based FP layout can be compiler/ABI-sensitive if misused outside intended context.
- **Study notes**:
  - Treat as “debug-format compatibility” rather than runtime programming interface.
  - Prefer modern procfs/ptrace/ucontext interfaces for new code; keep this for compatibility parsing only.

