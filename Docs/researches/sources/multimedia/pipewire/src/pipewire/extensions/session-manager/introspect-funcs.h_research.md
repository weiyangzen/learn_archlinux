# Research: sources/multimedia/pipewire/src/pipewire/extensions/session-manager/introspect-funcs.h

Source group: `group-025658-9e519fab1280`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/pipewire/src/pipewire/extensions/session-manager/impl-interfaces.h`

- **Purpose**: Defines internal/client-implementation-side session-manager interfaces (`ClientEndpoint`, `ClientSession`) used to push updates/events between PipeWire core/session-manager components and endpoint/session implementations.
- **Important symbols**:
  - Type IDs: `PW_TYPE_INTERFACE_ClientEndpoint`, `PW_TYPE_INTERFACE_ClientSession`.
  - Event vtables: `pw_client_endpoint_events`, `pw_client_session_events`.
  - Method vtables: `pw_client_endpoint_methods`, `pw_client_session_methods`.
  - Change masks for update calls: `PW_CLIENT_*_UPDATE_*` and stream/link update masks.
  - Call helpers: `pw_client_endpoint_method(...)`, `pw_client_session_method(...)` and convenience macros.
- **Behavioral contract highlights**:
  - `set_session_id`, `set_param`, `stream_set_param`, `create_link` on endpoint side.
  - `set_param`, `link_set_param`, `link_request_state` on session side.
  - Comments define expected error codes (`-EINVAL`, `-ENOTSUP`, `-ENOENT`, `-ESRCH`) and main-thread requirements for param mutation methods.
- **Dependencies**:
  - SPA interface/hook machinery: `spa/utils/defs.h`, `spa/utils/hook.h`, `spa_interface_call_res`.
  - Shared object model from `introspect.h` (`pw_*_info` structs, link states).
  - `errno.h` for standard negative errno semantics.
- **Integration role**:
  - Complements public-facing `interfaces.h`; this header is the “impl/control plane” bridge used to propagate object info/param/link updates into client-side implementations.
- **Risks / sharp edges**:
  - Version fields are all `0`; any struct evolution requires strict compatibility handling.
  - Threading constraints are documented but not enforced by type system.
  - Update APIs depend on correct `change_mask` and param array lifetimes from callers.
- **Study notes**:
  - Map each `*_events` callback to the corresponding public object operation in `interfaces.h`.
  - Track where `pw_client_*_update` is emitted to understand synchronization direction (core -> client impl).

---

## `sources/multimedia/pipewire/src/pipewire/extensions/session-manager/interfaces.h`

- **Purpose**: Public session-manager extension API for four object types: `Session`, `Endpoint`, `EndpointStream`, `EndpointLink`.
- **Important symbols/config**:
  - Interface IDs and versions: `PW_TYPE_INTERFACE_*`, `PW_VERSION_*`.
  - Permission masks: `PW_*_PERM_MASK` set to `PW_PERM_RWX`.
  - Event vtables per object: `pw_*_events` with `info` and `param` notifications.
  - Method vtables per object: `add_listener`, `subscribe_params`, `enum_params`, `set_param`; plus object-specific methods (`create_link`, `request_state`).
  - Method-dispatch helper macros: `pw_*_method(...)` + convenience wrappers.
- **Behavioral model**:
  - Parameter workflow is consistent across object types: subscribe -> enumerate -> set -> receive `param` events.
  - `Endpoint` can create links; `EndpointLink` can request state transitions.
- **Dependencies**:
  - SPA defs/hooks and PODs (`spa/utils/*`, `struct spa_pod`).
  - Data model from `introspect.h` (`pw_session_info`, `pw_endpoint_info`, etc.).
- **Integration role**:
  - Defines the ABI contract used by clients and server/session-manager components for runtime introspection and control of routing/session entities.
- **Risks / sharp edges**:
  - Documentation says operations require “X” / “W” permissions; enforcement is external to this header.
  - `enum_params` is async/event-driven; consumers must correlate via `seq`.
  - `-ENOTSUP` default from call macros means missing method implementation is a normal runtime case to handle.
- **Study notes**:
  - Compare method sets across the four interfaces to see capability layering (session-wide vs endpoint vs stream vs link lifecycle/state).

---

## `sources/multimedia/pipewire/src/pipewire/extensions/session-manager/introspect-funcs.h`

- **Purpose**: Inline utility layer for safe-ish incremental update/free of introspection info structs (`pw_*_info`), following `change_mask`.
- **Important symbols**:
  - Update/free pairs:
    - `pw_session_info_update/free`
    - `pw_endpoint_info_update/free`
    - `pw_endpoint_stream_info_update/free`
    - `pw_endpoint_link_info_update/free`
  - Internal `extended_info` wrapper pattern stores `pw_properties *props_storage` adjacent to public info struct.
- **Memory/update behavior**:
  - First update allocates via `calloc` and seeds immutable identity fields.
  - `change_mask` gates per-field replacement.
  - Props are deep-copied via `pw_properties_update`; params arrays are reallocated/copied; some string/POD fields duplicated (`strdup`, `spa_pod_copy`).
- **Dependencies**:
  - `introspect.h` object definitions.
  - PipeWire core utilities (`pw_properties_*`) and SPA POD helpers (`spa_pod_copy`).
  - C heap management (`malloc/free/calloc/strdup/memcpy`).
- **Integration role**:
  - Canonical client-side/state-cache merge helpers for event-driven info updates from `interfaces.h`/`impl-interfaces.h`.
- **Risks / sharp edges**:
  - No NULL guard in free functions; caller must pass valid allocated info pointer.
  - Partial allocation failures are minimally handled (return `NULL` only on top-level create); deeper copies don’t always propagate failure.
  - Correctness depends on accurate `change_mask`; stale fields persist if masks are wrong.
- **Study notes**:
  - The `extended_info` + `SPA_CONTAINER_OF` idiom is key to understanding ownership and why `info->props` points into internal storage.

---

## `sources/multimedia/pipewire/src/pipewire/extensions/session-manager/introspect.h`

- **Purpose**: Shared data model for session-manager introspection objects and link state enum.
- **Important symbols/configuration**:
  - `enum pw_endpoint_link_state`: `ERROR`, `PREPARING`, `INACTIVE`, `ACTIVE`.
  - Info structs:
    - `pw_session_info`
    - `pw_endpoint_info`
    - `pw_endpoint_stream_info`
    - `pw_endpoint_link_info`
  - Per-struct `PW_VERSION_*_INFO` constants and `*_CHANGE_MASK_*` bits.
  - Endpoint capability flag: `PW_ENDPOINT_FLAG_PROVIDES_SESSION`.
- **Field model**:
  - Common pattern: `version`, object IDs, `change_mask`, `props`, `params`, `n_params`.
  - Object-specific relation fields (session ownership, endpoint/stream IDs, link endpoints/streams, link error string).
- **Dependencies**:
  - SPA defs/dict/param headers.
  - `enum pw_direction` referenced for endpoint direction.
- **Integration role**:
  - Structural backbone referenced by both API headers and update helpers; all `info` events and update methods carry these structs.
- **Risks / sharp edges**:
  - Ownership/lifetime of pointers (`props`, `params`, strings, `link_params`) is not defined here; must follow helper/API conventions.
  - Version is fixed at `0`; future ABI extension must preserve layout compatibility expectations.
- **Study notes**:
  - Treat `change_mask` semantics as central: consumers should patch cached state, not blindly overwrite unknown fields.

---

## `sources/multimedia/pipewire/src/pipewire/extensions/session-manager/keys.h`

- **Purpose**: Central string key constants for session-manager properties in dict/metadata exchanges.
- **Important symbols**:
  - Session key: `PW_KEY_SESSION_ID`.
  - Endpoint keys: ID/name/monitor/client/icon/autoconnect/target.
  - Stream keys: ID/name/description.
  - Link keys: output/input endpoint and stream identifiers.
- **Dependencies**:
  - Standalone macro header (no SPA/PipeWire includes), C/C++ guard only.
- **Integration role**:
  - Shared vocabulary for properties stored in `spa_dict`/`pw_properties` used by introspection structs and control messages.
- **Risks / sharp edges**:
  - Stringly-typed contract: typos in downstream code silently break behavior/interoperability.
  - Some semantic interpretation (e.g., `autoconnect`, `target`) is policy-dependent and not validated here.
- **Study notes**:
  - Cross-reference with where `props` are read/written to understand which keys are mandatory vs optional in practice.

