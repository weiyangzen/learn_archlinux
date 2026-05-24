# Research: sources/gaming/wine/server/unicode.h

Source group: `group-020484-555affd51976`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/server/token.c`

- **Purpose**: Implements Wine server token objects (primary/impersonation), privilege/group/SID storage, token duplication/filtering, ACL/SD validation, and server request handlers for token operations and access checks.
- **Important symbols/config**:
  - Global privilege LUID constants (`Se*Privilege`) and well-known SIDs (`world_sid`, `local_system_sid`, `builtin_admins_sid`, etc.).
  - `struct token`, `struct privilege`, `struct group`, `token_ops`, `token_type`.
  - `prev_luid_value` + `allocate_luid()` as local LUID allocator.
  - Security helpers: `acl_is_valid()`, `sd_is_valid()`, `extract_security_labels()`, `replace_security_labels()`.
  - Core auth logic: `token_access_check()`, `token_check_privileges()`, `token_sid_present()`.
- **Dependencies**:
  - Server object/handle framework (`handle.h`, `request.h`, `object_ops` patterns).
  - Process/thread security context (`thread.h`, `process.h`, `security.h`).
  - SID/ACL/SD utilities (`sid_valid_size`, `sd_get_*`, `set_ace`, `map_access`, `default_set_sd`).
- **Integration role**:
  - Central security enforcement path for object access decisions (`check_object_access()` calls into `token_access_check()`).
  - Exposes RPC handlers (`DECL_HANDLER(...)`) for create/open/duplicate/filter/query/adjust token behavior used by Wine clients.
  - Provides default admin token construction (`token_create_admin`) and linked elevation token switching (`create_linked_token`).
- **Risks / edge cases**:
  - `allocate_luid()` is monotonic global state; wraparound/concurrency assumptions depend on server threading model.
  - `security_unix_uid_to_sid()` is intentionally simplistic (current UID vs anonymous), so identity fidelity is limited.
  - Access-check correctness is sensitive to DACL ordering and deny/allow merge logic; regressions here are high impact.
  - `token_create_admin()` uses fixed logon SID tail (`FIXME` comment), which weakens Windows-accurate isolation semantics.
- **Study notes**:
  - Trace callers of `check_object_access()` and `set_sd_defaults_from_token()` for full authorization flow.
  - Verify token mutation paths always bump `modified_id` consistently.
  - Compare behavior against Windows for `MAXIMUM_ALLOWED`, owner rights, and mandatory label handling.

## FILE: `sources/gaming/wine/server/trace.c`

- **Purpose**: Provides server-side trace formatting for requests/replies and complex varargs payloads (security descriptors, contexts, APC, IOCTLs, network endpoints, debug events, etc.).
- **Important symbols/config**:
  - Global trace cursor mechanics via `cur_data`/`cur_size` and `remove_data()`.
  - Core entry points: `trace_request()` and `trace_reply()`.
  - Huge family of `dump_*` / `dump_varargs_*` helpers for typed pretty-printing.
  - Status mapping through `get_status_name()` and `status_names`.
- **Dependencies**:
  - Generated/declared protocol metadata (`request_trace.h`, `req_names`, `req_dumpers`, `reply_dumpers`).
  - Many protocol structs/unions from server headers (`request.h`, `security.h`, `win*`, socket headers).
  - Unicode dumping uses `dump_strW()` from unicode utilities.
- **Integration role**:
  - Debug/diagnostic layer for Wine server IPC, crucial for investigating protocol/data-shape bugs.
  - Decodes raw request/reply blobs into semantically meaningful logs across many subsystems.
- **Risks / edge cases**:
  - Parser-style dumpers must keep `cur_size` bookkeeping exact; mismatches can desync later decoding in same trace.
  - Heavy trust in structure layout/version alignment; protocol drift can cause misleading traces.
  - Some payloads are intentionally shallow (`dump_varargs_message_data()` has `FIXME`), reducing diagnostic depth.
  - Large dumps may impact performance when tracing is enabled.
- **Study notes**:
  - Inspect `request_trace.h` generation path to understand how request-specific dumpers are wired.
  - For debugging a specific request, start at `trace_request()` -> request index -> corresponding dumper.

## FILE: `sources/gaming/wine/server/unicode.c`

- **Purpose**: Implements server-internal Unicode/case-mapping helpers, escaped-string parsing/printing, and loading of NLS case tables (`l_intl.nls`).
- **Important symbols/config**:
  - UTF-8 decode tables: `utf8_length`, `utf8_mask`, `utf8_minval`.
  - Global `casemap` and `to_lower()` lookup logic.
  - String utilities: `memicmp_strW()`, `hash_strW()`, `ascii_to_unicode_str()`, `parse_strW()`, `dump_strW()`.
  - Path/NLS loading pipeline: `get_nls_dir()`, `build_relative_path()`, `load_intl_file()`.
- **Dependencies**:
  - File abstraction and fd handling (`file.h`, `open_fd`, `get_unix_fd`).
  - Platform-specific executable path discovery (`/proc/self/exe`, `sysctl`, `_NSGetExecutablePath`).
  - Build-time directory macros (`BINDIR`, `DATADIR`).
- **Integration role**:
  - Provides case-insensitive comparisons/hashing used by server object naming and lookup.
  - Trace/logging and parser code depend on Unicode escape encode/decode behavior.
  - Startup hard-depends on `l_intl.nls` format correctness for case mapping.
- **Risks / edge cases**:
  - `casemap` must load correctly; failures are fatal.
  - `parse_strW()` ignores invalid UTF-8 bytes and returns `-1` on overflow/missing delimiter; callers must handle this strictly.
  - NLS file parsing uses low-level offsets; malformed file detection exists but remains format-fragile.
- **Study notes**:
  - Check initialization order: ensure `load_intl_file()` runs before any case-folding usage.
  - Validate assumptions around escaped-string grammar if reused for protocol parsing.

## FILE: `sources/gaming/wine/server/unicode.h`

- **Purpose**: Public server header declaring Unicode utility APIs used across server modules.
- **Important symbols/config**:
  - Exports for compare/hash/parse/dump and NLS load.
  - Ownership annotations on `ascii_to_unicode_str()` (`__WINE_DEALLOC(free)`, `__WINE_MALLOC`).
- **Dependencies**:
  - Relies on shared server types (`WCHAR`, `data_size_t`, `struct unicode_str`, `struct fd`).
- **Integration role**:
  - Contract surface for Unicode behavior used by tracing, object naming, and request parsing code.
- **Risks / edge cases**:
  - API consumers must respect byte-size semantics (`len` in bytes, not character count).
- **Study notes**:
  - Cross-check all callers for correct `len` units and error handling of `parse_strW()`.

## FILE: `sources/gaming/wine/server/user.c`

- **Purpose**: Manages server-side USER handle table bookkeeping (allocation, lookup, free, iteration) tied to shared session user-entry storage.
- **Important symbols/config**:
  - Storage: `server_objects[]`, `freelist`, `nb_handles`.
  - Mapping helpers: `handle_to_entry()`, `entry_to_handle()`, generation validation.
  - Lifecycle: `alloc_user_entry()`, `free_user_entry()`, `alloc_user_handle()`, `free_user_handle()`.
  - Cleanup path: `free_process_user_handles()` selective by object type and PID.
  - RPC handlers: `alloc_user_handle`, `free_user_handle`.
- **Dependencies**:
  - Shared session memory (`shared_session->user_entries`).
  - Thread/process identity (`get_thread_id`, `get_process_id`, `current`).
  - Memory ordering primitive `WriteRelease64` for publishing entry state.
- **Integration role**:
  - Bridges client-visible USER handle values and server object pointers.
  - Supports USER subsystem object lifecycle and per-process cleanup.
- **Risks / edge cases**:
  - Global arrays/counters imply capacity/range concerns (`MAX_USER_HANDLES`, `nb_handles` growth).
  - Handle generation logic allows zero/`0xffff` special handling; correctness depends on consumers honoring full handle semantics.
  - Concurrency safety depends on broader server synchronization model; local code has minimal locking visible.
- **Study notes**:
  - Inspect where `shared_session` and `MAX_USER_HANDLES` are initialized/enforced.
  - Review all `NTUSER_OBJ_*` cleanup policies for leak/stale-handle behavior.

## FILE: `sources/gaming/wine/server/user.h`

- **Purpose**: Core USER subsystem declarations for Wine server: winstation/desktop structs, handle APIs, and cross-module function contracts (queue/window/clipboard/hooks/region/etc.).
- **Important symbols/config**:
  - Major state structs: `struct winstation`, `struct desktop`, `struct key_repeat`.
  - USER handle API prototypes matching `user.c`.
  - Extensive subsystem interfaces for windowing/input/hook/region management.
  - Inline geometry/DPI helpers (`intersect_rect`, `union_rect`, `scale_dpi_rect`, etc.).
  - `get_valid_window_handle()` inline validation helper with Win32 error mapping.
- **Dependencies**:
  - Server protocol types (`wine/server_protocol.h`), Unicode utilities, and many forward-declared server objects.
- **Integration role**:
  - Shared contract header tying together most USER server modules.
  - Defines common data structures used by desktop/input/window management logic.
- **Risks / edge cases**:
  - Inline geometry/math helpers are widely reused; subtle arithmetic/sign errors can propagate broadly.
  - Header-level coupling is high; structural changes can have large rebuild and behavioral impact.
- **Study notes**:
  - Map implementations of each declared API across files to understand ownership boundaries.
  - Verify DPI scaling call sites for negative-coordinate correctness and rounding behavior.

