# Research: sources/base-system/glibc/sysdeps/mach/hurd/x86_64/htl/pt-machdep.c

Source group: `group-002806-795940a5ecf1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/mach/hurd/x86_64/htl/Implies`
- **Purpose**: Declares sysdeps inheritance for this target directory so glibc’s build system pulls in layered implementations.
- **Important symbols/configuration**: No C symbols; three dependency lines:
  - `mach/hurd/htl`
  - `mach/hurd/x86/htl`
  - `x86_64/htl`
- **Dependencies**: This file depends on glibc sysdeps resolution semantics (`Implies` processing order/merging).
- **Integration role**: Bridges generic Hurd HTL code, x86 Hurd HTL code, and x86_64 HTL code for final pthread/runtime behavior on GNU/Hurd x86_64.
- **Risks**: If ordering or directory contents diverge, architecture-specific overrides may be unexpectedly shadowed or omitted.
- **Study notes**: Compare with sibling `Implies` files for nearby architectures to confirm expected inheritance precedence patterns.

### `sources/base-system/glibc/sysdeps/mach/hurd/x86_64/htl/pt-machdep.c`
- **Purpose**: Provides machine-dependent helper `__thread_set_pcsptp` to update another thread’s PC/SP/TP on Hurd x86_64.
- **Important symbols/configuration**:
  - `__thread_set_pcsptp(thread, set_ip, ip, set_sp, sp, set_tp, tp)`
  - Mach state flavors/counts: `i386_REGS_SEGS_STATE`, `i386_THREAD_STATE_COUNT`, `i386_FSGS_BASE_STATE`, `i386_FSGS_BASE_STATE_COUNT`
  - Registers touched: `state.ursp`, `state.rip`, `fsgs_state.fs_base`
  - Alignment macro: `PTR_ALIGN_DOWN_8_16` before changing RIP.
  - `libc_hidden_def(__thread_set_pcsptp)` for internal symbol visibility.
- **Dependencies**: Mach thread RPC wrappers (`__thread_get_state`, `__thread_set_state`), Mach/x86_64 thread state structs, glibc pthread sysdep headers.
- **Integration role**: Core low-level primitive for thread control paths that need to redirect execution and/or install TLS base (`fs_base`) for target threads.
- **Risks**:
  - ABI-sensitive stack alignment; incorrect alignment can break SSE/call ABI expectations.
  - Assumes exact state counts (`assert`), so state flavor mismatch is a hard failure in debug/assert-enabled contexts.
  - Partial update hazards are handled by error returns, but caller must propagate/handle Mach `error_t`.
- **Study notes**: The use of `i386_*` state names on x86_64 is Mach interface convention; verify against other Hurd/x86_64 files for consistency.

### `sources/base-system/glibc/sysdeps/mach/hurd/x86_64/htl/pt-setup.c`
- **Purpose**: Initializes a new pthread’s initial stack/register state and TLS base for Hurd x86_64.
- **Important symbols/configuration**:
  - `stack_setup(struct __pthread *thread)` computes top-of-stack from `stackaddr + stacksize + round_page(guardsize)` and applies `PTR_ALIGN_DOWN_8_16`.
  - Guard page setup via `__vm_protect(__mach_task_self(), bottom, guardsize, 0, 0)`.
  - `__pthread_setup(...)` sets bootstrap call frame for `entry_point(thread, start_routine, arg)` using registers:
    - `rip = entry_point`, `ursp = aligned stack`
    - argument regs: `rdi=thread`, `rsi=start_routine`, `rdx=arg`
  - TLS install: `fsgs_state.fs_base = (uintptr_t) thread->tcb`
  - Special-case skip for main thread (`kernel_thread == __hurd_thread_self()`).
  - `libc_hidden_def(__pthread_setup)`.
- **Dependencies**: Hurd/Mach VM and thread APIs (`__vm_protect`, `__thread_set_state`), pthread internals (`struct __pthread`, `mcontext`, `tcb`), x86_64 calling convention.
- **Integration role**: Key thread creation path glue between HTL pthread metadata and kernel thread start state.
- **Risks**:
  - Guard mapping assumptions: protection starts at `bottom` for `guardsize`; correctness depends on allocator/layout invariants.
  - Main-thread early return preserves preinstalled libc TCB; comment notes unresolved reliable TCB release path, implying intentional retained/unused registration.
  - Uses `assert_perror` on Mach failures, so setup errors are treated as fatal in practice.
- **Study notes**: Cross-check with thread allocation code to confirm stack/guard memory layout assumptions and with entry trampoline implementation to validate register contract end-to-end.

