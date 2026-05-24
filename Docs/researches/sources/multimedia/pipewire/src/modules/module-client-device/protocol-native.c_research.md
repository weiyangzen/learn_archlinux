# Research: sources/multimedia/pipewire/src/modules/module-client-device/protocol-native.c

Source group: `group-025631-86614f7a28c5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/pipewire/src/modules/module-client-device/client-device.h`
**Purpose**
- Public header for the module’s client-device constructor and usage string.

**Important symbols/config**
- `CLIENT_DEVICE_USAGE`: documents accepted property syntax (`PW_KEY_DEVICE_NAME=<string>`).
- `pw_client_device_new(struct pw_resource *resource, struct pw_properties *properties)`: creates a `pw_impl_device` bound to a client resource.

**Dependencies**
- `pipewire/impl.h` for `pw_resource`, `pw_properties`, `pw_impl_device`.

**Integration role**
- Shared contract between module pieces (`resource-device.c` includes it) and any caller creating client-backed devices.

**Risks**
- Minimal in header itself; correctness depends on caller passing valid `resource/properties`.

**Study notes**
- This file is the API seam; behavior is implemented in `resource-device.c`.


### `sources/multimedia/pipewire/src/modules/module-client-device/protocol-native.c`
**Purpose**
- Implements native protocol marshal/demarshal for `spa_device` methods/events so client and server can exchange device operations over PipeWire native transport.

**Important symbols/config**
- Limits: `MAX_DICT=1024`, `MAX_PARAM_INFO=128`.
- Sanitization helpers: `push_item` / `parse_item` strip `"pointer:"` values before transmission/consumption.
- Parsing macros: `parse_dict`, `parse_param_info` (bounded, stack-allocated via `alloca`).
- Method marshaling/demarshaling:
  - Methods: `add_listener`, `sync`, `enum_params`, `set_param`.
  - Events: `info`, `result`, `event`, `object_info`.
- Registration:
  - `pw_protocol_native_client_device_marshal` descriptor.
  - `pw_protocol_native_ext_client_device_init()` attaches descriptor to native protocol.

**Dependencies**
- SPA POD builder/parser (`spa/pod/*`), result types (`spa/utils/result.h`), PipeWire impl/protocol-native headers.

**Integration role**
- Wire-format adapter layer used when a client-device object is exposed through PipeWire native protocol.

**Risks**
- `alloca` use is bounded, but still stack-sensitive under deep call chains.
- Strict parse failures return `-EINVAL`; malformed peer data can drop messages.
- `device_demarshal_object_info()` masks with `SPA_DEVICE_CHANGE_MASK_PROPS` instead of `SPA_DEVICE_OBJECT_CHANGE_MASK_PROPS`; likely intentional compatibility or a subtle constant-mix risk worth verifying.
- Pointer-value stripping may hide diagnostics if callers expect raw string payloads.

**Study notes**
- Core pattern: build POD struct in marshal path, parse POD struct in demarshal path, then relay via `pw_proxy_notify`/`pw_resource_notify`.
- Good file to trace full method/event ID mapping for `SPA_TYPE_INTERFACE_Device`.


### `sources/multimedia/pipewire/src/modules/module-client-device/proxy-device.c`
**Purpose**
- Exports a local `spa_device` as a PipeWire proxy object (`client-device`) and bridges callbacks both directions.

**Important symbols/config**
- `struct device_data`: holds device pointer, proxy pointer, and three hooks.
- `pw_core_spa_device_export(...)`: creates proxy object and connects listeners.
- `proxy_device_destroy`: removes listeners on proxy teardown.
- `proxy_events.destroy`: hooks cleanup into proxy lifecycle.

**Dependencies**
- SPA device interface (`spa/monitor/device.h`), PipeWire proxy/core APIs (`pipewire/pipewire.h`).

**Integration role**
- Client-side bridge that turns in-process `spa_device` into a remotely visible proxy object of type `SPA_TYPE_INTERFACE_Device`.

**Risks**
- Assumes `object` is a valid `spa_device` with interface callbacks.
- Cleanup relies on destroy path; listener symmetry looks correct, but double-destroy/order issues would be lifecycle-sensitive in callers.

**Study notes**
- Key bridging lines are:
  - proxy listens to device methods (`pw_proxy_add_object_listener`),
  - device listens to proxy callbacks (`spa_device_add_listener`).
- This is the counterpart of resource-side handling in `resource-device.c`.


### `sources/multimedia/pipewire/src/modules/module-client-device/resource-device.c`
**Purpose**
- Server/resource-side implementation of a client-provided device object, creating and registering a `pw_impl_device` tied to a client resource.

**Important symbols/config**
- `struct impl`: owns context/device/resource hooks and `registered` bit.
- `pw_client_device_new(...)`:
  - ensures properties exist,
  - injects `PW_KEY_CLIENT_ID`,
  - creates `pw_impl_device`,
  - attaches resource/object/device listeners.
- `device_info`: lazy registration trigger; first info event causes `pw_impl_device_set_implementation()` + `pw_impl_device_register()`.
- `device_initialized`: binds resource to created global ID via `pw_resource_set_bound_id`.
- Destruction handlers:
  - `device_resource_destroy` destroys impl device when resource dies.
  - `device_destroy` destroys resource when impl device dies.

**Dependencies**
- SPA device/events/filter/parser headers and PipeWire impl APIs.
- `client-device.h` for constructor declaration.

**Integration role**
- Converts a client resource implementing `spa_device` into a real PipeWire impl-device/global managed by the server context.

**Risks**
- Bidirectional destroy callbacks are delicate; current code nulls pointers before reciprocal destroy calls, reducing reentrancy risk.
- Registration is deferred until first `info`; missing/late `info` would delay global visibility.
- Property allocation failure and device creation failure paths are handled, but caller must handle `NULL` returns.

**Study notes**
- Lifecycle choreography is the main thing to study here: creation, first-info registration, global ID binding, and symmetric teardown.

