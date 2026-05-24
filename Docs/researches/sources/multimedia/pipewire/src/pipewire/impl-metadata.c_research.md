# Research: sources/multimedia/pipewire/src/pipewire/impl-metadata.c

Source group: `group-025653-6cceaaede52b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/pipewire/src/pipewire/impl-client.c`
- Purpose: Server-side implementation of `pw_impl_client`; owns client lifecycle, properties, permissions, resource binding, mempool propagation, and access-state transitions.
- Important symbols/configuration: `struct impl` (private state), `find_permission`/`ensure_permissions`, `client_error`, `update_properties`, `finish_register`, `pw_impl_client_update_permissions`, `update_busy`; restricted property logic blocks `pipewire.sec.*` and selected `pipewire.*` updates.
- Dependencies: `pw_context` global lookup/listeners, `pw_global` registration/permission updates, `pw_resource` object-method dispatch, `pw_mempool`, `pw_map` for client objects.
- Integration role: Glue between protocol resources and context-global authorization model; propagates client info/permissions to all bound resources and participates in access checks (`check_access` emit).
- Risks: Permission array indexing relies on `id+1` convention; stale-global handling branches on `errno`; property filter rules are security-sensitive; busy state is tied to core read permission and can deadlock behavior if mis-set.
- Study notes: Track `registered` vs `impl->registered` semantics (`register` vs `finish_register`); inspect how `context->current_client` masks self-escalation in permission updates.

## `sources/multimedia/pipewire/src/pipewire/impl-client.h`
- Purpose: Public API contract for client implementation object.
- Important symbols/configuration: `pw_impl_client_events` (`destroy/free/initialized/info_changed/resource_added/resource_removed/busy_changed`), creation/register/update/check-permissions getters.
- Dependencies: includes context/global/properties/resource/permission interfaces; used by protocol implementations.
- Integration role: Defines extension points for modules/protocol backends to observe and control client objects.
- Risks: Event version is `0`; ABI consumers must match struct layout and optional callbacks carefully.
- Study notes: Pair with `.c` to understand event emission timing (`initialized` during register, `info_changed` after property changes).

## `sources/multimedia/pipewire/src/pipewire/impl-core.c`
- Purpose: Implements server core global and core methods (`hello/sync/pong/error/get_registry/create_object/destroy`) exposed to clients.
- Important symbols/configuration: `registry_bind/destroy`, `core_hello` reset flow, portal gating branch (`PW_KEY_ACCESS=="portal"`), `core_create_object` factory dispatch, `pw_impl_core_register`.
- Dependencies: `pw_impl_client`, `pw_global`, `pw_registry`, `pw_impl_factory`, `pw_resource`, SPA node/result conventions.
- Integration role: Central request router for object creation and global binding with per-client permission checks; initializes per-client core/session wiring.
- Risks: Object-ID cleanup path (`pw_map_insert_at` + `remove_id`) must run on all failures to avoid client/server ID divergence; portal gate logic depends on peer property `"pipewire.access.portal.gate-supported"`.
- Study notes: Follow `core_hello` first; it clears old resources/mempool and may create client object binding (`PW_ID_CLIENT`) for protocol version >= 3.

## `sources/multimedia/pipewire/src/pipewire/impl-core.h`
- Purpose: API for creating/registering/destroying implementation core.
- Important symbols/configuration: `pw_impl_core_events` (`destroy/free/initialized`), property/info APIs, global getter.
- Dependencies: context/global/properties/resource headers.
- Integration role: Provides module-facing contract for bootstrapping and publishing a core object in context.
- Risks: Minimal event surface; most behavior is in method callbacks handled internally in `.c`.
- Study notes: Use as map of stable entrypoints; behavior details are all in `impl-core.c`.

## `sources/multimedia/pipewire/src/pipewire/impl-device.c`
- Purpose: Implements `pw_impl_device` around a SPA `spa_device`, including parameter enumeration/caching, subscription fanout, and dynamic child object creation (nodes/devices).
- Important symbols/configuration: `struct impl` with `param_list/pending_list/cache_params`; async flow via `resource_data` (`seq/end/pi`), `pw_impl_device_for_each_param`, `device_enum_params`, `device_set_param`, `device_add_object`, `handle_device_param`.
- Dependencies: SPA device APIs/events/results, param/pod/json conversion, PipeWire node/device creation/register APIs, context rules (`device.rules`).
- Integration role: Bridges low-level SPA device events/params into PipeWire globals/resources and auto-materializes managed objects under a device.
- Risks: Async busy tracking must call `remove_busy_resource` on all end paths; parameter cache coherence depends on `pi->user`; recursive object loading via handles/adapters can leak if cleanup paths missed.
- Study notes: Distinguish synchronous param path (cache read) vs async path (listener + sync token); review `device_info` for how param flag changes trigger subscriber notifications.

## `sources/multimedia/pipewire/src/pipewire/impl-device.h`
- Purpose: Public API for device implementation objects.
- Important symbols/configuration: `pw_impl_device_events` (`destroy/free/initialized/info_changed`), implementation setter/getter, property updates, `for_each_param`.
- Dependencies: SPA monitor device interface plus PipeWire core types.
- Integration role: Allows modules to expose device backends and stream parameter data through standard callbacks.
- Risks: Callers must handle async semantics returned by underlying device operations.
- Study notes: Match method usage in `.c` for required sequencing: create -> set_implementation -> register.

## `sources/multimedia/pipewire/src/pipewire/impl-factory.c`
- Purpose: Implements factory objects that advertise creation capability and forward create requests to pluggable implementation callbacks.
- Important symbols/configuration: `pw_context_create_factory`, `pw_impl_factory_register`, `pw_impl_factory_set_implementation`, `pw_impl_factory_create_object`, `pw_context_find_factory`.
- Dependencies: `pw_global`, `pw_resource`, properties, listener hooks.
- Integration role: Registry/discovery point used by core `create_object`; publishes factory metadata globally.
- Risks: `info.type` points to caller-provided string (not duplicated), so lifetime assumptions matter; failed register path frees incoming `properties`.
- Study notes: `create_object` uses `spa_callbacks_call_res`; inspect implementation providers to see actual object instantiation behavior.

## `sources/multimedia/pipewire/src/pipewire/impl-factory.h`
- Purpose: API contract for factory lifecycle and implementation callback.
- Important symbols/configuration: `pw_impl_factory_implementation.create_object`, factory events (`destroy/free/initialized`), registration and lookup.
- Dependencies: includes impl-client/global/resource for creation context.
- Integration role: Defines how modules expose constructors to remote clients via core method dispatch.
- Risks: ABI/versioned struct fields require strict initialization (`PW_VERSION_IMPL_FACTORY_IMPLEMENTATION`).
- Study notes: Use with `impl-core.c` `core_create_object` to understand permission and type/version gating before callback invocation.

## `sources/multimedia/pipewire/src/pipewire/impl-link.c`
- Purpose: Implements runtime link between output/input ports, including permission checks, loop/feedback detection, format negotiation, buffer allocation, IO activation, and state machine transitions.
- Important symbols/configuration: `struct impl` + `port_info`, `link_update_state`, `link_find_format`, `do_negotiate`, `do_allocation`, `pw_impl_link_prepare/activate/deactivate`, permission handlers (`check_permission`, global permission listeners).
- Dependencies: SPA node/port param APIs, work queue (`pw_work_queue_*`), port/node/link internal APIs, global permission system.
- Integration role: Core graph edge controller; transforms two ports into schedulable data path with negotiated media format and shared buffers.
- Risks: Complex async/state interplay (busy IDs, pending seq, work-queue completions) can race; feedback/cycle logic capped by `MAX_HOPS`; failures propagate to link error and resource errors.
- Study notes: Follow state progression `INIT -> NEGOTIATING -> ALLOCATING -> PAUSED -> ACTIVE`; inspect how port param/state changes force renegotiation.

## `sources/multimedia/pipewire/src/pipewire/impl-link.h`
- Purpose: API for creating/registering/destroying links and observing link state.
- Important symbols/configuration: `pw_impl_link_events` (`info_changed`, `state_changed`, etc.), getters for context/global/input/output.
- Dependencies: depends on impl core types from `pipewire/impl.h`.
- Integration role: Stable surface for graph-management components and modules.
- Risks: Consumers must treat `error` string in `state_changed` as transient ownership (from implementation side).
- Study notes: Pair with `.c` for semantics of `prepared/preparing` and activation timing.

## `sources/multimedia/pipewire/src/pipewire/impl-metadata.c`
- Purpose: Implements metadata store/service: key/type/value tuples per subject ID, with global exposure and permission-filtered propagation to clients.
- Important symbols/configuration: internal `struct metadata` + `struct item`, `impl_set_property`, `clear_subjects`, `pw_impl_metadata_set_implementation`, resource forwarding via `metadata_resource_property`.
- Dependencies: `pw_array`, hook lists, metadata extension interface, client permission checks, context global-removed events.
- Integration role: Shared control-plane store used by session/policy components; cleans metadata automatically when referenced globals disappear.
- Risks: In-memory storage is linear search (`find_item`) and may scale poorly; callback isolation in listener add is subtle but important to avoid mutation reentrancy issues.
- Study notes: Permission model: writes require `PW_PERM_R|PW_PERM_M`, reads filtered per subject read permission, with special allow for full-subject clear notifications.

## `sources/multimedia/pipewire/src/pipewire/impl-metadata.h`
- Purpose: Public API for metadata implementation object.
- Important symbols/configuration: events (`destroy/free/property`), implementation setter/getter (`pw_metadata*`), property set/setf helpers, register/get_global.
- Dependencies: metadata extension header + core PipeWire object types.
- Integration role: Lets modules provide alternate metadata backends while keeping same global interface.
- Risks: Event callback returns `int`; callers should define clear error-handling expectations for listener failures.
- Study notes: `set_propertyf` is convenience wrapper around `vasprintf`; allocation failures propagate as negative errno.

## `sources/multimedia/pipewire/src/pipewire/impl-module.c`
- Purpose: Dynamic module loader/unloader for PipeWire server modules (`.so`), including discovery, dlopen, init symbol invocation, global publication, and deferred destroy.
- Important symbols/configuration: `find_module` recursive search, `pw_context_load_module`, `PIPEWIRE_MODULE_DIR`/`MODULEDIR`, `PIPEWIRE_SYMBOL_MODULE_INIT`, `pw_impl_module_schedule_destroy`.
- Dependencies: libc `dlopen/dlsym/dlclose`, filesystem scanning (`opendir/readdir/stat`), work queue, global/resource/properties APIs.
- Integration role: Primary extension loading path; constructs module object and invokes module-defined init to register additional objects/services.
- Risks: Search recursion depth fixed (`8`); path sanitization only strips `"../"` patterns in module name; init failures must unwind partially registered state safely.
- Study notes: Lifecycle emits `initialized` before module init callback and `registered` after global registration; inspect unload policy via `pw_should_dlclose()`.

## `sources/multimedia/pipewire/src/pipewire/impl-module.h`
- Purpose: API and ABI contract for loadable modules.
- Important symbols/configuration: `PIPEWIRE_SYMBOL_MODULE_INIT`, `pw_impl_module_init_func_t`, module events (`destroy/free/initialized/registered`), load/update/destroy/schedule-destroy APIs.
- Dependencies: context and hook support.
- Integration role: Contract implemented by external module shared libraries and used by server/module manager.
- Risks: Init callback must follow errno-style negatives and own cleanup on partial setup.
- Study notes: `schedule_destroy` is main-thread/work-queue safe teardown path; prefer it when destruction may occur from unsafe contexts.

