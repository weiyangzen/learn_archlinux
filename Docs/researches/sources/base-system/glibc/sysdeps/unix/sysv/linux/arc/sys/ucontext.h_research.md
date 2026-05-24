# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/arc/sys/ucontext.h

Source group: `group-003078-855ddd991569`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/arc/sys/cachectl.h`

- **Purpose:** ARC/Linux glibc wrapper header for cache control API, exposing `cacheflush()` and importing kernel-defined cache operation bits.
- **Important symbols/configuration:** Include guard `_SYS_CACHECTL_H`; `#include <asm/cachectl.h>` for op flags; `cacheflush(void *__addr, int __nbytes, int __op)` declaration is gated by `__USE_MISC`; `__BEGIN_DECLS`/`__END_DECLS` for C++ compatibility.
- **Dependencies:** `features.h` (feature-test macros and declaration helpers), Linux UAPI arch header `asm/cachectl.h`.
- **Integration role:** User-space ABI surface for ARC-specific cache maintenance calls, expected by low-level runtime/JIT/self-modifying-code paths that must synchronize I-cache/D-cache state.
- **Risks:** Availability depends on nonstandard feature macro path (`__USE_MISC`); behavior and valid `__op` values are kernel-header-coupled; portability is low outside ARC/Linux.
- **Study notes:** Verify which public feature-test macros enable `__USE_MISC` in glibc builds; map `cacheflush` implementation path in ARC sysdeps and its syscall/error semantics.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/arc/sys/ucontext.h`

- **Purpose:** Defines ARC System V ABI user context structures for signal handling/context switching (`mcontext_t`, `ucontext_t`).
- **Important symbols/configuration:** `mcontext_t` contains explicit saved register fields (`__r*`, `__sp`, `__blink`, loop/status fields, exception-related fields like `__efa`/`__stop_pc`); `ucontext_t` includes `__uc_flags`, `uc_link`, `uc_stack`, `uc_mcontext`, `uc_sigmask`.
- **Dependencies:** `features.h`, `bits/types/sigset_t.h`, `bits/types/stack_t.h`.
- **Integration role:** ABI contract for `getcontext`/`setcontext`-style consumers, signal frame interpretation, unwind/debug tooling, and any component reading machine context on ARC.
- **Risks:** Field layout is ABI-critical; any mismatch with kernel/signal frame expectations breaks debugging, unwinding, or signal recovery; architecture-specific register naming can be misread by generic tooling.
- **Study notes:** Cross-check against ARC kernel signal context layout and ptrace register ordering; confirm whether all fields are stable across ARC variants and word sizes supported by this glibc port.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/arc/sys/user.h`

- **Purpose:** Provides ARC `sys/user.h` compatibility surface expected by ptrace-adjacent tools.
- **Important symbols/configuration:** Includes `<asm/ptrace.h>` for kernel-exported register structs; defines fallback `struct user { long int dummy; };`.
- **Dependencies:** Linux arch UAPI `asm/ptrace.h`.
- **Integration role:** Satisfies software expecting `struct user` to exist (comment explicitly mentions tools like `strace`) even when meaningful content is not provided here.
- **Risks:** Dummy `struct user` can mislead code assuming historical/full `struct user` semantics; consumers must rely on modern ptrace structures instead of this placeholder.
- **Study notes:** Identify downstream ARC user-space packages that include `sys/user.h`; verify they only need type presence, not concrete legacy layout data.

