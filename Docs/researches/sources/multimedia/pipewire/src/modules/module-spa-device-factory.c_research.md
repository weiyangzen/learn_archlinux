# Research: sources/multimedia/pipewire/src/modules/module-spa-device-factory.c

Source group: `group-025624-d709694cbee3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/pipewire/src/modules/module-rtp-source.c`
- **Purpose:** Implements `libpipewire-module-rtp-source`, a UDP RTP receiver source node (audio/midi/opus) with standby/wakeup behavior and two timing modes (constant-latency vs direct-timestamp).
- **Important symbols/config:** `struct impl`, `struct igmp_recovery`, `on_rtp_io()`, `make_socket()`, `stream_open_connection()`, `on_standby_timer_event()`. Key args: `source.ip`, `source.port`, `sess.latency.msec`, `sess.ts-direct`, `sess.ignore-ssrc`, `stream.may-pause`, `igmp.check.interval.sec`, `igmp.deadline.sec`.
- **Dependencies:** PipeWire core/loops/timers, `module-rtp/stream.h`, `network-utils.h`, SPA atomics/ratelimit/json/dll utilities, Linux socket multicast APIs.
- **Integration role:** Bridges network RTP packets into an `rtp_stream` in PipeWire; often paired with SAP-driven session setup.
- **Risks:** Complex multi-loop state machine (`STATE_*`, atomics, timers) is race-sensitive; IGMP recovery assumes socket/group state remains recoverable; ENODEV retry loop can hide persistent network setup faults.
- **Study notes:** Good reference for multicast rejoin strategy, address filtering for unicast, and operational property updates (`rtp.receiving`, runtime `source.ip` changes).

## FILE: `sources/multimedia/pipewire/src/modules/module-scheduler-v1.c`
- **Purpose:** Graph scheduler module (`libpipewire-module-scheduler-v1`) that recalculates runnable nodes, driver assignment, and target rate/quantum policy.
- **Important symbols/config:** `context_recalc_graph()`, `check_runnable()`, `collect_nodes()`, `find_best_rate()`, `reconfigure_driver()`, `ensure_state()`. Uses context settings (`clock_*`, forced rate/quantum, power-of-two quantum).
- **Dependencies:** Internal `pw_context`/`pw_impl_node`/`pw_impl_link` scheduling internals and SPA list/fraction helpers.
- **Integration role:** Central runtime scheduler path invoked on graph changes to keep node states and clock parameters coherent.
- **Risks:** High-complexity control flow (`goto again`, pending targets, reconfigure conditions) can cause subtle regressions; behavior depends heavily on node metadata flags (`lock_*`, `force_*`, groups/sync groups).
- **Study notes:** This file is the policy core for PipeWire timing behavior; trace logs are essential for understanding practical decisions.

## FILE: `sources/multimedia/pipewire/src/modules/module-sendspin-recv.c`
- **Purpose:** Implements sendspin receiver module that accepts websocket control/data and exposes incoming audio as PipeWire source streams.
- **Important symbols/config:** `struct client`, `create_stream()`, `do_parse_text()`, `do_handle_binary()`, time-sync handlers (`handle_server_time()`), ringbuffer + regression + DLL correction in `on_capture_stream_process()`. Config: `source.*`, `sendspin.*`, `stream.rules`, `sendspin.single-server`.
- **Dependencies:** `module-sendspin/sendspin.h`, websocket abstraction, regression helper, optional Avahi zeroconf, PipeWire streams/timers.
- **Integration role:** Terminates sendspin protocol client-side and converts timed binary payloads to local playback buffers.
- **Risks:** Several handlers are stubs (`server/state`, `server/command`, `group/update`); only partial codec handling is effectively wired for playback path; timing logic is sensitive to regression quality and timeout progression.
- **Study notes:** Useful example of adaptive drift correction (`spa_dll`) plus timestamp regression mapping.

## FILE: `sources/multimedia/pipewire/src/modules/module-sendspin-send.c`
- **Purpose:** Implements sendspin sender module: websocket server/client that negotiates with remote receivers and streams PipeWire input audio out as sendspin binary packets.
- **Important symbols/config:** `send_server_hello()`, `send_stream_start()`, `on_playback_stream_process()`, `handle_client_hello/state/time()`, `match_client()` and `stream.rules`. Config: `sendspin.group-*`, `sendspin.delay`, `source.*`, `sendspin.ip[]`.
- **Dependencies:** sendspin protocol headers/websocket layer, optional Avahi, PipeWire stream input callbacks.
- **Integration role:** Acts as sendspin server endpoint and per-client sink bridge.
- **Risks:** Command path mostly unimplemented (`handle_client_command`); format negotiation picks first suitable client format and may be narrow; disconnect/error handling is connection-centric and may leave higher-level policy to caller.
- **Study notes:** Pair with `module-sendspin-recv.c`; protocol framing is symmetric (`type` + JSON payload, binary opcode for PCM frames with 8-byte timestamp).

## FILE: `sources/multimedia/pipewire/src/modules/module-session-manager.c`
- **Purpose:** Thin module wiring session-manager extension factories/protocol into context.
- **Important symbols/config:** `pipewire__module_init()` calls `pw_protocol_native_ext_session_manager_init()` and several `*_factory_init()` functions.
- **Dependencies:** External implementation units (`client-endpoint`, `endpoint-link`, protocol-native extension).
- **Integration role:** Bootstrap-only; no runtime policy here.
- **Risks:** No per-step error checks after the first init call; downstream init failures may go unnoticed unless those functions self-handle.
- **Study notes:** Entry point map for session-manager extension components.

## FILE: `sources/multimedia/pipewire/src/modules/module-snapcast-discover.c`
- **Purpose:** Zeroconf discovery module that instantiates `module-protocol-simple` streams for Snapcast servers and configures remote stream creation via JSON-RPC.
- **Important symbols/config:** `on_zeroconf_added()`, `create_stream()`, `snapcast_connect()`, `handle_connect()`, `add_snapcast_stream()`. Config: `snapcast.discover-local`, `stream.rules`, `snapcast.stream-name`, audio format/rate/channels.
- **Dependencies:** `pw_zeroconf`, `module-protocol-simple`, socket/connect/getaddrinfo APIs, `network-utils.h`.
- **Integration role:** Discovery/orchestration layer between mdns service announcements and active Snapcast stream setup.
- **Risks:** `pw_properties_from_zeroconf()` is empty (potentially missing metadata mapping); JSON-RPC I/O handling is minimal and logs raw input; one-address selection in `add_snapcast_stream()` is first-only.
- **Study notes:** Good reference for “discover + load submodule + post-configure remote service” pattern.

## FILE: `sources/multimedia/pipewire/src/modules/module-spa-device-factory.c`
- **Purpose:** Registers a PipeWire factory (`spa-device-factory`) that can create SPA-backed devices dynamically.
- **Important symbols/config:** `create_object()` uses `SPA_KEY_FACTORY_NAME`; binds created device to client resource; tracks lifecycle via `device_data`.
- **Dependencies:** `pw_spa_device_load`, `pw_impl_factory`, `pw_resource` lifecycle callbacks.
- **Integration role:** Dynamic object creation bridge from factory requests to SPA device instances.
- **Risks:** Caller-supplied properties are critical; bad/missing factory names fail at runtime. Cleanup/error paths are dense but explicit.
- **Study notes:** Mirrors node-factory pattern with simpler export behavior.

## FILE: `sources/multimedia/pipewire/src/modules/module-spa-device.c`
- **Purpose:** Simple module to load one SPA device from CLI-style module args.
- **Important symbols/config:** `pipewire__module_init()` parses `<factory> [key=value ...]`, calls `pw_spa_device_load()`.
- **Dependencies:** SPA device loader and PipeWire module lifecycle.
- **Integration role:** Convenience/legacy single-device loader.
- **Risks:** Minimal validation beyond argument presence; all behavior delegated to selected SPA factory.
- **Study notes:** Smallest end-to-end example of module-managed `pw_impl_device`.

## FILE: `sources/multimedia/pipewire/src/modules/module-spa-node-factory.c`
- **Purpose:** Registers `spa-node-factory` for dynamic SPA node creation, client binding, optional lingering, and optional remote export.
- **Important symbols/config:** `create_object()`, `export_node()`, `resource_destroy()`, `node_destroy()`. Important props: `SPA_KEY_FACTORY_NAME`, `PW_KEY_OBJECT_LINGER`, `PW_KEY_OBJECT_EXPORT`, `PW_KEY_REMOTE_NAME`.
- **Dependencies:** `pw_spa_node_load`, core/proxy APIs for export, factory/resource lifecycle handling.
- **Integration role:** Core dynamic node provisioning endpoint for clients and cross-core export use cases.
- **Risks:** Export path adds extra failure modes (remote connect/export lifecycle); linger semantics can keep objects alive after client resource drop.
- **Study notes:** Compare with device-factory to understand additional complexity introduced by export and linger.

## FILE: `sources/multimedia/pipewire/src/modules/module-spa-node.c`
- **Purpose:** Single-instance SPA node loader module from `<factory> [props]`.
- **Important symbols/config:** argument split via `pw_split_strv`, node creation via `pw_spa_node_load(...PW_SPA_NODE_FLAG_ACTIVATE...)`.
- **Dependencies:** SPA node loader and standard module hook cleanup.
- **Integration role:** Lightweight way to instantiate one SPA node without using the factory.
- **Risks:** Strict argument format; creation errors directly bubble.
- **Study notes:** Useful for testing individual SPA node factories quickly.

## FILE: `sources/multimedia/pipewire/src/modules/module-vban-recv.c`
- **Purpose:** VBAN receiver module that listens on UDP, discovers per-stream VBAN headers, and spawns `vban_stream` sources per stream name.
- **Important symbols/config:** `on_vban_io()`, `make_stream()`, `do_setup_stream()`, `stream.rules` matching, `listen_start()/stop()`. Config: `source.*`, `cleanup.sec`, `sess.latency.msec`, `stream.props`.
- **Dependencies:** `module-vban/stream.h`, `module-vban/vban.h`, `network-utils.h`, PipeWire loop/timer/core.
- **Integration role:** Protocol ingress for VBAN audio/midi into PipeWire graph with dynamic stream creation.
- **Risks:** Stream identity keyed only by VBAN stream name (address not part of key); inactive stream cleanup is non-destructive (logs only); socket setup mutates bind address for unicast/multicast cases.
- **Study notes:** Clear rule-based dynamic stream construction example for packet protocols.

## FILE: `sources/multimedia/pipewire/src/modules/module-vban-send.c`
- **Purpose:** VBAN sender module creating a PipeWire sink/input stream and emitting VBAN UDP packets.
- **Important symbols/config:** `make_socket()` with TTL/loop/DSCP, `stream_send_packet()` (`sendmsg`), `pipewire__module_init()` property plumbing. Config: `source.ip`, `destination.ip/port`, `net.ttl`, `net.loop`, `net.dscp`, `sess.*`.
- **Dependencies:** `vban_stream`, socket QoS options, `network-utils.h`.
- **Integration role:** Protocol egress counterpart to `vban-recv`.
- **Risks:** DSCP and multicast socket options are IPv4-centric in this implementation path; packet send errors are debug-logged and not escalated.
- **Study notes:** Good reference for PipeWire-to-UDP sender pattern with stream-managed packetization.

## FILE: `sources/multimedia/pipewire/src/modules/module-x11-bell.c`
- **Purpose:** Intercepts X11 bell notifications and plays a configured libcanberra sample via Pulse backend.
- **Important symbols/config:** `x11_connect()`, `display_io()`, `play_sample()`, optional `x11.display` and `x11.xauthority`, `sample.name`.
- **Dependencies:** Xlib/XKB/Xfixes, libcanberra, PipeWire thread loop.
- **Integration role:** Desktop integration module (event-to-sound bridge), not an audio transport module.
- **Risks:** Global X error handler constructor/destructor affects process-wide handler state; uses separate thread loop due to blocking behavior and thread-safety constraints in canberra context creation.
- **Study notes:** Good case study for integrating non-thread-safe third-party library via dedicated loop + mutex.

## FILE: `sources/multimedia/pipewire/src/modules/module-zeroconf-discover.c`
- **Purpose:** Zeroconf discovery of Pulse sink/source services; auto-loads `module-pulse-tunnel` per service.
- **Important symbols/config:** `on_zeroconf_added()`, `pw_properties_from_zeroconf()`, `tunnel_new/find/free`, service types `_pulse-sink._tcp` and `_non-monitor._sub._pulse-source._tcp`. Config: `pulse.discover-local`, `pulse.latency`.
- **Dependencies:** `pw_zeroconf`, Pulse format/channel-map helpers, dynamic module loading.
- **Integration role:** Automatic remote sink/source tunnel provisioning.
- **Risks:** Duplicate mdns entries skipped by name+mode only; correctness depends on zeroconf metadata mapping and tunnel module behavior.
- **Study notes:** Reusable pattern for “discover service -> map TXT records -> load transport submodule.”

## FILE: `sources/multimedia/pipewire/src/modules/network-utils.h`
- **Purpose:** Shared inline network helpers for address parsing/formatting/comparison, multicast checks, and socket activation utilities.
- **Important symbols/config:** `pw_net_parse_address*`, `pw_net_are_addresses_equal()` (supports IPv4-mapped IPv6 comparisons), `pw_net_get_ip()`, `pw_net_is_multicast()`, `listen_fds()`, `is_socket_unix()`.
- **Dependencies:** libc networking APIs (`getaddrinfo`, `inet_ntop`, `getsockopt`, `if_indextoname`, etc.) and SPA parsing helpers.
- **Integration role:** Foundational utility layer used across RTP/VBAN/sendspin/snapcast modules.
- **Risks:** `pw_net_parse_address()` returns first `getaddrinfo` result without preference policy; callers must handle family-specific behavior carefully.
- **Study notes:** Key for understanding consistent address handling and mixed IPv4/IPv6 equality semantics across modules.

