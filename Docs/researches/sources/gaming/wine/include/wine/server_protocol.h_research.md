# Research: sources/gaming/wine/include/wine/server_protocol.h

Source group: `group-020001-1599d4625f27`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/include/wine/server_protocol.h`
- **Purpose:** Auto-generated ABI contract for Wine client ↔ Wine server IPC (`request`/`reply` structs, shared enums/unions, object handles, protocol version).
- **Important symbols/config:** `request_header`, `reply_header`, `enum request` (`REQ_*` opcodes), `union generic_request/reply`, `SERVER_PROTOCOL_VERSION 939`, handle typedefs (`obj_handle_t`, `user_handle_t`, etc.), shared-memory structs (`desktop_shm_t`, `queue_shm_t`, `input_shm_t`), execution context (`context_data`, `SERVER_CTX_*` flags).
- **Dependencies:** Windows type headers (`windef.h`, `winbase.h`, `ntuser.h`) and strict packing/alignment assumptions implied by fixed fields and explicit `__pad_*`.
- **Integration role:** Central wire format used across process/thread/object management, sync primitives, filesystem/registry I/O, windowing/input, security/token APIs, debug, jobs, D3DKMT, and async/APC paths.
- **Risks:** ABI breakage if field order/size/padding changes; `VARARG(...)` payload size mismatches; cross-arch context handling complexity; stale generated header if `server/protocol.def` and generated output diverge.
- **Study notes:** Read by domains (process, file, window, token, etc.) via `REQ_*`; track request↔reply pairs and related flags; treat as generated artifact only (edit source `.def`, not this file).

## `sources/gaming/wine/include/wine/strmbase.h`
- **Purpose:** Reusable DirectShow base infrastructure for Wine filters, pins, seeking, and renderer behavior.
- **Important symbols/config:** Media type helpers (`CopyMediaType`, `FreeMediaType`, etc.); core structs (`strmbase_pin`, `strmbase_source`, `strmbase_sink`, `strmbase_filter`, `strmbase_renderer`, `SourceSeeking`, `strmbase_passthrough`); ops tables (`*_ops`) define override points; `debugstr_time()` formatting helper.
- **Dependencies:** `dshow.h` COM interfaces (`IPin`, `IMemInputPin`, `IBaseFilter`, `IMediaSeeking`, etc.), Wine debug/logging (`wine/debug.h`), Win32 sync primitives (`CRITICAL_SECTION`, `HANDLE`).
- **Integration role:** Acts as shared “framework layer” for codec/source/renderer implementations to avoid duplicating COM plumbing, connection negotiation, allocator handling, and state transitions.
- **Risks:** COM lifetime/refcount bugs, lock ordering deadlocks (`filter_cs`/`stream_cs`), allocator negotiation mistakes, incomplete ops table implementations causing runtime failures.
- **Study notes:** Start from ops tables to see required callbacks; follow init/cleanup symmetry for each base object type; inspect renderer event usage for state-machine timing behavior.

## `sources/gaming/wine/include/wine/svcctl.idl`
- **Purpose:** IDL for Service Control Manager RPC (`svcctl`) exposed by `services.exe`, including wire types and operation signatures.
- **Important symbols/config:** RPC endpoint metadata (`ncacn_np:[\\pipe\\svcctl]`), context handles (`SC_RPC_HANDLE`, `SC_RPC_LOCK`, `SC_NOTIFY_RPC_HANDLE`), service startup pipe protocol constants (`SERVICE_PROTOCOL_MAGIC`, etc.), function set `svcctl_*` (0..56), config/notify/control unions with `[switch_is]`.
- **Dependencies:** `wtypes.idl`; C-side coupling via `cpp_quote` to `winsvc.h`/Win32 service constants; MIDL/NDR marshalling semantics (`size_is`, `string`, `unique`, `context_handle`).
- **Integration role:** Defines the SCM remote API surface consumed by advapi/service-management clients and implemented by Wine services stack.
- **Risks:** RPC wire incompatibility from incorrect annotations, ANSI/Unicode divergence, pointer-size issues (hence internal offset-based structs like `enum_service_status`), and explicitly noted non-Windows-compatible placeholders (`unknown*`, `SCSetServiceBits*`).
- **Study notes:** Map function ordinals to Windows behavior first; pay attention to `[size_is]`/buffer length contracts and info-level unions for config/status APIs.

## `sources/gaming/wine/include/wine/test.h`
- **Purpose:** Wine C unit-test harness macros/runtime for assertions, TODO/flaky semantics, trace output, and standalone test execution.
- **Important symbols/config:** Test entry macro `START_TEST`; assertion/logging macros (`ok`, `skip`, `trace`, `todo_wine`, `flaky_wine`); per-thread state `winetest_thread_data`; global counters and behavior flags (`winetest_debug`, `winetest_mute_threshold`, `winetest_report_flaky`, `winetest_color`).
- **Dependencies:** Win32 APIs (`Tls*`, `Interlocked*`, process/wait/console functions), C stdio/varargs, Wine debug attributes (`__WINE_PRINTF_ATTR`).
- **Integration role:** Standard test API used across Wine modules; `STANDALONE` block provides executable runner, environment-variable configuration, test listing/dispatch, and summary reporting.
- **Risks:** Misuse of `todo`/`flaky` can hide regressions; line-based muting (`line_counters`) can suppress useful noise if threshold too low; child-process handling relies on correct handle lifecycle.
- **Study notes:** Learn expected triage semantics (`todo` vs `flaky` vs `broken`); use context push/pop for parameterized loops to keep failures diagnosable.

## `sources/gaming/wine/include/wine/unixlib.h`
- **Purpose:** Interface boundary between Wine PE-side code and Unix-side helper libraries, including call dispatch and shared utility layer when building Unix libs.
- **Important symbols/config:** Handle types (`unixlib_handle_t`, `unixlib_module_t`); Unix-lib exports (`__wine_unix_lib_init`, call tables); dispatcher path (`__wine_unix_call_dispatcher`, `WINE_UNIX_CALL`); ARM64EC special call path; internal `__TRY/__EXCEPT/__ENDTRY` macros under `__WINESRC__`; custom wide-char/string/parse helpers with macro remaps.
- **Dependencies:** `winternl.h`, NTSTATUS/NTSYSAPI conventions, setjmp-based exception bridge, ntdll-private helpers.
- **Integration role:** Core glue for invoking Unix implementations from Windows-facing modules and for loading/unloading Unix companion libraries dynamically.
- **Risks:** Macro remapping (`wcs*`, `iswspace`) can surprise callers; setjmp-based exception macros require disciplined structure; conversion/parsing helpers must match Windows edge-case behavior.
- **Study notes:** Distinguish `WINE_UNIX_LIB` (provider side) from consumer side; trace `__wine_init_unix_call` and `WINE_UNIX_CALL` usage to understand per-module syscall-style dispatch.

## `sources/gaming/wine/include/wine/vulkan_driver.h`
- **Purpose:** Wine Vulkan driver ABI/types for client-handle wrapping, host-handle tracking, and function-table based dispatch between Win32 and Unix Vulkan layers.
- **Important symbols/config:** `vulkan_client_object` (must be first in dispatchable objects; includes loader magic/unix handle), extension bitfield structs (`vulkan_instance_extensions`, `vulkan_device_extensions`), object wrappers and handle conversion helpers (`*_from_handle`), `WINE_VULKAN_DRIVER_VERSION 47`, exported function tables (`struct vulkan_funcs`, `struct vulkan_driver_funcs`).
- **Dependencies:** Vulkan headers via `wine/vulkan.h`; Win32 base types; Unix-side data structures (`wine/rbtree.h`, `wine/list.h`) under `WINE_UNIX_LIB`.
- **Integration role:** Defines object model and dispatch contracts used by Wine Vulkan ICD/runtime and user drivers (surface creation, presentation support, extension mapping).
- **Risks:** Strict layout requirements for dispatchable objects; version mismatch (`WINE_VULKAN_DRIVER_VERSION`) between components; incorrect host↔client handle mapping can corrupt object lifetime; extension mapping drift can break feature exposure.
- **Study notes:** Verify first-member invariants and client/unix handle round-trips; audit `vulkan_funcs` completeness whenever Vulkan entry points or extension handling changes.

