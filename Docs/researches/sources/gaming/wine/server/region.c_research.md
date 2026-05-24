# Research: sources/gaming/wine/server/region.c

Source group: `group-020480-65bc91d0bf7e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/server/ptrace.c`

- **Purpose**: Server-side backend for cross-process/thread inspection and mutation using Unix `ptrace` (plus faster `process_vm_readv/writev` and `/proc/<pid>/mem` fast paths), including debug-register context handling.
- **Important symbols/configuration**:
  - `#ifdef USE_PTRACE` gates the whole implementation.
  - OS/ABI portability shims for `PTRACE_*`/`PT_*`, `__WALL`, `tkill`/`tgkill`/`thr_kill2`.
  - Core flow: `suspend_for_ptrace()` -> read/write/context ops -> `resume_after_ptrace()`.
  - Memory APIs: `read_process_memory()`, `write_process_memory()`, with VM syscalls first, ptrace fallback.
  - Signal/wait handling: `sigchld_callback()`, `waitpid_thread()`, `handle_child_status()`.
  - x86 debug regs: `get_thread_context()` / `set_thread_context()` variants for Linux and BSD families.
- **Dependencies**:
  - Internal server objects: `struct process`, `struct thread`, list traversal, status/error helpers (`set_error`, `file_set_error`).
  - Platform syscalls/APIs: `ptrace`, `waitpid`, `kill`/`tgkill`, `process_vm_*`, `/proc/<pid>/mem`.
- **Integration role**:
  - Provides low-level primitives used by Wine server debugging/introspection paths and memory-copy RPCs.
  - Tracks Unix thread/process liveness (`unix_pid`/`unix_tid` invalidation on `ESRCH`/exit) so higher layers can fail cleanly.
- **Risks**:
  - Racy attach/stop/liveness transitions; stale thread IDs can fail mid-operation.
  - Behavior differences by kernel/OS (ptrace semantics, debug register quirks, permissions).
  - Partial-copy cases (`STATUS_PARTIAL_COPY`) and implicit fallback switching can complicate caller expectations.
- **Study notes**:
  - Trace the happy path for memory read/write with and without `process_vm_*` support.
  - Verify where `SERVER_CTX_DEBUG_REGISTERS` is consumed client-side to understand split responsibilities.
  - Watch `set_error` mappings (`STATUS_ACCESS_DENIED`, `STATUS_PROCESS_IS_TERMINATING`, etc.) for API contract behavior.

---

### `sources/gaming/wine/server/queue.c`

- **Purpose**: Central Wine server message/input queue engine: posted/sent messages, hardware input routing, timers, hotkeys, raw input, queue wake bits, and per-thread shared input state.
- **Important symbols/configuration**:
  - Core structs: `msg_queue`, `thread_input`, `message`, `message_result`, `timer`, `hotkey`, `pointer`.
  - Queue classes: `msg_list[SEND_MESSAGE|POST_MESSAGE]`, plus thread-input `msg_list` for hardware stream.
  - Queue signaling bits: `QS_*` (including internal `QS_DRIVER`/`QS_HARDWARE`), managed by `set_queue_bits()`/`clear_queue_bits()`.
  - Shared-memory synchronization via `queue_shm_t` / `input_shm_t` + `SHARED_WRITE_BEGIN/END`.
  - Message lifecycle APIs: `send_message`, `get_message`, `reply_message`, `get_message_reply`, `accept_hardware_message`.
  - Hardware pipeline: `send_hardware_message` -> mouse/keyboard/custom queueing -> low-level hooks (`WH_*_LL`) -> delivery/accept.
  - Timer pipeline: pending/expired lists + timeout callbacks.
- **Dependencies**:
  - Server subsystems: object/handle/fd frameworks, thread/process/window/desktop/user state, timeout scheduler, hook manager.
  - Win32 constants/types (`WM_*`, `QS_*`, rawinput, keyboard/mouse flags).
- **Integration role**:
  - Acts as the server-side scheduler/arbiter between input devices, desktops, windows, hooks, and user32 clients.
  - Maintains shared queue/input state consumed by client-side message loops and async key-state APIs.
  - Enforces cross-thread/process policies (foreground restrictions, hotkey ownership, injected input constraints).
- **Risks**:
  - High concurrency complexity: queue bits, shared memory, timeouts, and cross-thread handoff can desynchronize under edge timing.
  - Hung-thread heuristics (`5s`) may be imperfect and affect send semantics/timeouts.
  - Message merge/coalescing can alter event granularity (intentional but behavior-sensitive).
  - Many policy branches around rawinput and legacy input (`RIDEV_NOLEGACY`, `RIDEV_INPUTSINK`) are easy regression points.
- **Study notes**:
  - Follow end-to-end flow for one mouse event and one keyboard event, including low-level hooks and `accept_hardware_message`.
  - Map each `DECL_HANDLER(...)` to its user32/win32u call site for API contract validation.
  - Validate invariants around `keystate_lock`, `QS_*` transitions, and `message_result` ownership/freeing paths.

---

### `sources/gaming/wine/server/region.c`

- **Purpose**: Region geometry engine (X11-derived) for rectangle-band regions: creation, serialization, transforms, and boolean ops (intersect/subtract/union/xor).
- **Important symbols/configuration**:
  - `struct region { size, num_rects, rects, extents }`.
  - Representation invariants enforced by `validate_rectangles()`: non-empty rects, y-x banded ordering, non-overlap in-band.
  - Core algorithm driver: `region_op()` with function pointers for overlap/non-overlap handlers.
  - Per-op handlers: `intersect_overlapping`, `subtract_*`, `union_*`, plus `coalesce_region()` band merging.
  - API surface: `create_*`, `free_region`, `copy_region`, `*_region` boolean ops, `point_in_region`, `rect_in_region`, transform helpers (`offset`, `mirror`, `scale`).
- **Dependencies**:
  - Utility/math/helpers from server headers: rectangle predicates/transforms, memory helpers, NT status error reporting.
- **Integration role**:
  - Provides canonical region math used by server-side windowing/painting/visibility logic and data transfer back to clients.
  - Supports both mutable operations and request-data conversion with strict validation.
- **Risks**:
  - Correctness relies on maintaining strict banded ordering; malformed inputs are rejected but internal corruption would cascade.
  - Integer boundary behavior in geometry transforms/scaling may be subtle for extreme coordinates.
  - Dynamic growth/shrink and in-place operation patterns require careful memory handling; failures propagate via `STATUS_NO_MEMORY`.
- **Study notes**:
  - Start from `region_op()` to understand all boolean ops; handlers are small but depend on band semantics.
  - Cross-check invariants before/after each transform (`mirror_region`, `scale_region`) when debugging geometry bugs.
  - Review empty-region encoding convention (single zero rect on wire) for client/server interoperability.

