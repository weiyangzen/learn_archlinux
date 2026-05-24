# Research: sources/multimedia/pipewire/src/modules/module-profiler/protocol-native.c

Source group: `group-025636-94e33efd8e11`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/pipewire/src/modules/module-profiler/protocol-native.c`

### Purpose
Implements the PipeWire native-protocol marshal/demarshal bridge for the `Profiler` extension interface (`PW_TYPE_INTERFACE_Profiler`). It wires profiler events (`profile`) between server resources and client proxies, then registers this interface marshal table into the native protocol at module init.

### Important symbols and configuration
- `profiler_proxy_marshal_add_listener(...)`
  - Client-side method shim: attaches `pw_profiler_events` listener to a `pw_proxy` via `pw_proxy_add_object_listener`.
- `profiler_demarshal_add_listener(...)`
  - Server-side demarshal for `ADD_LISTENER`; explicitly returns `-ENOTSUP`.
- `profiler_resource_marshal_profile(...)`
  - Server-side event marshal: begins a native resource message with opcode `PW_PROFILER_EVENT_PROFILE`, serializes one POD struct payload, ends message.
- `profiler_proxy_demarshal_profile(...)`
  - Client-side event demarshal: parses one POD from incoming message and emits `pw_proxy_notify(... profile ...)`.
- Marshal tables:
  - `pw_protocol_native_profiler_client_method_marshal`
  - `pw_protocol_native_profiler_server_method_demarshal`
  - `pw_protocol_native_profiler_server_event_marshal`
  - `pw_protocol_native_profiler_client_event_demarshal`
  - Combined into `pw_protocol_native_profiler_marshal` with:
    - interface type/version: `PW_TYPE_INTERFACE_Profiler`, `PW_VERSION_PROFILER`
    - method/event counts: `PW_PROFILER_METHOD_NUM`, `PW_PROFILER_EVENT_NUM`
- Entry point: `pw_protocol_native_ext_profiler_init(struct pw_context *context)`
  - Looks up native protocol by `PW_TYPE_INFO_PROTOCOL_Native`
  - Registers marshal via `pw_protocol_add_marshal(...)`
  - Fails with `-EPROTO` if native protocol missing.

### Dependencies
- SPA POD serialization/parsing:
  - `<spa/pod/builder.h>`, `<spa/pod/parser.h>`
- SPA/PipeWire error and result codes:
  - `<errno.h>`, `<spa/utils/result.h>`
- Core PipeWire protocol/resource/proxy APIs:
  - `<pipewire/pipewire.h>`
  - `<pipewire/extensions/protocol-native.h>`
  - `<pipewire/extensions/profiler.h>`

### Integration role
This file is the protocol-native glue layer for profiler extension traffic:
- Server emits profiler samples as POD payloads on resource events.
- Client receives and forwards those payloads to registered profiler event handlers.
- Initialization function plugs this extension into the shared native protocol registry so profiler IPC becomes available.

### Risks / edge cases
- `ADD_LISTENER` demarshal is unsupported on server path (`-ENOTSUP`), so any expectation of remote listener registration through this opcode will fail.
- POD parsing is strict; malformed or incompatible message layout returns `-EINVAL` and drops event.
- Payload is passed as raw `struct spa_pod *`; consumers must handle schema/version compatibility themselves (not validated here).
- Init hard-depends on native protocol presence (`-EPROTO` path).

### Study notes
- Compare this extension pattern with other PipeWire protocol-native extension files to understand consistent marshal table layout.
- Trace where `PW_PROFILER_EVENT_PROFILE` is produced to understand exact POD schema and frequency characteristics.
- Inspect profiler event consumers to verify lifetime/ownership assumptions for parsed `spa_pod` data passed through `pw_proxy_notify`.

