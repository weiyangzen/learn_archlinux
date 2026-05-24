# Research: sources/gaming/wine/server/protocol.def

Source group: `group-020479-9da17598a4fc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/server/object.h`
- **Purpose:** Core wineserver object model header: defines generic kernel-object shape, per-type vtable (`object_ops`), naming/namespace hooks, security hooks, and cross-subsystem object utility APIs.
- **Important symbols/config:** `struct object`, `struct object_ops`, `struct type_descr`, `struct object_name`, `struct wait_queue_entry`, `map_access()` generic-rights mapper, `make_object_permanent()/temporary()`, `KEYEDEVENT_*` access flags, `DEBUG_OBJECTS` instrumentation hooks.
- **Dependencies:** Pulls primitive protocol/types from `wine/server_protocol.h` and intrusive list utilities from `wine/list.h`; forward-declares many server subsystems (process/thread/token/fd/event/etc.) and exposes their entry points.
- **Integration role:** Acts as the common ABI for all server object implementations (process/job/event/mutex/semaphore/dir/symlink/token/etc.); request handlers and object-specific modules depend on these callbacks and lifecycle rules.
- **Risks:** Heavy reliance on manual refcount discipline (`grab_object`/`release_object`) and correct `object_ops` wiring; misuse of default/no-op ops can silently drop behavior; named-object/security descriptor handling is subtle and security-sensitive.
- **Study notes:** Track lifecycle path `alloc_object -> ops init -> handle/ref operations -> destroy`; map which object types override which `object_ops` slots vs inherited defaults.

## FILE: `sources/gaming/wine/server/process.c`
- **Purpose:** Main server-side implementation for process lifecycle, job objects, startup handshake, scheduling attributes, termination/shutdown behavior, and process-related protocol handlers.
- **Important symbols/config:** `process_type`, `job_type`, `process_ops`, `job_ops`, `startup_info` object; PTID allocator (`alloc_ptid/free_ptid/get_ptid_entry`); shutdown state (`shutdown_event`, `shutdown_timeout`, `shutdown_stage`); handlers like `new_process`, `init_process_done`, `get_process_info`, `set_process_info`, `create_job`, `assign_job`, `terminate_job`.
- **Dependencies:** Integrates with handle/thread/debug/security/token/winstation/console/completion/async modules via headers (`file.h`, `handle.h`, `thread.h`, `request.h`, `user.h`, `security.h`), plus platform facilities (`poll`, signals, `/proc` or `libprocstat` paths).
- **Integration role:** Bridges protocol requests to concrete server object state transitions; coordinates process/thread lists, debugger events, job completion notifications, and backend memory/tracing APIs (`read_process_memory`, `write_process_memory`).
- **Risks:** Complex ownership/lifecycle ordering (threads, process refs, job refs, timeouts); startup vararg parsing and length fixups are fragile; job parent/child chain invariants can fail with access-denied paths; shutdown/kill paths have multi-stage timing semantics.
- **Study notes:** Follow the end-to-end creation path (`new_process` parsing -> `create_process` init -> `init_process_done`), then teardown path (`remove_process_thread` -> `process_killed` -> `start_sigkill_timer` -> `process_died`).

## FILE: `sources/gaming/wine/server/process.h`
- **Purpose:** Public server-side process API and data model declaration shared across modules.
- **Important symbols/config:** `struct process` (full server process state), `enum startup_state`, exported APIs for creation/lookup/lifecycle/debug/tracing, inline helpers `get_process_id()`, `is_process_init_done()`, `is_wow64_process()`, and `default_session_id`.
- **Dependencies:** Builds on `object.h`; references protocol-defined types (`startup_info_data`, `pe_image_info`, IDs/handles/affinity/client_ptr types).
- **Integration role:** Contract layer consumed by process/thread/debug/user/tracing backends; determines what state other modules may read/update for process management.
- **Risks:** Very large mutable struct with many cross-module ownership fields (handles, token, console, startup info, rawinput arrays, tracing data), so cleanup order and invariants are easy to break.
- **Study notes:** Correlate each field with init/reset points in `process.c` (`create_process`, `process_killed`, `process_destroy`) to understand lifetime boundaries.

## FILE: `sources/gaming/wine/server/procfs.c`
- **Purpose:** Solaris `/proc` tracing backend implementation (`USE_PROCFS`) for process memory access and per-thread signaling.
- **Important symbols/config:** `open_proc_as()`, `open_proc_lwpctl()`, `send_thread_signal()`, `read_process_memory()`, `write_process_memory()`, stubs for context/register operations, `_FILE_OFFSET_BITS` forced to 32 for procfs compatibility.
- **Dependencies:** Requires `procfs.h` and process/thread abstractions; relies on `file_set_error()` and Wine NTSTATUS error mapping.
- **Integration role:** Provides platform-specific implementations of tracing hooks declared in `process.h`; used by generic process/thread logic when procfs backend is selected.
- **Risks:** Limited capability: debug register/context ops are TODO; address conversion rejects non-`off_t`-representable pointers; ENOENT handling marks Unix pid/tid invalid and can alter later control flow.
- **Study notes:** Compare behavior against ptrace/mach backends for parity gaps, especially thread context/debug register support and large-address handling.

## FILE: `sources/gaming/wine/server/protocol.def`
- **Purpose:** Canonical server protocol definition source consumed by `tools/make_requests` to generate `wine/server_protocol.h` and request/reply wire structures.
- **Important symbols/config:** Fundamental typedefs (`obj_handle_t`, `process_id_t`, `client_ptr_t`, etc.), variable-size structs (`startup_info_data`, `security_descriptor`, `object_attributes`, `pe_image_info`), and request schema for process/job/object operations (`new_process`, `get_process_info`, `set_process_info`, `create_job`, `assign_job`, `terminate_job`, `list_processes`, etc.).
- **Dependencies:** Includes Win32/NT headers (`windef.h`, `winbase.h`, `ntuser.h`) and defines constants/enums consumed by both client and server.
- **Integration role:** ABI contract between Wine clients and wineserver; `DECL_HANDLER(...)` implementations in `process.c` and elsewhere must match these layouts, size fields, and flags exactly.
- **Risks:** Any field order/size/alignment drift is protocol-breaking; vararg length validation is critical (directly tied to parsing logic in `new_process`); mixed 32/64-bit client semantics require strict type discipline.
- **Study notes:** For process research, map each relevant `@REQ`/`@REPLY` block to its handler in `process.c` and verify flag/length handling symmetry.

