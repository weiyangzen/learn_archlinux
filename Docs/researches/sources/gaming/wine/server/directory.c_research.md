# Research: sources/gaming/wine/server/directory.c

Source group: `group-020477-08134a71a191`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/server/device.c`
- **Purpose**: Implements Wine server-side device/IRP plumbing: device managers, device objects, open device files, IRP queueing/dispatch, async completion, cancellation, and client-kernel object pointer association.
- **Important symbols/config**:
  - Core structs: `device_manager`, `device`, `device_file`, `irp_call`, `kernel_object`.
  - Queueing/dispatch: `add_irp_to_queue()`, `queue_irp()`, `get_next_device_request` handler, `set_irp_result()`.
  - Pointer bridge: `set_kernel_object()`, `kernel_object_from_ptr()`, `grab_kernel_object()`, RB tree `manager->kernel_objects`.
  - Lifecycle: `create_device_manager()`, `create_device()`, `delete_device()`, `free_kernel_objects()`.
  - IRP types handled in `fill_irp_params()` (`CREATE/CLOSE/READ/WRITE/FLUSH/IOCTL/VOLUME/CANCEL/FREE`).
- **Dependencies**:
  - `object.h` object model + ops tables.
  - `file.h` async/fd interfaces and `iosb`.
  - `handle.h` for handle allocation/lookup.
  - `request.h` `DECL_HANDLER(...)` server protocol entrypoints.
  - `wine/rbtree.h` for pointer lookup map.
- **Integration role**:
  - Bridges user-side driver logic with server fd/object world.
  - Used by directory/bootstrap code via `create_unix_device()` and by fd/file async infrastructure for device I/O calls.
- **Risks**:
  - Refcount/queue correctness is fragile (`irp->file` nulling, dual queue removal, async ownership).
  - Cancellation race windows (`irp->canceled` + delayed `CANCEL` IRP once `user_ptr` exists).
  - Kernel pointer bookkeeping must stay consistent across per-object lists and manager RB tree.
- **Study notes**:
  - Trace `get_next_device_request` end-to-end; it is the critical state machine.
  - Compare destroy paths (`device_file_destroy`, `device_manager_destroy`, `delete_file`) for leak/double-release invariants.

---

### `sources/gaming/wine/server/directory.c`
- **Purpose**: Implements NT object directory namespace management, object type directory population, and global/session namespace bootstrap.
- **Important symbols/config**:
  - Types: `objtype_type`, `directory_type`, `object_type`.
  - Namespace operations: `directory_lookup_name()`, `directory_link_name()`, `create_directory()`.
  - Bootstrapping: `init_directories()`, `create_session()`.
  - Registered object types list: `types[]` (device/file/event/process/etc.).
  - Default hash sizing: `HASH_SIZE=7`, special larger hash for per-session `BaseNamedObjects` (37).
- **Dependencies**:
  - `file.h` for device/mapping creators used during initialization.
  - Handle/process/request layers for open/create/query handlers.
  - Unicode/path helpers (`unicode.h`, `get_path_element()`).
- **Integration role**:
  - Central object namespace root (`root_directory`) used by open/lookup across server subsystems.
  - Creates canonical Windows-style links (`GLOBALROOT`, `NUL`, `PIPE`, `MAILSLOT`, console aliases).
- **Risks**:
  - Path parsing edge cases (`\\` handling, STATUS_OBJECT_PATH_NOT_FOUND/INVALID).
  - Initialization ordering assumptions (root/session directories, permanent objects).
- **Study notes**:
  - Map namespace tree created in `init_directories()`; this explains many path resolutions elsewhere.
  - Verify status-code parity with Windows for malformed paths and duplicate objects.

---

### `sources/gaming/wine/server/event.c`
- **Purpose**: Implements event and keyed-event kernel objects, including signaling semantics and request handlers.
- **Important symbols/config**:
  - `event_type`, `keyed_event_type`.
  - Internal sync object: `event_sync` (`manual`, `signaled`) + ops (`signaled/satisfied/signal`).
  - Event object wrapper: `struct event { sync; kernel_object list; }`.
  - Keyed event matching logic: `matching_op()`, `keyed_event_signaled()`.
  - API handlers: `create/open/event_op/query_event`, keyed-event create/open.
- **Dependencies**:
  - Wait queue/thread/process infrastructure.
  - Handle/request/security/object frameworks.
  - In-proc sync support (`create_inproc_event_sync`, `create_inproc_internal_sync`) when available.
- **Integration role**:
  - Base synchronization primitive consumed broadly by server objects.
  - Event kernel-object list integrates with device manager kernel-pointer mapping.
- **Risks**:
  - Semantics divergence risk between in-proc and server sync paths.
  - Keyed-event pairing depends on same-process and matching key/op logic; subtle starvation/fairness behavior.
- **Study notes**:
  - Follow `event_signal()` access checks (`EVENT_MODIFY_STATE`) and signal path constraints (`signal == -1` assertion).
  - Validate keyed-event behavior against Windows edge cases.

---

### `sources/gaming/wine/server/fd.c`
- **Purpose**: Core fd subsystem: poll loop, timeout scheduler, Unix fd/object wrapping, sharing/locking/disposition/rename/eof, async I/O orchestration, ioctl/reparse handling, and completion integration.
- **Important symbols/config**:
  - Core objects: `fd`, `device`, `inode`, `file_lock`, `closed_fd`, `timeout_user`.
  - Event backends: `epoll`/`kqueue`/`event ports`/fallback `poll`.
  - Sharing checks: `check_sharing()`.
  - Locking: `set_unix_lock()`, `lock_fd()`, `unlock_fd()`, `remove_unix_locks()`.
  - Open/dup: `open_fd()`, `alloc_pseudo_fd()`, `dup_fd_object()`, `create_anonymous_fd()`.
  - Async: `fd_queue_async()`, `default_fd_*`, `register_async` handler.
  - Metadata ops: disposition (`set_fd_disposition`), rename/link (`set_fd_name`), EOF (`set_fd_eof`).
  - Reparse xattr path: `FSCTL_*_REPARSE_POINT`, `XATTR_REPARSE`.
- **Dependencies**:
  - Heavy OS interfaces (`open/poll/fcntl/statfs/xattr/...`) and many platform ifdefs.
  - Server object/handle/request/process/async/completion stack.
- **Integration role**:
  - Foundational I/O layer for file/device/pipe/socket abstractions across Wine server.
  - Exposes protocol handlers (`read/write/ioctl/get_file_info/...`) used by clients.
- **Risks**:
  - Very high complexity and platform divergence.
  - Locking and pending-close logic (`inode->closed`) can easily regress.
  - Rename/disposition/reparse operations can desync Unix/NT names if error paths are mishandled.
  - Poll backend fallback paths may behave differently under stress.
- **Study notes**:
  - Treat this as core runtime path; prioritize invariants around refcounts, `inode->open/locks/closed`, and async queue wakeup behavior.
  - Build test matrix around sharing violations, mmap/delete interactions, and unmount behavior.

---

### `sources/gaming/wine/server/file.c`
- **Purpose**: Implements server file object type on top of `fd`, including create/open policy, SD<->mode mapping, and file lock request handlers.
- **Important symbols/config**:
  - `file_type`, `struct file { fd, access, mode, uid, kernel_object list }`.
  - Constructors: `create_file_for_fd()`, `create_file_for_fd_obj()`, internal `create_file()`.
  - Security translation: `mode_to_sd()`, `sd_to_mode()`, `file_get_sd()`, `file_set_sd()`.
  - File ops integration: `file_ops`, `file_fd_ops`.
  - Error translation: `file_set_error()` from `errno` to NTSTATUS.
- **Dependencies**:
  - Depends heavily on `fd.c` exported functions and async/default fd ops.
  - Security/token subsystem for ACL/SID mapping.
  - Directory object pathing for root-relative opens.
- **Integration role**:
  - Main regular-file server object exposed through handle layer.
  - Bridges Windows create semantics (`FILE_CREATE`, `FILE_OPEN_IF`, etc.) to Unix flags and mode bits.
- **Risks**:
  - ACL/mode mapping is approximate; parity gaps possible (owner/group semantics, missing `fchown` path).
  - Create/open semantics subtleties (supersede/overwrite collision behavior marked FIXME).
- **Study notes**:
  - Cross-check create disposition behaviors and returned statuses against Windows tests.
  - Track where `file_uid/mode` cache invalidates to avoid stale SD reporting.

---

### `sources/gaming/wine/server/file.h`
- **Purpose**: Central header for fd/file/async/mapping/device APIs and shared types/constants used across server modules.
- **Important symbols/config**:
  - Key structs: `iosb`, `async_queue`, `fd_ops`.
  - API surface for fd lifecycle, async I/O, locking, poll, mappings, completion, device factories.
  - Timeout globals/utilities: `current_time`, `monotonic_time`, `TICKS_PER_SEC`, timeout conversion helpers.
  - Access masks/constants: `FILE_UNIX_READ_ACCESS`, `FILE_UNIX_WRITE_ACCESS`, `FILE_MAPPING_*`.
- **Dependencies**:
  - Includes `object.h`; forward-declares many cross-module types.
- **Integration role**:
  - Contract layer between `fd.c`, `file.c`, device modules, async/memory/completion systems.
- **Risks**:
  - Signature drift risk: many externs and callback contracts; mismatch causes subtle runtime bugs.
- **Study notes**:
  - Keep this as the canonical map of subsystem boundaries.
  - When analyzing behavior, start by locating relevant `fd_ops` callback path here.

---

### `sources/gaming/wine/server/handle.c`
- **Purpose**: Implements process/global handle tables, handle allocation/duplication/close, access checks, inheritance, pseudo-handles, and object/security query handlers.
- **Important symbols/config**:
  - Table structs: `handle_entry`, `handle_table`.
  - Encoding: index<->handle conversion (4-byte multiple), global obfuscation (`HANDLE_OBFUSCATOR`).
  - Reserved bits embedded in access (`RESERVED_INHERIT`, `RESERVED_CLOSE_PROTECT`).
  - Core ops: `alloc_handle*`, `get_handle_obj()`, `duplicate_handle()`, `close_handle()`, `open_object()`.
  - Pseudo-handle resolver: `get_magic_handle()`.
  - Enumeration handlers: system handles, object info/name, permanence, compare.
- **Dependencies**:
  - Object/process/thread/security/request/directory subsystems.
- **Integration role**:
  - Central authority for object lifetime via handle counts and per-process access mediation.
  - Used by nearly every `DECL_HANDLER` path needing object lookup or duplication.
- **Risks**:
  - Security-sensitive: access mask checks and duplication escalation paths must be exact.
  - Embedded flag bits in access can cause subtle bugs if not consistently masked.
  - Global-handle table lifecycle/permanence needs careful handling.
- **Study notes**:
  - Trace `duplicate_handle()` branches (`SAME_ACCESS`, `MAKE_GLOBAL`, `CLOSE_SOURCE`) for privilege behavior.
  - Verify pseudo-handle handling against expected Windows semantics.

---

### `sources/gaming/wine/server/handle.h`
- **Purpose**: Public handle subsystem interface for allocation, lookup, duplication, inheritance copy, and enumeration.
- **Important symbols/config**:
  - Exposes major APIs from `handle.c` (`alloc_handle`, `get_handle_obj`, `duplicate_handle`, `open_object`, etc.).
  - Declares process handle-table lifecycle helpers and typed handle enumeration callback API.
- **Dependencies**:
  - Uses `windef.h`, `wine/server_protocol.h`, and forward declarations for object/process types.
- **Integration role**:
  - Thin contract consumed by all server modules needing safe object-handle interaction.
- **Risks**:
  - Minimal logic here; main risk is misuse of access/attr contract by callers.
- **Study notes**:
  - Treat function comments as policy: e.g., `alloc_handle` assumes pointer begins with `struct object`.

