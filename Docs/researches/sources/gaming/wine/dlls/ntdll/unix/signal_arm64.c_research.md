# Research: sources/gaming/wine/dlls/ntdll/unix/signal_arm64.c

Source group: `group-019260-604ed7a9a803`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/ntdll/unix/serial.c`

- **Purpose**
  - Implements Unix-side backend for Windows serial `DeviceIoControl` operations in Wine (`IOCTL_SERIAL_*`), including line settings, flow control, modem status, waits, and buffer flushing.

- **Important symbols / configuration**
  - `serial_DeviceIoControl()` is the central dispatcher for all serial IOCTLs.
  - Core getters/setters: `get_baud_rate`, `set_baud_rate`, `get_hand_flow`, `set_handflow`, `get_line_control`, `set_line_control`, `get_modem_status`, `get_status`, `purge`.
  - Async event wait path: `wait_on()` + `async_wait_proc()` + `check_events()` + `get_irq_info()`.
  - Compile-time portability gates heavily behavior: `HAVE_ASM_TERMBITS_H`, `TIOCM*`, `TIOCINQ/TIOCOUTQ`, `TIOCGICOUNT`, `CRTSCTS`, `CMSPAR`, Linux `TIOCSSERIAL`.
  - Server-coupled wait mask query: `get_wait_mask()` via `SERVER_START_REQ(get_serial_info)`.

- **Dependencies**
  - POSIX tty/ioctl APIs (`termios`, `tc*`, `ioctl`, modem flags).
  - Wine server async/fileio infrastructure (`server_get_unix_fd`, `alloc_fileio`, `wait_async`, async completion helpers).
  - NT/WDM serial structures/constants from `ntddser.h`, `winioctl.h`.

- **Integration role**
  - Bridges Win32 serial semantics to Unix serial devices while cooperating with Wine server async/event model.
  - Called from ntdll file/device stack to satisfy app-visible serial control semantics.

- **Risks / limitations**
  - Multiple `FIXME`/stub paths: queue sizing, reset behavior, event char (`EV_RXFLAG`), partial comm property fidelity.
  - Capability-dependent failures: missing ioctls can cause `STATUS_INVALID_PARAMETER` for event waits.
  - Nonstandard baud fallback (`TIOCSSERIAL`) is legacy/risky and warns about hardware side effects.
  - DTR/DSR handshake incompletely supported; behavior differs by host platform.

- **Study notes**
  - Track which IOCTLs are server-side vs Unix-side (timeouts/masks are explicitly server-side unsupported here).
  - Event wait semantics combine kernel queue state + modem line transitions + server “pending write” flag.
  - Understand `needs_close` lifetime rules from `server_get_unix_fd()` to avoid fd leaks/double close bugs.

---

## `sources/gaming/wine/dlls/ntdll/unix/server.c`

- **Purpose**
  - Core client-side transport and runtime glue between ntdll and wineserver: request/reply I/O, APC handling, handle/fd translation, wait/select, and process/thread server initialization.

- **Important symbols / configuration**
  - Request path: `send_request()` → `wait_reply()` → `wine_server_call()`.
  - Robust protocol-failure behavior: `server_protocol_error()` / `abort_thread()`.
  - Wait/APC engine: `server_select()`, `server_wait()`, `invoke_system_apc()`, `invoke_user_apc()`, `wait_select_reply()`.
  - FD transfer and cache: `wine_server_send_fd()`, `wine_server_receive_fd()`, `server_get_unix_fd()`, `fd_cache` helpers.
  - Lifecycle init: `server_init_process()`, `server_init_process_done()`, `server_init_thread()`, `server_connect()`, `setup_config_dir()`.
  - Cross-arch thunking wrappers under `_WIN64`: `wow64_wine_server_call`, `wow64_wine_server_fd_to_handle`, `wow64_wine_server_handle_to_fd`.

- **Dependencies**
  - Unix IPC primitives (`AF_UNIX` sockets, `sendmsg/recvmsg` with SCM_RIGHTS/credentials, pipes, signals).
  - Wine server protocol macros/structures (`SERVER_START_REQ`, `wine_server_add_data`, reply structs).
  - NTDLL NT APIs used during APC handling (virtual memory ops, thread creation, handle duplication, waits).

- **Integration role**
  - This is the synchronization/control backbone for ntdll Unix side; most kernel-object operations and async behavior depend on this transport.
  - Also enforces environment/config-dir contract and compatibility checks (`WINEARCH`, protocol version, machine support).

- **Risks / limitations**
  - Many protocol errors are fatal by design (thread abort/process exit), so minor transport corruption is catastrophic.
  - Complex fd cache coherence; correctness relies on mutex + atomic swap patterns around close/dup paths.
  - Startup/security checks are strict (ownership/permissions), and misconfiguration hard-fails initialization.
  - APC dispatch touches memory-management and thread primitives directly; regression risk is high.

- **Study notes**
  - Follow `server_select()` loop carefully: kernel APCs may recurse before final wait result.
  - Cache encodes both valid fds and cached failure statuses via `FD_TYPE_INVALID`; this is subtle but important.
  - `server_enter_uninterrupted_section()` pattern is key for race-free close/dup/cache operations.

---

## `sources/gaming/wine/dlls/ntdll/unix/signal_arm.c`

- **Purpose**
  - ARM32 Unix signal/exception bridge for Wine ntdll: converts host signals/ucontext into Windows exceptions/contexts, and implements ARM syscall/callback dispatch stubs.

- **Important symbols / configuration**
  - Context translation: `save_context()`, `restore_context()`, `NtSetContextThread()`, `NtGetContextThread()`.
  - Signal handlers: `segv_handler`, `trap_handler`, `fpe_handler`, `int_handler`, `abrt_handler`, `quit_handler`, `usr1_handler`.
  - Exception staging: `setup_raise_exception()`, `call_user_exception_dispatcher()`, `call_user_apc_dispatcher()`.
  - Syscall frame ABI: `struct syscall_frame` plus assembly entrypoints `__wine_syscall_dispatcher`, `__wine_unix_call_dispatcher`, `signal_start_thread`.
  - Linux/FreeBSD divergence via register/FPU macros and extended sigcontext parsing (`vfp_sigframe` on Linux).

- **Dependencies**
  - Host `ucontext_t`/signal ABI and platform trap fields.
  - Wine exception/debug/suspend machinery (`send_debug_event`, `wait_suspend`, `virtual_handle_fault`, dispatcher function pointers).
  - Mixed C and hand-written ARM assembly ABI contracts.

- **Integration role**
  - Architecture-specific low-level runtime path for faults, APCs, callbacks, thread startup, and syscall transitions on ARM32 builds.

- **Risks / limitations**
  - Unsupported/stubbed pieces: instrumentation callback, WOW64 context ops, LDT entry.
  - Trap decoding and UDF immediate parsing are instruction-format sensitive.
  - Syscall-fault recovery is complex (longjmp/syscall return redirection); fragile under ABI drift.
  - FreeBSD path lacks explicit FPU save/restore implementation.

- **Study notes**
  - Keep stack layout structs synchronized with dispatcher ABI constants (`C_ASSERT` offsets are critical).
  - Thumb-mode bit handling (`Pc` LSB / CPSR bit 0x20) is central to correctness.
  - `restore_flags` in syscall frame controls selective register restoration on return.

---

## `sources/gaming/wine/dlls/ntdll/unix/signal_arm64.c`

- **Purpose**
  - ARM64 counterpart of Wine signal/syscall runtime: translates Unix faults/signals to Windows exceptions, manages thread context, handles WOW/CHPE interactions, and provides ARM64 syscall/callback assembly trampolines.

- **Important symbols / configuration**
  - Context/FPU handling: `save_context`, `restore_context`, `save_fpu`, `restore_fpu`.
  - ESR-based fault classification: `get_fault_esr`, `ESR_ELx_*` macros, `make_esr()`.
  - Signal handlers: `segv_handler`, `ill_handler`, `trap_handler`, `fpe_handler`, `usr1_handler`, `usr2_handler`, etc.
  - Syscall frame fastpath contract: `syscall_frame_fixup_for_fastpath()` using `x16/x17`.
  - Context APIs: `NtSetContextThread`, `NtGetContextThread`, plus WOW64 context bridging (`set_thread_wow64_context`, `get_thread_wow64_context` for i386/ARM).
  - Assembly core: `__wine_syscall_dispatcher`, `__wine_unix_call_dispatcher`, `signal_start_thread`, callback enter/return stubs.

- **Dependencies**
  - Linux/Apple ARM64 `ucontext` layout differences and optional extended records (FPSIMD, ESR).
  - Wine suspend/debugger/runtime components; CHPE/ARM64EC fields in TEB (`ChpeV2CpuAreaInfo`).
  - NT context structures across multiple guest machines (ARM64, ARM32, i386).

- **Integration role**
  - Primary architecture runtime layer for ARM64 Wine processes, including mixed-architecture emulation/coexistence paths.

- **Risks / limitations**
  - High complexity around cooperative suspend (`SuspendDoorbell`, `suspend_pending`) and ARM64EC transitions.
  - Some features still partial (`debug registers not supported`, instrumentation callback unsupported, LDT entry unimplemented).
  - Linux trap path synthesizes ESR for SIGTRAP; behavior depends on host signal metadata quality.
  - Fastpath correctness depends on strict `x16/x17 == pc/sp` invariant.

- **Study notes**
  - `context_init_empty_xstate()` is important for valid `CONTEXT_EX` framing when dispatching exceptions.
  - `usr2_handler` is the slowpath mechanism to re-materialize context from syscall frame during returns.
  - WOW context paths are explicit and size-based; wrong context size returns `STATUS_INFO_LENGTH_MISMATCH`.

