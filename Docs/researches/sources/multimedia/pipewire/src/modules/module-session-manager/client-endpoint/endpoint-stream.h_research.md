# Research: sources/multimedia/pipewire/src/modules/module-session-manager/client-endpoint/endpoint-stream.h

Source group: `group-025647-16ba720891f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/pipewire/src/modules/module-session-manager/client-endpoint/client-endpoint.c`

- **Purpose**
  - Implements the `client-endpoint` factory object: creates per-client `ClientEndpoint` resources, bridges client method calls into internal endpoint/stream state, and manages lifecycle of endpoint streams.
- **Important symbols / configuration**
  - `struct factory_data`: ties module and factory lifetimes (`module_listener`, `factory_listener`).
  - `find_stream()`: lookup by endpoint-local stream id.
  - `client_endpoint_update()`: forwards endpoint updates to `endpoint_update()`.
  - `client_endpoint_stream_update()`: creates/updates/destroys `endpoint_stream` instances based on stream change mask.
  - `create_object()`: factory constructor; sets `PW_KEY_CLIENT_ID`, `PW_KEY_FACTORY_ID`; creates `pw_resource`; initializes endpoint.
  - `module_registered()`: injects `PW_KEY_MODULE_ID` into factory props and registers factory.
  - `client_endpoint_factory_init()`: context factory registration entry point.
- **Dependencies**
  - PipeWire impl APIs (`pw_impl_module`, `pw_impl_factory`, `pw_resource`, globals/context).
  - Session-manager extension interfaces (`pw_client_endpoint_methods`, update masks).
  - Local modules: `endpoint.c`, `endpoint-stream.c`.
- **Integration role**
  - Acts as the top-level adapter between a client-owned `ClientEndpoint` control object and exported `Endpoint`/`EndpointStream` globals visible to other clients.
- **Risks**
  - OOM paths are handled, but behavior depends on correct cleanup ordering (`pw_resource_destroy` can trigger destroy callbacks).
  - Property propagation uses selected key lists; missing keys could cause incomplete metadata forwarding.
  - Stream deletion path relies on `PW_CLIENT_ENDPOINT_STREAM_UPDATE_DESTROYED`; incorrect mask use upstream can leak stale streams.
- **Study notes**
  - Read alongside `endpoint_init()/endpoint_stream_init()` to follow how one client call materializes multiple globals.
  - Trace resource listeners to understand who owns final free (`client_endpoint_destroy` via resource destroy event).

---

### `sources/multimedia/pipewire/src/modules/module-session-manager/client-endpoint/client-endpoint.h`

- **Purpose**
  - Declares `struct client_endpoint` and factory init API; defines helper macros for sending events/method calls via `pw_resource`.
- **Important symbols / configuration**
  - `struct client_endpoint`: contains resource/listeners, embedded `struct endpoint`, and stream list.
  - Macros:
    - `pw_client_endpoint_resource_*` wrappers for `set_id`, `set_session_id`, `set_param`, `stream_set_param`, `create_link`.
  - `client_endpoint_factory_init(struct pw_impl_module *module)`.
- **Dependencies**
  - Local `endpoint.h`.
  - PipeWire resource/event types (indirectly via included headers in C files).
- **Integration role**
  - Shared contract between factory/control layer and endpoint/stream implementations; macros standardize forwarding to client endpoint resource.
- **Risks**
  - Macro-based forwarding has minimal type safety; misuse of args/method versioning can fail at runtime.
- **Study notes**
  - Keep macro call sites in `endpoint.c`/`endpoint-stream.c` in sync with extension ABI.

---

### `sources/multimedia/pipewire/src/modules/module-session-manager/client-endpoint/endpoint-stream.c`

- **Purpose**
  - Implements exported `EndpointStream` global behavior: binding, info/param publication, per-resource param subscription, and forwarding `set_param` back to owning client endpoint.
- **Important symbols / configuration**
  - `struct resource_data`: per-bound-resource subscription state (`subscribe_ids[32]`).
  - Methods table `pw_endpoint_stream_methods`:
    - `subscribe_params`, `enum_params`, `set_param`.
  - `endpoint_stream_update()`: updates cached params/info from client endpoint updates and emits to subscribers.
  - `endpoint_stream_bind()`: creates resource for a client binding to stream global and emits initial full info.
  - `endpoint_stream_init()/clear()`: create/destroy global, properties, cached info.
- **Dependencies**
  - PipeWire globals/resources; SPA pod filter/dynamic builder (`spa_pod_filter`).
  - `client-endpoint.h` for upstream forwarding macro.
- **Integration role**
  - Per-stream mirror under an endpoint: receives updates from `client-endpoint.c`, publishes them to observers, and routes control writes upstream.
- **Risks**
  - Subscription array is fixed-size 32 (`subscribe_ids` truncates larger requests).
  - `info.name` is only set once (`if (!this->info.name)`), so later renames may not propagate.
  - Memory pressure paths reset arrays and emit errors, potentially dropping state.
- **Study notes**
  - Compare with `endpoint.c`; logic is intentionally parallel.
  - Follow `endpoint_stream_notify_subscribed()` to understand push-on-update behavior vs pull (`enum_params`).

---

### `sources/multimedia/pipewire/src/modules/module-session-manager/client-endpoint/endpoint-stream.h`

- **Purpose**
  - Declares `struct endpoint_stream` state and its lifecycle/update APIs.
- **Important symbols / configuration**
  - Fields: list link, back-pointer to `client_endpoint`, `pw_global`, endpoint-local `id`, cached `params`, `pw_endpoint_stream_info`, and `props`.
  - APIs: `endpoint_stream_init`, `endpoint_stream_clear`, `endpoint_stream_update`.
- **Dependencies**
  - Forward declaration of `struct client_endpoint`; uses PipeWire/SPA types via translation units.
- **Integration role**
  - Public internal header used by `client-endpoint.c` to create/manage stream instances.
- **Risks**
  - Struct exposes mutable internals; callers must follow strict init/update/clear ordering.
- **Study notes**
  - `id` is endpoint-local, while `info.id` is global object id; this distinction matters for mapping logic.

---

### `sources/multimedia/pipewire/src/modules/module-session-manager/client-endpoint/endpoint.c`

- **Purpose**
  - Implements exported `Endpoint` global behavior: bind handling, endpoint info/params cache, subscription-aware param emission, and forwarding control (`set_param`, `create_link`) to owning client endpoint.
- **Important symbols / configuration**
  - `struct resource_data`: per-resource subscribed param ids (`subscribe_ids[32]`).
  - Methods table `pw_endpoint_methods`:
    - `subscribe_params`, `enum_params`, `set_param`, `create_link`.
  - `endpoint_update()`: applies `PW_CLIENT_ENDPOINT_UPDATE_*` changes to cached data and broadcasts info/params.
  - `endpoint_bind()`: creates resource and sends full info (`PW_ENDPOINT_CHANGE_MASK_ALL`).
  - `endpoint_init()`:
    - Creates `Endpoint` global (`PW_TYPE_INTERFACE_Endpoint`).
    - Sets object identity keys (`PW_KEY_OBJECT_ID`, `PW_KEY_OBJECT_SERIAL`).
    - Updates selected global keys (`PW_KEY_FACTORY_ID`, `PW_KEY_CLIENT_ID`, `PW_KEY_MEDIA_CLASS`, etc.).
    - Calls `pw_resource_set_bound_id(client_ep->resource, this->info.id)`.
- **Dependencies**
  - PipeWire impl + session-manager extension.
  - SPA pod filter/dynamic builder.
  - Local `client-endpoint.h` for upstream method forwarding.
- **Integration role**
  - Core mirror of client-provided endpoint metadata/state into a PipeWire global object consumable by other clients.
- **Risks**
  - Same fixed subscription limit (32 ids).
  - Immutable-first-set fields (`name`, `media_class`, `direction`, `flags`) may not reflect later upstream changes.
  - OOM in param/info realloc paths can clear cached arrays and degrade published state.
- **Study notes**
  - `pw_global_update_keys()` uses a strict allowlist; track this if adding endpoint metadata fields.
  - `set_bound_id` links creator’s control resource to created global id; useful when tracing protocol object identity.

---

### `sources/multimedia/pipewire/src/modules/module-session-manager/client-endpoint/endpoint.h`

- **Purpose**
  - Declares internal `struct endpoint` and update/lifecycle APIs.
- **Important symbols / configuration**
  - Fields: owner pointer, global, param cache (`n_params` + `spa_pod**`), `pw_endpoint_info`, and property wrapper.
  - APIs: `endpoint_init`, `endpoint_clear`, `endpoint_update`.
- **Dependencies**
  - Forward declaration of `client_endpoint`; concrete type interactions occur in C implementation.
- **Integration role**
  - Shared internal interface consumed by `client-endpoint.c` to drive endpoint state from client updates.
- **Risks**
  - As with stream header, exposed mutable state requires disciplined ownership and cleanup.
- **Study notes**
  - Compare structure symmetry with `endpoint_stream.h` to understand module design pattern (endpoint + stream mirrors).

