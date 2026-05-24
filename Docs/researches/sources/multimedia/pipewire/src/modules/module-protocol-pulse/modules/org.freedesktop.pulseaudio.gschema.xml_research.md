# Research: sources/multimedia/pipewire/src/modules/module-protocol-pulse/modules/org.freedesktop.pulseaudio.gschema.xml

Source group: `group-025640-92da74323daa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `module-alsa-sink.c`
- **Purpose:** Pulse-compatible `module-alsa-sink` wrapper that creates an ALSA sink node (`api.alsa.pcm.sink`) via PipeWire adapter.
- **Key symbols/config:** `valid_args`, `module_alsa_sink_prepare/load/unload`, proxy/core listeners, `DEFAULT_DEVICE`, arg remaps (`fragments`→`api.alsa.period-num`, `fragment_size`→`api.alsa.period-size`, `mmap` inversion to `api.alsa.disable-mmap`).
- **Dependencies:** PipeWire core/proxy APIs, pulse module helpers (`module_args_*`, `audioinfo_to_properties`), manager lifecycle utilities.
- **Integration role:** Converts Pulse module args into node properties, sets `pulse.module.id`, async-loads a `PW_TYPE_INTERFACE_Node` through adapter.
- **Risks/study notes:** Some Pulse options are declared but not explicitly translated here (left to downstream ALSA factory). Error path relies on proxy/core events for unload scheduling.

### `module-alsa-source.c`
- **Purpose:** Pulse-compatible `module-alsa-source` wrapper that creates an ALSA source node (`api.alsa.pcm.source`).
- **Key symbols/config:** Same control flow as sink variant (`prepare/load/unload`, proxy/core listeners, arg remaps for periods/mmap/audioinfo).
- **Dependencies:** Same as ALSA sink.
- **Integration role:** Builds source node properties and asynchronously instantiates adapter node with `pulse.module.id`.
- **Risks/study notes:** `prepare()` uses `alsa_output.%s` fallback/name prefix for source node naming; likely copy/paste issue (expected `alsa_input.*`). Worth validating against upstream behavior.

### `module-always-sink.c`
- **Purpose:** Compatibility module that ensures a fallback sink module stays loaded.
- **Key symbols/config:** Loads `libpipewire-module-fallback-sink` with optional `sink_name` translated to `sink.name`; `load_once=true`.
- **Dependencies:** PipeWire impl-module loading, SPA JSON builder.
- **Integration role:** Delegates all actual sink behavior to fallback-sink module and unloads itself when child module is destroyed.
- **Risks/study notes:** Very thin wrapper; failures mainly from JSON builder/load errors.

### `module-combine-sink.c`
- **Purpose:** Builds a virtual sink that combines multiple sinks via `libpipewire-module-combine-stream`.
- **Key symbols/config:** `MAX_SINKS`, `TIMEOUT_SINKS_MSEC`, `sink_names`, `sinks_pending`, `check_initialized()`, manager listener matching by `pulse.module.id`.
- **Dependencies:** PipeWire manager/core, timer queue, JSON rule construction, property parsing/audioinfo helpers.
- **Integration role:** Constructs combine/stream/global props and dynamic `stream.rules` to create child streams per target sink.
- **Risks/study notes:** Initialization waits for sink discovery with timeout; partial/late discovery can trigger start error. `adjust_time` and `resample_method` are explicitly ignored (logged).

### `module-device-manager.c`
- **Purpose:** Stub compatibility module for Pulse device-manager extension.
- **Key symbols/config:** `valid_args` only, `prepare()` stores module pointer, `load()` no-op success.
- **Dependencies:** Minimal (`module.h`, PipeWire logging topic).
- **Integration role:** Satisfies module presence/load semantics without implementing routing logic here.
- **Risks/study notes:** Options are accepted but unused in this file.

### `module-device-restore.c`
- **Purpose:** Implements Pulse extension `module-device-restore` (test/subscribe/read/save formats for sink devices).
- **Key symbols/config:** Extension subcommands (`TEST`, `SUBSCRIBE`, `READ_FORMATS_ALL`, `READ_FORMATS`, `SAVE_FORMATS`), subscription list, manager event emission, codec setters (`set_card_codecs`, `set_node_codecs`).
- **Dependencies:** Client/message/reply framework, manager selectors, format conversion helpers, SPA pod builders.
- **Integration role:** Bridges Pulse extension protocol to PipeWire object params/metadata, especially IEC958 codec persistence.
- **Risks/study notes:** Supports sinks only for format operations; permission/proxy checks gate writes. Codec list capped to fixed arrays.

### `module-echo-cancel.c`
- **Purpose:** Pulse wrapper for `libpipewire-module-echo-cancel`.
- **Key symbols/config:** Property buckets (`global`, `aec`, `capture`, `source`, `sink`, `playback`), `aec_method`, `aec_args` translation (notably WebRTC key remaps), geometry/direction parsers.
- **Dependencies:** JSON builder, PipeWire module loading, module arg/audioinfo helpers.
- **Integration role:** Converts Pulse-style args into PipeWire echo-cancel schema and loads underlying module.
- **Risks/study notes:** Path-sanitizes `aec_method` against `/` and `..`; malformed geometry/direction causes prepare failure.

### `module-gsettings.c`
- **Purpose:** Dynamically load/unload module groups based on GSettings schemas/keys.
- **Key symbols/config:** GLib main context/thread loop, schemas `org.freedesktop.pulseaudio.module-groups` and `...module-group`, `MAX_MODULES=10`, group tracking list.
- **Dependencies:** GLib/GIO + PipeWire module lifecycle APIs.
- **Integration role:** Watches per-group settings, then creates/destroys PipeWire Pulse modules accordingly.
- **Risks/study notes:** Strong runtime dependency on installed schemas. Threaded GLib loop increases lifecycle complexity; clean stop is via `g_main_context_invoke()`.

### `module-jackdbus-detect.c`
- **Purpose:** Pulse wrapper for `libpipewire-module-jackdbus-detect`.
- **Key symbols/config:** Parses sink/source naming and channel maps, optional `connect`, builds nested `source.props` and `sink.props`.
- **Dependencies:** JSON builder, PipeWire module loader, audioinfo parsing helpers.
- **Integration role:** Creates compatibility layer so Pulse module args instantiate JACK-dbus auto-detect behavior.
- **Risks/study notes:** `sink_client_name` and `source_client_name` both map to `jack.client-name`; last one wins if both set.

### `module-ladspa-sink.c`
- **Purpose:** Exposes LADSPA effect sink by wrapping `libpipewire-module-filter-chain`.
- **Key symbols/config:** Mandatory `plugin`/`label`; constructs `filter.graph` with LADSPA node and optional control/input/output maps.
- **Dependencies:** SPA JSON builder, split helpers, audioinfo conversion.
- **Integration role:** Provides Pulse-style LADSPA sink config while delegating DSP execution to filter-chain.
- **Risks/study notes:** Control values are positional string entries (`"0"`, `"1"`, ...); validation of control count/ranges is deferred to plugin/runtime.

### `module-ladspa-source.c`
- **Purpose:** Source analogue of LADSPA sink wrapper (filter-chain backed).
- **Key symbols/config:** Same graph generation; supports `source_master`/`master` targeting with `.monitor` special case.
- **Dependencies:** Same as LADSPA sink.
- **Integration role:** Creates virtual source path with passive capture side and active playback/source side.
- **Risks/study notes:** Similar deferred validation; source/master target semantics depend on object names existing at runtime.

### `module-loopback.c`
- **Purpose:** Pulse wrapper for `libpipewire-module-loopback` (source→sink bridge).
- **Key symbols/config:** `source`, `sink`, `latency_msec`, `source_dont_move`, `sink_dont_move`, `remix` inversion to `stream.dont-remix`, optional prop injections.
- **Dependencies:** Loopback impl-module, audioinfo helpers, JSON builder.
- **Integration role:** Converts Pulse loopback args into global/capture/playback property sets.
- **Risks/study notes:** `latency_msec` uses `atoi` without strict validation; several Pulse modargs intentionally unimplemented.

### `module-native-protocol-tcp.c`
- **Purpose:** Enables Pulse native protocol over TCP listeners.
- **Key symbols/config:** Builds `pulse.tcp` JSON array with `tcp:listen:port`, optional unrestricted access when `auth-anonymous=true`.
- **Dependencies:** `servers_create_and_start()`, server lifecycle management, JSON builder.
- **Integration role:** Converts module args to listener config and spins server instances.
- **Risks/study notes:** `auth-anonymous` directly broadens client access; security-sensitive.

### `module-null-sink.c`
- **Purpose:** Creates a null audio sink node (`support.null-audio-sink`) for Pulse compatibility.
- **Key symbols/config:** Adapter proxy async lifecycle, sink naming/default description composition, audio format args.
- **Dependencies:** PipeWire core/proxy APIs + module arg helpers.
- **Integration role:** Instantiates a synthetic sink node with monitor options enabled by default.
- **Risks/study notes:** Behavior mirrors ALSA/null wrappers; async error handling depends on proxy callbacks.

### `module-pipe-sink.c`
- **Purpose:** Pulse wrapper to write sink audio into FIFO via `libpipewire-module-pipe-tunnel`.
- **Key symbols/config:** `tunnel.mode=sink`, optional `pipe.filename`, default format `S16`, `use_system_clock_for_timing` affects node group.
- **Dependencies:** Pipe-tunnel module, audioinfo parser, JSON builder.
- **Integration role:** Bridges Pulse `module-pipe-sink` args to pipe-tunnel properties.
- **Risks/study notes:** FIFO existence/permissions and timing mode are external runtime concerns; wrapper does little validation.

### `module-pipe-source.c`
- **Purpose:** Pulse wrapper to read audio from FIFO as source via pipe-tunnel.
- **Key symbols/config:** `tunnel.mode=source`, default `S16`, source defaults (`fifo_input`, mic icon), driver priorities.
- **Dependencies:** Same as pipe sink.
- **Integration role:** Declares source stream properties and loads pipe-tunnel.
- **Risks/study notes:** Priority defaults (`driver/session`) may affect graph scheduling unexpectedly in mixed setups.

### `module-raop-discover.c`
- **Purpose:** Pulse compatibility for RAOP device discovery (`libpipewire-module-raop-discover`).
- **Key symbols/config:** Optional `latency_msec` propagated as `raop.latency.ms`; `load_once=true`.
- **Dependencies:** JSON builder + impl-module loader.
- **Integration role:** Thin argument forwarder.
- **Risks/study notes:** Minimal validation; discovery behavior lives entirely in underlying module.

### `module-remap-sink.c`
- **Purpose:** Implements sink channel remapping using loopback module.
- **Key symbols/config:** Generates capture/playback node names, `master` target, `master_channel_map`, `remix` inversion, passive playback side.
- **Dependencies:** Loopback module + audioinfo helpers.
- **Integration role:** Converts Pulse remap semantics into two-node loopback topology.
- **Risks/study notes:** Channel-map mismatches are easy misconfig sources; no deep validation beyond parse.

### `module-remap-source.c`
- **Purpose:** Source channel remapping analogue of remap-sink.
- **Key symbols/config:** Playback is published source; capture targets master/source monitor; supports `master_channel_map` and `remix`.
- **Dependencies:** Same as remap sink.
- **Integration role:** Loopback-based remapped source wrapper.
- **Risks/study notes:** `#define NAME "remap-sink"` appears incorrect for this file (logging/topic naming inconsistency).

### `module-roc-sink-input.c`
- **Purpose:** Pulse compatibility for receiving ROC stream and routing it into a sink (`libpipewire-module-roc-source`).
- **Key symbols/config:** Local ROC receiver params (`local_*`, `sess_latency_msec`, `resampler_profile`, `fec_code`) + sink target.
- **Dependencies:** ROC source module wrapper, JSON/property helpers.
- **Integration role:** Maps Pulse sink-input module args to ROC source module schema.
- **Risks/study notes:** Mostly pass-through; missing mandatory networking values may fail in downstream module, not always here.

### `module-roc-sink.c`
- **Purpose:** Pulse wrapper for ROC sender sink (`libpipewire-module-roc-sink`).
- **Key symbols/config:** Requires `remote_ip`; optional remote ports and `fec_code`; sink naming/properties.
- **Dependencies:** ROC sink module, JSON builder.
- **Integration role:** Publishes local sink that transmits to remote ROC receiver.
- **Risks/study notes:** Hard failure if `remote_ip` absent. Network/QoS/FEC validation deferred.

### `module-roc-source.c`
- **Purpose:** Pulse wrapper for ROC source receiver (`libpipewire-module-roc-source`).
- **Key symbols/config:** Source naming/properties plus local ROC binding, latency, resampler, FEC.
- **Dependencies:** ROC source module, JSON/property helpers.
- **Integration role:** Exposes incoming ROC audio as local source.
- **Risks/study notes:** Optional local bind fields may lead to implicit defaults; wrapper does not enforce strict completeness.

### `module-rtp-recv.c`
- **Purpose:** Receive RTP streams discovered via SAP/SDP using `libpipewire-module-rtp-sap`.
- **Key symbols/config:** Global `sap.ip`; stream rule matching `rtp.session~.*` with `create-stream` action; sink/latency/extra props.
- **Dependencies:** RTP SAP module, JSON builder.
- **Integration role:** Auto-creates streams for discovered RTP sessions and routes to optional sink.
- **Risks/study notes:** Broad regex match can create many streams in noisy multicast domains.

### `module-rtp-send.c`
- **Purpose:** Send audio over RTP and announce via SAP (loads both `rtp-sink` and `rtp-sap`).
- **Key symbols/config:** Stream/global/SAP props, optional OPUS (`sess.media=opus`), network knobs (`destination_ip`, `source_ip`, `port`, `mtu`, `loop`, `ttl`).
- **Dependencies:** Two impl modules (`libpipewire-module-rtp-sink`, `...rtp-sap`), JSON builder.
- **Integration role:** Couples sender stream creation with corresponding SAP announcements keyed by `pulse.module.id`.
- **Risks/study notes:** Dual-module lifecycle complexity (either destroy triggers unload scheduling). No strict mandatory checks for destination fields here.

### `module-simple-protocol-tcp.c`
- **Purpose:** Pulse wrapper for simple PCM protocol over TCP (`libpipewire-module-protocol-simple`).
- **Key symbols/config:** Audio format parsing, playback/record toggles, source/sink node targets, server address JSON list (`tcp:...`).
- **Dependencies:** Protocol-simple module, audioinfo helpers.
- **Integration role:** Converts Pulse module args to protocol-simple properties and listener setup.
- **Risks/study notes:** Defaults to port `4711`; weak validation on mixed playback/record combinations.

### `module-stream-restore.c`
- **Purpose:** Implements Pulse stream-restore extension (read/write/delete/subscribe of per-stream routing/volume/mute state).
- **Key symbols/config:** Key translation (`key_from_name`/`key_to_name`) between Pulse names and metadata keys, extension subcommands, subscribe list and event emission.
- **Dependencies:** Client/message/reply framework, metadata manager, JSON parsing/builder, volume/channel-map helpers.
- **Integration role:** Persists/restores stream policy through PipeWire metadata (`client->routes` / `metadata_routes`).
- **Risks/study notes:** `DELETE` currently ACKs without explicit deletion logic in this file. Mapping only handles specific selector types.

### `module-switch-on-connect.c`
- **Purpose:** Pulse-compat module that switches default sink/source when new devices appear.
- **Key symbols/config:** Manager/core listeners, metadata default object, regex `blocklist` (default `hdmi`), flags `ignore_virtual`, `only_from_unavailable`.
- **Dependencies:** Manager object classification/selectors, metadata set APIs, POSIX regex.
- **Integration role:** Observes newly added nodes after initial sync and updates default metadata keys.
- **Risks/study notes:** `only_from_unavailable` is explicitly not implemented. Policy excludes most internal non-HDMI PCI/ISA devices by design.

### `module-tunnel-sink.c`
- **Purpose:** Creates local sink tunneling to remote Pulse server (`libpipewire-module-pulse-tunnel`).
- **Key symbols/config:** Mandatory `server`; optional remote `sink`; stream metadata (name/description/media class), reconnect and latency mapping.
- **Dependencies:** Pulse-tunnel module, i18n `_()`, audioinfo helpers.
- **Integration role:** Sets `tunnel.mode=sink`, remote address/target, and local stream identity.
- **Risks/study notes:** Server string becomes part of node name/description; sanitize expectations depend on downstream modules.

### `module-tunnel-source.c`
- **Purpose:** Creates local source tunneling from remote Pulse server.
- **Key symbols/config:** Parallel to tunnel-sink but `tunnel.mode=source`, remote `source`, local source naming/properties.
- **Dependencies:** Same as tunnel-sink.
- **Integration role:** Exposes remote source as local capture endpoint.
- **Risks/study notes:** Same reconnection/latency semantics; strict requirement for `server`.

### `module-virtual-sink.c`
- **Purpose:** Virtual sink wrapper built on loopback module.
- **Key symbols/config:** Global node identity (`sink_name` or defaults), optional master target, channel settings, playback node passive.
- **Dependencies:** Loopback module + audioinfo helpers.
- **Integration role:** Creates virtual sink front-end plus playback back-end to selected master.
- **Risks/study notes:** `use_volume_sharing`/`force_flat_volume` accepted in options but not handled here.

### `module-virtual-source.c`
- **Purpose:** Virtual source wrapper built on loopback module.
- **Key symbols/config:** Global source identity, optional master capture target (with `.monitor` handling), playback source props, passive capture side.
- **Dependencies:** Loopback module + audioinfo helpers.
- **Integration role:** Publishes virtual source, optionally fed from another source/sink monitor.
- **Risks/study notes:** `uplink_sink` is listed but not processed in this implementation.

### `module-x11-bell.c`
- **Purpose:** Pulse wrapper for X11 bell interception module (`libpipewire-module-x11-bell`).
- **Key symbols/config:** Maps `sink`, `sample`, `display`, `xauthority` into JSON keys (`sink.name`, `sample.name`, `x11.*`).
- **Dependencies:** JSON builder + impl-module loader.
- **Integration role:** Thin forwarding layer.
- **Risks/study notes:** No schema-level validation; runtime behavior depends on X11 environment availability.

### `module-zeroconf-discover.c`
- **Purpose:** Pulse compatibility wrapper for mDNS/DNS-SD discovery module.
- **Key symbols/config:** Optional `latency_msec` forwarded as `pulse.latency`; `load_once=true`.
- **Dependencies:** Zeroconf discover impl-module.
- **Integration role:** Minimal argument translation and lifecycle.
- **Risks/study notes:** Author string has `.con` typo in metadata; functional impact likely none.

### `module-zeroconf-publish.c`
- **Purpose:** Publishes local sinks/sources via Zeroconf/mDNS with rich TXT records.
- **Key symbols/config:** Service lists (`pending`/`published`), per-object service data attachment, server tracking, subtype logic (hardware/virtual/monitor), impl/server events for republish.
- **Dependencies:** PipeWire core/manager/server internals, zeroconf utility (`pw_zeroconf_*`), device/card info collectors.
- **Integration role:** Watches node lifecycle, builds TXT data (format/channels/map/device metadata), and announces/unannounces services dynamically.
- **Risks/study notes:** Complex lifecycle with multiple listener domains; republish behavior depends on active TCP servers. Uses object custom data with implicit ownership assumptions.

### `org.freedesktop.pulseaudio.gschema.xml`
- **Purpose:** GSettings schema defining Pulse module groups consumed by `module-gsettings`.
- **Key symbols/config:** Root schema `org.freedesktop.pulseaudio.module-groups` with fixed children; group schema `...module-group` with `enabled/locked`, `name`, and `name0..name9` + `args0..args9`.
- **Dependencies:** GLib GSettings tooling/runtime schema installation.
- **Integration role:** Declarative control plane for loading sets of Pulse compatibility modules.
- **Risks/study notes:** Hard cap of 10 modules per group aligns with `MAX_MODULES` in code; schema/code must stay synchronized.

