# Research: sources/multimedia/pipewire/src/pipewire/properties.c

Source group: `group-025655-2d7ce0908624`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/pipewire/src/pipewire/mem.c`
- **Purpose:** Implements PipeWire memory-pool runtime: allocate/import memblocks, mmap regions, reference-count mappings, lookup by id/fd/ptr/tag, and lifecycle notifications.
- **Important symbols/config:** `struct mempool`, `struct memblock`, `struct mapping`, `struct memmap`; `pw_mempool_alloc/import/import_block/import_map`, `pw_memblock_map`, `pw_memmap_free`, `pw_memblock_free`; memfd + seal fallbacks (`MFD_*`, `F_SEAL_*`), page-aligned mapping via `pw_map_range_init`.
- **Dependencies:** POSIX/Linux memory syscalls (`memfd_create`, `mmap`, `ftruncate`, `fcntl`, `fstat`, `shm_open`, `mkostemp`), SPA containers/hooks/lists/maps, PipeWire map/log/properties APIs.
- **Integration role:** Core shared-memory transport primitive used by clients/contexts/resources for zero-copy buffer exchange and imported FD sharing across pools.
- **Risks:** Complex refcount interactions (`block->ref`, `mapping->ref`, map objects), stale FD invalidation (`owner` chain), `PW_MEMMAP_FLAG_TWICE` unimplemented, possible leak/warn paths on stray mappings, platform-specific behavior differences.
- **Study notes:** Trace lifecycles: alloc/import -> map reuse or new mapping -> memmap refs -> unmap/free; pay attention to `PW_MEMBLOCK_FLAG_DONT_CLOSE` + `owner_listener` invalidation semantics.

### `sources/multimedia/pipewire/src/pipewire/mem.h`
- **Purpose:** Public mempool/memblock/memmap API and flags.
- **Important symbols/config:** `enum pw_memblock_flags`, `enum pw_memmap_flags`, `struct pw_memblock`, `struct pw_memmap`, `pw_memblock_unref()` inline, `pw_map_range_init()` overflow-safe helper.
- **Dependencies:** SPA overflow/rounding helpers, PipeWire properties types, SPA data type constants consumed by callers.
- **Integration role:** Stable contract consumed throughout client/server code for memory object ownership and mapping.
- **Risks:** API consumers must honor ref/unref and map free ordering; mapping flags and block flags combinations can fail at runtime if mismatched.
- **Study notes:** `pw_map_range_init()` is key to correct page alignment and overflow handling before `mmap`.

### `sources/multimedia/pipewire/src/pipewire/meson.build`
- **Purpose:** Build manifest for `libpipewire` headers/sources, compiler flags, dependencies, pkg-config metadata, and subdir wiring.
- **Important symbols/config:** `pipewire_headers`, `pipewire_sources`, `libpipewire_c_args` (`OLD_MEDIA_SESSION_WORKAROUND`, conditional `_POSIX_C_SOURCE`), `shared_library(...)`, `pkgconfig.generate(...)`.
- **Dependencies:** SPA, `dl`, `pthread`, `atomic`, `math`, `libintl`; Meson install/declare_dependency plumbing.
- **Integration role:** Defines what becomes public API and what is linked into runtime library.
- **Risks:** Header/source list drift can silently break installs or ABI exposure; platform-conditional C args can affect feature macros.
- **Study notes:** This file is authoritative for which modules in this group are compiled/exported.

### `sources/multimedia/pipewire/src/pipewire/module.h`
- **Purpose:** Public interface definition for PipeWire Module objects.
- **Important symbols/config:** `PW_VERSION_MODULE`, `PW_MODULE_PERM_MASK`, `struct pw_module_info` (+ change mask bits), `struct pw_module_events`, `struct pw_module_methods`, inline `pw_module_add_listener`.
- **Dependencies:** SPA hook/defs and `pipewire/proxy.h` for interface dispatch.
- **Integration role:** Client-side introspection/listener contract for loaded server modules.
- **Risks:** Versioned struct expansion requires strict compatibility handling by callers.
- **Study notes:** `change_mask` drives incremental updates; merge/update/free helpers are central in higher layers.

### `sources/multimedia/pipewire/src/pipewire/node.h`
- **Purpose:** Public Node interface (state, params, commands, subscriptions).
- **Important symbols/config:** `enum pw_node_state`, `struct pw_node_info` (+ `PW_NODE_CHANGE_MASK_*`), `pw_node_*` methods (`subscribe_params`, `enum_params`, `set_param`, `send_command`) and event callbacks.
- **Dependencies:** SPA command/pod/param types, SPA hook dispatch, proxy interface calling.
- **Integration role:** Main control plane for graph processing nodes in client API.
- **Risks:** Permission-sensitive methods (`X`, `W`) and async param/event sequencing can be misused.
- **Study notes:** Understand `info` vs `param` event flows and how sequence IDs correlate with `enum_params`.

### `sources/multimedia/pipewire/src/pipewire/permission.h`
- **Purpose:** Defines permission bitmask model for object visibility/control/metadata/linking.
- **Important symbols/config:** `PW_PERM_R/W/X/M/L`, combined masks (`PW_PERM_RWXML`, etc.), predicate macros, `struct pw_permission`, formatting macros.
- **Dependencies:** SPA defs only.
- **Integration role:** Shared permission language used by globals/resources/interfaces.
- **Risks:** `PW_PERM_ALL` excludes `L`, which can surprise callers expecting every bit.
- **Study notes:** `L` (“link without visibility”) is a nuanced policy capability.

### `sources/multimedia/pipewire/src/pipewire/pipewire.c`
- **Purpose:** Library-wide init/deinit, support registry, plugin loading/unloading, i18n, logger setup, utility getters.
- **Important symbols/config:** `struct support`/`registry`/`plugin`/`handle`; `pw_init`, `pw_deinit`, `pw_load_spa_handle`, `pw_unload_spa_handle`; env vars (`SPA_PLUGIN_DIR`, `SPA_SUPPORT_LIB`, `PIPEWIRE_DEBUG`, `PIPEWIRE_LOG_*`, `PIPEWIRE_DLCLOSE`, `PIPEWIRE_NO_CONFIG`).
- **Dependencies:** `dlopen/dlsym/dlclose`, pthread locks, gettext, valgrind, SPA support interfaces (log/cpu/i18n).
- **Integration role:** Global bootstrap for all PipeWire runtime components and SPA factory loading.
- **Risks:** Global mutable singleton + locking complexity, plugin lifetime/refcount correctness, dlclose policy impacts, init/deinit pairing requirements.
- **Study notes:** Follow lock handoff patterns around plugin/factory operations; understand why handle clear occurs outside lock.

### `sources/multimedia/pipewire/src/pipewire/pipewire.h`
- **Purpose:** Umbrella public header plus top-level runtime APIs.
- **Important symbols/config:** Re-exports core headers; declares `pw_init/deinit`, support loading APIs, name/host/client helpers, `pw_direction_reverse`.
- **Dependencies:** Broad PipeWire public surface and SPA plugin support type.
- **Integration role:** Primary include for applications using PipeWire client APIs.
- **Risks:** Wide include surface can increase compile coupling.
- **Study notes:** Treat as entrypoint map to locate subsystem headers quickly.

### `sources/multimedia/pipewire/src/pipewire/port.h`
- **Purpose:** Public Port interface (directional endpoint metadata and param enumeration).
- **Important symbols/config:** Port direction aliases/macros, `PW_PORT_PERM_MASK`, `struct pw_port_info`, events (`info`, `param`), methods (`subscribe_params`, `enum_params`), inline wrappers.
- **Dependencies:** SPA params/pods/hooks and proxy dispatch.
- **Integration role:** Node-port level negotiation/introspection API.
- **Risks:** Permission-gated param operations; versioned structs/events must match protocol marshal expectations.
- **Study notes:** Compare with `node.h` to see consistent param event semantics at different graph granularity.

### `sources/multimedia/pipewire/src/pipewire/private.h`
- **Purpose:** Internal master header for server/client core structures, graph scheduling internals, event macros, helper inlines.
- **Important symbols/config:** Internal structs (`pw_context`, `pw_impl_client`, `pw_global`, `pw_impl_node`, `pw_impl_port`, `pw_resource`, `pw_proxy`, etc.), activation model (`pw_node_activation*`), helper macros (`pw_*_emit`), parameter helpers (`pw_param_*`), settings model.
- **Dependencies:** Extensive SPA internals (atomic, pod, type info, plugin, ratelimit, latency utils) and most PipeWire subsystems.
- **Integration role:** Glue layer binding nearly all implementation units.
- **Risks:** Very high coupling; ABI/internal contract fragility; concurrency/RT correctness hazards in activation and trigger logic.
- **Study notes:** Best read by subsystem slice: permissions/resources, graph scheduling, ports/links, then context lifecycle.

### `sources/multimedia/pipewire/src/pipewire/properties.c`
- **Purpose:** Implementation of mutable string key/value store (`pw_properties`) with parse/update/merge/serialize helpers.
- **Important symbols/config:** `struct properties` wrapping `pw_array`; core mutator `do_replace`; parsers `update_string`/`pw_properties_update_string_checked`; typed fetchers; serializer `pw_properties_serialize_dict`.
- **Dependencies:** SPA dict/array/json/string/result helpers, PipeWire logging utilities.
- **Integration role:** Shared configuration substrate across nearly all objects (context, globals, nodes, modules, etc.).
- **Risks:** Ownership/duplication flags (`take_key/take_value`) are subtle; parse errors can be partially handled via staging; value type conversion failures are runtime-only.
- **Study notes:** `update_string` stages changes then applies, enabling “checked update” semantics.

### `sources/multimedia/pipewire/src/pipewire/properties.h`
- **Purpose:** Public API for properties creation, mutation, typed reads, iteration, and serialization flags.
- **Important symbols/config:** `struct pw_properties`, update/add variants, typed fetch/get helpers, parse helpers (`pw_properties_parse_*`), serialize flags (`PW_PROPERTIES_FLAG_*`), cleanup macro.
- **Dependencies:** SPA dict/string/cleanup and stdarg interfaces.
- **Integration role:** Public config API used by both library internals and external applications/modules.
- **Risks:** Stringly-typed data model pushes validation burden to callers.
- **Study notes:** Prefer `*_fetch_*` for error-aware parsing; `*_get_*` helpers silently fallback.

### `sources/multimedia/pipewire/src/pipewire/protocol.c`
- **Purpose:** Implements protocol object creation/destruction and marshal registration/lookup.
- **Important symbols/config:** `pw_protocol_new/destroy`, `pw_protocol_add_marshal`, `pw_protocol_get_marshal`, `pw_context_find_protocol`; internal `struct marshal`.
- **Dependencies:** `private.h` context lists, SPA string/list, protocol client/server destroy hooks.
- **Integration role:** Dispatch layer between object types and wire marshalling logic.
- **Risks:** Marshal selection currently ignores requested `version` in lookup (matches type+flags), so caller/version discipline matters elsewhere.
- **Study notes:** Understand lifecycle ordering: emit destroy, clean listeners, destroy servers/clients, free marshals.

### `sources/multimedia/pipewire/src/pipewire/protocol.h`
- **Purpose:** Public protocol abstractions for protocol clients/servers, marshals, and protocol implementation vtable.
- **Important symbols/config:** `struct pw_protocol_client/server`, `struct pw_protocol_marshal`, `struct pw_protocol_implementation`, helper macros (`pw_protocol_new_client`, `pw_protocol_add_server`, `pw_protocol_ext`).
- **Dependencies:** PipeWire context/properties/utils and SPA list infrastructure.
- **Integration role:** Contract enabling transport backends to plug into core object model.
- **Risks:** Function-pointer ABI/versioning mismatches can break runtime behavior.
- **Study notes:** `PW_PROTOCOL_MARSHAL_FLAG_IMPL` separates implementor vs normal marshal paths.

### `sources/multimedia/pipewire/src/pipewire/proxy.c`
- **Purpose:** Client-side proxy object lifecycle, marshalling installation, listener plumbing, sync/error helpers.
- **Important symbols/config:** `pw_proxy_init/new/destroy/remove/ref/unref`, `pw_proxy_install_marshal`, `pw_proxy_set_bound_id`, `pw_proxy_sync/error`.
- **Dependencies:** Core object map, protocol marshal lookup, SPA interface/hook/list infrastructure.
- **Integration role:** Fundamental client abstraction for remote object calls/events.
- **Risks:** State machine (`removed`, `destroyed`, `zombie`, `in_map`) is subtle; wrong ordering can leak IDs or emit duplicate/late events.
- **Study notes:** `remove_from_map()` intentionally invalidates `id` to fail future calls safely.

### `sources/multimedia/pipewire/src/pipewire/proxy.h`
- **Purpose:** Public proxy API/docs for client-side remote object representation.
- **Important symbols/config:** `struct pw_proxy_events`, create/destroy/listener APIs, bound-id and sync/error helpers, marshal install/get, call/notify macros.
- **Dependencies:** Protocol definitions and SPA hook/interface call macros.
- **Integration role:** High-level application-facing control of remote PipeWire objects.
- **Risks:** Users must explicitly destroy proxies; event callbacks may outlive assumptions if lifecycle not handled.
- **Study notes:** Distinguish proxy-level lifecycle events (`destroy/removed`) from object-specific events via `add_object_listener`.

### `sources/multimedia/pipewire/src/pipewire/resource.c`
- **Purpose:** Server-side resource object lifecycle for client-owned objects and protocol signaling.
- **Important symbols/config:** `pw_resource_new/destroy/remove/ref/unref`, marshal install, `pw_resource_ping`, bound-id propagation (`bound_id` vs `bound_props` depending core version), error helpers.
- **Dependencies:** `pw_impl_client`, context global map, protocol marshal tables, core-resource event send macros.
- **Integration role:** Mirror counterpart to client `pw_proxy`; represents server-side per-client object endpoint.
- **Risks:** Correct removal from client object map and refcount discipline are critical; behavior differs by core protocol version.
- **Study notes:** `pw_resource_remove()` suppresses remove-id roundtrip by marking removed before destroy.

### `sources/multimedia/pipewire/src/pipewire/resource.h`
- **Purpose:** Public API for server-side resource management and signaling.
- **Important symbols/config:** `struct pw_resource_events`, constructors/destructors, listener/object-listener APIs, bound-id, ping, error, marshal utilities.
- **Dependencies:** `impl-client.h`, protocol types, SPA hooks.
- **Integration role:** API used by server-side implementations to expose/manipulate client-owned protocol objects.
- **Risks:** Mixing `destroy` vs `remove` semantics incorrectly can produce wrong wire behavior.
- **Study notes:** `pw_resource_call/_res` macros are central for interface dispatch to client.

### `sources/multimedia/pipewire/src/pipewire/settings.c`
- **Purpose:** Context settings defaults initialization and runtime update via metadata (`settings` object).
- **Important symbols/config:** default constants (`DEFAULT_CLOCK_*`, etc.), `pw_settings_init/expose/clean`, metadata callback `metadata_property`, parsing helpers (`parse_uint32_array`, `parse_clock_rate`).
- **Dependencies:** Context/properties/private internals, metadata extension API, SPA json/string/filter utilities.
- **Integration role:** Bridges static config properties and dynamic runtime control-plane (metadata updates trigger graph recalculation).
- **Risks:** Runtime metadata values can force unstable graph behavior if invalid; validation gates depend on `settings.check-*` flags.
- **Study notes:** Defaults are normalized/clamped aggressively; metadata-driven changes target `context->settings` while defaults remain baseline.

