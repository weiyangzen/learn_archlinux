# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/sys/ucontext.h

Source group: `group-003066-5990148ff694`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/sys/elf.h`
- **Purpose:** Compatibility shim for legacy `sys/elf.h` includes on Linux/AArch64 in glibc.
- **Important symbols/config:**
  - Emits compile-time `#warning`: header is obsolete; prefer `<sys/procfs.h>`.
  - Only behavior is `#include <sys/procfs.h>`.
- **Dependencies:** `sys/procfs.h`.
- **Integration role:** Keeps old code building while steering consumers to the modern procfs-based definitions.
- **Risks:**
  - Builds with `-Werror` may fail because of the deliberate warning.
  - New code depending on this header prolongs technical debt.
- **Study notes:** Treat this as a deprecation bridge, not a source of canonical ELF/process register interfaces.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/sys/ptrace.h`
- **Purpose:** AArch64/Linux glibc `ptrace` request constants and API-facing request type.
- **Important symbols/config:**
  - `enum __ptrace_request` defines classic and modern requests (`PTRACE_TRACEME` … `PTRACE_GET_SYSCALL_USER_DISPATCH_CONFIG`).
  - Provides legacy `PT_*` aliases.
  - Explicit `#undef` block avoids collisions when kernel ptrace macros were already included.
  - Includes `bits/ptrace-shared.h` for shared option/event structures/constants.
- **Dependencies:** `<features.h>`, `<bits/types.h>`, `<bits/ptrace-shared.h>`.
- **Integration role:** User-space ABI contract for debuggers, tracers, seccomp/rseq inspection tooling on AArch64.
- **Risks:**
  - Numeric request codes are kernel-ABI coupled; mismatch with running kernel support yields runtime `EINVAL`-style failures.
  - Self-referential `#define PTRACE_* PTRACE_*` pattern is non-obvious and can confuse static tooling/readers.
  - Availability is architecture and kernel-version sensitive (e.g., MTE-tag related operations).
- **Study notes:** Read together with `bits/ptrace-shared.h` and kernel UAPI ptrace docs to separate glibc exposure from kernel feature availability.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/sys/ucontext.h`
- **Purpose:** System V ABI-style user context/machine context definitions for AArch64 (signals, context switching, unwinding-related consumers).
- **Important symbols/config:**
  - `mcontext_t` with core CPU state: fault address, `regs[31]`, `sp`, `pc`, `pstate`.
  - `mcontext_t.__reserved[4096]` (16-byte aligned) for extension records (FP/SIMD and other architectural state).
  - `ucontext_t` includes flags, link, stack, signal mask, and machine context.
  - `__ctx(fld)` macro renames fields based on `__USE_MISC` (`fld` vs `__fld`) for namespace compatibility.
  - Under `__USE_MISC`, imports procfs register typedefs (`greg_t`, `gregset_t`, `fpregset_t`).
- **Dependencies:** `<features.h>`, `<bits/types/sigset_t.h>`, `<bits/types/stack_t.h>`, and optionally `<sys/procfs.h>`.
- **Integration role:** Defines the in-memory context layout used by signal/ucontext APIs and by low-level runtime components handling saved CPU state.
- **Risks:**
  - Layout is ABI-critical; field/order/alignment assumptions must match kernel signal frame conventions.
  - `__USE_MISC` changes exposed names/types, so mixed feature-test macro builds can break source compatibility.
- **Study notes:** Cross-check against AArch64 `sigcontext` kernel UAPI when reasoning about `__reserved` extension parsing.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/sys/user.h`
- **Purpose:** Exposes AArch64 user register structures traditionally used by ptrace/core-dump/debug tooling interfaces.
- **Important symbols/config:**
  - `struct user_regs_struct`: `regs[31]`, `sp`, `pc`, `pstate`.
  - `struct user_fpsimd_struct`: `vregs[32]` (`__uint128_t` lanes), `fpsr`, `fpcr`.
- **Dependencies:** Relies on compiler support for `__uint128_t`; otherwise minimal and self-contained.
- **Integration role:** Data-shape contract for debugger/introspection code handling GPR and FP/SIMD register snapshots.
- **Risks:**
  - ABI/layout assumptions are architecture-specific; unsafe casting or wrong packing assumptions can corrupt interpretation.
  - Does not describe newer optional architectural states beyond base FP/SIMD (those may live in extensible/context records elsewhere).
- **Study notes:** Use with ptrace regset paths and signal context definitions to map full thread state coverage boundaries.

