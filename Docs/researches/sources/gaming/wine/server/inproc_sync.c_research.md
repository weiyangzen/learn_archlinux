# Research: sources/gaming/wine/server/inproc_sync.c

Source group: `group-020478-6f354866284d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/server/hook.c`

- **Purpose:** Server-side implementation of Windows hook chains (thread/local + desktop/global), including install/remove and hook-chain traversal RPC handlers.
- **Important symbols/config:**
  - `struct hook`, `struct hook_table` (`hooks[NB_HOOKS]`, per-chain `counts[]` use counters).
  - Filtering helpers: `run_hook_in_thread()`, `run_hook_in_current_thread()`.
  - Traversal: `get_first_valid_hook()`, `get_next_hook()`.
  - Lifecycle: `add_hook()`, `remove_hook()`, `free_hook()`, `release_hook_chain()`.
  - RPC handlers: `set_hook`, `remove_hook`, `start_hook_chain`, `finish_hook_chain`, `get_hook_info`.
- **Dependencies/integration role:** Integrates with server object model, desktop/thread/process state, user handles, queue hook counters, and async Wine event posting (`post_win_event`) for out-of-context winevent hooks.
- **Risks:**
  - Deferred deletion (`hook->proc = 0`) relies on balanced `counts[]`; mismatches can leak dead hooks.
  - Low-level hook owner-thread routing + debug suspend checks are subtle and easy to regress.
  - Global hook counter updates iterate desktop threads; correctness depends on `run_hook_in_thread()` symmetry.
- **Study notes:** Focus on chain use-count protocol (`start_hook_chain`/`finish_hook_chain`) and why global + queue tables are both counted/released.

---

## FILE: `sources/gaming/wine/server/inproc_sync.c`

- **Purpose:** In-process sync backend using Linux `ntsync` device FDs, with fallback stubs when unsupported.
- **Important symbols/config:**
  - Compile-time gates: `HAVE_LINUX_NTSYNC_H`, `NTSYNC_IOC_EVENT_READ`.
  - `get_inproc_device_fd()` opens `/dev/ntsync` once (cached static fd).
  - `struct inproc_sync` with `type`, `fd`, list `entry`; global mutex list `inproc_mutexes`.
  - Creators: `create_inproc_*_sync()` for event/internal/mutex/semaphore.
  - `abandon_inproc_mutexes()` issues `NTSYNC_IOC_MUTEX_KILL`.
  - RPC handler `get_inproc_sync_fd` exports fd to client (`send_client_fd`).
- **Dependencies/integration role:** Bridges Wine server object waits/signals to kernel ntsync primitives and enables user-mode fast-path sync via shared fd semantics.
- **Risks:**
  - Unsupported builds silently return `STATUS_NOT_IMPLEMENTED` path; caller behavior must handle fallback.
  - ioctl failures are coarsely mapped to `STATUS_TOO_MANY_OPENED_FILES` in creators.
  - Global mutex list correctness is critical for thread-abandon semantics.
- **Study notes:** Compare behavior between ntsync-enabled and stub builds; check how higher-level objects (mutex/semaphore/event) switch between server/inproc sync.

---

## FILE: `sources/gaming/wine/server/mach.c`

- **Purpose:** macOS debugger/process-control backend using Mach ports (when `USE_MACH`).
- **Important symbols/config:**
  - Bootstrap registration of `server_mach_port` in `init_tracing_mechanism()`.
  - Per-process trace port capture in `init_process_tracing()` (receives task ports over Mach messages).
  - Context ops: `get_thread_context()` / `set_thread_context()` handle debug registers on x86/x64.
  - Rosetta handling via `is_rosetta()` (special restrictions for debug regs / memory writes).
  - Remote memory ops: `read_process_memory()`, `write_process_memory()` with protection workaround flow.
- **Dependencies/integration role:** Backend for server debugger APIs, signal delivery (`send_thread_signal`), and cross-process memory access on macOS.
- **Risks:**
  - Complex write fallback path (suspend/protect/write/restore across regions) is fragile.
  - Rosetta behavior diverges from native; potential mismatch with Windows expectations.
  - Port-right extraction failures collapse to access-denied style errors.
- **Study notes:** Trace error translation (`mach_set_error`) and compare with ptrace-based backends for semantic differences.

---

## FILE: `sources/gaming/wine/server/mailslot.c`

- **Purpose:** Implements mailslot IPC objects (reader endpoint + writer handles) and mailslot device namespace.
- **Important symbols/config:**
  - `struct mailslot` with message queue, writers list, async read queue, timeout/max message size metadata.
  - `struct mail_writer` for write-only opens.
  - Device objects: `mailslot_device`, `mailslot_device_file`.
  - Core flow: writes enqueue `mailslot_message` (IOSB-backed), reads dequeue via `reselect_mailslot()`.
  - Handlers: `create_mailslot`, `set_mailslot_info`.
- **Dependencies/integration role:** Uses generic object/fd/async subsystems to emulate Win32 mailslot behavior under `\Device\Mailslot`-style namespace patterns.
- **Risks:**
  - Message queue growth appears unbounded in this file.
  - `max_msgsize` is reported but not enforced in shown write path.
  - Sharing logic between multiple writers/readers is subtle and policy-heavy.
- **Study notes:** Follow `reselect_mailslot()` as the central async pump; verify timeout semantics (`0` vs `-1` handling).

---

## FILE: `sources/gaming/wine/server/main.c`

- **Purpose:** Wineserver entrypoint: option parsing, startup environment, and subsystem initialization order.
- **Important symbols/config:**
  - Globals: `debug_level`, `foreground`, `master_socket_timeout`.
  - Custom getopt-like parser supports short/long options and optional args (`-d`, `-k`, `-p`).
  - `init_limits()` raises `RLIMIT_NOFILE` (with macOS-specific fallback).
  - Startup sequence: sockets -> time/signals -> memory -> directories/intl -> threading/registry -> `main_loop()`.
- **Dependencies/integration role:** Process bootstrap coordinator for all server modules.
- **Risks:**
  - Custom option parser has nontrivial ambiguity handling; regressions can affect CLI compatibility.
  - Signal handlers intentionally call `exit()` to run `atexit` cleanup; behavior depends on later signal re-init.
- **Study notes:** Keep initialization order in mind when debugging early-start failures.

---

## FILE: `sources/gaming/wine/server/mapping.c`

- **Purpose:** Core section/mapping subsystem: file/anonymous mappings, PE image mapping metadata, per-process views, and shared session memory allocator.
- **Important symbols/config:**
  - Objects: `mapping`, `memory_view`, `ranges` (commit tracking), `shared_map` (shared PE writable sections).
  - PE parsing pipeline: `get_image_params()` + helpers (`load_export_name`, `load_version_resource`, `load_clr_header`, `load_cfg_header`).
  - Address management: `assign_map_address()`, `free_map_addr()`, 32/64-bit free-range pools.
  - Session shared memory: `create_session_mapping()`, `alloc_shared_object()`, `invalidate_shared_object()`.
  - RPC handlers include `create_mapping`, `map_view`, `map_image_view`, `get_mapping_info`, etc.
- **Dependencies/integration role:** Central to process virtual memory model, debug load/unload events, PE loader metadata propagation, and server-client shared object cache coherence.
- **Risks:**
  - Large amount of size/offset arithmetic; overflow and alignment errors are high-impact.
  - Temp file + cwd switching (`fchdir`) for executable mappings can have global side effects.
  - Shared PE mapping cache (`shared_map_list`) lifetime/identity must stay consistent across opens.
- **Study notes:** Study separately in layers: generic mappings, PE-image specifics, then session SHM allocator.

---

## FILE: `sources/gaming/wine/server/mutex.c`

- **Purpose:** Server-side mutant (mutex) object semantics, with optional inproc ntsync-backed sync object creation.
- **Important symbols/config:**
  - `mutex_type` access mapping.
  - `struct mutex_sync` (owner, recursion `count`, `abandoned`, owner thread list linkage).
  - `do_grab()` / `do_release()` implement recursive ownership rules.
  - `create_mutex_sync()` switches to `create_inproc_mutex_sync()` when ntsync device exists.
  - Handlers: `create_mutex`, `open_mutex`, `release_mutex`, `query_mutex`.
- **Dependencies/integration role:** Hooks into wait queues, thread-owned mutex tracking, thread teardown (`abandon_mutexes`), and object handle/security layer.
- **Risks:**
  - Recursion counter wraparound noted by FIXME.
  - Some code paths assert non-inproc sync object type; mixed backend behavior needs careful call-path separation.
- **Study notes:** Verify abandoned-state behavior across both server-sync and ntsync paths.

---

## FILE: `sources/gaming/wine/server/named_pipe.c`

- **Purpose:** Full named-pipe server/client implementation with message queues, connect/listen state machine, async I/O, and FSCTL operations.
- **Important symbols/config:**
  - Core structs: `named_pipe`, `pipe_server`, `pipe_end` (client/server common), `pipe_message`.
  - Namespacing via `named_pipe_device` and directory/file pseudo-objects.
  - State transitions: LISTENING / CONNECTED / DISCONNECTED / CLOSING.
  - Async orchestration: `reselect_read_queue()`, `reselect_write_queue()`, read/write queues + waiter/listener queues.
  - IOCTLs: listen/disconnect/peek/transceive/wait/impersonate/get connection attributes.
  - Handlers: `create_named_pipe`, `set_named_pipe_info`.
- **Dependencies/integration role:** Emulates Windows named-pipe semantics on top of Wine server object/fd/async framework.
- **Risks:**
  - Complex async recursion control (`ignore_reselect` global) is subtle.
  - Queue memory/backpressure and quota behavior are partially TODO/FIXME.
  - `FSCTL_PIPE_IMPERSONATE` currently duplicates current process token (not client token), explicitly marked FIXME.
- **Study notes:** Build a state/event table from `pipe_server_ioctl`, `named_pipe_open_file`, and `pipe_end_disconnect`.

---

## FILE: `sources/gaming/wine/server/object.c`

- **Purpose:** Fundamental object manager for Wine server: allocation/refcounting, namespaces, named lookup/create/open, default ops, and security descriptor plumbing.
- **Important symbols/config:**
  - `struct namespace` hash buckets; `find_object()`, `lookup_named_object()`, `create_named_object()`.
  - Object lifecycle: `alloc_object()`, `grab_object()`, `release_object()`, `unlink_named_object()`.
  - Memory helpers: `mem_alloc()`, `memdup()`, debug poisoning/valgrind hooks.
  - Default ops: `default_get_sync`, `default_map_access`, `default_get_sd`/`default_set_sd`, `no_*`.
  - Reserve-object types (`apc_reserve_ops`, `completion_reserve_ops`) and allocate/bind APIs.
- **Dependencies/integration role:** Base infrastructure every server object type relies on (naming, lifetime, ACLs, handle model).
- **Risks:**
  - Refcount correctness is global correctness; misuse causes leaks/UAF.
  - Path lookup recursion guard (`>32`) prevents runaway traversal but can reject deeply nested cases.
  - Security descriptor merge logic is complex and easy to mis-handle for partial updates.
- **Study notes:** Understand `create_named_object()` + `OBJ_OPENIF` semantics first; many higher-level object behaviors depend on these exact error/type outcomes.

