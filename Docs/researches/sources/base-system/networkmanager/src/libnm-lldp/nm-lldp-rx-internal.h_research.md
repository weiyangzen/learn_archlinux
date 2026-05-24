# Research: sources/base-system/networkmanager/src/libnm-lldp/nm-lldp-rx-internal.h

Source group: `group-004041-eafb5c66d02c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/networkmanager/src/libnm-lldp/meson.build`
- **Purpose**: Defines `libnm_lldp` as a static library for LLDP receive/parsing support.
- **Important symbols/config**: `static_library('nm-lldp', ...)`; source set is `nm-lldp-neighbor.c`, `nm-lldp-network.c`, `nm-lldp-rx.c`.
- **Dependencies**: `glib_dep`, `libudev_dep`, include dirs `src_inc`, `top_inc`.
- **Integration role**: Build wiring layer that makes LLDP code available to NetworkManager internals.
- **Risks**: Static linkage can hide ABI drift issues until full-project link stage; tight coupling to internal headers.
- **Study notes**: Use this file to track compile unit boundaries and dependency surface for LLDP module changes.

### `sources/base-system/networkmanager/src/libnm-lldp/nm-lldp-neighbor.c`
- **Purpose**: Core LLDP frame parser and `NMLldpNeighbor` lifecycle/access API.
- **Important symbols/config**:
  - Identity/keying: `nm_lldp_neighbor_id_hash/cmp/equal`.
  - Parse path: `nm_lldp_neighbor_parse()` validates Ethernet type/destination, iterates TLVs, enforces mandatory TLVs (chassis, port, TTL).
  - TTL scheduling: `nm_lldp_neighbor_start_ttl()` computes `until_usec` and reshuffles prioq.
  - Data access: high-level getters (`*_get_system_name`, etc.) and low-level TLV iterator (`tlv_rewind/next/get_type/get_raw/get_oui`).
  - Memory model: refcount + “linked into RX” ownership split (`ref/unref/unlink`).
- **Dependencies**: GLib, internal NM utility helpers (`nm_hash_*`, UTF-8 escaping, endian unaligned reads, time utils), LLDP constants from `nm-lldp.h`, RX internals for logging/prioq.
- **Integration role**: Normalizes raw datagrams into deduplicated neighbor objects used by RX state machine and callbacks.
- **Risks**:
  - Strict parser rejects malformed/duplicate fields aggressively; can drop noisy vendor frames.
  - `parse_string()` ignores duplicates silently (logs only), so later TLV instances are lost.
  - `has_port_vlan_id`/`port_vlan_id` fields exist in struct but are not populated here.
- **Study notes**: Key behavior is “mandatory TLVs + TTL-driven validity”; iterative TLV API is the escape hatch for vendor/private extensions.

### `sources/base-system/networkmanager/src/libnm-lldp/nm-lldp-neighbor.h`
- **Purpose**: Internal struct/layout contract and low-level inline accessors for neighbor raw/TLV data.
- **Important symbols/config**:
  - `struct _NMLldpNeighbor` includes parsed fields, timing, ownership, and appended raw frame buffer.
  - Inlines: `NM_LLDP_NEIGHBOR_RAW`, `NM_LLDP_NEIGHBOR_TLV_TYPE/LENGTH/DATA`.
- **Dependencies**: `nm-lldp-rx.h` types; assumes NM alignment macro behavior.
- **Integration role**: Shared private ABI between parser and RX engine; enables zero-copy TLV iteration.
- **Risks**: Struct offset/layout assumptions are critical (later asserted in RX code); accidental reordering can break hash-key/id logic.
- **Study notes**: Treat as private/internal header; external consumers should stay on public `nm-lldp-rx.h` API.

### `sources/base-system/networkmanager/src/libnm-lldp/nm-lldp-network.c`
- **Purpose**: Opens/binds raw packet socket for LLDP and installs kernel-level filtering.
- **Important symbols/config**:
  - `nm_lldp_network_bind_raw_socket(ifindex)`.
  - Classic BPF filter accepts only destination MAC `01:80:c2:00:00:{00,03,0e}` and Ethertype `0x88cc`.
  - Joins three LLDP multicast groups via `PACKET_ADD_MEMBERSHIP`.
- **Dependencies**: Linux packet socket APIs (`AF_PACKET`, `SO_ATTACH_FILTER`, `PACKET_MR_MULTICAST`), endian helper for protocol creation.
- **Integration role**: Front door of RX pipeline; ensures userspace sees only LLDP-relevant traffic.
- **Risks**:
  - Linux-specific implementation (non-portable).
  - Any mismatch between BPF and parser acceptance rules can cause unexpected drops/accepts.
  - Requires privileges for raw sockets.
- **Study notes**: This is performance-critical prefiltering; parser should rarely see non-LLDP frames if this stays correct.

### `sources/base-system/networkmanager/src/libnm-lldp/nm-lldp-network.h`
- **Purpose**: Declares network binding API and LLDP ethertype constant.
- **Important symbols/config**: `#define NM_ETHERTYPE_LLDP 0x88cc`, `nm_lldp_network_bind_raw_socket`.
- **Dependencies**: Consumed by both socket setup and parser validation code.
- **Integration role**: Single shared constant/API point prevents ethertype divergence.
- **Risks**: Small header, but constant mismatch would be catastrophic for receive path.
- **Study notes**: Good anchor when tracing LLDP packet acceptance logic end-to-end.

### `sources/base-system/networkmanager/src/libnm-lldp/nm-lldp-rx-internal.h`
- **Purpose**: Private `NMLldpRX` state definition and LLDP-specific logging macro wrapper.
- **Important symbols/config**:
  - `struct _NMLldpRX`: fd, config, `GSource`s, `neighbor_by_id` hash, `neighbor_by_expiry` prioq.
  - `_NMLOG2(...)` macro binds logs to `LOGD_PLATFORM` with interface/UUID context.
- **Dependencies**: GLib main loop, NM priority queue/logging infrastructure.
- **Integration role**: Internal control plane contract for RX lifecycle and observability.
- **Risks**: Logging macro assumes `config.log_ifname/log_uuid` validity; internal-only but heavily relied on by parser/RX.
- **Study notes**: Start here to understand ownership of timers, fd event source, and neighbor indexes.

### `sources/base-system/networkmanager/src/libnm-lldp/nm-lldp-rx.c`
- **Purpose**: LLDP receiver engine: socket lifecycle, datagram ingest, neighbor DB updates, expiry callbacks.
- **Important symbols/config**:
  - Lifecycle: `nm_lldp_rx_new/start/stop/ref/unref/is_running`.
  - IO callback: `lldp_rx_receive_datagram()` reads datagram, timestamps it, parses neighbor, updates DB.
  - State management: `lldp_rx_add_neighbor()`, `lldp_rx_make_space()` (TTL expiry + max-neighbor eviction), timer scheduling via `lldp_rx_start_timer()`.
  - Event model: callback emits `ADDED/REMOVED/UPDATED/REFRESHED`.
  - Defaults: `LLDP_DEFAULT_NEIGHBORS_MAX = 128`, capability mask fallback to `UINT16_MAX`.
- **Dependencies**: `nm-lldp-network` for raw socket, `nm-lldp-neighbor` for parse/object ops, GLib main context/sources, NM time/io utilities.
- **Integration role**: Central orchestrator bridging kernel packet stream to stable neighbor inventory for upper layers.
- **Risks**:
  - Timing complexity (real/boot/monotonic mapping) can skew expiry under clock anomalies.
  - Database keying relies on `NMLldpNeighbor` starting with `id` (asserted); structural changes are high risk.
  - Eviction strategy mixes expiry and cap-enforcement; high churn environments may generate frequent add/remove events.
- **Study notes**: Most behavior questions (why event fired, why neighbor disappeared) are answered by `lldp_rx_add_neighbor` + `lldp_rx_make_space`.

### `sources/base-system/networkmanager/src/libnm-lldp/nm-lldp-rx.h`
- **Purpose**: Public LLDP RX/neighbor API contract used by other NM components.
- **Important symbols/config**:
  - Types: `NMLldpRX`, `NMLldpNeighbor`, `NMLldpNeighborID`, `NMLldpRXConfig`, `NMLldpRXEvent`.
  - Config knobs: `ifindex`, `neighbors_max`, callback/userdata, `filter_address`, `capability_mask` + `has_capability_mask`.
  - Neighbor API split: parsed-field getters and iterative TLV getters.
- **Dependencies**: `nm-lldp.h` constants and base NM ethernet/address types.
- **Integration role**: Stable interface between LLDP subsystem and platform/device logic.
- **Risks**: Caller must respect return-code contract (`-ENODATA`, `-EBADMSG`, etc.); misuse can look like missing LLDP data.
- **Study notes**: Key for integration tests: validate expected event transitions and getter behavior for absent optional TLVs.

### `sources/base-system/networkmanager/src/libnm-lldp/nm-lldp.h`
- **Purpose**: LLDP protocol constants/enums used across parser and consumers.
- **Important symbols/config**:
  - TLV types, chassis/port subtypes, system capability bitmasks.
  - Convenience masks: `NM_LLDP_SYSTEM_CAPABILITIES_ALL`, `_ALL_ROUTERS`.
  - OUIs and vendor subtype constants, including IANA MUD OUI/subtype tuple.
- **Dependencies**: Consumed by parsing and feature filtering logic.
- **Integration role**: Canonical protocol vocabulary for this LLDP implementation.
- **Risks**: Spec-version drift or vendor extension mismatches can cause partial parse coverage.
- **Study notes**: Use as reference map when decoding TLV subtype handling or adding new private TLV parsing.

