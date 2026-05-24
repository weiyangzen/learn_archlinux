# Research: sources/base-system/systemd/src/network/netdev/netdev-gperf.gperf

Source group: `group-008747-e7104073baa1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/src/network/netdev/bareudp.c`
- **Purpose:** Implements BareUDP netdev behavior for config parsing, validation, and netlink create payload generation.
- **Important symbols/config:** `bare_udp_protocol_table`, `config_parse_bare_udp_iftype`, `netdev_bare_udp_fill_message_create()`, `netdev_bare_udp_verify()`, `bare_udp_vtable`.
- **Dependencies:** `sd-netlink` attribute appends (`IFLA_BAREUDP_*`), config-parser/string-table macros, kernel ARP/type constants.
- **Integration role:** Registers `bare_udp_vtable` used by core `netdev` framework to create/update BareUDP devices.
- **Risks/study notes:** Requires both `DestinationPort=` and `EtherType=`; missing values cause warning+ignore. Endianness is explicit (`htobe16`) for egress fields.

## FILE: `sources/base-system/systemd/src/network/netdev/bareudp.h`
- **Purpose:** Declares BareUDP data model and parser hooks.
- **Important symbols/config:** `BareUDPProtocol` enum maps to EtherType constants (`ETH_P_*`), `BareUDP` struct fields `iftype/dest_port/min_port`.
- **Dependencies:** `netdev.h` base type and casting macros, config parser prototype macros.
- **Integration role:** Header contract consumed by `bareudp.c` and parser dispatch table.
- **Risks/study notes:** Invalid sentinel is `-EINVAL`; call sites must initialize/verify before message emission.

## FILE: `sources/base-system/systemd/src/network/netdev/batadv.c`
- **Purpose:** Implements Batman-adv netdev defaults, parsing, creation attributes, and post-create mesh parameter programming via generic netlink.
- **Important symbols/config:** `batadv_init()` defaults, gateway/routing tables, `config_parse_badadv_bandwidth()`, `netdev_batadv_post_create_message()`, `batadv_vtable`.
- **Dependencies:** `linux/batman_adv.h` attrs/cmds, `sd_genl_message_new()`, async `netlink_call_async()`, parser/string-table helpers.
- **Integration role:** Two-phase setup: create link (routing algorithm) then send BATADV `SET_MESH` for tunables.
- **Risks/study notes:** Bandwidth parser scales with `parse_size(...,1000)` then divides (`k/1000/100`); verify expected kernel unit assumptions. There is legacy typo compatibility (`Bandwith`) in parser mapping (seen in gperf).

## FILE: `sources/base-system/systemd/src/network/netdev/batadv.h`
- **Purpose:** Declares Batman-adv object layout and enums.
- **Important symbols/config:** `BatadvGatewayModes`, `BatadvRoutingAlgorithm`, `BatmanAdvanced` struct knobs (gateway bw, OGM interval, booleans).
- **Dependencies:** `linux/batman_adv.h`, `netdev.h`.
- **Integration role:** Shared schema for parser offsets and runtime netlink emitters.
- **Risks/study notes:** Routing algorithm enum is local index; conversion to kernel string happens in `.c`.

## FILE: `sources/base-system/systemd/src/network/netdev/bond.c`
- **Purpose:** Implements bond netdev creation payload logic and custom parsers for complex fields.
- **Important symbols/config:** bounds/default macros, `netdev_bond_fill_message_create()`, ARP target parser, AD actor/system parsers, `bond_init()/bond_done()`, `bond_vtable`.
- **Dependencies:** `sd-netlink`, `networkd-link` state queries, `ordered-set`, IP/MAC parse helpers.
- **Integration role:** Emits many `IFLA_BOND_*` attrs conditionally based on mode/link-up/slave state to avoid kernel-side rejection.
- **Risks/study notes:** Behavior is highly state-dependent (`up`, `has_slaves`). ARP targets capped (`NETDEV_BOND_ARP_TARGETS_MAX`) and deduplicated; invalid entries are logged and skipped.

## FILE: `sources/base-system/systemd/src/network/netdev/bond.h`
- **Purpose:** Declares bond configuration state persisted in `NetDev`.
- **Important symbols/config:** `Bond` struct includes mode/policy enums, timers (`usec_t`), actor settings, ARP target set.
- **Dependencies:** `bond-util.h` enum types, `OrderedSet`.
- **Integration role:** Backing storage for gperf offset-based parsers and netlink encoding.
- **Risks/study notes:** `tlb_dynamic_lb` uses tri-state int semantics (`-1` unset), not bool.

## FILE: `sources/base-system/systemd/src/network/netdev/bridge.c`
- **Purpose:** Handles bridge-specific parsing and post-create parameter programming.
- **Important symbols/config:** `multicast_router_table`, `netdev_bridge_post_create_message()`, IGMP/FDB parser helpers, `bridge_init()`, `bridge_vtable`.
- **Dependencies:** `linux/if_bridge.h`, rtnetlink message containers (`IFLA_LINKINFO/IFLA_INFO_DATA`), boolopt struct `br_boolopt_multi`.
- **Integration role:** Bridge attrs are pushed after creation via RTM_NEWLINK async call.
- **Risks/study notes:** Time values converted to jiffies; `linklocal_learn` is inverted into `BR_BOOLOPT_NO_LL_LEARN`. `igmp_version` bounded to 2..3.

## FILE: `sources/base-system/systemd/src/network/netdev/bridge.h`
- **Purpose:** Bridge type definitions and parser declarations.
- **Important symbols/config:** `Bridge` struct knobs (STP, VLAN, multicast, timers), `MulticastRouter` enum.
- **Dependencies:** `netdev.h`.
- **Integration role:** Used by parser dispatch and bridge message builder.
- **Risks/study notes:** `fdb_max_learned_set` separates “explicitly set” from numeric default `0`.

## FILE: `sources/base-system/systemd/src/network/netdev/dummy.c`
- **Purpose:** Minimal vtable for dummy netdev.
- **Important symbols/config:** `dummy_can_set_mac()` always true; `dummy_vtable`.
- **Dependencies:** Kernel ARPHRD constants.
- **Integration role:** Lets core netdev path create dummy interfaces and allows MAC updates.
- **Risks/study notes:** No kind-specific parsing or verification.

## FILE: `sources/base-system/systemd/src/network/netdev/dummy.h`
- **Purpose:** Declares trivial dummy type wrapper.
- **Important symbols/config:** `Dummy` struct with `NetDev meta`, cast macro, vtable extern.
- **Dependencies:** `netdev.h`.
- **Integration role:** Type identity for `NETDEV_KIND_DUMMY`.
- **Risks/study notes:** None beyond base netdev behavior.

## FILE: `sources/base-system/systemd/src/network/netdev/fou-tunnel.c`
- **Purpose:** Implements Foo-over-UDP tunnel creation through generic netlink and validation/parsing logic.
- **Important symbols/config:** `fou_encap_type_table`, `netdev_fill_fou_tunnel_message()`, `netdev_fou_tunnel_verify()`, `foutnl_vtable`.
- **Dependencies:** `linux/fou.h`, `sd_genl_message_new()`, async netlink helpers, IP address parsers.
- **Integration role:** Uses custom `.create` callback (not RTM_NEWLINK path) for `FOU_CMD_ADD`.
- **Risks/study notes:** Enforces protocol rules: direct requires protocol; GUE forbids it. Peer address/port must be paired.

## FILE: `sources/base-system/systemd/src/network/netdev/fou-tunnel.h`
- **Purpose:** Declares FOU tunnel model.
- **Important symbols/config:** `FooOverUDPEncapType`, `FouTunnel` fields (`protocol`, ports, local/peer family+addr).
- **Dependencies:** `linux/fou.h`, `in-addr-util.h`, `netdev.h`.
- **Integration role:** Storage contract for parser offsets and create verification.
- **Risks/study notes:** Family fields drive which address attrs are emitted.

## FILE: `sources/base-system/systemd/src/network/netdev/geneve.c`
- **Purpose:** Implements GENEVE netdev parsing, validation, defaults, and create payload.
- **Important symbols/config:** DF table/parser, `netdev_geneve_fill_message_create()`, parsers for VNI/address/flow-label/TTL, `geneve_vtable`.
- **Dependencies:** `sd-netlink` `IFLA_GENEVE_*` attrs, parse utilities, IP helpers.
- **Integration role:** Independent netdev created via core path, with GENEVE info-data payload.
- **Risks/study notes:** VNI must be `<= GENEVE_VID_MAX`; flow label masked to 20 bits; multicast remote rejected.

## FILE: `sources/base-system/systemd/src/network/netdev/geneve.h`
- **Purpose:** Declares GENEVE model and DF enum mapping.
- **Important symbols/config:** `GENEVE_VID_MAX`, `GeneveDF`, `Geneve` struct including checksum flags and `inherit_inner_protocol`.
- **Dependencies:** `linux/if_link.h`, `in-addr-util.h`.
- **Integration role:** Parser offset targets and vtable type backing.
- **Risks/study notes:** `id` initialized to invalid sentinel (`VID_MAX+1`) and must be explicitly configured.

## FILE: `sources/base-system/systemd/src/network/netdev/hsr.c`
- **Purpose:** Implements HSR/PRP link creation requiring two existing port links.
- **Important symbols/config:** `hsr_protocol_table`, `hsr_get_port_links()`, `netdev_hsr_fill_message_create()`, `netdev_hsr_config_verify()`, `hsr_vtable`.
- **Dependencies:** `networkd-link` name lookup, `strv` utilities, rtnetlink `IFLA_HSR_*`.
- **Integration role:** Independent netdev with readiness gate tied to both configured ports resolving.
- **Risks/study notes:** Exactly two distinct ports required; duplicate or missing ports reject config.

## FILE: `sources/base-system/systemd/src/network/netdev/hsr.h`
- **Purpose:** HSR type declarations.
- **Important symbols/config:** `HsrProtocol` enum (HSR/PRP), `Hsr` struct (`ports`, `protocol`, `supervision`).
- **Dependencies:** `linux/if_link.h`, `netdev.h`.
- **Integration role:** Backing for parser + message fill.
- **Risks/study notes:** `ports` is heap `strv` and must be freed (`done` handles this).

## FILE: `sources/base-system/systemd/src/network/netdev/ifb.c`
- **Purpose:** Minimal IFB netdev registration.
- **Important symbols/config:** `ifb_vtable` only; independent ARPHRD_ETHER with generated MAC support.
- **Dependencies:** base `netdev` framework.
- **Integration role:** Enables `Kind=ifb` without kind-specific options.
- **Risks/study notes:** No custom validation/parsing hooks.

## FILE: `sources/base-system/systemd/src/network/netdev/ifb.h`
- **Purpose:** IFB wrapper type definition.
- **Important symbols/config:** `IntermediateFunctionalBlock` struct and cast.
- **Dependencies:** `netdev.h`.
- **Integration role:** Type identity for vtable mapping.
- **Risks/study notes:** None beyond generic lifecycle.

## FILE: `sources/base-system/systemd/src/network/netdev/ipoib.c`
- **Purpose:** Implements IP-over-InfiniBand netdev creation attrs and parsing.
- **Important symbols/config:** mode table/parser, `config_parse_ipoib_pkey()`, `ipoib_set_netlink_message()`, `ipoib_vtable`.
- **Dependencies:** `linux/if_link.h` IPOIB attrs, link/network objects for runtime per-link settings.
- **Integration role:** Stacked netdev (`NETDEV_CREATE_STACKED`) with both create-time and set-link-time IPOIB option encoding.
- **Risks/study notes:** `PartitionKey` forbids `0` and `0x8000`; unset fields encoded as sentinel (`mode invalid`, `umcast=-1`).

## FILE: `sources/base-system/systemd/src/network/netdev/ipoib.h`
- **Purpose:** Declares IPOIB mode enum and data struct.
- **Important symbols/config:** `IPoIB` fields `pkey/mode/umcast`; parser prototypes.
- **Dependencies:** `netdev.h`.
- **Integration role:** Shared with parser gperf offsets and emitters.
- **Risks/study notes:** `umcast` is int tri-state style, not bool.

## FILE: `sources/base-system/systemd/src/network/netdev/ipvlan.c`
- **Purpose:** Shared implementation for IPVLAN and IPVTAP kinds.
- **Important symbols/config:** `netdev_ipvlan_fill_message_create()`, `ipvlan_can_set_mac()`, `ipvlan_vtable`, `ipvtap_vtable`, `link_get_ipvlan_mode()`.
- **Dependencies:** `ipvlan-util.h` enums, `networkd-link`, rtnetlink attrs (`IFLA_IPVLAN_*`).
- **Integration role:** Stacked netdevs with `keep_existing=true`; logic branches by `netdev->kind`.
- **Risks/study notes:** Existing devices do not allow MAC setting (explicitly blocked); mode/flags default to invalid sentinel.

## FILE: `sources/base-system/systemd/src/network/netdev/ipvlan.h`
- **Purpose:** IPVLAN/IPVTAP type declaration.
- **Important symbols/config:** `IPVlan` struct (`mode`, `flags`), dual cast macros.
- **Dependencies:** `ipvlan-util.h`, `netdev.h`.
- **Integration role:** Supports shared implementation for two netdev kinds.
- **Risks/study notes:** Caller must respect kind when interpreting state.

## FILE: `sources/base-system/systemd/src/network/netdev/l2tp-tunnel.c`
- **Purpose:** Full lifecycle for L2TP tunnel + multiple L2TP sessions, including config parsing, validation, attach/name tracking, and async creation.
- **Important symbols/config:** `L2tpSession` alloc/hash helpers, `l2tp_get_local_address()`, message builders for tunnel/session, session verify, attach/detach/set_ifindex/get_ifindex, `l2tptnl_vtable`.
- **Dependencies:** generic netlink `L2TP_GENL_NAME`, manager/link/address reachability helpers, ordered hashmaps, config-section identity.
- **Integration role:** Independent netdev with extra managed interface names per session; post tunnel creation triggers per-session creation.
- **Risks/study notes:** Complex local-address selection (explicit, reachable, static/dynamic, optional `@ifname`) is easy to misread. `skip_netdev_kind_check=true` is intentional because session interfaces are not kind-identical to tunnel object.

## FILE: `sources/base-system/systemd/src/network/netdev/l2tp-tunnel.h`
- **Purpose:** Declares L2TP tunnel/session data models.
- **Important symbols/config:** enums `L2tpL2specType`, `L2tpEncapType`, `L2tpLocalAddressType`; `L2tpSession`; `L2tpTunnel`.
- **Dependencies:** `linux/l2tp.h`, `in-addr-util.h`, `netdev.h`.
- **Integration role:** Config parser targets and runtime bookkeeping schema.
- **Risks/study notes:** Session identity is section-based (`ConfigSection`) and later validated for uniqueness by `Name`.

## FILE: `sources/base-system/systemd/src/network/netdev/macsec.c`
- **Purpose:** Implements MACsec’s multi-section config model (base, TX SA, RX channel, RX SA), verification, secure key handling, and post-create generic-netlink programming.
- **Important symbols/config:** SA/channel constructors keyed by `ConfigSection`, key parsers (`Key`, `KeyFile`, `KeyId`), verification routines, `netdev_macsec_configure_*`, `macsec_vtable`.
- **Dependencies:** `linux/if_macsec.h`, secure file/key helpers, ordered hashmaps, async generic netlink commands (`MACSEC_CMD_ADD_*`).
- **Integration role:** Stacked netdev where creation sets base attrs, then `post_create` configures TX/RX channels and associations.
- **Risks/study notes:** Sensitive key material is explicitly zeroed on replacement/free. Verification enforces key presence and SCI fields; association count capped at 4. Multiple `UseForEncoding=yes` entries are normalized with warnings.

## FILE: `sources/base-system/systemd/src/network/netdev/macsec.h`
- **Purpose:** MACsec type definitions, including packed SCI and SA structs.
- **Important symbols/config:** `MACsecSCI`, `SecurityAssociation`, `TransmitAssociation`, `ReceiveAssociation`, `ReceiveChannel`, `MACSEC_MAX_ASSOCIATION_NUMBER`.
- **Dependencies:** `linux/if_macsec.h`, `sparse-endian.h`, `netdev.h`.
- **Integration role:** Core schema used by parser offsets and async configuration logic.
- **Risks/study notes:** SCI port stored big-endian (`be16_t`), so parser writes with endian helpers.

## FILE: `sources/base-system/systemd/src/network/netdev/macvlan.c`
- **Purpose:** Shared implementation for MACVLAN and MACVTAP creation + parsing.
- **Important symbols/config:** `config_parse_macvlan_mode`, queue length/threshold parsers, source-MAC container encoding for source mode, `macvlan_vtable`/`macvtap_vtable`.
- **Dependencies:** `macvlan-util.h`, sets of MAC addresses, link/network settings (`promiscuous`).
- **Integration role:** Stacked netdevs with optional broadcast queue tuning and source address filtering.
- **Risks/study notes:** `BroadcastQueueThreshold=no` maps to `-1`; empty resets to undefined sentinel. `keep_existing=true` means existing interfaces are reused without full update semantics.

## FILE: `sources/base-system/systemd/src/network/netdev/macvlan.h`
- **Purpose:** MACVLAN/MACVTAP state declaration.
- **Important symbols/config:** `MacVlan` struct (`mode`, `match_source_mac`, broadcast queue settings).
- **Dependencies:** `netdev.h`, `macvlan-util.h`.
- **Integration role:** Parser offset destination and runtime memory ownership (`Set*`).
- **Risks/study notes:** `match_source_mac` must be freed (`done` in `.c`).

## FILE: `sources/base-system/systemd/src/network/netdev/netdev-gperf.gperf`
- **Purpose:** Central section/key → parser-function dispatch table for `.netdev` parsing.
- **Important symbols/config:** `network_netdev_gperf_lookup`, rows with section+lvalue, parser callback, parser arg, and struct offset.
- **Dependencies:** Includes all kind headers so offsets/types are visible at generation time.
- **Integration role:** Used in both initial kind-discovery parse and full per-kind parse in `netdev_load_one()`.
- **Risks/study notes:** Contains compatibility aliases/deprecated keys and typo aliases (e.g., `GatewayBandwith*`), so behavioral surface is broader than docs might suggest.

## FILE: `sources/base-system/systemd/src/network/netdev/netdev-util.c`
- **Purpose:** Utility for resolving local addresses by source type on a link.
- **Important symbols/config:** `netdev_local_address_type_table`, `link_get_local_address()`.
- **Dependencies:** `Link`/`Address` state helpers, address source enums, set iteration.
- **Integration role:** Shared by netdev kinds needing dynamic local address selection.
- **Risks/study notes:** Returns `-EBUSY` until link ready, `-ENXIO` if no matching address; callers must treat as retryable vs terminal correctly.

## FILE: `sources/base-system/systemd/src/network/netdev/netdev-util.h`
- **Purpose:** Declares local-address source enum and lookup/API.
- **Important symbols/config:** `NetDevLocalAddressType` and `link_get_local_address()` signature.
- **Dependencies:** forward networkd types.
- **Integration role:** Public helper contract for netdev modules.
- **Risks/study notes:** Family constraints depend on type (IPv4-only vs IPv6-only).

## FILE: `sources/base-system/systemd/src/network/netdev/netdev.c`
- **Purpose:** Core netdev orchestration: loading/reloading `.netdev` files, object lifecycle, attach/detach, create/update requests, ifindex/kind matching, MAC/MTU handling.
- **Important symbols/config:** `netdev_vtable[]`, `netdev_kind_table`, `netdev_load_one()/load()/reload()`, create paths (`independent_netdev_create`, `stacked_netdev_create`), `netdev_set_ifindex()`, `netdev_generate_hw_addr()`.
- **Dependencies:** parser/gperf, manager/link request queues, rtnetlink/genl wrappers, many kind-specific headers.
- **Integration role:** This is the central control plane that all per-kind vtables plug into.
- **Risks/study notes:** Two-pass parse is intentional (kind discovery then full parse). MAC update policy is kernel-version/state aware and may skip updates even when configured. `keep_existing` kinds enter ready when already present instead of reprogramming attrs.

## FILE: `sources/base-system/systemd/src/network/netdev/netdev.h`
- **Purpose:** Defines generic netdev object, lifecycle states, kind enum, and vtable callback contract.
- **Important symbols/config:** `NetDev`, `NetDevVTable`, `NetDevKind`, `NETDEV_COMMON_SECTIONS`, `NETDEV_OTHER_SECTIONS`, casting/logging macros.
- **Dependencies:** foundational networkd forward types, address/logging helpers.
- **Integration role:** ABI-like internal interface between core orchestrator and per-kind implementations.
- **Risks/study notes:** `keep_existing` semantics are inverted from common naming expectations (true means do not update existing). `skip_netdev_kind_check` is powerful and should stay limited to special cases.

## FILE: `sources/base-system/systemd/src/network/netdev/nlmon.c`
- **Purpose:** Minimal nlmon kind support with config verification.
- **Important symbols/config:** `netdev_nlmon_verify()` clears unsupported `MACAddress=`, `nlmon_vtable`.
- **Dependencies:** base netdev/logging.
- **Integration role:** Independent netdev kind with ARPHRD_NETLINK type.
- **Risks/study notes:** User-provided MAC is silently normalized away with warning.

## FILE: `sources/base-system/systemd/src/network/netdev/nlmon.h`
- **Purpose:** Declares NLMon wrapper type and vtable extern.
- **Important symbols/config:** `NLMon` struct with `NetDev meta`.
- **Dependencies:** `netdev.h`.
- **Integration role:** Type anchor for `NETDEV_KIND_NLMON`.
- **Risks/study notes:** No kind-specific fields; behavior entirely in core + verify hook.

