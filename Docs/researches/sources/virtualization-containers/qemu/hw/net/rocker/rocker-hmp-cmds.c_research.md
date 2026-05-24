# Research: sources/virtualization-containers/qemu/hw/net/rocker/rocker-hmp-cmds.c

Source group: `group-036292-97360d792e9e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/hw/net/rocker/rocker-hmp-cmds.c`
- **Purpose:** Implements HMP (human monitor) commands that render rocker switch state (switch info, ports, OF-DPA flows, OF-DPA groups) using QMP query results.
- **Important symbols/config:** `hmp_rocker`, `hmp_rocker_ports`, `hmp_rocker_of_dpa_flows`, `hmp_rocker_of_dpa_groups`; uses optional filters via `tbl_id` (`-1` sentinel) and `type` (`9` sentinel).
- **Dependencies:** Monitor/HMP APIs (`Monitor`, `monitor_printf`, `hmp_handle_error`), `QDict` parsing, rocker QAPI query commands/types, `VLAN_VID_MASK`.
- **Integration role:** Operator-facing diagnostics layer; no dataplane logic, only formatting/printing structured data returned by QMP implementations.
- **Risks:** Output mapping is partly hardcoded (ethertype names, group type strings, speed only recognizes `10000 -> 10G`); can display `??` for valid but unsupported values.
- **Study notes:** Good entry point to understand what runtime state is considered externally observable/debuggable.

### `sources/virtualization-containers/qemu/hw/net/rocker/rocker-stubs.c`
- **Purpose:** Provides fallback QMP handlers when rocker backend is unavailable; always returns “not found”.
- **Important symbols/config:** Stubbed `qmp_query_rocker*` functions all call `error_setg(errp, "rocker %s not found", name)` and return `NULL`.
- **Dependencies:** QAPI command declarations and QEMU error API.
- **Integration role:** Link-time/default-safe behavior so monitor/QMP command set exists even without active rocker instances.
- **Risks:** Can mask build/config issues as runtime “not found” if wrong object/files are linked.
- **Study notes:** Useful to distinguish “feature absent” vs “device absent” paths in tests.

### `sources/virtualization-containers/qemu/hw/net/rocker/rocker.c`
- **Purpose:** Core PCI device model for rocker switch: MMIO register handling, ring plumbing, MSI-X, port/world lifecycle, and QMP switch/port queries.
- **Important symbols/config:** `struct rocker`; global `rockers` list; `pci_rocker_realize/uninit`; `rocker_mmio_ops`; rings layout (`cmd`, `event`, per-port `tx/rx`); command dispatcher `cmd_consume`; dataplane hooks `tx_consume`, `rx_produce`; events `rocker_event_link_changed`, `rocker_event_mac_vlan_seen`.
- **Dependencies:** PCI/MSI-X subsystems, descriptor ring module, TLV helpers, front-panel port module, world abstraction, OF-DPA world allocator, QAPI rocker types.
- **Integration role:** Central orchestrator connecting guest driver MMIO+DMA interface to QEMU net backends and OF-DPA forwarding logic.
- **Risks:** Offloads are parsed but largely unimplemented (logs only); TX fragment allocation can be guest-driven up to limits; device marked unmigratable (`.unmigratable = 1`); strict ring/register assumptions mean guest-driver mismatch fails hard.
- **Study notes:** Read alongside `rocker_hw.h` and `rocker_desc.c`; ring index math (`(pport-1)*2+{2,3}`) is key to control/data flow.

### `sources/virtualization-containers/qemu/hw/net/rocker/rocker.h`
- **Purpose:** Public rocker module interface and shared utility helpers.
- **Important symbols/config:** `TYPE_ROCKER`, `DECLARE_INSTANCE_CHECKER`; exported APIs (`rocker_find`, event emitters, `rx_produce`, `rocker_port_eg`); debug macro `DPRINTF`; multicast helpers for IPv4/IPv6.
- **Dependencies:** QOM/QEMU base headers, socket byte-order helpers.
- **Integration role:** Thin contract consumed by submodules (`fp`, `desc`, `world`, `of_dpa`) without exposing `struct rocker` internals.
- **Risks:** Debug logging compiles out entirely unless `DEBUG_ROCKER`.
- **Study notes:** Handy map of cross-file callable surface.

### `sources/virtualization-containers/qemu/hw/net/rocker/rocker_desc.c`
- **Purpose:** Descriptor ring engine for guest/host DMA exchange and completion accounting.
- **Important symbols/config:** `DescRing`, `DescInfo`; setters/getters for base/size/head/tail/credits; `desc_ring_set_head` pumps consumers; completion posting via `desc_ring_post_desc`.
- **Dependencies:** PCI DMA read/write, rocker hw return codes/register semantics.
- **Integration role:** Shared transport layer used by command/event/TX/RX queues; bridges MMIO ring register updates to actual descriptor processing.
- **Risks:** Ring protocol correctness is critical; wrap/head validation is nontrivial; `desc_ring_free` does not free per-entry `info[i].buf` allocations explicitly (potential leak footprint over lifecycle).
- **Study notes:** Understand `credits` behavior: interrupt signaling depends on transitions and returned credits.

### `sources/virtualization-containers/qemu/hw/net/rocker/rocker_desc.h`
- **Purpose:** Public API for descriptor ring operations.
- **Important symbols/config:** `desc_ring_consume` callback type; buffer accessors (`desc_get_buf`, `desc_set_buf`); ring control functions.
- **Dependencies:** `rocker_hw.h` type/constant definitions.
- **Integration role:** Interface boundary between core device (`rocker.c`) and ring implementation.
- **Risks:** API assumes caller enforces sequencing (set base/size before head movement).
- **Study notes:** Minimal header; behavior details are in `rocker_desc.c`.

### `sources/virtualization-containers/qemu/hw/net/rocker/rocker_fp.c`
- **Purpose:** Models front-panel ports and their NIC integration (ingress/egress, link state, per-port settings).
- **Important symbols/config:** `struct fp_port`; packet ingress callbacks (`fp_port_receive[_iov]`); egress `fp_port_eg`; world binding (`fp_port_set_world`); port naming `"<switch>p<idx>"`; default reset settings `10Gbps/full/no autoneg`.
- **Dependencies:** QEMU net client/NIC APIs, rocker world ingress path, rocker event callback on link change.
- **Integration role:** Edge between external virtual network peers and rocker internal pipeline.
- **Risks:** `fp_port_set_macaddr` is intentionally unimplemented (no-op); settings validation is TODO; disabled-port ingress drops immediately.
- **Study notes:** Port enable/disable toggles both admin state and link event emission.

### `sources/virtualization-containers/qemu/hw/net/rocker/rocker_fp.h`
- **Purpose:** Front-panel port API and limits.
- **Important symbols/config:** `ROCKER_FP_PORTS_MAX 62`; getters/setters for link/settings/world/learning; alloc/free/reset API.
- **Dependencies:** Net/iovec types and `World`/`Rocker` forward usage.
- **Integration role:** Contract used by core device and OF-DPA logic.
- **Risks:** Max ports is compile-time fixed; callers must validate pport-to-index conversion.
- **Study notes:** Use as quick reference for port capabilities exposed to other modules.

### `sources/virtualization-containers/qemu/hw/net/rocker/rocker_hw.h`
- **Purpose:** Canonical hardware contract: MMIO layout, ring formats, TLV schema, OF-DPA enums, group-id encoding macros.
- **Important symbols/config:** Return codes (`ROCKER_E*`), BAR sizes, MSI-X vector macros, descriptor formats (`RockerDesc`, `RockerTlv`), command/event/RX/TX TLV IDs, OF-DPA table/group constants, group encode/decode helpers.
- **Dependencies:** Network byte-order conversions used by macros and callers.
- **Integration role:** Shared ABI between guest driver expectations and all rocker emulation modules.
- **Risks:** Endianness-sensitive fields/macros must be used consistently; wrong TLV ID/encoding breaks command parsing silently.
- **Study notes:** Treat as source of truth before interpreting any ring/TLV code path.

### `sources/virtualization-containers/qemu/hw/net/rocker/rocker_of_dpa.c`
- **Purpose:** Implements OF-DPA “world”: flow/group tables, command handling, packet classification pipeline, action execution, and QMP state export.
- **Important symbols/config:** `OfDpa`, `OfDpaFlowKey/Flow/Group`, table-ops dispatch (`of_dpa_tbl_ops`), ingress pipeline `of_dpa_flow_ig_tbl`, command parsers for each OF-DPA table/group type, egress group executors (`L2 interface/rewrite/flood`, `L3 unicast`), QMP fill/query functions.
- **Dependencies:** TLV helpers, descriptor buffers, front-panel APIs, world abstraction, hash tables (`GHashTable`), timing (`qemu_clock_get_ms`), QAPI rocker types.
- **Integration role:** Dataplane policy engine attached to rocker world type `OF_DPA`; invoked by `world_ingress` and command ring operations.
- **Risks:** Complex validation surface; several features partial (`group stats` not supported, table size limits tracked but not enforced, tunnel/tenant paths limited); behavior depends heavily on exact TLV construction.
- **Study notes:** Best read in phases: packet parse/match model, per-table add/validate logic, then group output logic; QMP fill functions show what internal fields are externally visible.

### `sources/virtualization-containers/qemu/hw/net/rocker/rocker_of_dpa.h`
- **Purpose:** OF-DPA world allocator declaration.
- **Important symbols/config:** `of_dpa_world_alloc(Rocker *r)`.
- **Dependencies:** `World`/`Rocker` types from broader rocker subsystem.
- **Integration role:** Single entry for `rocker.c` world creation.
- **Risks:** None in header; behavior complexity lives in implementation.
- **Study notes:** Minimal by design.

### `sources/virtualization-containers/qemu/hw/net/rocker/rocker_tlv.h`
- **Purpose:** Inline TLV parse/build utilities used across command/event/RX/TX paths.
- **Important symbols/config:** Alignment macros (`ROCKER_TLV_ALIGN*`), iteration macros (`rocker_tlv_for_each*`), typed getters, parse helpers (`rocker_tlv_parse[_nested]`), put helpers including nested TLVs.
- **Dependencies:** `RockerTlv` format from `rocker_hw.h`, iovec utilities.
- **Integration role:** Core serialization layer for all guest<->device structured messages.
- **Risks:** Callers must precompute buffer sizes correctly; some raw getters (`get_u16/u32/u64`) assume appropriate alignment/representation.
- **Study notes:** Critical for debugging malformed commands; verify `len`/padding math when tracing failures.

### `sources/virtualization-containers/qemu/hw/net/rocker/rocker_world.c`
- **Purpose:** Generic “world” framework wrapping per-mode ingress and command handlers with private per-world storage.
- **Important symbols/config:** `struct world`; dispatchers `world_ingress`, `world_do_cmd`; lifecycle `world_alloc/free/reset`; accessors `world_private`, `world_rocker`, `world_type`, `world_name`.
- **Dependencies:** `WorldOps` contract and rocker core types.
- **Integration role:** Strategy layer allowing rocker to host different forwarding/control worlds (currently OF-DPA).
- **Risks:** `world_alloc` does not propagate `ops->init` failure explicitly; callers rely on implementation discipline.
- **Study notes:** Keep in mind `world_private` uses trailing allocation (`world + 1`) pattern.

### `sources/virtualization-containers/qemu/hw/net/rocker/rocker_world.h`
- **Purpose:** Public world abstraction API and ops interface definition.
- **Important symbols/config:** `enum rocker_world_type`, `WorldOps` function pointers (`init/uninit/ig/cmd`), helpers and `rocker_get_world` declaration.
- **Dependencies:** TLV and descriptor types from rocker headers.
- **Integration role:** Compile-time contract between core rocker device and pluggable world implementations.
- **Risks:** No capability negotiation; missing ops become runtime `-ROCKER_ENOTSUP`.
- **Study notes:** Use to understand extension points if adding a non-OF-DPA world.

