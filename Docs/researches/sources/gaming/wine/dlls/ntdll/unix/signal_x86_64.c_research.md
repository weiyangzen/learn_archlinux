# Research: sources/gaming/wine/dlls/ntdll/unix/signal_x86_64.c

Source group: `group-019261-d7285e822b42`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/ntdll/unix/signal_i386.c`

**Purpose**
- Implements 32-bit x86 Unix signal handling for Wine `ntdll`, translating Unix `siginfo/ucontext` traps into Windows-style exceptions, context APIs, APC/callback dispatch, and syscall frame transitions.
- Provides i386-specific low-level assembly dispatchers for entering/exiting Wine syscall/unix-call paths while preserving CPU/FPU/XState state.

**Important symbols and configuration**
- Platform register-access macros: `EAX_sig`, `EIP_sig`, `TRAP_sig`, `FPU_sig`, `FPUX_sig`, `XState_sig` map OS-specific `ucontext_t` layouts across Linux/BSD/Solaris/macOS/NetBSD/GNU.
- Core per-thread state: `struct x86_thread_data` (FS/GS selectors, DR0-DR7, frame size, FPU CW).
- Syscall save area: `struct syscall_frame` with restore flags, GP regs, segment regs, FPU/XSAVE buffers, and chained frame metadata.
- Stack contracts with Windows user dispatchers:
  - `exc_stack_layout` for `KiUserExceptionDispatcher`
  - `apc_stack_layout` for `KiUserApcDispatcher`
  - `callback_stack_layout` for `KiUserCallbackDispatcher`
- XState helpers: `context_init_xstate()`, `xstate_from_context()`, `xstate_size`, `xstate_extended_features`.
- Signal handlers: `segv_handler`, `trap_handler`, `fpe_handler`, `int_handler`, `abrt_handler`, `quit_handler`, `usr1_handler`.
- Context APIs: `NtGetContextThread`, `NtSetContextThread`, plus i386 WOW64 stubs returning invalid info class here.

**Dependencies**
- Internal Wine runtime: `unix_private.h`, `dwarf.h`, shared `thread_data`/`TEB`/`user_shared_data`, virtual memory fault handlers, debugger event hooks, server calls, suspend logic.
- CPU feature gating via `user_shared_data->ProcessorFeatures` and `XState`.
- Heavy inline/standalone asm (`__ASM_GLOBAL_FUNC`) for dispatcher, callback trampolines, and low-level register/FPU manipulation.

**Integration role**
- Bridge layer between Unix kernel signal delivery and Windows SEH/NT context semantics on 32-bit.
- Critical for syscall boundary correctness: saving user state on entry, restoring selective state on return, handling traps/faults during syscall prolog/epilog.
- Supports compatibility edge cases: 16-bit segment mode checks, ATL thunk emulation for DEP faults, invalid `%gs` repair used by some copy protections.

**Risks and sharp edges**
- High fragility from hardcoded offsets and ABI assumptions (`C_ASSERT`s protect but maintenance cost is high).
- Cross-platform `ucontext` variability: wrong macro mapping can silently corrupt context restore.
- Mixed FPU/FXSAVE/XSAVE paths can desync status/control words if feature checks drift.
- Signal-time complexity (syscall fault recovery, longjmp fallback, debugger event interaction) increases reentrancy and unwinding risk.
- Some platforms marked `FIXME` for FPU/XState paths, implying reduced fidelity outside primary Linux paths.

**Study notes**
- Trace flow starting at `segv_handler`/`trap_handler`:
  1. `init_handler()` fixes segment/alignment state.
  2. `save_context()` converts `ucontext` to Windows `CONTEXT`.
  3. exception mapping/fault handling runs.
  4. `setup_raise_exception()` rewires stack/IP to user dispatcher.
- Then read assembly in order: `signal_start_thread` -> `__wine_syscall_dispatcher` -> `__wine_unix_call_dispatcher` to understand kernel-stack/user-stack handoff model.
- Keep focus on `restore_flags` contract; many later paths depend on precise bit semantics.

---

## `sources/gaming/wine/dlls/ntdll/unix/signal_x86_64.c`

**Purpose**
- Implements x86-64 counterpart of Wine Unix signal handling, with native 64-bit and WOW64 interop support.
- Converts Unix traps/signals into Windows exceptions and handles NT context operations, syscall dispatch, APC/callback paths, and optional instrumentation callback flow.

**Important symbols and configuration**
- Platform `ucontext` adapters: `RAX_sig`, `RIP_sig`, `TRAP_sig`, `FPU_sig`, `XState_sig`, with Linux/FreeBSD/NetBSD/macOS variants.
- Global selector/config state: `cs32_sel`, `cs64_sel`, `ds64_sel`, `fs32_sel`.
- Per-thread CPU cache: `struct amd64_thread_data` (DR regs, frame size, WOW fs selector, `mxcsr`, syscall dispatch filter byte, instrumentation callback pointer).
- Syscall save area: `struct syscall_frame` (full GP register snapshot + XSAVE + restore flags).
- Restore flags include:
  - `RESTORE_FLAGS_INSTRUMENTATION`
  - `RESTORE_FLAGS_INCOMPLETE_FRAME_CONTEXT`
- Key handlers/functions:
  - `NtGetContextThread` / `NtSetContextThread`
  - `get_thread_wow64_context` / `set_thread_wow64_context`
  - `setup_raise_exception`, `handle_syscall_fault`, `handle_syscall_trap`
  - `sigsys_handler` for syscall-user-dispatch/nonexistent syscall behavior.

**Dependencies**
- Internal Wine exception/server/virtual-memory infrastructure (same conceptual dependencies as i386 file).
- OS-specific system calls/APIs:
  - Linux: `arch_prctl`, `prctl(PR_SET_SYSCALL_USER_DISPATCH)`, `dl_iterate_phdr`.
  - macOS: `_thread_set_tsd_base` private syscall thunk, Mach thread info for GS base.
- DWARF unwinding: `_Unwind_Find_FDE`, `dwarf_virtual_unwind()` for builtin module unwind parity with `RtlVirtualUnwind`.

**Integration role**
- Main 64-bit signal/syscall ABI glue for Wine `ntdll` on Unix.
- Adds WOW64 bridge responsibilities: maintains i386 context mirror and segment behavior during mixed-mode execution.
- Owns syscall dispatcher indirection at fixed shared-user-data-adjacent page and can switch between normal and instrumentation dispatchers dynamically.

**Risks and sharp edges**
- Very sensitive to register/stack contracts in handwritten asm and CFI annotations; minor offset mistakes can break unwinding or crash on return paths.
- Syscall user-dispatch behavior differs by kernel/runtime; fallback paths (`sigsys_handler`, disable toggle) are critical and platform-conditional.
- GS/FS base switching is subtle (especially Linux FSGSBASE vs `arch_prctl`, and macOS syscall selector quirks), with potential hard-to-debug faults.
- WOW64 dual-context maintenance can drift if one side updates without synchronized restore-flag logic.
- XState compaction/size validation must stay consistent with user-shared-data feature masks to avoid buffer overflow/invalid parameter failures.

**Study notes**
- Start from `signal_init_process()` to understand one-time setup: selector detection/allocation, xstate sizing, signal registration, syscall-dispatch pointer install.
- Then follow runtime path:
  1. entry via `__wine_syscall_dispatcher` / `__wine_unix_call_dispatcher`,
  2. asynchronous signal handlers (`segv_handler`, `trap_handler`, `sigsys_handler`),
  3. exception/APC/callback stack fabrication (`setup_raise_exception`, `call_user_apc_dispatcher`, `KeUserModeCallback`),
  4. return sequencing via dispatcher restore logic.
- Compare with i386 file to isolate architecture-independent concepts vs x86-64-specific mechanisms (user dispatch, instrumentation callback, WOW64 dual state).

