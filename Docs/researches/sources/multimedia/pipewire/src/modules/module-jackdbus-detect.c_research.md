# Research: sources/multimedia/pipewire/src/modules/module-jackdbus-detect.c

Source group: `group-025621-005beb58042e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/pipewire/src/modules/module-ffado-driver.c`
- **Purpose**: PipeWire driver module for FireWire audio via `libffado`, exposing sink/source/duplex filter nodes and handling FFADO device lifecycle.
- **Important symbols/config**:
  - Core state: `struct impl`, per-stream state in `struct stream`, per-port in `struct port`.
  - Device lifecycle: `open_ffado_device()`, `start_ffado_device()`, `stop_ffado_device()`, `close_ffado_device()`, `schedule_reset_ffado_device()`.
  - RT loop: `on_ffado_timeout()` drives graph timing, xrun detection, trigger logic.
  - MIDI conversions: `midi_to_ffado()`, `ffado_to_midi()`, `process_byte()` (MIDI byte-stream reconstruction).
  - Config keys: `driver.mode`, `ffado.devices`, period/rate/rtprio/realtime/slave/snoop, `latency.internal.*`, `source.props`, `sink.props`.
- **Dependencies**: `libffado`, PipeWire filter API (`pw_filter`), SPA POD/latency/audio utilities.
- **Integration role**: Acts as a hardware-backed clock/driver node pair; synchronizes PipeWire graph to FFADO timing and maps FFADO streams to PipeWire ports.
- **Risks**:
  - Complex RT synchronization (`impl->rt.*`) can xrun/reset frequently on unstable setups.
  - MIDI buffering/reassembly edge cases (saved leftovers, pending sys-ex) can drop events under pressure.
  - Dynamic port rebuild on `SPA_PARAM_PortConfig` and repeated open/close paths are failure-prone if device behavior is inconsistent.
- **Study notes**:
  - Follow timeout-driven state machine (`on_ffado_timeout` + sink/source `process` handlers) first.
  - Track mode-specific branches (`MODE_SINK`, `MODE_SOURCE`, duplex) because behavior diverges sharply.

---

### `sources/multimedia/pipewire/src/modules/module-filter-chain.c`
- **Purpose**: Builds a configurable DSP graph (LADSPA/LV2/builtin/sofa/ffmpeg/onnx/etc.) and exposes it as capture/playback PipeWire streams.
- **Important symbols/config**:
  - Runtime state in `struct impl`; graph handle in `impl->graph`.
  - Processing path: `do_process()` dequeues capture buffers, runs `spa_filter_graph_process()`, queues playback.
  - Graph lifecycle: `activate_graph()`, `deactivate_graph()`, `reset_graph()`.
  - Stream wiring: `setup_streams()` builds dynamic params from graph prop info and connects streams with async/trigger flags.
  - Config key: `filter.graph` (nodes/links/inputs/outputs/control/config), plus `capture.props` and `playback.props`.
- **Dependencies**: `spa_filter_graph` handle (`filter-graph/libspa-filter-graph`), PipeWire streams (`pw_stream`), SPA dynamic POD builder.
- **Integration role**: Generic effects/processing bridge between PipeWire nodes; can be virtual sink/source or in-graph processing element.
- **Risks**:
  - Graph/plugin misconfiguration can fail activation at stream format change.
  - Runtime prop and latency propagation is bi-directional and easy to mis-handle.
  - FFmpeg backend is noted non-RT-safe; can impact RT threads unless async configuration is used.
- **Study notes**:
  - Understand `graph_info()` auto-adjustment (`n_default_inputs/outputs`) and channel inference.
  - Observe capture->playback trigger model (capture can trigger playback or process directly).

---

### `sources/multimedia/pipewire/src/modules/module-jack-tunnel.c`
- **Purpose**: Tunnels PipeWire audio/MIDI to a JACK server using dynamically loaded JACK symbols (`weakjack`).
- **Important symbols/config**:
  - Core state: `struct impl` with JACK client, xrun stats, trigger/done synchronization.
  - JACK thread: `jack_process_thread()` is scheduling source/sink process triggers and clock updates.
  - Port creation/autoconnect: `make_stream_ports()` with `jack.connect`, `jack.connect-audio`, `jack.connect-midi`.
  - MIDI conversion: `midi_to_jack()`, `jack_to_midi()`, optional note-on velocity-0 fix (`fix_midi_event`).
  - Config keys: `jack.library`, `jack.server`, `jack.client-name`, `tunnel.mode`, per-stream props and MIDI port count.
- **Dependencies**: JACK C API via `weakjack`, PipeWire filters, SPA MIDI/audio POD tools.
- **Integration role**: Interop bridge between PipeWire graph and external JACK graph, including latency callback integration.
- **Risks**:
  - Tight cross-thread coordination (`triggered/done`) is sensitive to timing and can produce xruns.
  - Autoconnect behavior depends on JACK port discovery order and configured arrays.
  - Weak symbol loading and server shutdown behavior can fail at runtime.
- **Study notes**:
  - Read latency callbacks (`jack_latency`, `stream_handle_latency`) to understand end-to-end latency reporting.
  - Follow mode-specific trigger semantics; source-only differs from duplex.

---

### `sources/multimedia/pipewire/src/modules/module-jackdbus-detect.c`
- **Purpose**: Watches JACK DBus service state and auto-loads/unloads `libpipewire-module-jack-tunnel`.
- **Important symbols/config**:
  - DBus signal handling: `filter_handler()` for `NameOwnerChanged`, `ServerStarted`, `ServerStopped`.
  - Startup probe: `check_jack_running()` sends `IsStarted` async call; handled by `on_is_started_received()`.
  - Module control: `set_started()`, `load_jack_tunnel()`, `unload_jack_tunnel()`.
  - Config override hook: `pw_context_conf_update_props(context, "module.jackdbus-detect.args", ...)`.
- **Dependencies**: DBus (`dbus/dbus.h`), SPA DBus support, PipeWire module loader APIs.
- **Integration role**: Convenience orchestration module; not audio processing itself, but lifecycle automation for JACK tunneling.
- **Risks**:
  - Comment notes DBus reconnection is not handled.
  - Race potential around pending calls and owner changes (mitigated with `cancel_and_unref`).
- **Study notes**:
  - Good reference for async DBus + dynamic module management patterns in PipeWire.

---

### `sources/multimedia/pipewire/src/modules/module-link-factory.c`
- **Purpose**: Registers `link-factory`, allowing clients/config to create `PW_TYPE_INTERFACE_Link` objects between ports.
- **Important symbols/config**:
  - Factory state: `struct factory_data`; per-link state: `struct link_data`.
  - Object creation entrypoint: `create_object()`.
  - Discovery helpers: `find_node()`, `find_port()`, `get_port()` (fallback to free port).
  - Lifecycle: `link_initialized()` binds global to client resource; errors handled via work queue and `destroy_link`.
  - Module option: `allow.link.passive` controls whether client `link.passive` is honored.
- **Dependencies**: PipeWire impl objects (`pw_impl_factory`, `pw_impl_link`, globals/resources/work-queue).
- **Integration role**: Core infrastructure module enabling user/session-manager link creation by symbolic properties.
- **Risks**:
  - Port/node lookup ambiguity (IDs vs names) can produce unexpected target selection.
  - Deprecated local port-id lookup path still exists and may confuse behavior.
- **Study notes**:
  - Important for understanding PipeWire object factory/resource/global binding mechanics.

---

### `sources/multimedia/pipewire/src/modules/module-loopback.c`
- **Purpose**: Connects capture stream to playback stream (with optional delay buffer), used for virtual sinks/sources or remap/upmix/downmix routing.
- **Important symbols/config**:
  - Processing: `capture_process()` triggers playback; `playback_process()` copies/dequeues/queues buffers.
  - Delay engine: ringbuffer (`spa_ringbuffer`) via `recalculate_buffer()`, `recalculate_delay()`, `target.delay.sec`.
  - Format and latency propagation: `param_format_changed()`, `update_latency()`, `param_process_latency_changed()`.
  - Config: global plus `capture.props`/`playback.props`; auto node naming/grouping and resample defaults.
- **Dependencies**: PipeWire streams, SPA ringbuffer, SPA latency/audio format utilities.
- **Integration role**: Generic stream-level bridge module managed by session manager; frequently used for virtual routing endpoints.
- **Risks**:
  - Delay buffer sizing/overflow checks are handled, but large delays can disable feature.
  - Mismatched stream rates/channels trigger reconciliation behavior that may mask config issues.
- **Study notes**:
  - Understand that playback is connected first and capture runs async-triggered.
  - Watch `recalc_delay` timing: applied during playback process after state transitions.

---

### `sources/multimedia/pipewire/src/modules/module-metadata.c`
- **Purpose**: Provides metadata factory and export type so clients can publish shared metadata stores.
- **Important symbols/config**:
  - Factory create path: `create_object()` creates metadata for client-owned or local context-owned use.
  - Initial values parser: `fill_metadata()` parses `metadata.values` JSON array (`id`, `key`, `type`, `value`).
  - Export registration: `pw_context_register_export_type()` with `PW_TYPE_INTERFACE_Metadata`.
- **Dependencies**: PipeWire metadata extension APIs, native protocol metadata extension init.
- **Integration role**: Control-plane module; exposes shared key/value metadata used by policy/session logic and tools.
- **Risks**:
  - `fill_metadata()` uses ad-hoc JSON parsing and heap allocations per field; malformed input returns `-EINVAL`.
  - Minimal module options means behavior is mostly driven by create-time properties.
- **Study notes**:
  - Key file for understanding PipeWire export-type registration and factory-backed control objects.

---

### `sources/multimedia/pipewire/src/modules/module-netjack2-driver.c`
- **Purpose**: NetJACK2 follower/driver module over UDP multicast/unicast; syncs to a NetJACK2 manager and exposes sink/source filters.
- **Important symbols/config**:
  - Networking/session: includes `module-netjack2/peer.c`; setup via `send_follower_available()` and `handle_follower_setup()`.
  - Socket/timer orchestration: `create_netjack2_socket()`, `on_socket_io()` (setup/control), `on_data_io()` (data cycle), `on_timer_event()` retries/timeouts.
  - Stream processing: `sink_process()` sends `netjack2_send_data`, `source_process()` receives `netjack2_recv_data`.
  - Config keys: `net.ip/port/mtu/ttl/loop/dscp`, `source.ip/port`, `netjack2.client-name`, `netjack2.latency`, per-stream `audio.ports`/`midi.ports`, `driver.mode`.
- **Dependencies**: PipeWire filter API, SPA utilities, internal NetJACK2 packet/peer code, socket APIs.
- **Integration role**: Distributed audio driver endpoint for low-latency network audio aligned to manager timing/quantum.
- **Risks**:
  - Includes `peer.c` directly (non-header include), increasing coupling and maintenance complexity.
  - Network instability triggers restart path; timing jitter can cause frequent xruns/reconnects.
  - Setup parameter validation is strict; manager mismatch causes early rejection.
- **Study notes**:
  - Trace lifecycle in order: socket creation -> AVAILABLE announcements -> FOLLOWER_SETUP -> filter creation -> data loop.
  - Distinguish setup socket (main loop) vs data socket monitoring (data loop).

