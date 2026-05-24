# Research: sources/multimedia/pipewire/src/modules/module-metadata/protocol-native.c

Source group: `group-025634-85bb153657cb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/pipewire/src/modules/module-metadata/metadata.c`

**Purpose**
- Implements the server-side Metadata global (`PW_TYPE_INTERFACE_Metadata`) and binds client resources to a backing `pw_metadata` implementation.
- Bridges metadata events/methods between clients and the internal metadata object, with permission checks and lifecycle cleanup.

**Important symbols / configuration**
- `struct impl`: module instance state (`global`, backing `resource`, `metadata`, pending ping/pong tracking).
- `struct resource_data`: per-client binding state (`resource`, listeners, `pong_seq`).
- `metadata_set_property()`: enforces `PW_PERM_R | PW_PERM_M` on subject before writes.
- `metadata_property()`: forwards property events only when allowed; includes special-case forwarding of clear markers (`key/type/value == NULL` with `-ENOENT`).
- `global_bind()`: creates `pw_resource`, installs object methods/listeners, marks client busy, initiates sync ping, increments `impl->pending`.
- `context_global_removed()`: clears metadata entries for removed globals by setting NULL triplet.
- `pw_metadata_new()`: constructs and registers metadata global; sets `PW_KEY_OBJECT_SERIAL`.

**Dependencies**
- SPA: hooks, result/error formatting (`spa_strerror`), dict helpers.
- PipeWire core internals: `pw_global_*`, `pw_resource_*`, `pw_impl_client_*`, `pw_context_*`.
- Metadata extension ABI: `pw_metadata_methods`, `pw_metadata_events`, `PW_VERSION_*`.

**Integration role**
- Core module glue between PipeWire global registry and metadata extension behavior.
- Ensures metadata updates are permission-gated and propagated to bound clients after initial sync barrier (ping/pong + busy flag).

**Risks / edge cases**
- Pending counter/busy-state correctness depends on `pong`/destroy paths; leaks here could leave clients stuck busy.
- Permission logic has nuanced `-ENOENT + NULLs` exception; wrong interpretation could expose/omit clear notifications.
- `pw_metadata_clear()` is not per-client scoped; it wipes entire metadata store.

**Study notes**
- Trace handshake flow: `global_bind()` → `pw_resource_ping()` → `impl_resource_pong()` → `remove_pending()`.
- Compare `metadata_property()` read filtering with write filtering in `metadata_set_property()` to understand full access model.
- Verify how `impl->resource` is chosen (backing implementation resource passed into `pw_metadata_new()`).

---

### `sources/multimedia/pipewire/src/modules/module-metadata/protocol-native.c`

**Purpose**
- Defines native protocol marshal/demarshal handlers for Metadata methods/events on both proxy (client-side object) and resource (server-side object) directions.
- Registers metadata marshaling tables with PipeWire native protocol.

**Important symbols / configuration**
- Method handlers: `add_listener`, `set_property`, `clear`.
- Event handler: `property`.
- POD serializers/parsers:
  - `metadata_marshal_set_property()` / `metadata_demarshal_set_property()`
  - `metadata_marshal_property()` / `metadata_demarshal_property()`
  - `metadata_marshal_clear()` with `SPA_POD_None()`.
- Marshal tables:
  - `pw_protocol_native_metadata_marshal` (regular interface wiring).
  - `pw_protocol_native_metadata_impl_marshal` (`PW_PROTOCOL_MARSHAL_FLAG_IMPL`, reversed method/event direction for impl side).
- Permission flags in demarshal table: `set_property`/`clear` require `PW_PERM_W`.

**Dependencies**
- SPA POD builder/parser.
- PipeWire native protocol APIs: `pw_protocol_native_begin_*`, `pw_protocol_native_end_*`, `pw_protocol_add_marshal`.
- Metadata extension enums/constants (`PW_METADATA_METHOD_*`, `PW_METADATA_EVENT_*`).

**Integration role**
- Serialization boundary between in-process interface calls and wire messages over PipeWire native protocol.
- Enables both normal client<->server metadata object traffic and implementation-side traffic.

**Risks / edge cases**
- `metadata_resource_demarshal_add_listener()` returns `-ENOTSUP`; behavior relies on higher-level bootstrap path handling listener registration elsewhere.
- Parse failures return `-EINVAL`; malformed peer messages are dropped.
- String fields are passed as parsed pointers; correctness depends on message buffer lifetime assumptions in notify path.

**Study notes**
- Map each method/event ID to marshal+demarshal pair to debug protocol mismatches.
- Distinguish “client/server” naming in tables from runtime direction in `_impl_marshal` (it is intentionally inverted).

---

### `sources/multimedia/pipewire/src/modules/module-metadata/proxy-metadata.c`

**Purpose**
- Exports a local `pw_metadata` object as a `pw_proxy`, wiring method/event callbacks both ways so proxy users can interact with metadata transparently.

**Important symbols / configuration**
- `struct object_data`: holds object/proxy pointers and hooks for cross-listening.
- `pw_core_metadata_export()`: creates `"metadata"` object via `pw_core_create_object()`, installs marshal, attaches listeners in both directions.
- `proxy_object_destroy()`: removes all hooks on proxy destruction.

**Dependencies**
- PipeWire core/proxy/object interfaces (`pw_core_create_object`, `pw_proxy_install_marshal`, listeners).
- SPA interface callback layout (`struct spa_interface`, callback tables).
- Metadata extension listener API (`pw_metadata_add_listener`).

**Integration role**
- Adapter layer for exposing an existing metadata implementation through proxy semantics.
- Connects proxy callback table to metadata object callback table (`iface`/`miface` bridging).

**Risks / edge cases**
- Uses pointer offset arithmetic (`SPA_PTROFF`) for colocated user data; caller must provide correct `user_data_size`.
- Hook symmetry is critical; missed removal can leave stale callbacks.
- Relies on callback ABI compatibility between proxy and metadata interface cb tables.

**Study notes**
- Follow callback flow setup:
  - proxy methods → `miface->cb.funcs` (metadata implementation funcs)
  - metadata events → `iface->cb.funcs` (proxy-side funcs)
- Check callers of `pw_core_metadata_export()` for ownership/lifetime guarantees of `object`.

