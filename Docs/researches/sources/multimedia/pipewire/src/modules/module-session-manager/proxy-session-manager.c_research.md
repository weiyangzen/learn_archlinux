# Research: sources/multimedia/pipewire/src/modules/module-session-manager/proxy-session-manager.c

Source group: `group-025646-79320461bad6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/pipewire/src/modules/module-session-manager/endpoint-link.c`

- **Purpose**
  - Implements the server-side factory/object wrapper for `PW_TYPE_INTERFACE_EndpointLink`.
  - Bridges one internal `pw_endpoint_link` implementation resource to a global object that clients can bind to.
  - Caches `info` + `param` state before global registration so new clients get a warm snapshot immediately.

- **Important symbols/config**
  - `struct impl`: core state (`global`, impl `resource/link`, listeners, cached info/params, ping/registration state).
  - `method_*`: client-invokable methods (`subscribe_params`, `enum_params`, `set_param`, `request_state`).
  - `event_info` / `event_param`: ingest impl events, refresh cache, rebroadcast to all bound resources.
  - `register_global()` + `impl_resource_pong()`: delayed registration handshake after initial param subscription.
  - `endpoint_link_factory_init()`: registers factory `"endpoint-link"` and export hook `pw_core_endpoint_link_export`.
  - `MAX_PARAMS` (32): size of temporary changed-param ID buffer.

- **Dependencies**
  - PipeWire core/impl APIs (`pw_global`, `pw_resource`, `pw_impl_factory`, module lifecycle).
  - Session-manager extension types/events/methods/introspection helpers.
  - SPA POD APIs for filtering (`spa_pod_filter`) and dynamic builder.

- **Integration role**
  - One of the module-session-manager object providers; used when session manager creates/exports endpoint-link objects.
  - Depends on native protocol marshal registrations (in `protocol-native.c`) and export adapter (`proxy-session-manager.c`).

- **Risks**
  - `changed_ids[MAX_PARAMS]` can overflow if `info->n_params` has >32 newly-readable changed entries.
  - `event_info()` allocates new `param_data` entries on each change without dedup/removal by `id`; can accumulate duplicates/leaks.
  - Assumes `impl->cached_info` exists at bind time (works only if delayed registration invariant holds).

- **Study notes**
  - Pattern is “cache-first then expose global”; this prevents empty initial state for late binders.
  - `set_param` writes through to impl only; cache correctness relies on receiving back `param` events.

---

## `sources/multimedia/pipewire/src/modules/module-session-manager/endpoint-stream.c`

- **Purpose**
  - Same architectural pattern as `endpoint-link.c`, but for `PW_TYPE_INTERFACE_EndpointStream`.
  - Provides factory, global binding, info/param caching, and per-client method dispatch.

- **Important symbols/config**
  - `stream_methods`: `subscribe_params`, `enum_params`, `set_param`.
  - `event_info` / `event_param`: cache + fanout path.
  - `stream_new()` + `create_object()` + `endpoint_stream_factory_init()` lifecycle.
  - Export registration uses `pw_core_endpoint_stream_export`.

- **Dependencies**
  - PipeWire impl/factory/global/resource APIs.
  - Session-manager endpoint-stream extension contracts.
  - SPA POD builder/filter/dynamic utilities.

- **Integration role**
  - Server object wrapper used by module-session-manager to expose endpoint-stream instances to clients.
  - Must match marshal table and method/event ordinals defined in `protocol-native.c`.

- **Risks**
  - Same `MAX_PARAMS` fixed-size temp array overflow risk as endpoint-link.
  - Same potential duplicate `param_data` accumulation in `event_info()`.
  - Heavy code duplication across endpoint/link/session wrappers raises drift risk on future fixes.

- **Study notes**
  - Good reference for the baseline wrapper pattern without extra control methods (no link state request method here).

---

## `sources/multimedia/pipewire/src/modules/module-session-manager/endpoint.c`

- **Purpose**
  - Factory/wrapper for `PW_TYPE_INTERFACE_Endpoint`.
  - Exposes endpoint object globally, relays methods/events, caches info/params for subscriber replay.

- **Important symbols/config**
  - `endpoint_methods`: adds `create_link` beyond common param methods.
  - `method_create_link()`: forwards to underlying impl `pw_endpoint_create_link`.
  - `event_info` / `event_param`: cache synchronization and fanout.
  - `endpoint_factory_init()`: registers factory `"endpoint"` + export hook `pw_core_endpoint_export`.

- **Dependencies**
  - PipeWire impl/global/resource/factory APIs.
  - Session-manager endpoint API and introspection update/free helpers.
  - SPA POD filter/dynamic builder for enum filtering.

- **Integration role**
  - Main endpoint exposure layer for session-manager module.
  - Connects to protocol layer (`protocol-native.c`) where `create_link` has execute permission gating (`PW_PERM_X`).

- **Risks**
  - Same fixed `MAX_PARAMS` changed-id buffer overflow possibility.
  - Same repeated allocation of `param_data` per changed ID with no dedup.
  - Registration correctness depends on ping/pong round-trip after initial subscribe.

- **Study notes**
  - `create_link` path is key for endpoint graph manipulation; inspect matching demarshal permission entries in protocol file when auditing access control.

---

## `sources/multimedia/pipewire/src/modules/module-session-manager/protocol-native.c`

- **Purpose**
  - Defines native protocol marshalling/demarshalling for session-manager extension interfaces:
    - Deprecated: `ClientEndpoint`, `ClientSession`
    - Current client-server: `EndpointLink`, `EndpointStream`, `Endpoint`, `Session`
    - Impl-server variants (`PW_PROTOCOL_MARSHAL_FLAG_IMPL`) for internal/object-export paths.

- **Important symbols/config**
  - Limits: `MAX_DICT=1024`, `MAX_PARAMS=4096`, `MAX_PARAM_INFO=128`.
  - Utility serializers/parsers:
    - `push_dict` / `parse_dict`
    - `push_param_infos` / `parse_param_infos`
    - `marshal_*_info` / `demarshal_*_info` for session/endpoint/stream/link infos.
  - Method/event marshal+demarshal tables per interface with permission flags on mutating methods (`PW_PERM_W`, `PW_PERM_X`).
  - Async enum sequence rewriting via `SPA_RESULT_RETURN_ASYNC(msg->seq)`.
  - Entry point: `pw_protocol_native_ext_session_manager_init()` registers all marshal blocks.

- **Dependencies**
  - PipeWire protocol-native messaging APIs (`begin_proxy/resource`, `end_proxy/resource`, marshal table registration).
  - SPA POD parser/builder primitives.
  - Session-manager extension interface definitions and method/event enum constants.

- **Integration role**
  - Wire-format contract between client proxies/resources and module-session-manager object wrappers.
  - Shared serialization layer that must remain lockstep with interface versions and method/event ordering.

- **Risks**
  - Extensive duplicated boilerplate across four interfaces and two directions (normal vs impl) is error-prone to maintain.
  - Uses `alloca` in parse macros (bounded, but still stack-pressure sensitive under hostile/large inputs).
  - Parsed `version` fields are read but not validated; compatibility relies on external version checks.
  - Any enum/order mismatch between these tables and extension headers breaks ABI behavior.

- **Study notes**
  - Best read as repeated template blocks:
    1. info/param event marshal/demarshal
    2. method marshal/demarshal
    3. `pw_protocol_marshal` descriptor(s)
  - Permission annotations in demarshal arrays are critical for security review.

---

## `sources/multimedia/pipewire/src/modules/module-session-manager/proxy-session-manager.c`

- **Purpose**
  - Implements export helpers that wrap local session-manager objects (`endpoint`, `endpoint-stream`, `endpoint-link`, `session`) into `pw_proxy` objects on a core.
  - Connects proxy callbacks and local object callbacks bidirectionally.

- **Important symbols/config**
  - `struct object_data`: stores three hooks (object listener/method bridge + proxy listener).
  - `proxy_object_destroy()`: removes object listener on proxy destruction.
  - `pw_core_*_export()` functions:
    - create proxy object of matching interface/type/version
    - install marshal (`pw_proxy_install_marshal`)
    - bridge methods/events via `pw_proxy_add_object_listener` + `pw_*_add_listener`.

- **Dependencies**
  - PipeWire proxy/core creation APIs and extension object listener APIs.
  - Session-manager interface types and versions.

- **Integration role**
  - Acts as the export adapter referenced by each factory init (`data->export.func = pw_core_*_export`).
  - Enables impl-side objects to appear as protocol-native proxy objects.

- **Risks**
  - `type` parameter is accepted but unused in all export functions.
  - Bridge wiring is generic and repetitive; copy/paste mistakes across interface variants are a maintenance risk.

- **Study notes**
  - This file is thin glue; behavior is mostly determined by marshal tables in `protocol-native.c` and object wrappers in `endpoint*.c`/`session.c`.

---

## `sources/multimedia/pipewire/src/modules/module-session-manager/session.c`

- **Purpose**
  - Session counterpart of endpoint wrappers: factory/global wrapper for `PW_TYPE_INTERFACE_Session` with info/param cache and client fanout.

- **Important symbols/config**
  - `session_methods`: `subscribe_params`, `enum_params`, `set_param`.
  - `event_info` / `event_param`: cache + broadcast logic.
  - `session_new()` / `create_object()` / `session_factory_init()` lifecycle and export registration (`pw_core_session_export`).
  - Uses same delayed `register_global()` ping/pong strategy.

- **Dependencies**
  - PipeWire impl/global/resource/factory APIs.
  - Session-manager session extension + introspection helpers.
  - SPA POD filtering/dynamic builder for param enumeration.

- **Integration role**
  - Provides global session objects for module-session-manager and ties into protocol native marshal layer.

- **Risks**
  - `global_destroy()` does not `free(impl)` (unlike endpoint/link/stream files), suggesting a leak/inconsistency.
  - `impl_resource_destroy()` does not remove `session_listener`, unlike sibling wrappers removing their object listeners.
  - Same `MAX_PARAMS` changed-id temporary array overflow risk.
  - Same potential `param_data` duplicate buildup in `event_info()`.

- **Study notes**
  - Compare line-by-line with `endpoint.c`; differences likely reveal regressions (notably cleanup asymmetry).

