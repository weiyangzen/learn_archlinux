# Research: sources/multimedia/pipewire/src/modules/module-parametric-equalizer.c

Source group: `group-025622-328e05f61470`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/pipewire/src/modules/module-netjack2-manager.c`
- Purpose: NetJACK2 manager that listens for follower announcements (typically multicast), negotiates session params, and creates PipeWire source/sink filters per follower for network audio/MIDI exchange.
- Important symbols/config: `struct impl` (global module state), `struct follower` (per remote driver), `struct stream`/`struct port`; options like `net.ip/net.port/net.mtu/net.ttl/net.loop/net.dscp`, `netjack2.*`, `audio.ports`, `midi.ports`, `source.props`, `sink.props`.
- Dependencies: PipeWire filter API, SPA audio/latency POD APIs, `module-netjack2/packets.h`, `module-netjack2/peer.c`, `network-utils.h`, UDP sockets/multicast.
- Integration role: Acts as control-plane + data-plane bridge between NetJACK2 peers and PipeWire graph; dynamically instantiates/removes follower streams and drives packet I/O from data loop.
- Risks: Complex cross-loop lifecycle (`main_loop`/`data_loop`) can be fragile; packet handling is permissive (ignores some malformed/unknown cases); large dynamic per-port stack arrays and high follower counts can stress RT paths; includes a `.c` file directly (`peer.c`), increasing coupling.
- Study notes: Handshake flow centers on `NJ2_ID_FOLLOWER_AVAILABLE` -> setup -> `NJ2_ID_START_DRIVER`; stream direction naming is reversed vs driver perspective (commented in code).

## `sources/multimedia/pipewire/src/modules/module-parametric-equalizer.c`
- Purpose: Thin loader module that instantiates `libpipewire-module-filter-chain` with a `param_eq` node pointing to an EQ file path.
- Important symbols/config: `enhance_properties()` (inject defaults into `capture.props`/`playback.props`), `create_eq_filter()`, required `equalizer.filepath`, optional `equalizer.description`.
- Dependencies: PipeWire module loader, SPA JSON builder/serialization, filter-chain module.
- Integration role: Convenience wrapper translating user args into filter-chain module args; lifecycle-tracks loaded submodule (`impl->eq_module`).
- Risks: This file itself does not parse EQ lines; parsing is delegated to downstream filter logic, so error messaging can appear indirect/misleading. `eq_node_param` is currently unused.
- Study notes: Good entry point for understanding module chaining/loading patterns in PipeWire; real EQ parsing behavior must be inspected in filter-chain/builtin `param_eq`.

## `sources/multimedia/pipewire/src/modules/module-pipe-tunnel.c`
- Purpose: Tunnels audio between PipeWire stream(s) and a Unix FIFO (`capture/playback/sink/source` modes).
- Important symbols/config: `tunnel.mode`, `tunnel.may-pause`, `pipe.filename`, `stream.props`; ringbuffer + DLL-based drift correction (`spa_ringbuffer`, `spa_dll`), timer-driven processing (`on_timeout`).
- Dependencies: PipeWire stream API, SPA ringbuffer/DLL utilities, POSIX FIFO/file I/O.
- Integration role: Creates one stream and one FIFO endpoint, then bridges data in RT callbacks and I/O callbacks with pause/resume behavior.
- Risks: In `playback_stream_process()`, non-EAGAIN write errors log but still adjust offsets with negative `written`, which can corrupt loop behavior; FIFO backpressure/underrun behavior depends heavily on `may_pause`; ringbuffer resync may drop data.
- Study notes: Direction naming is subtle (`PW_DIRECTION_INPUT` used for capture/sink mode); understand `driving` vs non-driving stream behavior for rate correction.

## `sources/multimedia/pipewire/src/modules/module-portal.c`
- Purpose: Access-control helper for XDG portal: identifies portal DBus owner PID and grants portal-originating clients `PW_KEY_ACCESS=portal` + full permissions.
- Important symbols/config: `context_check_access()`, `update_portal_pid()`, `name_owner_changed_handler()`.
- Dependencies: Session DBus (`dbus` + SPA dbus helpers), PipeWire context/client permission APIs.
- Integration role: Hooks `pw_context` access checks and annotates only clients whose `PW_KEY_SEC_PID` matches current portal PID.
- Risks: Trust is PID-based; PID reuse windows exist (mitigated by NameOwnerChanged updates but not eliminated). DBus reconnection handling is explicitly incomplete.
- Study notes: Security boundary is delegated to portal after initial full-permission handoff.

## `sources/multimedia/pipewire/src/modules/module-profiler.c`
- Purpose: Exposes `Profiler` global interface and streams runtime graph profiling data to clients (e.g., `pw-top`, `pw-profiler`).
- Important symbols/config: `profile.interval.ms`; per-driver `struct node` ringbuffers; `context_do_profile()` collects activation/clock/follower timing pods; `do_flush_event()` batches and broadcasts.
- Dependencies: PipeWire node RT activation internals, SPA POD + ringbuffer, profiler extension protocol.
- Integration role: Starts profiling only when at least one profiler resource is bound (`impl->busy > 0`), minimizing overhead when unused.
- Risks: Sample drops on ringbuffer full/xrun; flush buffer realloc under load can add overhead; only driver lifecycle hooks are tracked, so interpretation requires graph context.
- Study notes: Good reference for RT-safe data capture + main-loop emission pattern.

## `sources/multimedia/pipewire/src/modules/module-protocol-native.c`
- Purpose: Core PipeWire native protocol transport over Unix sockets, implementing both server-side and client-side protocol plumbing.
- Important symbols/config: `struct server/client/client_data/protocol_data`; message loops `process_messages()` and `process_remote()`; socket config via `sockets` JSON array (`name/owner/group/mode/selinux.context/props`); footer marshal/demarshal support.
- Dependencies: protocol-native connection/marshal defs, PipeWire core/resource/proxy APIs, systemd socket activation helpers, SELinux (optional), peer credential APIs.
- Integration role: Registers protocol implementation + extension, optionally creates daemon sockets, accepts clients, enforces per-method permission bits, and supports internal/screencast/local-socket connection intents.
- Risks: Large security-critical surface; subtle lifecycle/flush/busy-state interactions; config parsing errors can silently reduce availability; footer extensibility depends on strict parser discipline.
- Study notes: Central file for understanding PipeWire IPC semantics and permission checks; lockfile + symlink protections are important hardening details.

## `sources/multimedia/pipewire/src/modules/module-protocol-pulse.c`
- Purpose: Minimal bootstrap module that creates/destroys the full PulseAudio-compatible server implementation.
- Important symbols/config: `pw_protocol_pulse_new(context, props, 0)`; module args are passed directly as pulse server properties.
- Dependencies: `module-protocol-pulse/pulse-server.h` and underlying pulse protocol subsystem.
- Integration role: Entrypoint used by `pipewire-pulse`; initializes log topics and wires module lifecycle hooks.
- Risks: Very thin wrapper; operational/security behavior lives elsewhere, so issues won’t be visible in this file.
- Study notes: Treat this file as glue; inspect pulse-server sources for real protocol logic.

## `sources/multimedia/pipewire/src/modules/module-protocol-simple.c`
- Purpose: Lightweight TCP audio protocol server creating per-client capture and/or playback PipeWire streams.
- Important symbols/config: `capture`/`playback` booleans, `server.address`, `capture.props`, `playback.props`, `local.ifname`, `local.ifaddress`; `MAX_CLIENTS=10`.
- Dependencies: PipeWire streams/context/work-queue, SPA audio parsing, network socket helpers.
- Integration role: Listens on configured TCP endpoints, accepts clients, opens a PipeWire core connection per client, and shuttles raw audio over socket.
- Risks: `create_streams()` result is ignored in `on_connect()`; transport has no jitter buffer (EAGAIN causes partial/drop behavior); UNIX server type enum exists but path currently errors; fixed low client cap.
- Study notes: Simple bridge by design; suitable as reference for custom socket-backed PW stream adapters.

## `sources/multimedia/pipewire/src/modules/module-pulse-tunnel.c`
- Purpose: Tunnels audio between local PipeWire stream and remote PulseAudio server (`source` or `sink` mode), with latency targeting and optional reconnect.
- Important symbols/config: `pulse.server.address`, `pulse.latency`, `reconnect.interval.ms`, `tunnel.mode`, `stream.props`; libpulse threaded mainloop callbacks; ringbuffer + DLL correction; volume/mute sync via Pulse subscription.
- Dependencies: libpulse (`pa_context`, `pa_stream`), PipeWire stream/core APIs, SPA ringbuffer/DLL/ratelimit.
- Integration role: Maintains dual-loop bridge (Pulse thread + PW loops), creating local stream when remote PA stream reaches READY.
- Risks: Cross-thread coordination is complex; underflow/overflow resync can cause audible discontinuities; reconnect is fixed-interval (no backoff) and disabled by default (`0` destroys module).
- Study notes: Good example of external-audio-stack integration with PipeWire and bidirectional volume control propagation.

## `sources/multimedia/pipewire/src/modules/module-raop-discover.c`
- Purpose: Zeroconf discovery for RAOP/AirPlay sinks; auto-loads `libpipewire-module-raop-sink` based on rule matches.
- Important symbols/config: `raop.discover-local`, `raop.latency.ms`, `stream.rules` (`create-stream` action), default catch-all rule; `pw_properties_from_zeroconf()` maps mDNS TXT fields to `raop.*`/audio properties.
- Dependencies: `pw_zeroconf`, PipeWire rule matcher (`pw_conf_match_rules`), dynamic submodule loading, Pulse format helpers for audio enum mapping context.
- Integration role: Acts as discovery/orchestration layer; tracks spawned sink submodules in `tunnel_list`.
- Risks: Tunnel key is service name only; duplicate names across devices can collide (skip/create/remove wrong instance). Rapid mDNS churn can cause frequent load/unload.
- Study notes: Rule-driven architecture is the extension point; default behavior is permissive (create for any discovered RAOP IP).

