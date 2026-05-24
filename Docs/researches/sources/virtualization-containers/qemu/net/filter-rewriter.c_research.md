# Research: sources/virtualization-containers/qemu/net/filter-rewriter.c

Source group: `group-036522-5e3127d4a9d7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/net/af-xdp.c`
- **Purpose:** Implements the AF_XDP net backend (`-netdev af-xdp`) for high-performance packet I/O via XDP sockets.
- **Important symbols/config:** `AFXDPState`; ring handlers (`rx/tx/cq/fq`); `af_xdp_receive()/af_xdp_send()` data path; `inhibit`, `sock-fds`, `map-path`, `map-start-index`, `mode`, `force_copy`.
- **Dependencies:** `libxdp` (`xsk_*` APIs), `libbpf` (`bpf_obj_get`, `bpf_map_update_elem`), Linux AF_XDP/XDP headers, QEMU net client/event loop APIs.
- **Integration role:** Registered through `NetClientInfo net_af_xdp_info`; `net_init_af_xdp()` validates options, creates per-queue clients, UMEM, socket, optional XSK map entry, and enables polling.
- **Risks:** Tight buffer-pool accounting (`pool`, `outstanding_tx`) is correctness-critical; option coupling (`inhibit` vs `sock-fds/map-path`) is strict; only final `s` gets initial read poll after multiqueue init (worth verifying intent).
- **Study notes:** Compare with `tap`/`netmap` backend flow; trace `needs_wakeup` behavior and CQ/FQ refill logic under load.

## `sources/virtualization-containers/qemu/net/announce.c`
- **Purpose:** Sends self-announcement packets (RARP) from NICs, usually around migration/failover visibility.
- **Important symbols/config:** `AnnounceTimer`; `qemu_announce_timer_step/reset/del`; `announce_self_create()`; QMP entry `qmp_announce_self`.
- **Dependencies:** QEMU timer subsystem, NIC iteration (`qemu_foreach_nic`), QAPI clone/visit, tracing.
- **Integration role:** Maintains named timers (`named_timers`) so repeated calls can update/replace active announce jobs by ID.
- **Risks:** Manual Ethernet/RARP frame construction and pointer writes require careful layout assumptions; timer lifetime management depends on BQL/main-thread discipline.
- **Study notes:** Check how `AnnounceParameters` defaults are sourced (migration settings) and how interface filtering maps to `nic->ncs->name`.

## `sources/virtualization-containers/qemu/net/checksum.c`
- **Purpose:** Provides checksum helpers for IPv4/TCP/UDP packet fixups across raw buffers and iovecs.
- **Important symbols/config:** `net_checksum_add_cont`, `net_checksum_finish`, `net_checksum_tcpudp`, `net_checksum_calculate`, `net_checksum_add_iov`; flags `CSUM_IP/CSUM_TCP/CSUM_UDP`.
- **Dependencies:** `net/eth.h` header structs/macros and endian-safe accessors.
- **Integration role:** Used by packet mutators (e.g., COLO rewriter) and offload-related adjustments.
- **Risks:** Assumes IPv4 path for `net_checksum_calculate`; fragmented or truncated packets are skipped silently by design.
- **Study notes:** Cross-read with `eth_fix_ip4_checksum` and virtio offload handling to understand when this is invoked vs bypassed.

## `sources/virtualization-containers/qemu/net/clients.h`
- **Purpose:** Central prototypes for backend initializers (`net_init_*`).
- **Important symbols/config:** Declarations gated by build options (`CONFIG_AF_XDP`, `CONFIG_SLIRP`, `CONFIG_NETMAP`, etc.).
- **Dependencies:** `net/net.h`, QAPI `Error`.
- **Integration role:** Shared dispatch surface for netdev creation code.
- **Risks:** Feature-flag mismatch between declarations and build wiring can cause link/compile issues.
- **Study notes:** Track this header alongside `meson.build` and netdev parser tables.

## `sources/virtualization-containers/qemu/net/colo-compare.c`
- **Purpose:** Core COLO compare engine: compares primary/secondary outgoing traffic and triggers checkpoint on divergence.
- **Important symbols/config:** `CompareState`, `SendCo`, `Connection` queues, `compare_timeout`, `expired_scan_cycle`, global `max_queue_size`, COLO events (`CHECKPOINT`, `FAILOVER`), QOM type `colo-compare`.
- **Dependencies:** COLO helpers (`colo.h`, `util.h`), chardev frontends, iothread/AioContext, coroutine send path, notifier framework, migration COLO events.
- **Integration role:** User-creatable object connecting three/four chardev streams (`primary_in`, `secondary_in`, `outdev`, optional `notify_dev`); integrated into COLO event fan-out and timer-based stale-packet checks.
- **Risks:** Concurrency complexity (global locks + per-instance BH/timers/coroutines), queue growth and timeout sensitivity, TCP partial-payload compare logic is intricate and easy to regress.
- **Study notes:** Follow lifecycle: `complete()` -> iothread handler setup -> packet enqueue/compare -> event handling -> finalize waits; verify failure semantics when chardev writes fail.

## `sources/virtualization-containers/qemu/net/colo-compare.h`
- **Purpose:** Public API for COLO compare control/cleanup and notifier registration.
- **Important symbols/config:** `colo_notify_compares_event`, register/unregister notifier, `colo_compare_cleanup`.
- **Dependencies:** QEMU notifier/error types.
- **Integration role:** Consumed by migration/COLO coordination code.
- **Risks:** ABI is thin; behavior heavily depends on `colo-compare.c` runtime state.
- **Study notes:** Pair with `colo-stubs.c` to see feature-disabled behavior.

## `sources/virtualization-containers/qemu/net/colo-stubs.c`
- **Purpose:** Stub implementation when COLO compare is not built.
- **Important symbols/config:** Empty `colo_compare_cleanup()`.
- **Dependencies:** Includes `net/colo-compare.h`.
- **Integration role:** Satisfies link requirements under disabled replication/colo build configs.
- **Risks:** Missing non-cleanup stubs implies other calls are expected to be compiled out by feature gating.
- **Study notes:** Confirm with `meson.build` conditions.

## `sources/virtualization-containers/qemu/net/colo.c`
- **Purpose:** Shared COLO packet/connection utility library (hashing, parsing, tracking, lifecycle).
- **Important symbols/config:** `connection_key_hash/equal`, `parse_packet_early`, `fill_connection_key`, `connection_get`, `packet_new/_nocopy`, `HASHTABLE_MAX_SIZE` reset behavior.
- **Dependencies:** Ethernet helpers, timers (`creation_ms`), GLib hash/queue.
- **Integration role:** Used by compare/rewriter/proxy flows to normalize packet metadata and connection state tracking.
- **Risks:** `parse_packet_early()` currently rejects VLAN/non-IPv4; hashtable reset on size cap drops all tracking state abruptly.
- **Study notes:** Understand `reverse` keying path; it is central for RX/TX direction symmetry.

## `sources/virtualization-containers/qemu/net/colo.h`
- **Purpose:** Data model and API declarations for COLO packet/connection utilities.
- **Important symbols/config:** `Packet`, `ConnectionKey` (`QEMU_PACKED`), `Connection` TCP-related fields, protocol fallback defines.
- **Dependencies:** `qemu/jhash.h`, timer and Ethernet headers, virtio net header definitions.
- **Integration role:** Shared contract across COLO modules.
- **Risks:** Packed key and direct transport-header casts are performance-oriented but alignment-sensitive.
- **Study notes:** Map each struct field to where it is set/consumed in `colo.c`, compare, rewriter.

## `sources/virtualization-containers/qemu/net/dgram.c`
- **Purpose:** Datagram backend for unicast/multicast inet/unix/fd sockets.
- **Important symbols/config:** `NetDgramState`; async send/recv callbacks; multicast setup `net_dgram_mcast_create`; init entry `net_init_dgram`.
- **Dependencies:** socket helpers, monitor fd passing, QEMU event loop/queue APIs.
- **Integration role:** Provides `-netdev dgram` endpoint, including mcast membership and optional connectionless destination.
- **Risks:** Error-prone address-type branching; multicast `local.fd` path appears complex and worth close validation; backpressure handled by write polling.
- **Study notes:** Verify model string in multicast path (`"dram"` literal) and inspect if intentional or typo.

## `sources/virtualization-containers/qemu/net/dump.c`
- **Purpose:** Packet capture filter writing PCAP files (`filter-dump`).
- **Important symbols/config:** `DumpState`, PCAP global/packet headers, `dump_receive_iov`, QOM props `file`, `maxlen`.
- **Dependencies:** Net filter chain, iovec utilities, virtual clock/time conversion.
- **Integration role:** Passive observer filter; never blocks packet flow, logs truncated packet data up to `maxlen`.
- **Risks:** On write failure it silently disables further capture (`fd=-1`), so observability can degrade without hard failure.
- **Study notes:** Time stamps combine virtual clock microseconds with startup wall clock epoch.

## `sources/virtualization-containers/qemu/net/eth.c`
- **Purpose:** Ethernet/L3/L4 parsing and helpers (VLAN ops, protocol detection, checksum helpers, IPv6 extension parsing, short-frame padding).
- **Important symbols/config:** `eth_get_protocols`, `eth_parse_ipv6_hdr`, `eth_strip_vlan(_ex)`, `eth_get_gso_type`, pseudo-header checksum calculators.
- **Dependencies:** `net/checksum.h`, tap/vnet header constants, iov utilities, QEMU logging.
- **Integration role:** Utility layer used across net backends/filters/offload logic.
- **Risks:** Parsing depends on careful bounds checks and mixed encapsulation assumptions; unsupported protocol paths degrade to defaults.
- **Study notes:** Study `eth_get_protocols()` flow for generic packet classification in filters/offload decision code.

## `sources/virtualization-containers/qemu/net/filter-buffer.c`
- **Purpose:** `filter-buffer` delays packet release via periodic timer and internal queue.
- **Important symbols/config:** `FilterBufferState`, `interval` property, `incoming_queue`, release timer callback.
- **Dependencies:** Net filter and queue APIs, virtual clock timers.
- **Integration role:** Sits in filter chain; buffers packets then forwards using `qemu_netfilter_pass_to_next`.
- **Risks:** Documented behavior can over-accept packets while downstream cannot receive; flush may purge unsent packets.
- **Study notes:** Toggle behavior via `status` property and observe timer re-arming semantics.

## `sources/virtualization-containers/qemu/net/filter-mirror.c`
- **Purpose:** Implements `filter-mirror` (copy out) and `filter-redirector` (send out + inject from indev) via chardev streams.
- **Important symbols/config:** `MirrorState`, `filter_send()` coroutine wrapper, optional `vnet_hdr_support`, redirector socket framing via `SocketReadState`.
- **Dependencies:** Net filter chain, chardev frontend, coroutine/aio wait, iov helpers.
- **Integration role:** Traffic export/injection bridge for COLO/proxy-style topologies and observability pipelines.
- **Risks:** Synchronous wait loop in `filter_send` can impact latency; chardev disconnect paths must keep handlers consistent to avoid stalls.
- **Study notes:** Compare return semantics of mirror (always non-blocking for path) vs redirector (may return send result).

## `sources/virtualization-containers/qemu/net/filter-replay.c`
- **Purpose:** Replay-aware net filter integrating deterministic record/replay subsystem.
- **Important symbols/config:** `NetFilterReplayState`, `ReplayNetState`, behavior switch on global `replay_mode`.
- **Dependencies:** replay module APIs, net filter framework.
- **Integration role:** Records outbound packets in record mode and drops live packets in playback mode (log-driven injection).
- **Risks:** Misconfigured replay mode can silently suppress real traffic.
- **Study notes:** Follow `replay_register_net`/`replay_unregister_net` lifecycle with VM replay setup.

## `sources/virtualization-containers/qemu/net/filter-rewriter.c`
- **Purpose:** COLO TCP sequence/ack rewriter to keep secondary-side connections consistent across replication/failover.
- **Important symbols/config:** `RewriterState`, per-connection `offset`/TCP state machine transitions, `failover_mode`, COLO event handler.
- **Dependencies:** COLO packet parsing/keying (`colo.c`), checksum recalculation, net queue/filter framework, migration COLO events.
- **Integration role:** Active inline filter that rewrites TX/RX TCP headers then forwards via internal queue.
- **Risks:** Simplified TCP FSM and offset logic can mis-handle unusual flows; non-TCP packets bypass rewrite; checksum fixes are mandatory for correctness.
- **Study notes:** Validate state transitions around SYN/FIN edge cases and event-triggered offset reset (`CHECKPOINT`/`FAILOVER`).

## `sources/virtualization-containers/qemu/net/filter.c`
- **Purpose:** Base netfilter framework: dispatch, chaining order, object properties, lifecycle, default event handling.
- **Important symbols/config:** `qemu_netfilter_receive`, `qemu_netfilter_pass_to_next`, insertion controls (`position`, `insert`), `status` on/off, `queue` direction.
- **Dependencies:** QOM user-creatable infra, net client/filter lists, COLO event enum.
- **Integration role:** Common substrate all concrete filters plug into.
- **Risks:** No multiqueue support; return-value conventions (held packet vs pass-through) are subtle and easy for filter implementations to misuse.
- **Study notes:** Trace one packet through multiple filters in TX and RX to internalize direction-dependent traversal.

## `sources/virtualization-containers/qemu/net/hub.c`
- **Purpose:** Software hub backend that broadcasts packets across hub ports.
- **Important symbols/config:** `NetHub`, `NetHubPort`, global `hubs` list, `net_hub_add_port`, `net_hub_check_clients`, `net_hub_flush`.
- **Dependencies:** QEMU net client APIs, monitor output, qtest checks.
- **Integration role:** Provides isolated emulated L2 segments and hubport netdev type.
- **Risks:** Broadcast fan-out can amplify traffic; miswired hubs are only warned at runtime.
- **Study notes:** Check hub membership/reporting behavior in HMP (`info network`).

## `sources/virtualization-containers/qemu/net/hub.h`
- **Purpose:** Public declarations for hub operations.
- **Important symbols/config:** add port, info print, sanity check, flush APIs.
- **Dependencies:** `NetClientState`, `Monitor`.
- **Integration role:** Used by net config and HMP command code.
- **Risks:** Thin API; correctness depends on `hub.c` list consistency.
- **Study notes:** Pair with `net-hmp-cmds.c` and `net_init_hubport`.

## `sources/virtualization-containers/qemu/net/l2tpv3.c`
- **Purpose:** L2TPv3 backend over raw IP or UDP, with cookie/session/counter support and batched receive (`recvmmsg`).
- **Important symbols/config:** `NetL2TPV3State`; header formatting/verification; ring queue (`queue_head/tail/depth`); options (`ipv6`, `udp`, `cookie64`, `counter`, `offset`).
- **Dependencies:** Linux IP headers, socket APIs, QEMU queue/poll/iov/memalign helpers.
- **Integration role:** Registers `NET_CLIENT_DRIVER_L2TPV3`; encapsulates guest Ethernet frames into L2TPv3 transport.
- **Risks:** Complex header offset math across mode combinations; raw-socket mode requires privileges; mismatch suppression only logs once (`header_mismatch`).
- **Study notes:** Validate option interactions (cookie pair requirement, UDP port requirements, offset bounds) and queue backpressure behavior.

## `sources/virtualization-containers/qemu/net/meson.build`
- **Purpose:** Build manifest for net subsystem source selection.
- **Important symbols/config:** Conditional inclusion for COLO/replication, replay (`CONFIG_TCG`), L2TPv3, AF_XDP (`libxdp`+`libbpf`), host-OS tap variants, vhost/vdpa/vmnet.
- **Dependencies:** Meson options (`replication`, `colo_proxy`, etc.) and dependency probes.
- **Integration role:** Determines which net backends/filters are compiled and which stubs are used.
- **Risks:** Feature matrix complexity can hide dead code paths until specific build combos.
- **Study notes:** Keep in sync with `clients.h` and runtime option exposure.

## `sources/virtualization-containers/qemu/net/net-hmp-cmds.c`
- **Purpose:** HMP command handlers/completions for networking operations.
- **Important symbols/config:** `hmp_info_network`, `hmp_set_link`, `hmp_announce_self`, `hmp_netdev_add/del`, completion helpers.
- **Dependencies:** Monitor/HMP APIs, QMP net commands, hub/query helpers, config/opts parsers.
- **Integration role:** Human-facing CLI layer mapping monitor commands to QMP/backend actions.
- **Risks:** Error propagation relies on monitor handlers; command behavior depends on shared netdev/global state.
- **Study notes:** Compare HMP wrappers with QMP counterparts to understand user-facing diagnostics and parameter normalization.

