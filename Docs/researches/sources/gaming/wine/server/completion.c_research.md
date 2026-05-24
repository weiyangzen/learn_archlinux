# Research: sources/gaming/wine/server/completion.c

Source group: `group-020476-d37576bdf53b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/server/Makefile.in`
- **Purpose:** Build definition for `wineserver` in this directory.
- **Important symbols/configuration:** `PROGRAMS = wineserver`; `SOURCES` lists core server modules (async, object/process/thread/file subsystems, UI/user objects, IPC, registry, etc.) plus manpage templates.
- **Dependencies:** Build flags/libraries are feature-driven: `INOTIFY_CFLAGS`, `INOTIFY_LIBS`, `PROCSTAT_LIBS`, `RT_LIBS`, and `LDEXECFLAGS`.
- **Integration role:** Central composition point for server-side Wine runtime pieces; determines which subsystems compile into the server binary.
- **Risks:** Feature flags can silently change behavior/platform coverage (e.g., inotify/procstat availability); build-time mismatch here affects runtime capabilities.
- **Study notes:** `unicode_EXTRADEFS` injects `BINDIR` and `DATADIR` macros, so path-dependent behavior may be in `unicode.c`/related code.

## FILE: `sources/gaming/wine/server/async.c`
- **Purpose:** Core server async I/O lifecycle: creation, queuing, completion, cancellation, timeout, and client handoff.
- **Important symbols/configuration:** `struct async`, `struct iosb`, `struct async_cancel`; state flags (`pending`, `unknown_status`, `direct_result`, `alerted`, `terminated`, `canceled`, `blocking`, `is_system`); handlers `cancel_sync`, `cancel_async`, `get_async_result`, `set_async_direct_result`.
- **Dependencies:** Heavy coupling to `fd` async queueing/cancel/reselect, APC delivery (`thread_queue_apc`), completion ports (`add_completion`), events, per-process async list, handle management, and timeout users.
- **Integration role:** Cross-cutting async substrate used by file/device/console/change-notify and other server objects; bridges Unix readiness and Win32 async semantics.
- **Risks:** Complex state machine with restart paths (`STATUS_ALERTED`, unknown initial status, direct-result flow), mutation during iteration (restart loops), and tight lifetime/handle ordering; easy area for race/use-after-release regressions.
- **Study notes:** Track transitions around `async_handoff()` and `async_set_result()` first; they define most correctness rules for completion signaling and client-visible status.

## FILE: `sources/gaming/wine/server/atom.c`
- **Purpose:** Implements server-managed atom tables for global and USER atom namespaces.
- **Important symbols/configuration:** `struct atom_table`, `struct atom_entry`; fixed atom range (`MIN_STR_ATOM`..`MIN_STR_ATOM + MAX_ATOMS`), hash buckets, refcounted entries, predefined global/user atoms.
- **Dependencies:** Unicode helpers (`hash_strW`, `memicmp_strW`), object framework, request handlers, USER/Win32 constants.
- **Integration role:** Provides shared string-to-atom identity used by window classes, properties, clipboard formats, and USER/OLE interoperability behavior.
- **Risks:** Fixed-capacity table (`MAX_ATOMS`) with no growth; refcount correctness is critical to avoid stale handles/leaks; numeric `#123` atom parsing has strict bounds.
- **Study notes:** `add_atom()/find_atom()/release_atom()` plus preloaded atom sets are the key compatibility surface.

## FILE: `sources/gaming/wine/server/change.c`
- **Purpose:** Directory change notification backend (`ReadDirectoryChanges*`-style behavior) with Linux `inotify` and fallback `dnotify`.
- **Important symbols/configuration:** `struct dir`, `struct change_record`, per-process `dir_cache`, global `change_list`, inode/watch graphs for recursive inotify tracking.
- **Dependencies:** `fd` async wakeups, process cache state, Unix fs/stat/poll/signal APIs, security descriptor mapping, optional `HAVE_SYS_INOTIFY_H`.
- **Integration role:** Converts kernel/fs events into Wine async notifications and optional event payloads (`filesystem_event`) for clients.
- **Risks:** Signal-path global scanning (`do_change_notify` is O(n)); recursive watch graph maintenance is intricate; rename cookie reconciliation is explicitly imperfect (`FIXME` can degrade rename fidelity).
- **Study notes:** Start from `read_directory_changes` and `read_change`; then map how `inotify_notify_all` populates `change_records`.

## FILE: `sources/gaming/wine/server/class.c`
- **Purpose:** Window class registration/state for a process, including shared metadata and atom linkage.
- **Important symbols/configuration:** `struct window_class` with `local` vs non-local, `atom`, `client_ptr`, and shared block `class_shm_t`; handlers `create_class`, `destroy_class`, `set_class_info`, `get_class_info`.
- **Dependencies:** User atom table, shared-memory object allocator, process class list, window lookup (`get_window_class`).
- **Integration role:** Server authority for class lifetime and mutable class attributes consumed by window creation and message dispatch paths.
- **Risks:** Duplicate-class checks/locality semantics are subtle; extra-byte bounds capped (4096) to prevent abuse; many `get_class_info` offsets return unsupported/invalid.
- **Study notes:** Review atom strategy: class name atom vs base-name/version atom (`name_offset`) and their refcount handling.

## FILE: `sources/gaming/wine/server/clipboard.c`
- **Purpose:** Clipboard ownership/open-state, format storage, synthesized formats, viewer/listener notifications, delayed rendering coordination.
- **Important symbols/configuration:** `struct clipboard`, `struct clip_format`; seqno-based cache validation; synthesized mappings (TEXT/OEM/UNICODE, DIB/BITMAP, metafile families).
- **Dependencies:** Winstation access checks, window validation, USER messaging (`WM_DRAWCLIPBOARD`, `WM_CLIPBOARDUPDATE`), process/thread cleanup hooks.
- **Integration role:** Session-scoped clipboard state machine serving open/close/set/get/enumerate requests and notification fanout.
- **Risks:** Open-lock semantics (`open_thread` + `open_win`) must stay consistent; delayed-render format cleanup on owner loss is edge-heavy; listener array growth/compaction can be a bug hotspot.
- **Study notes:** `close_clipboard()` + `synthesize_formats()` determines when seqno advances and when clients must invalidate caches.

## FILE: `sources/gaming/wine/server/completion.c`
- **Purpose:** IO completion port implementation (queue, waiters, dequeue/retrieve APIs).
- **Important symbols/configuration:** `struct completion`, `struct comp_msg`, `struct completion_wait`; exported type `IoCompletion`; handlers `create/open/add/remove/query/get_thread_completion`.
- **Dependencies:** Object namespace/open/handle ACL mapping, per-thread waiter state, async producers (`add_completion` used by async paths).
- **Integration role:** Central IOCP endpoint for async subsystems to post completion packets and for client threads to wait/dequeue.
- **Risks:** `concurrent` parameter is marked unused; queue depth and sync signal/reset must remain in lockstep; close-handle path must safely abandon/cleanup waiting threads.
- **Study notes:** Follow `remove_completion` and `completion_close_handle` together to understand normal vs teardown dequeue semantics.

## FILE: `sources/gaming/wine/server/console.c`
- **Purpose:** Full console object model and conhost bridge: console, server endpoint, screen buffers, input/output pseudo-devices, connection objects, ioctl routing.
- **Important symbols/configuration:** Object families (`console`, `console_server`, `screen_buffer`, `console_input/output`, `console_connection`), ioctl queues (`queue_host_ioctl`), blocking-read segregation (`read_queue`), ctrl-event propagation.
- **Dependencies:** Async framework, pseudo-fd layer, process console attachment, Unix termios/tty handling, `wine/condrv.h` ioctl protocol.
- **Integration role:** Translates Win32 console/file/ioctl semantics into server-mediated host-console operations and process-visible handles.
- **Risks:** High state complexity across multiple queues (`busy`, `queue`, `read_queue`), teardown ordering/cancellation, and terminal mode restoration; regressions here can break input responsiveness or leave terminal state corrupted.
- **Study notes:** The request pump is `get_next_console_request`; trace its “complete previous + dispatch next” flow to understand host/server synchronization.

## FILE: `sources/gaming/wine/server/d3dkmt.c`
- **Purpose:** Server-side D3DKMT global object registry and sharing (resources, sync objects, keyed mutexes, optional fd binding).
- **Important symbols/configuration:** `struct d3dkmt_object`, `d3dkmt_mutex`, shared wrapper objects (`dxgk_shared_resource`, `dxgk_shared_sync`), custom global handle table (`index_to_handle`/`handle_to_index` with `D3DKMT_HANDLE_BIT`).
- **Dependencies:** Object/handle namespace, optional inflight Unix fd transfer, named object sharing/open, thread-owned mutex tracking.
- **Integration role:** Provides cross-process/shareable graphics-kernel-style resource indirection for Wine’s D3DKMT compatibility paths.
- **Risks:** Custom handle table growth/capacity correctness is critical; keyed-wait bookkeeping and owner-abandon logic are concurrency-sensitive; runtime blob size checks differ by type (resource strictness).
- **Study notes:** Focus on `d3dkmt_object_create/open/share` plus `d3dkmt_mutex_acquire/release` to capture data and synchronization contracts.

## FILE: `sources/gaming/wine/server/debugger.c`
- **Purpose:** Debug object/event queue infrastructure for attach, event delivery, continue semantics, and exception queueing.
- **Important symbols/configuration:** `struct debug_obj`, `struct debug_event`, event state machine (`EVENT_QUEUED/SENT/DELAYED/CONTINUED`), handlers `wait_debug_event`, `continue_debug_event`, `debug_process`, `queue_exception_event`.
- **Dependencies:** Process/thread suspend/resume, memory view/image metadata for load/create events, handle allocation for debug payloads, debug flags (including kill-on-close behavior).
- **Integration role:** Coordinates debugger-target synchronization and translates internal process/thread/image transitions into debugger-consumable events.
- **Risks:** `DBG_REPLY_LATER` delayed-event logic is subtle; per-process “single active event” gating can deadlock if mismanaged; event detach/cleanup must correctly resume targets.
- **Study notes:** Trace lifecycle through `link_event` → `wait_debug_event` → `continue_debug_event`; that path defines correctness for debugger interaction and process stop/resume behavior.

