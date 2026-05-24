# Research: sources/virtualization-containers/qemu/include/net/vhost-vdpa.h

Source group: `group-036443-53bc2f4d32bb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/include/net/announce.h`
- Purpose: Declares the self-announcement timer API (likely for periodic network announce packets, e.g., guest presence updates).
- Important symbols/config:
  - `AnnounceTimer` (`QEMUTimer *tm`, `AnnounceParameters params`, `QEMUClockType type`, `int round`)
  - `qemu_announce_timer_step()`, `qemu_announce_timer_del()`, `qemu_announce_timer_reset()`, `qemu_announce_self()`
  - Explicit lifecycle semantics (`free_named` behavior for named timers).
- Dependencies: `qapi/qapi-types-net.h` (`AnnounceParameters`), `qemu/timer.h` (`QEMUTimer`, clock/timer callbacks).
- Integration role: Timer orchestration utility used by net backends/devices that need delayed/repeated announce behavior under QEMU main loop/BQL.
- Risks:
  - Ownership/lifetime ambiguity (`free_named` path can cause double-free/leak if misused).
  - Threading constraint documented only in comments (“Under BQL/main thread”).
  - Round/step policy hidden in implementation; callers may assume wrong cadence.
- Study notes: Trace all callsites of `qemu_announce_timer_reset` and `qemu_announce_self` to map announce trigger paths and shutdown cleanup guarantees.

### `sources/virtualization-containers/qemu/include/net/can_emu.h`
- Purpose: Core CAN bus emulation contract for QEMU-internal CAN clients and bus routing.
- Important symbols/config:
  - Data types: `qemu_canid_t`, `qemu_can_frame` (supports CAN FD-sized `data[64]` + flags).
  - Flag/mask constants (`QEMU_CAN_EFF_FLAG`, `QEMU_CAN_RTR_FLAG`, `QEMU_CAN_ERR_FLAG`, SFF/EFF masks, FD flags).
  - Filtering: `qemu_can_filter`, `QEMU_CAN_INV_FILTER`, `can_bus_filter_match()`.
  - Bus/client abstractions: `CanBusState`, `CanBusClientState`, `CanBusClientInfo` callbacks.
  - APIs: insert/remove clients, send frames, set filters, DLC<->length conversion.
- Dependencies: `qemu/queue.h` (QTAILQ client list), `qom/object.h` (QOM type declarations).
- Integration role: Defines CAN message ABI and dispatch behavior shared by emulated controllers and host-bridge adapters.
- Risks:
  - Filter inversion and error-frame semantics are easy to misinterpret.
  - `ssize_t` send/receive return contracts must be consistent across clients.
  - CAN FD mode (`fd_mode`) compatibility must align across peers.
- Study notes: Validate how `can_dlc2len/can_len2dlc` are implemented for FD edge DLC values; inspect client filter storage/update behavior for concurrency assumptions.

### `sources/virtualization-containers/qemu/include/net/can_host.h`
- Purpose: QOM base class for host-connected CAN backends.
- Important symbols/config:
  - Type: `TYPE_CAN_HOST`, `CanHostState`, `CanHostClass`.
  - State members: `bus`, embedded `bus_client`.
  - Virtual methods: `connect()` / `disconnect()`.
- Dependencies: `net/can_emu.h`, `qom/object.h`.
- Integration role: Bridges host CAN transport implementations into the common emulated CAN bus model via class hooks.
- Risks:
  - Connect/disconnect lifecycle correctness is backend-defined; misordering can leave dangling bus client links.
  - Embedded `CanBusClientState` implies strict init/teardown sequencing.
- Study notes: Find subclasses of `TYPE_CAN_HOST` to compare host I/O setup, error handling, and reconnection semantics.

### `sources/virtualization-containers/qemu/include/net/checksum.h`
- Purpose: Network checksum and Toeplitz hash helper API (used for packet fixups/offload emulation/RSS-related hashing).
- Important symbols/config:
  - Checksum flags: `CSUM_IP`, `CSUM_TCP`, `CSUM_UDP`, `CSUM_ALL`.
  - Core routines: `net_checksum_add_cont()`, `net_checksum_finish()`, `net_checksum_tcpudp()`, `net_checksum_calculate()`, `net_checksum_add_iov()`.
  - Inline helpers: `net_checksum_add()`, `net_checksum_finish_nozero()`, `net_raw_checksum()`.
  - Toeplitz state/helpers: `net_toeplitz_key`, `net_toeplitz_key_init()`, `net_toeplitz_add()`.
- Dependencies: `qemu/bswap.h`; forward `struct iovec`.
- Integration role: Shared low-level primitive layer used across NIC/backends for checksum computation and hash-based steering.
- Risks:
  - Pointer cast in `net_toeplitz_key_init` (`(uint32_t *)key_bytes`) can be alignment-sensitive on strict architectures.
  - Endianness correctness depends on consistent use of `be32_to_cpu`.
  - `net_checksum_finish_nozero()` semantics are subtle (maps zero to `0xFFFF`).
- Study notes: Confirm architecture assumptions and whether unaligned loads are guarded elsewhere; inspect where Toeplitz helpers feed vhost/virtio hash features.

### `sources/virtualization-containers/qemu/include/net/eth.h`
- Purpose: Central Ethernet/IP packet structure definitions, protocol constants, parsing helpers, and frame utility APIs.
- Important symbols/config:
  - L2/L3/L4 structs: `eth_header`, `vlan_header`, `ip_header`, `ip6_header`, `tcp_header`, `udp_header`, pseudo-headers.
  - Protocol/constants: EtherTypes, IP protocol IDs, fragmentation bits, ECN masks, VLAN masks.
  - Access/parsing macros: `PKT_GET_*`, `IP_HDR_GET_LEN`, `IP4_IS_FRAGMENT`, `IP_HEADER_VERSION`, etc.
  - Inline helpers: multicast/broadcast checks, packet type classification, L2 header length (buffer/iov), VLAN TCI extraction.
  - APIs: VLAN strip/setup, protocol extraction, checksum/pseudo-header calc, IPv6 parse, short-frame padding, protocol summary extraction.
  - Metadata structs: `eth_ip6_hdr_info`, `eth_ip4_hdr_info`, `eth_l4_hdr_info`, `EthL4HdrProto`.
- Dependencies: `qemu/bswap.h`, `qemu/iov.h`.
- Integration role: Packet-inspection and manipulation foundation used by net frontends/backends, filters, offload emulation, and migration-safe packet handling.
- Risks:
  - Heavy macro/pointer arithmetic; malformed/truncated packets can trigger unsafe assumptions if callers skip bounds checks.
  - Duplicate-looking TCP/UDP struct variants (`tcp_header` vs `tcp_hdr`, `udp_header` vs `udp_hdr`) increase confusion risk.
  - Endianness/packing assumptions are pervasive.
  - VLAN double-tag logic must align with real frame layout to avoid wrong offsets.
- Study notes: Map which helpers are “safe on iov/truncated data” versus requiring prevalidated contiguous buffers; prioritize reviewing `eth_get_protocols` and `eth_parse_ipv6_hdr` callers.

### `sources/virtualization-containers/qemu/include/net/filter.h`
- Purpose: QOM netfilter framework for per-netdev packet interception and chaining.
- Important symbols/config:
  - Type: `TYPE_NETFILTER`, `NetFilterState`, `NetFilterClass`.
  - Callback contracts:
    - Optional: `setup`, `cleanup`, `status_changed`, `handle_event`
    - Mandatory: `receive_iov`
  - Data path API: `qemu_netfilter_receive()`, `qemu_netfilter_pass_to_next()`, `colo_notify_filters_event()`.
  - Return convention for `FilterReceiveIOV`: `0` continue, `size` means packet stolen/stop.
- Dependencies: `qapi/qapi-types-common.h`, `qemu/queue.h`, `qom/object.h`, `net/queue.h`.
- Integration role: Provides pluggable packet-processing stages (including COLO-related event notification) in `NetClientState` filter chains.
- Risks:
  - Return-value semantics are nonstandard and easy to misuse.
  - Filter ordering depends on `position`/`insert_before_flag`; misconfiguration changes behavior silently.
  - Event/status hooks can diverge from datapath state if not synchronized.
- Study notes: Inspect filter insertion and traversal code to confirm deterministic ordering and ownership of `sent_cb`.

### `sources/virtualization-containers/qemu/include/net/net.h`
- Purpose: Primary QEMU networking core interface: client types, NIC config/state, packet send/receive APIs, offload/vnet feature negotiation, NIC creation helpers.
- Important symbols/config:
  - Core structs: `NetClientInfo`, `NetClientState`, `NICConf`, `NICState`, `NICInfo`, `NetOffloads`, `SocketReadState`.
  - Function pointer interfaces for backend/frontends (`receive`, `receive_iov`, `can_receive`, offload/vnet methods, `announce`, `check_peer_type`, `get_vhost_net`).
  - Queueing/pipeline APIs: `qemu_send*`, `qemu_receive_packet`, flush/purge functions.
  - Device lifecycle/config APIs: `qemu_new_net_client`, `qemu_new_nic`, `qemu_del_*`, `qemu_find_nic_info`, `qemu_configure_nic_device`, `qemu_create_nic_device`, bus device creation.
  - Global knobs/default paths: `MAX_QUEUE_NUM`, `NET_BUFSIZE`, default scripts/helpers.
  - Utility macros: MAC formatting, VMState MAC serialization, `net_peer_needs_padding`.
- Dependencies: `qemu/queue.h`, QAPI net types, `net/queue.h`, qdev property system headers.
- Integration role: The central glue layer connecting emulated NICs, host backends, filters, queues, monitor commands, and configuration parsing.
- Risks:
  - Large polymorphic API surface with many optional callbacks; null-check discipline is critical.
  - `MAX_QUEUE_NUM` static array in `NICPeers` can be over-assumed by callers.
  - Lifecycle complexity (peer pointers, filters, incoming queues, destructor hooks) can cause leaks/use-after-free.
  - Mixed sync/async packet APIs require careful callback ownership.
- Study notes: Build a call graph around `qemu_sendv_packet[_async]` and `qemu_can_receive_packet`; track `NetClientState` ownership boundaries per backend type.

### `sources/virtualization-containers/qemu/include/net/queue.h`
- Purpose: Generic packet queue abstraction for deferred delivery and flow control.
- Important symbols/config:
  - Opaque types: `NetPacket`, `NetQueue`.
  - Callback contracts: `NetQueueDeliverFunc`, `NetPacketSent`.
  - Flags: `QEMU_NET_PACKET_FLAG_NONE`, `QEMU_NET_PACKET_FLAG_RAW`.
  - APIs: queue create/delete, append iov, send/send_iov/receive, purge, flush.
  - Documented deliver result semantics (`>0` success, `0` requeue, `<0` drop).
- Dependencies: Uses `NetClientState` and `struct iovec` (via including contexts).
- Integration role: Underpins buffered/asynchronous packet handling between net clients and filters.
- Risks:
  - Return code semantics can cause accidental packet loops or drops if callback contracts are violated.
  - Flush/purge behavior under concurrent state changes must be consistent to avoid stale packets.
- Study notes: Review queue implementation for fairness/backpressure behavior and how `sent_cb` is triggered across queued vs immediate paths.

### `sources/virtualization-containers/qemu/include/net/slirp.h`
- Purpose: Conditional declarations for monitor commands tied to user-mode networking (slirp).
- Important symbols/config:
  - Guard: `#ifdef CONFIG_SLIRP`.
  - HMP handlers: `hmp_hostfwd_add`, `hmp_hostfwd_remove`, `hmp_info_usernet`.
- Dependencies: Build-time `CONFIG_SLIRP`; monitor/QDict types from broader QEMU headers.
- Integration role: Exposes CLI/monitor control plane for slirp port forwarding and status reporting.
- Risks:
  - API availability is build-conditional; callers must be similarly guarded.
  - Header itself gives no runtime validation expectations for forwarding rules.
- Study notes: Correlate with slirp backend source to understand persistence and validation of hostfwd entries.

### `sources/virtualization-containers/qemu/include/net/tap.h`
- Purpose: Minimal TAP backend control API.
- Important symbols/config:
  - Functions: `tap_enable()`, `tap_disable()`, `tap_get_fd()`.
  - Includes virtio net standard header (`standard-headers/linux/virtio_net.h`), suggesting virtio/TAP interplay.
- Dependencies: `NetClientState` from net core; Linux virtio net definitions.
- Integration role: Allows generic net code or devices to toggle TAP datapath and obtain underlying fd.
- Risks:
  - FD lifecycle/ownership is not expressed in header; misuse can cause double-close or stale fd usage.
  - Enable/disable semantics likely backend-specific (may interact with link state and queue handling).
- Study notes: Check TAP implementation for threading context and whether enable/disable is idempotent.

### `sources/virtualization-containers/qemu/include/net/vhost-vdpa.h`
- Purpose: Defines QOM type name constant for vhost-vDPA component.
- Important symbols/config: `TYPE_VHOST_VDPA`.
- Dependencies: None in this header.
- Integration role: Type-string anchor for object registration/lookups related to vDPA-backed vhost networking.
- Risks: Extremely thin header; actual behavior/lifecycle entirely elsewhere.
- Study notes: Locate corresponding source/object class to understand capability negotiation and backend binding.

### `sources/virtualization-containers/qemu/include/net/vhost_net.h`
- Purpose: Public interface for vhost-net integration with virtio devices and QEMU net clients.
- Important symbols/config:
  - Types: opaque `struct vhost_net` / `VHostNetState`; `VhostNetOptions`.
  - Option fields: backend type, net backend, busyloop timeout, queue count, feature bits, max TX queue size, vhost-user flag, feature callbacks (`get_acked_features`, `save_acked_features`), opaque ptr.
  - Lifecycle/control APIs: `vhost_net_init/start/stop/cleanup`, queue reset/restart, vring enable.
  - Feature APIs: get/ack features (`_ex` and u64 wrappers), get acked features.
  - Config and event APIs: get/set config, virtqueue/config pending/mask, migration done notify, MTU set.
  - Accessor: `get_vhost_net(NetClientState *nc)`.
- Dependencies: `net/net.h`, `hw/virtio/virtio-features.h`, `hw/virtio/vhost-backend.h`.
- Integration role: Bridge between virtio frontend devices and kernel/userspace vhost backends for accelerated datapath.
- Risks:
  - Feature bitmap width handling (`_ex` arrays vs u64 wrappers) can cause truncation mistakes if callers use wrong variant.
  - Start/stop/reset/restart sequencing across multiple queues is error-prone.
  - Migration/config notification correctness is critical for guest/network consistency.
- Study notes: Audit callsites for consistent use of `VIRTIO_FEATURES_NU64S` APIs and for correct order around `vhost_net_set_vring_enable`, `start/stop`, and migration hooks.

