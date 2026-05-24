# Research: sources/multimedia/pipewire/src/modules/module-session-manager/client-session/client-session.c

Source group: `group-025648-fa683fe916b8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/pipewire/src/modules/module-session-manager/client-session/client-session.c`
- **Purpose**: Implements the `client-session` factory/object lifecycle for PipeWire’s session-manager module. It creates per-client `ClientSession` resources, forwards session/link updates, and owns link object list management.
- **Important symbols/config**:
  - `struct factory_data`: ties module + factory lifecycles.
  - `create_object()`: allocates `struct client_session`, sets `PW_KEY_CLIENT_ID` and `PW_KEY_FACTORY_ID`, creates `pw_resource`, initializes `session`.
  - `client_session_update()` -> `session_update()`.
  - `client_session_link_update()`: creates/destroys/updates `endpoint_link` by session-local `link_id`.
  - Module/factory event handlers: `module_registered()`, `module_destroy()`, `factory_destroy()`.
- **Dependencies**:
  - Internal: `session.{h,c}`, `endpoint-link.{h,c}`.
  - PipeWire core: `pw_impl_module`, `pw_impl_factory`, `pw_resource`, globals/properties.
  - Session-manager extension APIs (`pw_client_session_methods`, change masks, link/session info structs).
- **Integration role**: Bridge between client-facing `ClientSession` protocol methods and internally published `Session`/`EndpointLink` globals.
- **Risks**:
  - Link matching is linear search (`find_link`), potential scalability issue with many links.
  - Error path mostly collapsed to `-ENOMEM`; functional errors from deeper init/update stages can be under-differentiated.
  - Correctness depends on destroy/update ordering; destroyed links are freed immediately.
- **Study notes**:
  - Follow control path: factory registration -> `create_object` -> client method callbacks -> link/session updates.
  - Compare `change_mask` handling with session/link implementations to understand state propagation guarantees.

### `sources/multimedia/pipewire/src/modules/module-session-manager/client-session/client-session.h`
- **Purpose**: Defines `struct client_session` state and convenience macros for emitting `pw_client_session_events` over `pw_resource`.
- **Important symbols/config**:
  - `struct client_session`: contains owning `pw_resource`, listeners, embedded `session`, and `links` list.
  - Macros like `pw_client_session_resource_set_param`, `...create_link`, `...destroy_link`, `...link_request_state`.
- **Dependencies**:
  - Depends on `session.h` and PipeWire resource/event ABI.
- **Integration role**: Shared interface glue used by `session.c` and `endpoint-link.c` to call back into the originating client session resource.
- **Risks**:
  - Macro indirection can hide ABI/version mismatch problems at compile time.
- **Study notes**:
  - Treat this as the protocol “egress” helper layer for upstreaming requests to the controlling client.

### `sources/multimedia/pipewire/src/modules/module-session-manager/client-session/endpoint-link.c`
- **Purpose**: Implements exported `EndpointLink` globals/resources for each client-session link and synchronizes params/info with subscribers.
- **Important symbols/config**:
  - `struct resource_data`: per-bound-resource subscription state (`subscribe_ids[32]`).
  - Methods: `endpoint_link_subscribe_params`, `endpoint_link_enum_params`, `endpoint_link_set_param`, `endpoint_link_request_state`.
  - `endpoint_link_update()`: processes `PW_CLIENT_SESSION_UPDATE_PARAMS` and `...UPDATE_INFO`, updates cached pods/info, broadcasts to subscribers.
  - `endpoint_link_init()/clear()`: global creation/destruction and ownership cleanup.
  - `endpoint_link_bind()`: bind callback for clients accessing this global.
- **Dependencies**:
  - `client-session.h` for forwarding control messages.
  - SPA POD filter/dynamic builder for filtered param enumeration.
  - PipeWire global/resource APIs.
- **Integration role**: Per-link proxy/cache layer exposing link state as first-class PipeWire globals while forwarding mutating requests to the owning client session.
- **Risks**:
  - Subscription cap of 32 IDs per resource; excess silently truncated.
  - Full param array replacement on updates may be costly under high-frequency churn.
  - Memory-failure paths clear arrays and emit resource errors; consumers must tolerate partial state loss.
- **Study notes**:
  - Key pattern: local cache + publish/subscribe replay (`notify_subscribed`) + upstream forwarding for writes.
  - Compare with `session.c`; code structure is intentionally parallel.

### `sources/multimedia/pipewire/src/modules/module-session-manager/client-session/endpoint-link.h`
- **Purpose**: Declares `struct endpoint_link` and lifecycle/update APIs.
- **Important symbols/config**:
  - Fields include session-local `id`, `pw_global *global`, cached `params`, `pw_endpoint_link_info info`, and `props`.
  - API: `endpoint_link_init`, `endpoint_link_clear`, `endpoint_link_update`.
- **Dependencies**:
  - Forward-declares `struct client_session`; relies on PipeWire/SPA types from includers.
- **Integration role**: Contract between `client-session.c` (owner/list manager) and `endpoint-link.c` (implementation).
- **Risks**:
  - Struct is mutable/shared across callbacks; sequencing assumptions are critical.
- **Study notes**:
  - `id` is explicitly session-local, distinct from global object id in `info.id`.

### `sources/multimedia/pipewire/src/modules/module-session-manager/client-session/session.c`
- **Purpose**: Implements exported `Session` global/resource for a client session; caches session params/info and handles subscriber replay.
- **Important symbols/config**:
  - `struct resource_data`: per-resource subscription IDs (`subscribe_ids[32]`).
  - Methods: `session_subscribe_params`, `session_enum_params`, `session_set_param`.
  - `session_update()`: handles params/info change masks, updates caches, emits `info` and subscribed `param` events.
  - `session_init()/clear()`: creates/destroys session global; sets object metadata props and bound id.
  - `session_bind()`: binds resources and sends full initial info.
- **Dependencies**:
  - `client-session.h` for forwarding `set_param` upstream.
  - SPA POD filtering utilities.
  - PipeWire global/resource APIs and session-manager extension constants.
- **Integration role**: Main session object adapter between private client-session control plane and public PipeWire session global visibility.
- **Risks**:
  - Same 32-ID subscription cap/truncation behavior.
  - On realloc failure during updates, cached params/info arrays are dropped; clients may see reset-like behavior.
  - Change-mask correctness is critical; stale masks could suppress expected notifications.
- **Study notes**:
  - Lifecycle coupling: `session_init` sets bound id on the client-session resource, linking client-private and global identities.
  - Good file to study first; `endpoint-link.c` mirrors most mechanisms.

### `sources/multimedia/pipewire/src/modules/module-session-manager/client-session/session.h`
- **Purpose**: Declares `struct session` state and the session lifecycle/update API.
- **Important symbols/config**:
  - `struct session`: back-pointer to `client_session`, global handle, cached params, `pw_session_info`, and wrapped properties.
  - API: `session_init`, `session_clear`, `session_update`.
- **Dependencies**:
  - Forward declaration of `client_session`; concrete PipeWire types expected from includers.
- **Integration role**: Public internal header consumed by `client-session.c` and `session.c`.
- **Risks**:
  - Mutable state struct passed widely; misuse can break cache consistency.
- **Study notes**:
  - `props` owns `info.props` backing storage; cleanup ordering in `session_clear` matters for safe teardown.

