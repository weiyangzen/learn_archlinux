# Research: sources/base-system/networkmanager/src/linux-headers/README.md

Source group: `group-004077-3a86d7483c5c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/networkmanager/src/linux-headers/README.md`
**Purpose**
- Explains why `src/linux-headers/` contains vendored Linux UAPI headers: stable build-time kernel API surface even when building on older host kernels.

**Important symbols/configuration**
- Policy requirement: do **not** include vendored headers directly.
- Required include path: `libnm-std-aux/nm-linux-compat.h` as the compatibility funnel.
- Constraint: headers should be copied from Linux “without modification”.

**Dependencies**
- Depends on upstream Linux UAPI header snapshots and NM’s compatibility wrapper layer.

**Integration role**
- Defines include discipline for NetworkManager code to avoid accidental mixing of system headers and vendored/patched variants.

**Risks**
- Direct includes can cause ABI/API skew and subtle compile/runtime mismatches.
- Modifying vendored copies breaks traceability with upstream kernel interfaces.

**Study notes**
- Treat this as an ownership/usage contract for all files under `linux-headers/`.
- When auditing include paths, verify they route through `nm-linux-compat.h`.

---

## `sources/base-system/networkmanager/src/linux-headers/ethtool.h`
**Purpose**
- Linux UAPI contract for ethtool ioctl/netlink-facing data structures, constants, bitmasks, and command IDs used for NIC configuration/inspection.

**Important symbols/configuration**
- Legacy vs modern link APIs:
  - Deprecated: `struct ethtool_cmd`, `ETHTOOL_GSET/SSET`.
  - Preferred: `struct ethtool_link_settings`, `ETHTOOL_GLINKSETTINGS/SLINKSETTINGS`.
- Large command ID namespace: `ETHTOOL_*` opcodes (`GDRVINFO`, `GFEATURES`, `GCHANNELS`, `GFECPARAM`, etc.).
- Capability/feature surfaces:
  - Link mode bits: `enum ethtool_link_mode_bit_indices`.
  - Wake flags: `WAKE_*`.
  - Offload/feature blocks: `ethtool_gfeatures`, `ethtool_sfeatures`, return flags `ETHTOOL_F_*`.
  - RSS/RX flow steering: `ethtool_rxnfc`, `ethtool_rxfh`, `ethtool_rx_flow_spec`.
  - FEC config: `ethtool_fecparam`, `ETHTOOL_FEC_*`.
- ABI behavior rules embedded in comments:
  - Keep 32/64 userspace layout consistency.
  - Zero reserved fields.
  - Flexible array tails (`data[0]`, `features[0]`, etc.) require caller-sized buffers.

**Dependencies**
- Kernel headers: `<linux/const.h>`, `<linux/types.h>`, `<linux/if_ether.h>`, plus scalar limits from `<limits.h>`.

**Integration role**
- Provides low-level wire/layout definitions that userland (including NM-adjacent tooling or helpers) must match exactly when querying/setting NIC behavior.
- Vendored copy helps NM build consistently across host kernels with different UAPI versions.

**Risks**
- High ABI fragility: wrong struct sizing/alignment or non-zero reserved fields can fail calls or misparse replies.
- Deprecated API misuse (`GSET/SSET`, legacy `SUPPORTED_*`/`ADVERTISED_*`) can miss newer link modes (>31 bits).
- Endianness pitfalls in flow classification structs (`__be*` fields must be network byte order).
- Flexible-array allocation mistakes can cause truncation or memory corruption.
- Command semantics differ by driver; many fields are “advisory” or silently ignored.

**Study notes**
- Learn by grouping symbols: link settings, pause/coalesce/ring/channel tuning, RSS/nfc, EEPROM/module, timestamping, FEC.
- Prioritize modern handshake semantics for `ethtool_link_settings` (`link_mode_masks_nwords` negotiation).
- Treat comments as normative behavior documentation, not just prose.

---

## `sources/base-system/networkmanager/src/linux-headers/mptcp.h`
**Purpose**
- Linux UAPI definitions for Multipath TCP control/telemetry: path-manager generic netlink API, event attributes, and socket options.

**Important symbols/configuration**
- Subflow flags: `MPTCP_SUBFLOW_FLAG_*` (join/backup/connected/map-valid state).
- PM generic netlink identity: `MPTCP_PM_NAME`, command/event group names, version `MPTCP_PM_VER`.
- PM command/attribute enums:
  - Commands: `MPTCP_PM_CMD_ADD_ADDR`, `DEL_ADDR`, `SET_LIMITS`, `SET_FLAGS`, etc.
  - Attributes: top-level `MPTCP_PM_ATTR_*`, nested address `MPTCP_PM_ADDR_ATTR_*`.
  - Address flags: `MPTCP_PM_ADDR_FLAG_SIGNAL`, `SUBFLOW`, `BACKUP`, `FULLMESH`, etc.
- Runtime info/events:
  - `struct mptcp_info` (`MPTCP_INFO_FLAG_*`, token/seq counters/limits).
  - Event types `enum mptcp_event_type` and payload attrs `enum mptcp_event_attr`.
  - Reset reason codes `MPTCP_RST_*` (RFC8684-aligned).
- Socket options: `MPTCP_INFO`, `MPTCP_TCPINFO`, `MPTCP_SUBFLOW_ADDRS`.
- Subflow address packing structs: `mptcp_subflow_data`, `mptcp_subflow_addrs`.

**Dependencies**
- Includes Linux networking/socket types (`<linux/in.h>`, `<linux/in6.h>`, `<linux/socket.h>`) and `struct sockaddr` from `<sys/socket.h>`.

**Integration role**
- Enables userspace components to discover MPTCP state, manage announced addresses/subflows, and consume lifecycle events over netlink.
- In NM context, this is foundational for any future MPTCP-aware policy/control integration.

**Risks**
- Netlink nested-attribute parsing complexity; type/length mismatch bugs are common.
- Mixed IPv4/IPv6 unions require careful family checks before casting.
- ABI evolution risk if userspace assumes fixed enum coverage without defensive handling.
- Structure-size handshake fields (`size_*`) must be respected for forward/backward compatibility.

**Study notes**
- Map command->required attrs and event->possible attrs before implementing handlers.
- Build parsers around family-discriminated address decoding and unknown-attribute tolerance.

---

## `sources/base-system/networkmanager/src/linux-headers/nl802154.h`
**Purpose**
- Public generic-netlink API definitions for IEEE 802.15.4 (`nl802154`) PHY/interface configuration and capabilities.

**Important symbols/configuration**
- Family name: `NL802154_GENL_NAME`.
- Core command enum `nl802154_commands` (get/set PHY, interface, channel/PAN/CCA/backoff/LBT/ackreq, netns move).
- Core attributes `nl802154_attrs` (PHY/if identifiers, channel/page, CCA, retries, caps, supported commands, etc.).
- Interface types: `nl802154_iftype` (`NODE`, `MONITOR`, `COORD`).
- Capability modeling:
  - `nl802154_wpan_phy_capability_attr`.
  - CCA modes/options: `nl802154_cca_modes`, `nl802154_cca_opts`.
  - Boolean capability mask states: `nl802154_supported_bool_states`.
- Optional experimental security API under `CONFIG_IEEE802154_NL802154_EXPERIMENTAL`:
  - Extra commands/attrs and enums for keys, devices, key-id modes, security levels, frame/cmd-frame filters.
  - Constants like `NL802154_KEY_SIZE`.

**Dependencies**
- Generic netlink consumers and kernel support for nl802154 family; experimental pieces are compile-time gated.

**Integration role**
- Defines user/kernel control-plane ABI for low-power WPAN stack configuration and capability discovery.
- For NM source research, this is a vendored UAPI boundary rather than implementation logic.

**Risks**
- ABI ordering sensitivity is explicitly called out (“don’t change order”).
- Experimental sections may be absent on some builds; userspace must feature-detect rather than assume availability.
- Nested capability attrs and bitflag semantics can be misinterpreted if policy tables drift from kernel expectations.

**Study notes**
- Separate stable core API from `EXPERIMENTAL` security extension during analysis.
- Build a command-attribute matrix and track which attrs are nested vs scalar for robust parsing.

