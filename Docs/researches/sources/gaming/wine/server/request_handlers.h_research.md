# Research: sources/gaming/wine/server/request_handlers.h

Source group: `group-020481-477781b6a03f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/server/registry.c`

- **Purpose**: Implements wineserver’s in-memory Windows Registry object model plus persistence (`system.reg`, `userdef.reg`, `user.reg`) and request handlers for key/value operations.
- **Important symbols/config**:
  - Core structs: `struct key`, `struct key_value`, `struct notify`, `struct file_load_info`.
  - Object plumbing: `key_ops`, `key_type`, `root_key`.
  - Flags: `KEY_VOLATILE`, `KEY_DELETED`, `KEY_DIRTY`, `KEY_SYMLINK`, `KEY_WOWSHARE`, `KEY_PREDEF`, and internal `OBJ_KEY_WOW64`.
  - Limits: `MAX_NAME_LEN`, `MAX_VALUE_LEN`; sorted arrays for subkeys/values with binary search (`find_subkey`, `find_value`).
  - Persistence/timers: `save_branch_info[]`, `periodic_save()`, `flush_registry()`, `save_period`.
- **Dependencies**:
  - Server object/handle/process/event/security/time subsystems (`object.h`, `handle.h`, `process.h`, `security.h`, timer APIs).
  - Unicode parsing/serialization helpers (`parse_strW`, `dump_strW`, `memicmp_strW`).
  - File/socket-facing helpers through server infra (`get_file_obj`, `file_set_error`, `config_dir_fd`, `server_dir_fd`).
- **Integration role**:
  - Backend for registry protocol requests via `DECL_HANDLER(...)` block (`create_key`, `open_key`, `set_key_value`, `load_registry`, etc.).
  - Ties registry initialization to machine/WoW64 setup (`init_supported_machines`, `Wow6432Node` handling) and server lifecycle (periodic save).
- **Risks / edge cases**:
  - Correctness depends on keeping subkey/value arrays sorted; corruption here breaks lookup semantics.
  - Global `chdir` usage during save/load (`config_dir_fd`/`server_dir_fd`) is process-wide state.
  - Symlink behavior is partial/complex (`KEY_SYMLINK`, `SymbolicLinkValue`, TODO note at top).
  - `KEY_PREDEF` keys intentionally reject many operations; callers must handle returned NTSTATUS codes.
- **Study notes**:
  - Follow request path: handler -> internal helper (`create_key`/`open_key`) -> object manager callbacks.
  - Trace `touch_key()` + notify path for change propagation semantics.
  - Compare text format v2 parser/writer (`load_keys`/`save_all_subkeys`) for round-trip behavior.

## `sources/gaming/wine/server/request.c`

- **Purpose**: Central request transport/runtime for wineserver: socket setup, lock arbitration, daemonization, request read/dispatch/reply, and FD passing.
- **Important symbols/config**:
  - Globals: `current`, `global_error`, `server_start_time`, `server_dir`, `server_dir_fd`, `config_dir_fd`.
  - Socket/lock names: `server_socket_name` (`socket`), `server_lock_name` (`lock`).
  - Dispatch path: `read_request()` -> `call_req_handler()` -> `send_reply()`/`write_reply()`.
  - Master socket object: `struct master_socket`, `master_socket_ops`, `master_socket_fd_ops`.
- **Dependencies**:
  - Process/thread/object/fd layers plus generated handler table (`request_handlers.h`).
  - Unix IPC/syscalls: `socket`, `bind`, `listen`, `accept`, `read/write/writev`, `sendmsg/recvmsg`, `fcntl` locks, `poll`.
- **Integration role**:
  - Owns server bootstrap (`open_master_socket`, `acquire_lock`, `create_server_dir`) and shutdown timer path (`close_master_socket` -> `flush_registry`).
  - Provides shared request helpers used by all handlers (`get_req_object_attributes`, reply buffer allocation).
- **Risks / edge cases**:
  - Protocol errors are fatal to client/process; partial reads/writes trigger termination.
  - Uses global `current` request context (non-reentrant by design).
  - Locking fallback behavior differs on filesystems lacking lock support (socket existence becomes lock signal).
  - Security relies on strict ownership/permission checks for config/server dirs and socket mode `0600`.
- **Study notes**:
  - Read alongside `thread.c/process.c/fd.c` to understand event-loop and object lifetime.
  - FD transfer path (`receive_fd`/`send_client_fd`) is critical for handle<->Unix-fd bridging.

## `sources/gaming/wine/server/request.h`

- **Purpose**: Public server-side request API header: handler declaration macro, request/reply helpers, and shared externs for request runtime.
- **Important symbols/config**:
  - `MAX_REQUEST_LENGTH` (8192).
  - `DECL_HANDLER(name)` convention used across handler implementations.
  - Inline helpers: `get_req_data()`, `get_req_data_size()`, `get_req_unicode_str()`, `get_reply_max_size()`, `set_reply_data()`.
  - Extern lifecycle/API functions (`read_request`, `write_reply`, `open_master_socket`, etc.).
- **Dependencies**:
  - `thread.h` (for `current`) and generated protocol types from `wine/server_protocol.h`.
- **Integration role**:
  - Shared contract between request runtime (`request.c`) and all request handler modules (including `registry.c`).
- **Risks / edge cases**:
  - Inline helpers assume valid `current` context; misuse outside handler/request flow is unsafe.
  - Size arithmetic correctness depends on prior validation in `request.c`.
- **Study notes**:
  - Use this as the entry map for how handler code accesses variable request payloads and reply buffers.

## `sources/gaming/wine/server/request_handlers.h`

- **Purpose**: Auto-generated protocol glue: declares every `req_*` handler and builds the `req_handlers[REQ_NB_REQUESTS]` dispatch table.
- **Important symbols/config**:
  - Massive ordered `DECL_HANDLER(...)` list covering all server domains (process, sync, file, registry, GUI, token, etc.).
  - `req_handlers[]` function-pointer table used directly by `call_req_handler()` in `request.c`.
  - Extensive `C_ASSERT` ABI checks (`sizeof`/`offsetof`) for protocol structs and scalar types.
- **Dependencies**:
  - Generated from `server/protocol.def` via `tools/make_requests`; includes `request.h`.
- **Integration role**:
  - Single compile-time source of truth for request ID -> handler mapping and binary layout compatibility.
- **Risks / edge cases**:
  - Manual edits are unsafe (file is generated and overwritten).
  - Handler order must stay exactly aligned with `enum request`; generator enforces this.
  - ABI asserts are strict; platform/compiler drift will fail build early (intentional safeguard).
- **Study notes**:
  - For protocol changes, modify `server/protocol.def` and regenerate; do not patch this file directly.
  - Use registry-related entries here (`req_create_key`, `req_open_key`, etc.) to trace dispatch linkage to `registry.c`.

