# Research: sources/multimedia/pipewire/src/pipewire/capabilities.h

Source group: `group-025652-77a84e1be56b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/pipewire/src/pipewire/array.h`
- **Purpose:** Header-only dynamic byte-array utility (`struct pw_array`) used across PipeWire for compact POD/object storage.
- **Important symbols/config:** `PW_ARRAY_INIT`, `pw_array_add`, `pw_array_ensure_size`, `pw_array_remove`, iteration macros (`pw_array_for_each`, `pw_array_consume`), static-array mode via `pw_array_init_static`.
- **Dependencies:** SPA pointer/overflow helpers (`SPA_PTROFF`, `SPA_ROUND_UP`, `spa_overflow_add`), libc alloc/memmove/errno.
- **Integration role:** Fundamental container used by context/global/object registries and other internals needing lightweight append/remove semantics.
- **Risks/study notes:** Remove is O(n) memmove; unchecked access macros require caller bounds discipline; `extend==0` makes array fixed-size (`-ENOSPC` on growth); overflow paths are explicitly guarded.

### `sources/multimedia/pipewire/src/pipewire/buffers.c`
- **Purpose:** Buffer negotiation/allocation between output and input SPA node ports, including metadata and shared-memory layout.
- **Important symbols/config:** `alloc_buffers`, `param_filter`, `pw_buffers_negotiate`, `pw_buffers_clear`; flags like `PW_BUFFERS_FLAG_SHARED`, `NO_MEM`, `DYNAMIC`, `ASYNC`, `IN_PRIORITY`.
- **Dependencies:** SPA param/pod/buffer alloc APIs, `pw_mempool`, context settings (`link_max_buffers`, `clock_quantum_limit`, page size), CPU alignment property.
- **Integration role:** Core link setup path deciding buffer counts, block layout, memory type (`MemPtr` vs `MemFd`), metadata propagation, and mappable offsets/fd wiring.
- **Risks/study notes:** Heavy `alloca` usage with param-derived sizes; `types` handling is strict (`-ENOTSUP` if unsupported); `NO_MEM` changes semantics significantly; fallback behavior when no compatible params can affect latency/memory footprint.

### `sources/multimedia/pipewire/src/pipewire/buffers.h`
- **Purpose:** Public interface for negotiated buffer bundles (`struct pw_buffers`).
- **Important symbols/config:** `PW_BUFFERS_FLAG_*`, `pw_buffers_negotiate`, `pw_buffers_clear`.
- **Dependencies:** `spa/node/node.h`, `pipewire/context.h`, `pipewire/mem.h`.
- **Integration role:** API contract consumed by code that prepares inter-node transport buffers.
- **Risks/study notes:** Flag combinations materially alter ownership and mapping expectations; callers must always clear via `pw_buffers_clear`.

### `sources/multimedia/pipewire/src/pipewire/capabilities.h`
- **Purpose:** Defines capability string keys for endpoint/link capability advertisement.
- **Important symbols/config:** `PW_CAPABILITY_DEVICE_ID_NEGOTIATION`, `PW_CAPABILITY_DEVICE_IDS`.
- **Dependencies:** `pipewire/utils.h`.
- **Integration role:** Shared key namespace for device-ID negotiation features in stream/link properties.
- **Risks/study notes:** Header guard typo (`CAPABILITIESS`) is harmless if consistent but notable; values are string protocol contracts, so renaming would be breaking.

### `sources/multimedia/pipewire/src/pipewire/client.h`
- **Purpose:** Public client interface definition (events, methods, info struct, inline dispatch wrappers).
- **Important symbols/config:** `struct pw_client_info`, `struct pw_client_events`, `struct pw_client_methods`, `PW_CLIENT_PERM_MASK`, `PW_ID_CLIENT`.
- **Dependencies:** SPA defs/param, PipeWire proxy/type/permission infrastructure.
- **Integration role:** ABI/API for client proxy communication (properties and permission management).
- **Risks/study notes:** Permission-sensitive methods require W+X; versioned structs must be handled carefully for compatibility.

### `sources/multimedia/pipewire/src/pipewire/conf.c`
- **Purpose:** Full config/state resolution, loading/saving, override layering, rule matching, and section parsers for modules/objects/exec/spa-libs.
- **Important symbols/config:** Path resolvers (`get_config_path`, `get_config_dir`, `get_state_path`), state save/load (`pw_conf_save_state`, `conf_load`), rule engine (`pw_conf_find_match`, `pw_conf_match_rules`), section parsers (`parse_modules`, `parse_objects`, `parse_exec`, `parse_spa_libs`).
- **Dependencies:** POSIX FS/process APIs, SPA json/string/result utilities, PipeWire context/properties/module/object creation.
- **Integration role:** Central bootstrap logic translating config files into runtime context behavior (libraries, modules, factories, exec helpers, property rules).
- **Risks/study notes:** Executes external commands (`context.exec`); regex conditions can fail at runtime; precedence/override logic is subtle; robust error logging exists but malformed configs can silently skip sections depending on branch.

### `sources/multimedia/pipewire/src/pipewire/conf.h`
- **Purpose:** Public config helper API declarations.
- **Important symbols/config:** `pw_conf_load_conf_for_context`, `pw_conf_section_update_props_rules`, `pw_conf_section_match_rules`, rule-matching entry points.
- **Dependencies:** `spa/utils/json-core.h`, `pipewire/context.h`.
- **Integration role:** Shared API used by context and higher-level components to apply config/rules uniformly.
- **Risks/study notes:** Callers must provide valid dict/property lifetimes; matching callbacks define side effects.

### `sources/multimedia/pipewire/src/pipewire/context.c`
- **Purpose:** Implements `pw_context` lifecycle, support/plugin loading, config-driven initialization, loop management, global iteration, SPA lib mapping, and object registry.
- **Important symbols/config:** `pw_context_new/destroy`, data-loop setup/acquire/release, `pw_context_set_freewheel`, `pw_context_recalc_graph`, `pw_context_add_spa_lib/find_spa_lib/load_spa_handle`, `pw_context_set_object/get_object`.
- **Dependencies:** SPA CPU/thread/plugin/dbus support, mempool/work queue/timer queue, config subsystem, regex/fnmatch/rlimit/POSIX primitives.
- **Integration role:** Server/client foundation object coordinating resources, defaults, modules, loops, permissions visibility, and extension points.
- **Risks/study notes:** Initialization is multi-stage with many failure exits; loop selection heuristics depend on names/classes and last-used; rlimit/mlock changes are environment-sensitive; object arrays and globals rely on correct teardown ordering.

### `sources/multimedia/pipewire/src/pipewire/context.h`
- **Purpose:** Public context API surface and event model.
- **Important symbols/config:** `struct pw_context_events`, context creation/destruction, config-section APIs, loop/work/timer/mempool accessors, global iteration/find, SPA handle loading, export/object registration.
- **Dependencies:** core/loop/properties headers, SPA hooks/defs.
- **Integration role:** Primary integration entry point for embedding PipeWire contexts and extensions.
- **Risks/study notes:** Event/version fields must match expected ABI; some legacy APIs marked deprecated in comments.

### `sources/multimedia/pipewire/src/pipewire/control.c`
- **Purpose:** Implements control objects linking IO areas between ports (e.g., `SPA_IO_Control`/`SPA_IO_Notify`) via shared memblocks.
- **Important symbols/config:** `pw_control_new/destroy`, `pw_control_add_link/remove_link`, `port_set_io`.
- **Dependencies:** PipeWire mempool/memblock and impl-port/node IO APIs.
- **Integration role:** Connects control-plane data flow between nodes/ports outside regular media buffers.
- **Risks/study notes:** Direction checks are strict; link lifecycle must unset IO correctly; output-side memblock ownership is key to avoid leaks/use-after-free.

### `sources/multimedia/pipewire/src/pipewire/control.h`
- **Purpose:** Public control event/listener declarations.
- **Important symbols/config:** `struct pw_control_events`, `pw_control_get_port`, `pw_control_add_listener`.
- **Dependencies:** SPA hooks, `pipewire/impl.h`.
- **Integration role:** Minimal API for observing control link/unlink and lifecycle.
- **Risks/study notes:** Mostly observer API; behavior depends on internal control.c state machine.

### `sources/multimedia/pipewire/src/pipewire/core.c`
- **Purpose:** Client-side core/proxy connection management to PipeWire protocol, including event handling, mempool import/remove, proxy lifecycle, and export support.
- **Important symbols/config:** `pw_context_connect*`, `pw_core_disconnect`, `pw_core_update_properties`, `pw_core_export`, core/proxy event handlers (`ping`, `done`, `error`, `add_mem`, `bound_props`).
- **Dependencies:** protocol-native client, proxy/map/mempool subsystems, context protocol lookup.
- **Integration role:** Main transport/session object for remote interaction and object creation/binding.
- **Risks/study notes:** Destruction path is sensitive (proxy-first static assert); server memory import ID mismatch is fatal; leaked proxies are warned and detached.

### `sources/multimedia/pipewire/src/pipewire/core.h`
- **Purpose:** Public Core and Registry interface definitions (events/methods/inline wrappers) plus connect/disconnect APIs.
- **Important symbols/config:** `struct pw_core_events/methods`, `struct pw_registry_events/methods`, `PW_ID_CORE`, `PW_DEFAULT_REMOTE`.
- **Dependencies:** type/context/properties/proxy/hook APIs.
- **Integration role:** Protocol-facing API contract for clients.
- **Risks/study notes:** Permission model is encoded in docs; versioned interfaces require negotiated compatibility.

### `sources/multimedia/pipewire/src/pipewire/data-loop.c`
- **Purpose:** Real-time data-loop thread implementation (create/start/stop/invoke/wait/exit) over `pw_loop`.
- **Important symbols/config:** `pw_data_loop_new`, `pw_data_loop_start/stop`, `pw_data_loop_invoke`, thread setup (`do_loop`), cleanup/cancel behavior, thread-utils integration.
- **Dependencies:** pthreads, SPA thread utils, loop control callbacks, properties parsing.
- **Integration role:** Execution backbone for RT graph processing and loop affinity/class scheduling.
- **Risks/study notes:** Cancel-vs-signal stop behavior differs; invoke may cause reentrancy when called from loop thread; RT priority acquisition is best-effort.

### `sources/multimedia/pipewire/src/pipewire/data-loop.h`
- **Purpose:** Public data-loop API and semantics.
- **Important symbols/config:** `struct pw_data_loop_events`, start/stop/wait/invoke/thread inspection APIs.
- **Dependencies:** SPA hooks/thread, loop/properties headers.
- **Integration role:** Consumer-facing contract for creating RT processing loops.
- **Risks/study notes:** Docs explicitly warn about invoke reentrancy and ringbuffer-full `-EPIPE`.

### `sources/multimedia/pipewire/src/pipewire/device.h`
- **Purpose:** Public device proxy interface (info/events/methods) for parameter subscription/enumeration and updates.
- **Important symbols/config:** `struct pw_device_info`, `pw_device_events`, `pw_device_methods`, `PW_DEVICE_PERM_MASK`.
- **Dependencies:** proxy/hook/SPA param POD types.
- **Integration role:** API layer for remote device control/introspection.
- **Risks/study notes:** Parameter APIs are async/event-driven; writes require W+X permissions.

### `sources/multimedia/pipewire/src/pipewire/factory.h`
- **Purpose:** Public factory proxy metadata/event interface.
- **Important symbols/config:** `struct pw_factory_info`, `pw_factory_events`, `pw_factory_add_listener`.
- **Dependencies:** proxy/hook and stdarg/errno includes.
- **Integration role:** Read-mostly discovery of object factories exposed by registry.
- **Risks/study notes:** Minimal surface; version/type metadata is critical for later `create_object` calls via core.

### `sources/multimedia/pipewire/src/pipewire/filter.c`
- **Purpose:** Full `pw_filter` implementation: local SPA node wrapper, ports/params/buffers, processing callbacks, connect/export lifecycle, latency handling, trigger/flush/drain behavior.
- **Important symbols/config:** Internal `filter/port/buffer/param` structs, queue ringbuffers, `pw_filter_connect/disconnect`, `impl_node_process`, buffer map/unmap (`mlock` optional), rule-based property updates (`filter.rules`), port add/remove and param propagation.
- **Dependencies:** SPA node/buffer/pod/ringbuffer/latency utilities, PipeWire core/context/impl-node/proxy loops and config rules.
- **Integration role:** High-level convenience abstraction for user DSP/video/control filters bridging app callbacks to PipeWire graph runtime.
- **Risks/study notes:** Concurrency across main/data loops is non-trivial; queue discipline (`DEQUEUED` flag) enforced; mmap/munmap and mlock paths can fail; state machine transitions and disconnect path must avoid reentrancy/use-after-destroy.

### `sources/multimedia/pipewire/src/pipewire/filter.h`
- **Purpose:** Public filter API (states, flags, events, port/buffer/process operations).
- **Important symbols/config:** `enum pw_filter_state`, `enum pw_filter_flags`, `enum pw_filter_port_flags`, lifecycle/process/buffer APIs.
- **Dependencies:** core/stream plus SPA buffer/node/io/param/event/command types.
- **Integration role:** Application-facing API for building processing filters with optional RT callbacks.
- **Risks/study notes:** RT-safety constraints are explicit in docs; flag combinations (`RT_PROCESS`, `ASYNC`, `TRIGGER`) significantly change scheduling semantics.

### `sources/multimedia/pipewire/src/pipewire/global.c`
- **Purpose:** Implements server-side global object lifecycle, registration/visibility, bind dispatch, permission updates, and resource fanout.
- **Important symbols/config:** `pw_global_new/register/destroy`, `pw_global_bind`, `pw_global_update_permissions`, serial generation, resource iteration/add.
- **Dependencies:** context maps/lists, impl-client/resource/core-registry helpers, permission callbacks.
- **Integration role:** Registry backbone controlling what remote clients can see/bind and when.
- **Risks/study notes:** Permission transitions can hide/show globals and destroy resources; bind version mismatch returns protocol error and removes object id; serial/generation tracking affects staleness logic upstream.

### `sources/multimedia/pipewire/src/pipewire/global.h`
- **Purpose:** Public/impl-facing declarations for global objects and permission/resource operations.
- **Important symbols/config:** `pw_global_bind_func_t`, `struct pw_global_events`, getters, bind/register/destroy APIs.
- **Dependencies:** `pipewire/impl.h`.
- **Integration role:** Contract for components exposing globals to clients.
- **Risks/study notes:** Bind callback correctness is critical; permission mask semantics define security boundary.

### `sources/multimedia/pipewire/src/pipewire/i18n.h`
- **Purpose:** Minimal gettext abstraction for PipeWire.
- **Important symbols/config:** `pw_gettext`, `pw_ngettext`, `_` and `N_` macros.
- **Dependencies:** SPA i18n support.
- **Integration role:** Standardized translation hooks across codebase.
- **Risks/study notes:** Header-only declarations/macros; runtime behavior depends on linked i18n backend initialization.

