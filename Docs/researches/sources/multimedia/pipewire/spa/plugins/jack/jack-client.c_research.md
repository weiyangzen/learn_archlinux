# Research: sources/multimedia/pipewire/spa/plugins/jack/jack-client.c

Source group: `group-025596-3c99086b53f3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/pipewire/spa/plugins/jack/jack-client.c`
- **Purpose:** Thin JACK client lifecycle wrapper for SPA plugins: open/close client, receive JACK process/shutdown callbacks, publish events to listeners.
- **Important symbols/config:** `jack_process()`, `jack_shutdown()`, `status_to_result()`, `spa_jack_client_open()`, `spa_jack_client_close()`. Uses `JackNoStartServer`.
- **Dependencies:** JACK C API (`jack_client_open`, callbacks, transport/cycle-time queries), SPA hook/log APIs.
- **Integration role:** Shared timing/transport state hub used by `jack-device`, `jack-source`, and `jack-sink`.
- **Risks:** `server_name` argument is unused; shared fields are written in JACK callback context without explicit synchronization; error mapping is coarse (`-EFAULT` fallback).
- **Study notes:** Activation is not done here (`jack_activate` is done in source/sink init), so lifecycle spans multiple modules.

### FILE: `sources/multimedia/pipewire/spa/plugins/jack/jack-client.h`
- **Purpose:** Defines shared JACK client state and event contract for plugin modules.
- **Important symbols/config:** `struct spa_jack_client_events` (`destroy/process/shutdown`), `struct spa_jack_client` (timing + `jack_position_t` + listener list), emit/add-listener macros.
- **Dependencies:** SPA hook/log headers and JACK types.
- **Integration role:** ABI-like internal interface between device discovery and node factories.
- **Risks:** Exposes mutable shared state directly; consumers must treat callback-time data carefully.
- **Study notes:** Event versioning exists (`SPA_VERSION_JACK_CLIENT_EVENTS`), useful when checking compatibility across PipeWire revisions.

### FILE: `sources/multimedia/pipewire/spa/plugins/jack/jack-device.c`
- **Purpose:** SPA `Device` implementation that exposes JACK on/off profile and emits source/sink node objects based on physical JACK ports.
- **Important symbols/config:** `activate_profile()`, `emit_node()`, `emit_info()`, `impl_enum_params()/impl_set_param()`, `spa_jack_device_factory`. Profiles: `0=off`, `1=on`.
- **Dependencies:** SPA device/param/pod APIs + JACK port enumeration APIs + shared `spa_jack_client`.
- **Integration role:** Entry point for discovery: opens/closes shared JACK client and publishes node factories with `SPA_KEY_API_JACK_CLIENT=pointer:%p`.
- **Risks:** Config drift: `props.server` is reported in properties but not actually used when opening JACK (`spa_jack_client_open(..., NULL)` path); no dynamic re-scan for runtime JACK port changes.
- **Study notes:** Direction mapping is intentional: physical JACK outputs produce a SPA source node; physical JACK inputs produce a SPA sink node.

### FILE: `sources/multimedia/pipewire/spa/plugins/jack/jack-sink.c`
- **Purpose:** SPA `Node` sink that writes PipeWire buffers into JACK playback-side ports.
- **Important symbols/config:** `init_ports()`, `client_process()`, `impl_node_process()`, port param handlers, `MAX_PORTS/MAX_BUFFERS/MAX_SAMPLES`. Format support is DSP `F32` mono only.
- **Dependencies:** SPA node/io/param APIs, JACK ports/buffers, shared `spa_jack_client` events.
- **Integration role:** Created by device factory (`SPA_NAME_API_JACK_SINK`), subscribes to JACK process events, publishes clock/position IO, and pushes data to JACK.
- **Risks:** `started` flag is toggled by commands but not enforced in process path; buffer copy ignores per-buffer chunk bounds; media-type validation uses `&&` (likely should reject if either field mismatches).
- **Study notes:** If upstream provides no valid `SPA_IO_Buffers`, sink outputs silence (zero-fill), which is a deliberate underrun behavior.

### FILE: `sources/multimedia/pipewire/spa/plugins/jack/jack-source.c`
- **Purpose:** SPA `Node` source that captures from JACK and fills PipeWire output buffers.
- **Important symbols/config:** buffer freelist helpers `reuse_buffer()/dequeue_buffer()`, `client_process()`, `impl_node_process()`, same format constraints as sink (`F32` mono DSP).
- **Dependencies:** Same SPA/JACK stack as sink + shared JACK client callbacks.
- **Integration role:** Created by device factory (`SPA_NAME_API_JACK_SOURCE`), connected to physical JACK outputs, emits data via SPA buffer IO.
- **Risks:** `impl_node_process()` always returns `... | SPA_STATUS_HAVE_DATA` even on error/empty paths; out-of-buffer path sets `io->status=-EPIPE` but global return still signals data; same `&&` media-type check issue; `started` not enforced.
- **Study notes:** Buffer ownership is explicit via `port_reuse_buffer`; this is key when tracing backpressure behavior.

### FILE: `sources/multimedia/pipewire/spa/plugins/jack/meson.build`
- **Purpose:** Build definition for JACK SPA plugin shared library.
- **Important symbols/config:** `spa_jack_sources` list; `shared_library('spa-jack', ...)`; install path `spa_plugindir / 'jack'`.
- **Dependencies:** `spa_dep`, `jack_dep`, `mathlib`.
- **Integration role:** Produces loadable SPA module containing device/source/sink factories.
- **Risks:** None obvious in this file; source list order is static/manual.
- **Study notes:** Good quick map of module composition (`plugin.c` + 4 implementation units).

### FILE: `sources/multimedia/pipewire/spa/plugins/jack/plugin.c`
- **Purpose:** Plugin entrypoint that enumerates exported handle factories.
- **Important symbols/config:** `spa_handle_factory_enum()`, factory order: device, source, sink.
- **Dependencies:** SPA plugin/log APIs; external factory symbols from other compilation units.
- **Integration role:** Loader-facing registry used by SPA to discover constructible interfaces.
- **Risks:** Factory order is index-based contract; callers depending on stable ordering should treat it as API surface.
- **Study notes:** This is the top-level dispatch layer; execution path starts here before reaching device/node implementations.

