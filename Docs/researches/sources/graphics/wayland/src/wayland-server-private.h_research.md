# Research: sources/graphics/wayland/src/wayland-server-private.h

Source group: `group-022262-620634c9beb8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/wayland/src/wayland-server-core.h`
- **Purpose:** Public core server API surface for libwayland-server: event loop, display/client/global/resource lifecycles, shm helpers, logging hooks, and listener/signal primitives.
- **Important symbols/config:** `WL_EVENT_*` mask flags; callback typedefs (`wl_event_loop_*_func_t`, `wl_notify_func_t`, `wl_protocol_logger_func_t`); `struct wl_listener`/`struct wl_signal` plus inline `wl_signal_*`; resource/client/global iteration macros; protocol logger types.
- **Dependencies:** `sys/types.h`, `stdint.h`, `stdbool.h`, `wayland-util.h`, `wayland-version.h`; extensive forward-declared server types and protocol metadata (`wl_interface`, `wl_message`).
- **Integration role:** Main ABI boundary used by compositors and by internal `.c` implementations; defines contracts that `wayland-server.c` and `wayland-shm.c` implement.
- **Risks:** Varargs event/error APIs are type-fragile; many APIs require strict type pairing (fd source vs timer source, etc.); listener lifecycle misuse can corrupt lists; deprecated APIs remain visible for compatibility.
- **Study notes:** Read this first as the API map, then trace each family in implementation (`display`/`client`/`resource`/`global`) to understand ordering guarantees.

## `sources/graphics/wayland/src/wayland-server-private.h`
- **Purpose:** Internal-only signal abstraction (`wl_priv_signal`) used by server code for safer listener emission during mutation/destruction.
- **Important symbols/config:** `struct wl_priv_signal { listener_list, emit_list; }`; functions `wl_priv_signal_init/add/get/emit/final_emit`.
- **Dependencies:** Includes `wayland-server-core.h`, reuses `wl_list` and `wl_listener`.
- **Integration role:** Used throughout `wayland-server.c` for destroy/create/resource-created signals where plain `wl_signal_emit` behavior is insufficiently safe.
- **Risks:** Mixing `wl_signal` and `wl_priv_signal` semantics incorrectly can cause subtle listener ordering/removal bugs.
- **Study notes:** Compare `wl_priv_signal_emit` and `wl_priv_signal_final_emit` in `wayland-server.c` to see why two-phase behavior exists.

## `sources/graphics/wayland/src/wayland-server.c`
- **Purpose:** Core libwayland-server runtime implementation: client connection handling, request demarshal/dispatch, resource/global management, socket setup, event loop integration, and protocol logging.
- **Important symbols/config:** Internal structs (`wl_display`, `wl_client`, `wl_global`, `wl_resource`, `wl_socket`, `wl_registry`, `wl_global_offer`); key paths `wl_client_connection_data`, `wl_resource_post_*`, `wl_client_destroy`, `wl_display_run`, `wl_global_remove`; env/config handling via `WAYLAND_DEBUG`, `NO_COLOR`, `FORCE_COLOR`, `WAYLAND_DISPLAY`, `XDG_RUNTIME_DIR`; message hard limit `WL_MAX_MESSAGE_SIZE`.
- **Dependencies:** OS/syscalls (`socket`, `eventfd`, `flock`, `mmap`-adjacent fd ops), internal protocol/connection machinery from `wayland-private.h` and `wayland-os.h`, public types from server/util headers.
- **Integration role:** Central orchestrator tying transport, protocol objects, event loop, and compositor-facing API into one execution model.
- **Risks:** Re-entrant destruction hazards (explicitly guarded but still complex); legacy resource ABI compatibility branches; global withdraw/ack flow requires correct `wl_fixes_handle_ack_global_remove` usage; socket lock/path edge cases; protocol error path must avoid dead display resource.
- **Study notes:** Follow lifecycle in order: `wl_display_create` -> socket add -> `wl_display_run` -> client read/dispatch -> resource/global destroy paths; pay special attention to map/object ID handling and error-triggered disconnect logic.

## `sources/graphics/wayland/src/wayland-server.h`
- **Purpose:** Compatibility umbrella header: includes core server API plus deprecated public structs/functions and generated server protocol C API.
- **Important symbols/config:** `WL_HIDE_DEPRECATED` gate; deprecated public `struct wl_object`/`struct wl_resource` layout; deprecated APIs (`wl_client_add_resource`, `wl_display_add_global`, etc.).
- **Dependencies:** `wayland-server-core.h` and `wayland-server-protocol.h`.
- **Integration role:** Transitional include for older codebases; newer code is expected to include `wayland-server-core.h` directly.
- **Risks:** Depending on deprecated struct layout can conflict with opaque/internal evolution; forward-compat behavior depends on not expanding hidden/deprecated surface.
- **Study notes:** Treat as legacy bridge; for new integrations use core header only.

## `sources/graphics/wayland/src/wayland-shm.c`
- **Purpose:** Implements server-side `wl_shm` protocol support: SHM pool creation/resizing, SHM buffer lifecycle, format advertisement, and SIGBUS-safe memory access helpers.
- **Important symbols/config:** `struct wl_shm_pool`, `struct wl_shm_buffer`, TLS `wl_shm_sigbus_data`; refcount API (`wl_shm_buffer_ref/unref`, `wl_shm_buffer_ref_pool`, `wl_shm_pool_unref`); guarded access API (`wl_shm_buffer_begin_access`/`end_access`); feature macros `HAVE_MEMFD_CREATE`, `MREMAP_MAYMOVE`.
- **Dependencies:** `mmap`/`mremap`, `fcntl` seals, `pthread_once`/TLS, signal handling (`SIGBUS`), plus server API/resource helpers.
- **Integration role:** Registered by `wl_display_init_shm`; used by compositors to consume client-shared pixel buffers safely.
- **Risks:** Incorrect begin/end pairing aborts; installing own SIGBUS handler in compositor may conflict; deferred pool resize with external refs can surprise callers; refcount underflow triggers abort; mmap/resize failures are converted to protocol errors.
- **Study notes:** Understand the safety model first: pool/buffer dual refcounts + SIGBUS fallback mapping + client error reporting path.

## `sources/graphics/wayland/src/wayland-util.c`
- **Purpose:** Core utility implementation for linked lists, grow-only arrays, object ID map (`wl_map`), interface comparison, and log/abort plumbing.
- **Important symbols/config:** `wl_list_*`, `wl_array_*`, `wl_map_*`, `wl_interface_equal`, global `wl_log_handler`, `wl_log`, `wl_abort`; map entry bit encoding (free-list marker + flags).
- **Dependencies:** Standard C libs, `wayland-util.h`, internal `wayland-private.h`.
- **Integration role:** Foundational substrate used by both client and server sides for container and object namespace mechanics.
- **Risks:** `wl_list_remove` leaves link invalid; misuse of `wl_list_insert_list` invalidates donor list; `wl_map` side/id rules are strict; map exhaustion (`WL_MAP_MAX_OBJECTS`) yields `ENOSPC`; subtle bit-packed map entry semantics.
- **Study notes:** Master `wl_map` behavior (client/server partitions, reserve/insert/remove/flags) to reason about object lifecycle correctness elsewhere.

## `sources/graphics/wayland/src/wayland-util.h`
- **Purpose:** Public utility contract and documentation: ABI macros, protocol metadata types, list/array APIs, fixed-point helpers, generic argument/dispatcher/log types.
- **Important symbols/config:** `WL_EXPORT`, `WL_DEPRECATED`, `WL_PRINTF`, `WL_TYPEOF`; `WL_MAX_MESSAGE_SIZE`; `struct wl_message`, `struct wl_interface`, `struct wl_list`, `struct wl_array`, `union wl_argument`; iterator macros and `wl_container_of`; `enum wl_iterator_result`.
- **Dependencies:** Standard headers (`math.h`, `stddef.h`, `inttypes.h`, `stdarg.h`).
- **Integration role:** Base header consumed across libwayland code and generated protocol glue; documents behavioral contracts for utility primitives.
- **Risks:** Macro misuse (especially `wl_container_of` type assumptions); “safe” iterators only protect current-element removal; API consumers may rely on docs for subtle protocol nullability/version semantics.
- **Study notes:** This is the semantic reference for core types; use it alongside `wayland-util.c` to separate API guarantees from implementation details.

## `sources/graphics/wayland/src/wayland-version.h.in`
- **Purpose:** Build-time template for generated version macros.
- **Important symbols/config:** `WAYLAND_VERSION_MAJOR`, `WAYLAND_VERSION_MINOR`, `WAYLAND_VERSION_MICRO`, `WAYLAND_VERSION` with `@...@` substitution tokens.
- **Dependencies:** None beyond build-system substitution.
- **Integration role:** Generates `wayland-version.h`, which is included by public headers (e.g., `wayland-server-core.h`) to expose library version info.
- **Risks:** Incorrect configure/meson substitution would propagate wrong version metadata.
- **Study notes:** Not a runtime logic file; verify generated output in build artifacts when diagnosing version/reporting issues.

