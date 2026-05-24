# Research: sources/gaming/wine/dlls/ntdll/unix/unix_private.h

Source group: `group-019264-e5dd41b1a3db`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/ntdll/unix/thread.c`

**Purpose**
- Implements Unix-side `ntdll` thread lifecycle and thread-related NT APIs for Wine.
- Bridges Windows thread semantics (contexts, APCs, suspend/resume, debug exception flow, info classes) to Wine server + POSIX pthread/process primitives.
- Handles cross-architecture context translation (x86, x64, ARM32, ARM64, WoW64/ARM64EC paths).

**Important Symbols / Configuration**
- Global/state: `nb_threads`, `native_machine`, `main_image_info.Machine`, `server_block_set`, `pid`, `peb`.
- Context translation core:
  - `context_to_server()`, `context_from_server()`
  - `contexts_to_server()`, `contexts_from_server()`
  - `get_server_context_flags()`, `get_native_context_flags()`
  - `xstate_to_server()`, `xstate_from_server()`
  - `fpux_to_fpu()`, `fpu_to_fpux()`
- Thread creation/teardown:
  - `NtCreateThreadEx()`, `PsCreateSystemThread()`, `create_server_thread()`, `spawn_thread()`
  - `init_thread_stack()`, `set_thread_id()`, `get_cpu_area()`
  - `exit_thread()`, `exit_process()`, `abort_thread()`, `abort_process()`
- Runtime control APIs:
  - `NtOpenThread()`, `NtSuspendThread()`, `NtResumeThread()`, `NtTerminateThread()`
  - APC queueing: `NtQueueApcThread*`
  - Context ops: `set_thread_context()`, `get_thread_context()`
  - Info/query/set dispatchers: `NtQueryInformationThread()`, `NtSetInformationThread()`
- Platform-conditional behavior:
  - Linux `/proc` parsing for times and native thread naming.
  - macOS / FreeBSD thread naming branches.
  - `_WIN64`, `__aarch64__`, wow64/arm64ec conditional stack/context handling.
- Notable stubs/partials:
  - `NtCreateThread()` stub.
  - `NtAlertThread()`, `NtWorkerFactoryWorkerReady()` not implemented.
  - Several thread info classes return `STATUS_NOT_IMPLEMENTED` or `FIXME`.

**Dependencies**
- Heavy Wine server RPC usage (`SERVER_START_REQ`, `wine_server_call`, select/wait helpers).
- Virtual memory/thread infra (`virtual_alloc_teb`, `virtual_alloc_thread_stack`, `virtual_alloc_thread_data`).
- Signal/syscall glue (`server_init_thread`, `server_select`, interrupted sections).
- NT structs and constants from `winternl.h`, `wdm.h`, `unix_private.h`.
- OS APIs: pthreads, signals, `/proc`, sched/times, platform-specific thread name syscalls.

**Integration Role**
- Central execution point for translating user-mode NT thread API calls into server-managed thread objects and host threads.
- Ensures debugger/exception semantics survive host differences (`send_debug_event()`, `NtRaiseException()`).
- Maintains context coherence across native and WoW contexts, including XSAVE/YMM and execution-space reporting flags.

**Risks / Sharp Edges**
- Architecture conversion is high-risk: many bidirectional mappings, truncation/sign-extension possibilities, and flag-gating dependencies.
- Mixed-context updates (`native` + `wow`) rely on correct `ContextFlags`; malformed flags may silently omit state.
- Linux `/proc/.../stat` parsing is format-sensitive; resilient but still host-kernel-dependent.
- Some API classes are stubs; compatibility gaps can appear in software depending on obscure thread info classes.
- Thread-exit cleanup uses static previous-thread join handoff (`exit_thread`), subtle concurrency behavior worth regression scrutiny.

**Study Notes**
- Start with `NtCreateThreadEx()` flow, then trace into `create_server_thread()` and `spawn_thread()`.
- For context handling, read `context_to_server()` and `context_from_server()` as the canonical mapping tables.
- Compare `get_thread_context()` pending path (async handle wait + requery) to understand server synchronization contract.
- Review `NtQueryInformationThread`/`NtSetInformationThread` switch cases to map compatibility surface and stubs.

---

## `sources/gaming/wine/dlls/ntdll/unix/unix_private.h`

**Purpose**
- Private Unix-side contract header for Wine `ntdll`: shared types, globals, inline helpers, and function declarations used across Unix backend modules.
- Defines key ABI assumptions for thread/TEB layout, wow64 split behavior, stack regions, and server interaction helpers.

**Important Symbols / Configuration**
- Machine/wow64 identity:
  - `current_machine`, `native_machine`, `is_win64`, `is_wow64()`, `is_old_wow64()`, `is_arm64ec()`.
- Core per-thread data structures:
  - `struct thread_data` (fds, TEB pointer, start routine, signal/kernel stack embedding).
  - `struct teb_data` overlay in `TEB->GdiTebBatch` with compile-time `C_ASSERT` offsets.
- Memory/stack constants:
  - `page_size`, `signal_stack_size`, `kernel_stack_size`, `teb_offset`, `limit_2g`, `limit_4g`.
- Inline helpers heavily used by `thread.c` and others:
  - `get_thread_data()`, `get_wow_teb()`, `get_kernel_stack()`, `get_syscall_frame()`, `alloc_syscall_frame()`
  - `make_client_id()`, `get_zero_bits_limit()`, `set_async_iosb()`
  - context/exception helpers (`set_context_exception_reporting_flags`).
- Interface surface (extern declarations):
  - Server call/wait/select functions, virtual memory subsystem, signal/context handlers, file/device async helpers, wow64 syscall bridges.
- x86/x64 LDT support block:
  - LDT entry composition/allocation/free helpers and selector classification (`is_gdt_sel`).

**Dependencies**
- Depends on Wine internal headers (`wine/server.h`, `wine/list.h`, `wine/debug.h`, `unixlib.h`) and NT types.
- Relies on pervasive global state exported elsewhere (`peb`, `pid`, `main_image_info`, `server_block_set`, mutexes, shared data pointers).

**Integration Role**
- Acts as the Unix `ntdll` internal “spine”: most backend `.c` files include it to share cross-module contracts.
- Encodes critical layout/offset invariants required for syscall and exception machinery to operate safely across architectures/WoW modes.
- Provides small but semantic-heavy inline logic to avoid duplicated policy in call sites.

**Risks / Sharp Edges**
- ABI/layout fragility: `teb_data` offset assumptions are strict; changes in TEB definitions can break syscall/context plumbing.
- Extensive globals mean ordering/initialization bugs can cascade across subsystems.
- Inlines like `get_zero_bits_limit()` and `set_async_iosb()` implement subtle correctness rules (address-space constraints, release semantics); easy to break if refactored casually.
- LDT utilities are arch-limited and carry legacy segmentation complexity.

**Study Notes**
- Treat this header as the index map: identify subsystem by extern groups (server, virtual, signal, file I/O).
- Focus on `thread_data` + stack helpers first; they explain many design choices in `thread.c`.
- Revisit memory-order commentary in `set_async_iosb()`; it documents cross-thread completion guarantees clearly.
- For wow64/arm64ec behavior, track `is_*` helpers plus `WOW_TEB/WOW_PEB` typedef split paths.

