# Research: sources/virtualization-containers/qemu/net/stream_data.h

Source group: `group-036523-167205c1dc28`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/net/net.c`
- **Purpose:** Core networking orchestrator for QEMU net clients/NICs: object lifecycle, packet path, CLI/QMP parsing, NIC model resolution, and global net subsystem init/cleanup.
- **Important symbols/config:** `net_clients` (global QTAILQ), `nd_table[MAX_NICS]`/`nb_nics`, `net_client_init_fun[]` dispatch table, `qemu_send_packet*` + `qemu_deliver_packet_iov()`, MAC allocator (`mac_table`, `qemu_macaddr_default_if_unset()`), `netdev_is_modern()` / `netdev_parse_modern()`.
- **Dependencies:** QAPI visitors (`visit_type_Netdev`), device/qdev APIs, hub/filter modules, runstate + main loop, net queue helpers, virtio-net header definitions.
- **Integration role:** Central glue between frontend NIC devices and backend implementations (`tap`, `socket`, `slirp`, `passt`, etc.); owns backend registration and runtime behavior for `-net`, `-netdev`, `-nic`, and QMP netdev commands.
- **Risks:** Complex deletion semantics (peer NIC transfer, multiqueue), many global mutable states, legacy IPv4-only host parsing (`gethostbyname`), subtle reentrancy/queue-flush behavior during VM state transitions.
- **Study notes:** Trace `net_client_init1()` and `qemu_send_packet_async_with_flags()` first; then follow `qemu_del_net_client()`/`qemu_del_nic()` for ownership rules.

### `sources/virtualization-containers/qemu/net/netmap.c`
- **Purpose:** Netmap backend implementation mapping QEMU packet I/O to netmap TX/RX rings.
- **Important symbols/config:** `NetmapState`, `netmap_receive_iov()`, `netmap_send()`, polling toggles (`netmap_read_poll`/`write_poll`), vnet-hdr controls (`NETMAP_BDG_VNET_HDR` via `NIOCREGIF`).
- **Dependencies:** netmap userspace API (`nm_open`, rings), QEMU fd handlers, queueing path (`qemu_sendv_packet_async`), virtio-net header types.
- **Integration role:** Registered as `NET_CLIENT_DRIVER_NETMAP` backend with offload/vnet-hdr capability hooks.
- **Risks:** Ring-space management is delicate (multi-slot fragments, `NS_MOREFRAG`), truncated packet handling can defer progress, restore failure in `netmap_has_vnet_hdr_len()` aborts process.
- **Study notes:** Validate ring head/cur/tail transitions; understand backpressure contract (`ret==0` disables read poll until completion callback).

### `sources/virtualization-containers/qemu/net/passt.c`
- **Purpose:** `passt` backend that launches/manages external `passt` daemon, supporting stream mode and optional vhost-user acceleration.
- **Important symbols/config:** `NetPasstState`, `net_passt_decode_args()` (QAPI options -> CLI args), `net_passt_start_daemon()`, `net_passt_stream_start()`, vhost-user path (`net_passt_vhost_user_init`, `passt_vhost_user_event`).
- **Dependencies:** GLib subprocess and file APIs, QIO stream helpers (`stream_data`), chardev frontend, vhost-user/vhost-net modules.
- **Integration role:** Backend `NET_CLIENT_DRIVER_PASST`; bridges QEMU net backend to external userspace network stack process.
- **Risks:** PID-file based lifecycle can misbehave if stale/unexpected contents; restart-on-stream-failure can flap; feature/peer constraints in vhost-user mode must match virtio-net frontends.
- **Study notes:** Compare stream vs vhost-user startup paths and cleanup symmetry; inspect `acked_features` persistence logic across reconnects.

### `sources/virtualization-containers/qemu/net/queue.c`
- **Purpose:** Generic per-client packet queue/backpressure layer used by net backends/frontends.
- **Important symbols/config:** `NetQueue`, `NetPacket`, `qemu_net_queue_send*()`, `qemu_net_queue_flush()`, `qemu_net_queue_purge()`, `nq_maxlen=10000`.
- **Dependencies:** `NetQueueDeliverFunc` callback contract and `qemu_can_send_packet()` from `net.c`.
- **Integration role:** Prevents reentrancy and handles temporary receiver unavailability (`deliver == 0`) while preserving callback semantics.
- **Risks:** If backend violates flush/purge contract, queues can stall or leak packets; dropping policy differs when `sent_cb` is absent.
- **Study notes:** Internal `delivering` guard is key to avoid recursive delivery loops.

### `sources/virtualization-containers/qemu/net/slirp.c`
- **Purpose:** User-mode networking backend using libslirp, including host/guest forwarding, DNS/DHCP/network config, optional SMB helper integration, and migration state.
- **Important symbols/config:** `SlirpState`, `SlirpCb slirp_cb`, `net_slirp_init()`, forwarding parsers (`slirp_hostfwd`, `slirp_guestfwd`), migration handlers (`savevm_slirp_state`), global `slirp_stacks` and `slirp_configs`.
- **Dependencies:** libslirp APIs, QEMU main-loop poll notifier, monitor/HMP, chardev for guestfwd, migration framework.
- **Integration role:** `NET_CLIENT_DRIVER_USER` backend; default NAT-style network stack for guests without host tap/bridge.
- **Risks:** Large parsing surface for fwd rules; global transient config list requires careful lifecycle; SMB path executes host commands and temp-dir cleanup logic.
- **Study notes:** Understand libslirp version conditionals (`SLIRP_CHECK_VERSION`) and why migration version is pinned (`g_assert(slirp_state_version()==4)`).

### `sources/virtualization-containers/qemu/net/socket.c`
- **Purpose:** Legacy socket backend supporting TCP stream framing, UDP/multicast datagrams, listen/connect, and pre-opened fd handoff.
- **Important symbols/config:** `NetSocketState`, `net_socket_receive*`, `net_socket_send*`, `SocketReadState` framing (`net_fill_rstate`), init variants (`listen`, `connect`, `mcast`, `udp`, `fd`).
- **Dependencies:** socket utilities, monitor fd lookup, main-loop fd handlers, queue callbacks for async flow control.
- **Integration role:** `NET_CLIENT_DRIVER_SOCKET` backend for point-to-point/mcast links and external process connectivity.
- **Risks:** Stream framing mismatch or partial-send handling issues can deadlock; fd mode assumes caller provided compatible socket type/state.
- **Study notes:** Compare stream path (length-prefixed packets) vs datagram path (raw packet per recv).

### `sources/virtualization-containers/qemu/net/stream.c`
- **Purpose:** Modern generic stream backend using QIO sockets + `SocketAddress` QAPI, supporting client reconnect and server listen modes.
- **Important symbols/config:** `NetStreamState`, `reconnect_ms`, `net_stream_client_init()`, `net_stream_server_init()`, reconnect timer (`net_stream_arm_reconnect`), QAPI events for connect/disconnect.
- **Dependencies:** `stream_data` helper layer, QIO net listener/channel, socket address visitor/event QAPI.
- **Integration role:** `NET_CLIENT_DRIVER_STREAM` backend; newer replacement-style path for structured socket addressing.
- **Risks:** Reconnect only in client mode; cleanup must cancel timers/watchers to avoid dangling callbacks.
- **Study notes:** Distinguish transport orchestration in this file from data-path framing in `stream_data.c`.

### `sources/virtualization-containers/qemu/net/stream_data.c`
- **Purpose:** Shared stream packetization and async I/O helpers used by stream-like backends (including passt stream mode).
- **Important symbols/config:** `net_stream_data_receive()`, `net_stream_data_send()`, `net_stream_data_client_connected()`, `net_stream_data_rs_finalize()`, watch tags (`ioc_read_tag`, `ioc_write_tag`).
- **Dependencies:** QIO channel API, iov helpers, net queue callbacks, `net_fill_rstate()` framing parser.
- **Integration role:** Reusable data-plane layer for length-prefixed packet transport over byte streams.
- **Risks:** Watcher lifecycle must stay consistent through disconnect/reconnect to avoid duplicate reads/writes.
- **Study notes:** Focus on partial write bookkeeping via `send_index` and callback-driven backpressure.

### `sources/virtualization-containers/qemu/net/stream_data.h`
- **Purpose:** Defines `NetStreamData` struct and shared stream helper prototypes.
- **Important symbols/config:** Embedded `NetClientState`, `QIOChannel*` endpoints, watcher tags, `SocketReadState`, send/listen function pointers.
- **Dependencies:** QIO, net core types.
- **Integration role:** Common contract between stream-capable backends and shared helper implementation.
- **Risks:** Struct field ownership/lifetime conventions are implicit; misuse can break reconnect/listener semantics.
- **Study notes:** Treat as internal ABI for `stream.c` and `passt.c`.

### `sources/virtualization-containers/qemu/net/tap-bsd.c`
- **Purpose:** BSD-specific TAP open/probe helpers implementing `tap_int.h` API.
- **Important symbols/config:** `tap_open()` variants (FreeBSD vs others), `TAPGIFNAME` / clone naming, vnet-hdr unsupported behavior.
- **Dependencies:** OS-specific TAP ioctls and device nodes.
- **Integration role:** Platform backend under generic `tap.c`.
- **Risks:** Most advanced features are stubs (`*_offload`, queue enable/disable, steering eBPF), so behavior diverges from Linux expectations.
- **Study notes:** FreeBSD path supports clone/open naming; multi-queue explicitly unsupported.

### `sources/virtualization-containers/qemu/net/tap-linux.c`
- **Purpose:** Linux TAP/TUN implementation with feature probing and offload control.
- **Important symbols/config:** `tap_open()` using `/dev/net/tun` or `/dev/tapN`, ioctl set (`TUNSETIFF`, `TUNGETFEATURES`, `TUNSETVNETHDRSZ`, `TUNSETOFFLOAD`, `TUNSETQUEUE`, `TUNSETSTEERINGEBPF`), offload mapping from `NetOffloads`.
- **Dependencies:** Linux tun/tap kernel ABI (`tap-linux.h`), qemu socket/blocking helpers.
- **Integration role:** Primary production TAP platform layer for `tap.c`.
- **Risks:** Kernel capability variance; offload fallback logic progressively drops USO/UFO but may still fail silently after final fallback.
- **Study notes:** Read alongside `tap.c` to see how detected capabilities gate virtio offload/vnet-hdr behavior.

### `sources/virtualization-containers/qemu/net/tap-linux.h`
- **Purpose:** Local definitions for Linux TUN/TAP ioctl numbers, flags, and offload feature bits.
- **Important symbols/config:** `TUNSETIFF`, `TUNSETOFFLOAD`, `IFF_VNET_HDR`, `IFF_MULTI_QUEUE`, `TUN_F_*` including tunnel GSO checksum bits.
- **Dependencies:** Linux ioctl header macros.
- **Integration role:** ABI constants consumed by `tap-linux.c`.
- **Risks:** Header/kernel mismatch risk if constants drift; guarded by `#ifdef __linux__`.
- **Study notes:** Useful map for translating `NetOffloads` fields into kernel offload flags.

### `sources/virtualization-containers/qemu/net/tap-solaris.c`
- **Purpose:** Solaris TAP implementation via STREAMS plumbing and interface mux setup.
- **Important symbols/config:** `tap_alloc()` (opens `/dev/tap`, links IP/ARP modules), custom `tap_read_packet()` using `getmsg()`, many feature stubs.
- **Dependencies:** Solaris-specific STREAMS ioctls/modules (`I_STR`, `I_LINK`, `SIOCSLIFNAME`, etc.).
- **Integration role:** Solaris platform provider for generic tap backend API.
- **Risks:** Error handling is explicitly weak in comments; many errors only reported, not fatalized, which can leave partial setup.
- **Study notes:** High-maintenance OS-specific path; compare with Linux/BSD for missing feature parity.

### `sources/virtualization-containers/qemu/net/tap-stub.c`
- **Purpose:** Build-time fallback when TAP support is not available.
- **Important symbols/config:** `tap_open()` always errors `"tap is not supported in this build"`, other APIs return inert defaults/stubs.
- **Dependencies:** none beyond error/report types.
- **Integration role:** Keeps link-time API complete across unsupported platforms/configurations.
- **Risks:** Callers must properly detect and surface unsupported backend; otherwise failures appear late.
- **Study notes:** Baseline for understanding minimal required `tap_int.h` surface.

### `sources/virtualization-containers/qemu/net/tap-win32.c`
- **Purpose:** Windows TAP backend using TAP-Win32 driver, registry discovery, and overlapped I/O with internal buffer queues.
- **Important symbols/config:** TAP IOCTL constants, registry keys, `tap_win32_overlapped_t`, reader thread (`tap_win32_thread_entry`), queue semaphore logic, `net_tap_win32_info`.
- **Dependencies:** Win32 API (`CreateFile`, `DeviceIoControl`, registry APIs, events/semaphores/threads), QEMU wait object integration.
- **Integration role:** Windows implementation of `net_init_tap()` backend (separate from POSIX `tap.c` path).
- **Risks:** Cleanup notes indicate incomplete resource teardown (`FIXME` thread/handle closure); async write path documented as problematic.
- **Study notes:** Data path differs significantly from POSIX fd handlers; read thread + semaphore wakeups drive packet ingress.

### `sources/virtualization-containers/qemu/net/tap.c`
- **Purpose:** Main cross-platform TAP/bridge backend orchestration: TAP client object, fd polling, scripts, bridge-helper, multiqueue/vhost-net setup.
- **Important symbols/config:** `TAPState`, `net_tap_info`, `net_init_tap()`, `net_init_tap_one()`, `net_bridge_run_helper()`, `tap_enable/disable()`, kernel vhost feature bit table.
- **Dependencies:** `tap_int.h` platform hooks, vhost-net, monitor fd passing, scripts/exec, net queue and packet send path.
- **Integration role:** High-level `NET_CLIENT_DRIVER_TAP`/`BRIDGE` backend entrypoint that maps QAPI options to concrete TAP/vhost instances.
- **Risks:** Option matrix is large and error-prone (`fd/fds/helper/script/vhost` combinations); script execution/bridge helper process control is security-sensitive.
- **Study notes:** Follow `net_init_tap()` branch-by-branch; then inspect `tap_send()` throttling (`packets >= 50`) and backpressure interactions.

### `sources/virtualization-containers/qemu/net/tap_int.h`
- **Purpose:** Internal abstraction interface for platform-specific TAP operations.
- **Important symbols/config:** `tap_open`, probes (`tap_probe_*`), offload/vnet setters, queue enable/disable, interface-name and steering eBPF helpers.
- **Dependencies:** `net/net.h` core types (`NetOffloads`, `Error`).
- **Integration role:** Contract between generic `tap.c` logic and OS-specific implementations.
- **Risks:** Feature support is platform-fragmented; generic layer must handle stubs/failures robustly.
- **Study notes:** Good checklist for platform capability parity audits.

### `sources/virtualization-containers/qemu/net/trace-events`
- **Purpose:** Tracepoint declarations for net subsystem components (announce, vhost-user, COLO, filters, vdpa).
- **Important symbols/config:** Event names and printf-style payload schemas (e.g., `vhost_user_event`, `colo_compare_*`, `vhost_vdpa_*`).
- **Dependencies:** QEMU tracing generation pipeline.
- **Integration role:** Source for generated tracing headers/implementations used across net modules.
- **Risks:** Format/argument mismatches would break trace builds; coverage is selective (not all files instrumented).
- **Study notes:** Useful for runtime debugging without invasive logging.

### `sources/virtualization-containers/qemu/net/trace.h`
- **Purpose:** Net-local include wrapper for generated trace declarations.
- **Important symbols/config:** `#include "trace/trace-net.h"`.
- **Dependencies:** Trace code generation outputs.
- **Integration role:** Standardizes include point for net tracepoints.
- **Risks:** Build dependency on generated header availability.
- **Study notes:** Minimal but required glue.

### `sources/virtualization-containers/qemu/net/util.c`
- **Purpose:** Utility parser for MAC address strings.
- **Important symbols/config:** `net_parse_macaddr()` supports either numeric 24-bit suffix (`0..0xFFFFFF`) or full 6-byte `xx:xx:...`/`xx-xx-...` forms.
- **Dependencies:** libc parsing (`strtol`), errno.
- **Integration role:** Used by NIC/tap/slirp option parsing paths for MAC configuration.
- **Risks:** Limited validation granularity (per-octet overflow handling relies on `strtol` conversion behavior); caller must enforce multicast/semantic constraints (done elsewhere).
- **Study notes:** Distinguish syntax parse here vs policy checks (e.g., multicast MAC rejection in `net.c`).

