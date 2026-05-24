# Research: sources/base-system/iproute2/ip/iplink_bridge_slave.c

Source group: `group-003337-8d22167f7634`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/iproute2/ip/iplink_bridge.c`
- **Purpose:** Implements `ip link ... type bridge` parsing/printing plus bridge extended stats (`xstats`) handling.
- **Important symbols/config:** `bridge_parse_opt()`, `bridge_print_opt()`, `bridge_parse_xstats()`, `bridge_print_xstats()`, `bridge_link_util`, and `ipstats_stat_desc_xstats_*` descriptors for `stp/mcast/vlan`.
- **Dependencies:** Linux bridge netlink attrs (`IFLA_BR_*`, `BRIDGE_XSTATS_*`), shared helpers from `utils.h`/`ip_common.h`, multicast/STP printers from `bridge.h`.
- **Integration role:** Core bridge-type handler used by generic link framework; also plugs bridge stats into generic `ip stats` descriptor tree.
- **Risks:** Very large option surface; boolean options split between direct attrs and `IFLA_BR_MULTI_BOOLOPT` bitmask can drift from kernel definitions; global filters (`xstats_print_attr`, `filter_index`) are process-global state.
- **Study notes:** Trace this file together with `iplink_xstats.c` and bridge kernel UAPI to understand how regular link attrs and xstats dumps are selected.

## `sources/base-system/iproute2/ip/iplink_bridge_slave.c`
- **Purpose:** Implements bridge port (`bridge_slave`) option parsing and display.
- **Important symbols/config:** `bridge_slave_parse_opt()`, `bridge_slave_print_opt()`, `bridge_slave_link_util`, `port_states[]`, `_bitmask2str()` for `group_fwd_mask`.
- **Dependencies:** `IFLA_BRPORT_*` attrs, `br_dump_bridge_id()` from bridge code, common on/off parsers.
- **Integration role:** Slave-kind companion to bridge master; reuses bridge xstats callbacks (`bridge_parse_xstats`, `bridge_print_xstats`).
- **Risks:** `IFLA_BRPORT_FAST_LEAVE` is used for both `fastleave` and printed `mcast_fast_leave` alias (intentional but easy to misread); many toggles with similar names are error-prone.
- **Study notes:** Compare CLI names vs exact netlink attr names to avoid conflating STP port controls and multicast port controls.

## `sources/base-system/iproute2/ip/iplink_can.c`
- **Purpose:** Full CAN/CAN-FD/CAN-XL link configuration and status/xstats printer.
- **Important symbols/config:** `can_parse_opt()`, `can_print_opt()`, `can_print_xstats()`, `set_ctrlmode()`, control flags (`CAN_CTRLMODE_*`), nested attrs for TDC/PWM.
- **Dependencies:** `<linux/can/netlink.h>` structures (`can_bittiming`, `can_ctrlmode`, stats), generic print and netlink helpers.
- **Integration role:** Main CAN handler for `ip link` setup and inspection, including fixed bitrate-const and detailed timing capability output.
- **Risks:** Complex mutual constraints (classic/data/xl timings, tdc modes, flags) rely on user correctness; sentinel `-1` in unsigned fields is idiomatic but subtle.
- **Study notes:** Map command-line knobs to nested attrs (`IFLA_CAN_TDC`, `IFLA_CAN_XL_PWM`) before modifying behavior.

## `sources/base-system/iproute2/ip/iplink_dsa.c`
- **Purpose:** Minimal DSA link option handler (`conduit`/legacy `master`).
- **Important symbols/config:** `dsa_parse_opt()`, `dsa_print_opt()`, `dsa_link_util`.
- **Dependencies:** Interface index translation (`ll_name_to_index`, `ll_index_to_name`), `IFLA_DSA_MASTER`.
- **Integration role:** Enables `ip link ... type dsa conduit DEV` creation/update output.
- **Risks:** Tiny parser, but only one attr path; misuse of non-existent device fails fast.
- **Study notes:** Alias handling (`master` == `conduit`) is backward-compat oriented.

## `sources/base-system/iproute2/ip/iplink_dummy.c`
- **Purpose:** Registers dummy link kind and help text only.
- **Important symbols/config:** `dummy_link_util` with `.id="dummy"` and `dummy_print_help()`.
- **Dependencies:** Core link-util dispatch only.
- **Integration role:** Lightweight stub for types requiring no extra type-specific attrs.
- **Risks:** None significant.
- **Study notes:** Pattern repeated by other trivial link kinds (`ifb`, `vcan`, `nlmon`, etc.).

## `sources/base-system/iproute2/ip/iplink_geneve.c`
- **Purpose:** GENEVE tunnel option parser/printer.
- **Important symbols/config:** `geneve_parse_opt()`, `geneve_print_opt()`, attr bit tracking via `GENEVE_ATTRSET` + `check_duparg()`.
- **Dependencies:** Tunnel attrs `IFLA_GENEVE_*`, address parsing/validation, DSCP/TTL/DF helpers.
- **Integration role:** Handles create/set semantics including metadata mode (`external`) and IPv4/IPv6 remote attrs.
- **Risks:** Set-vs-create logic (`set_op`) is subtle; `external` conflicts with explicit VNI and must remain enforced.
- **Study notes:** Understand how `TTL inherit/auto/value` and `TOS inherit` are encoded (not symmetric in storage).

## `sources/base-system/iproute2/ip/iplink_gtp.c`
- **Purpose:** GTP link parser/printer for role/hashsize/restart_count.
- **Important symbols/config:** `gtp_parse_opt()`, `gtp_print_opt()`, mandatory `IFLA_GTP_CREATE_SOCKETS`, role mapping helpers.
- **Dependencies:** `IFLA_GTP_*` UAPI constants and shared parsers.
- **Integration role:** `ip link ... type gtp` creator/updater.
- **Risks:** Unknown tokens are effectively ignored (no final `else` error path in parse loop), which can hide user mistakes.
- **Study notes:** Role is mandatory; default hashsize fallback to `1024` is applied when absent.

## `sources/base-system/iproute2/ip/iplink_hsr.c`
- **Purpose:** HSR/PRP link setup and state printer.
- **Important symbols/config:** `hsr_parse_opt()`, `hsr_print_opt()`, attrs for `slave1/slave2/interlink/supervision/version/proto`.
- **Dependencies:** `IFLA_HSR_*`, interface lookup, MAC address formatting.
- **Integration role:** Builds HSR topology device from existing interfaces.
- **Risks:** Version/proto validation style is awkward (`get_u8(...)==0 || ...==1` pattern) and easy to misread; required slave presence is not enforced here.
- **Study notes:** Printer validates payload sizes aggressively before reading attrs.

## `sources/base-system/iproute2/ip/iplink_ifb.c`
- **Purpose:** IFB link kind registration with help only.
- **Important symbols/config:** `ifb_link_util`.
- **Dependencies:** Core dispatch.
- **Integration role:** Stub type (no custom parse/print attrs).
- **Risks:** None material.
- **Study notes:** Same minimalist pattern as dummy/vcan/nlmon.

## `sources/base-system/iproute2/ip/iplink_ipoib.c`
- **Purpose:** IPoIB device option parser/printer (`pkey`, `mode`, `umcast`).
- **Important symbols/config:** `ipoib_parse_opt()`, `ipoib_print_opt()`, mode enum mapping.
- **Dependencies:** `IFLA_IPOIB_*` attrs and shared parsing/printing helpers.
- **Integration role:** Supports Infiniband IP link subtype configuration.
- **Risks:** Printer returns early if `pkey` missing, so other attrs won’t print; strict payload checks can suppress partial output.
- **Study notes:** JSON/non-JSON rendering differs for hex formatting of `pkey`/`umcast`.

## `sources/base-system/iproute2/ip/iplink_ipvlan.c`
- **Purpose:** Shared IPVLAN/IPVTAP parser/printer.
- **Important symbols/config:** `ipvlan_parse_opt()`, `ipvlan_print_opt()`, two link utils (`ipvlan_link_util`, `ipvtap_link_util`).
- **Dependencies:** `IFLA_IPVLAN_MODE` / `IFLA_IPVLAN_FLAGS`.
- **Integration role:** Single implementation reused by two related link types.
- **Risks:** Only one mode-flag (`private|vepa|bridge`) accepted via `mflag_given`; extra flags become “unknown option”.
- **Study notes:** Defaults are implicit (`l3` + `bridge`) unless overridden by attrs.

## `sources/base-system/iproute2/ip/iplink_macvlan.c`
- **Purpose:** MACVLAN/MACVTAP config parser/printer including source-mode MAC list management and broadcast queue controls.
- **Important symbols/config:** `macvlan_parse_opt()`, `macvlan_print_opt()`, modes (`private/vepa/bridge/passthru/source`), flags (`nopromisc`, `nodst`), MAC list attrs.
- **Dependencies:** `IFLA_MACVLAN_*` attrs, MAC parsers, nested attr builders.
- **Integration role:** Main userland control path for macvlan/macvtap advanced behavior.
- **Risks:** Source-mode parsing has multi-token subgrammar (`macaddr set ...`) that is easy to break; `nopromisc` valid only in passthru and validated late.
- **Study notes:** Review both direct `flag` syntax and shorthand legacy flags (`nopromisc`, `nodst`) when testing compatibility.

## `sources/base-system/iproute2/ip/iplink_netdevsim.c`
- **Purpose:** Netdevsim link kind registration/help only.
- **Important symbols/config:** `netdevsim_link_util`.
- **Dependencies:** Core link-util framework.
- **Integration role:** Minimal hook for simulated netdev type.
- **Risks:** None notable.
- **Study notes:** No type-specific attrs handled here.

## `sources/base-system/iproute2/ip/iplink_netkit.c`
- **Purpose:** Netkit link management parser/printer, including peer-side nested link creation.
- **Important symbols/config:** `netkit_parse_opt()`, `netkit_print_opt()`, mode/policy/scrub enums and string maps.
- **Dependencies:** `IFLA_NETKIT_*`, `iplink_parse()` for peer nested options, ifinfomsg manipulation.
- **Integration role:** Similar to veth/vxcan-style “peer” workflow with netkit-specific policy/scrub attributes.
- **Risks:** Uses `static` parser state (`seen_mode`, `seen_peer`, `data`) that can leak across invocations in-process; peer parsing path is fragile due manual ifinfomsg rewrites.
- **Study notes:** This file is a good candidate for state-localization hardening.

## `sources/base-system/iproute2/ip/iplink_nlmon.c`
- **Purpose:** NL monitor link-kind help/registration stub.
- **Important symbols/config:** `nlmon_link_util`.
- **Dependencies:** Core dispatch only.
- **Integration role:** Enables type recognition and help output.
- **Risks:** None.
- **Study notes:** No parser/print callbacks beyond help.

## `sources/base-system/iproute2/ip/iplink_rmnet.c`
- **Purpose:** RMNET mux and ingress/egress MAP feature flags parser/printer.
- **Important symbols/config:** `rmnet_parse_opt()`, `rmnet_print_opt()`, `ifla_rmnet_flags` mask+value pattern.
- **Dependencies:** `IFLA_RMNET_*`, `RMNET_FLAGS_*`, `parse_on_off`.
- **Integration role:** Exposes Qualcomm RMNET logical-link toggles through `ip link`.
- **Risks:** `mux_id` range is documented but not explicitly bounds-checked beyond `u16` parsing.
- **Study notes:** Flags are only emitted if mask is non-zero, enabling partial updates.

## `sources/base-system/iproute2/ip/iplink_team.c`
- **Purpose:** Team/team_slave help-only registrations.
- **Important symbols/config:** `team_link_util`, `team_slave_link_util`.
- **Dependencies:** Core link kind registry.
- **Integration role:** Keeps CLI type recognition for team objects while detailed config is elsewhere.
- **Risks:** None in this file.
- **Study notes:** Another pure stub pair.

## `sources/base-system/iproute2/ip/iplink_vcan.c`
- **Purpose:** VCAN help-only registration.
- **Important symbols/config:** `vcan_link_util`.
- **Dependencies:** Core dispatch.
- **Integration role:** Type exposure in `ip link`.
- **Risks:** None.
- **Study notes:** Minimal implementation.

## `sources/base-system/iproute2/ip/iplink_virt_wifi.c`
- **Purpose:** virt_wifi help-only link registration.
- **Important symbols/config:** `virt_wifi_link_util`.
- **Dependencies:** Core dispatch.
- **Integration role:** Allows creating/showing fake wireless link type.
- **Risks:** None.
- **Study notes:** No parser logic here.

## `sources/base-system/iproute2/ip/iplink_vlan.c`
- **Purpose:** VLAN link option parsing/printing including protocol, flags, and QoS mappings.
- **Important symbols/config:** `vlan_parse_opt()`, `vlan_print_opt()`, `vlan_parse_qos_map()`, `ifla_vlan_flags`.
- **Dependencies:** `<linux/if_vlan.h>`, protocol name converters, mapping parser.
- **Integration role:** Primary userspace config path for VLAN type in `ip link`.
- **Risks:** QoS map grammar depends on shared `parse_mapping()` behavior; malformed nested attrs can partially parse.
- **Study notes:** Flags use mask/value semantics; defaults (protocol `802.1q`) are implied at print time if attr absent.

## `sources/base-system/iproute2/ip/iplink_vrf.c`
- **Purpose:** VRF type parser/printer plus helper queries (`ipvrf_get_table`, `name_is_vrf`).
- **Important symbols/config:** `vrf_parse_opt()`, `vrf_print_opt()`, `vrf_slave_print_opt()`, netlink query helpers.
- **Dependencies:** `IFLA_VRF_*`, rtnetlink request/response parsing, global `rth`.
- **Integration role:** Supports `ip link add ... type vrf table ...` and provides utility APIs used by other ip commands.
- **Risks:** Helpers depend on runtime netlink replies and infer `"default"` as main table on `ENODEV`; silent fallbacks can hide misconfigurations.
- **Study notes:** Read helper functions with error paths to understand VRF name/table resolution behavior.

## `sources/base-system/iproute2/ip/iplink_vxcan.c`
- **Purpose:** VXCAN pair creation parser (peer syntax).
- **Important symbols/config:** `vxcan_parse_opt()`, nested `VXCAN_INFO_PEER` handling, `vxcan_link_util`.
- **Dependencies:** `iplink_parse()` for peer options, manual ifinfomsg field save/restore.
- **Integration role:** Virtual CAN tunnel analogue of `veth`.
- **Risks:** Requires first token `peer`; parse errors in nested call can leave partially built message.
- **Study notes:** Return value (`argc - 1 - err`) differs from many parse functions and matters for caller token advancement.

## `sources/base-system/iproute2/ip/iplink_vxlan.c`
- **Purpose:** VXLAN parser/printer with rich option set for addressing, encapsulation behavior, and feature toggles.
- **Important symbols/config:** `vxlan_parse_opt()`, `vxlan_print_opt()`, `vxlan_opts[]` default bool table, `VXLAN_ATTRSET`.
- **Dependencies:** `IFLA_VXLAN_*`, addr/proto/df helpers, interface mapping.
- **Integration role:** Main VXLAN front-end for create/set/show; enforces key semantic constraints (`external` vs `id`, `group` requires `dev`, `vnifilter` with metadata).
- **Risks:** High complexity; set/create behavior and implicit defaults (family selection, dstport warning path) are easy to regress.
- **Study notes:** Study validation block after parse loop first; that is where most user-visible semantics are defined.

## `sources/base-system/iproute2/ip/iplink_wwan.c`
- **Purpose:** WWAN link option parser/printer for `linkid`.
- **Important symbols/config:** `wwan_parse_opt()`, `wwan_print_opt()`, `wwan_link_util`.
- **Dependencies:** `IFLA_WWAN_LINK_ID`.
- **Integration role:** Exposes WWAN per-link identifier configuration.
- **Risks:** No extra semantic validation beyond `u32`.
- **Study notes:** Straightforward single-attr type.

## `sources/base-system/iproute2/ip/iplink_xdp.c`
- **Purpose:** XDP program attach/detach parsing and rendering for link output.
- **Important symbols/config:** `xdp_parse()`, `xdp_ebpf_cb()`, `xdp_dump()`, JSON detail helpers, `xdp_req.flags`.
- **Dependencies:** BPF loader plumbing (`bpf_parse_and_load_common`, `bpf_dump_prog_info`), `IFLA_XDP_*` attrs, global `force`.
- **Integration role:** Shared XDP control path used by `ip link set ... xdp...`.
- **Risks:** Flag combinations (`generic/drv/offload`) and replace semantics (`XDP_FLAGS_UPDATE_IF_NOEXIST`) are subtle; behavior depends on kernel support level (`PROG_ID` vs mode-specific IDs).
- **Study notes:** Distinguish link-summary mode from detailed mode; output paths diverge heavily.

## `sources/base-system/iproute2/ip/iplink_xstats.c`
- **Purpose:** Generic `ip link xstats` entrypoint and dispatcher by link type.
- **Important symbols/config:** `iplink_ifla_xstats()`, link kind resolution (`get_link_kind`), stats filter-mask selection.
- **Dependencies:** link util callbacks (`parse_ifla_xstats`, `print_ifla_xstats`), rtnetlink stats dump APIs.
- **Integration role:** Bridges generic CLI command to type-specific xstats implementations (e.g., bridge).
- **Risks:** Correct slave/non-slave filter bit choice depends on `_slave` name convention.
- **Study notes:** This file is glue; actual stats formatting lives in each link-type implementation.

## `sources/base-system/iproute2/ip/ipmacsec.c`
- **Purpose:** Full `ip macsec` command implementation plus MACsec link-type creation printer/parser.
- **Important symbols/config:** Command handlers (`do_modify*`, `do_show`, `do_offload`), SA/RXSC/SCI parsers, netlink message builders, stats printers, `macsec_link_util`.
- **Dependencies:** Generic netlink (`MACSEC_GENL_*`), rtnetlink helpers, ll map, JSON printer, MACsec UAPI attr trees.
- **Integration role:** Both control-plane management (`ip macsec ...`) and link-type option handling in one translation unit.
- **Risks:** Large, stateful command grammar; many nested attrs and command matrix paths; strict argument coupling (replay/window, SA key/PN requirements) can be easy to break.
- **Study notes:** Treat this as two modules: runtime management via genetlink and link creation options via `link_util`.

## `sources/base-system/iproute2/ip/ipmaddr.c`
- **Purpose:** Implements `ip maddress` add/delete/show.
- **Important symbols/config:** `multiaddr_list()`, `multiaddr_modify()`, readers for `/proc/net/dev_mcast`, `/proc/net/igmp`, `/proc/net/igmp6`.
- **Dependencies:** procfs parsing, ioctl multicast add/del (`SIOCADDMULTI`/`SIOCDELMULTI`), address formatting helpers.
- **Integration role:** Legacy-style multicast address management outside rtnetlink-centric flows.
- **Risks:** Relies on proc file formats and fixed assumptions (ETH_ALEN for modify path); unknown parsing deviations can silently drop entries.
- **Study notes:** `show` is read-only aggregation from procfs, not a netlink dump.

## `sources/base-system/iproute2/ip/ipmonitor.c`
- **Purpose:** Implements `ip monitor` event subscription and replay from file.
- **Important symbols/config:** `do_ipmonitor()`, `accept_msg()` dispatcher, object mask bits (`IPMON_L*`), `print_headers()`.
- **Dependencies:** rtnetlink group subscriptions, many downstream printers (`print_route`, `print_linkinfo`, `ipstats_print`, etc.), namespace/nsid support.
- **Integration role:** Central async event multiplexer for iproute2.
- **Risks:** Feature availability depends on kernel group support (`EINVAL` handling varies by requested object); filtering by device/family is distributed across subsystem reset helpers.
- **Study notes:** Useful map for which netlink message types are handled by which print function.

## `sources/base-system/iproute2/ip/ipmptcp.c`
- **Purpose:** Implements `ip mptcp` subcommands for endpoints, limits, and monitor events.
- **Important symbols/config:** `mptcp_parse_opt()`, `mptcp_addr_modify/show/flush`, `mptcp_limit_get_set`, `mptcp_monitor_msg`, flag tables (`mptcp_addr_flag_names`).
- **Dependencies:** MPTCP PM generic netlink family, rtnetlink/genl wrappers, ll map, JSON output helpers.
- **Integration role:** Userland control plane for MPTCP path manager objects and live event stream.
- **Risks:** Flag semantics are context-sensitive (`add` vs `change`); ID/address deletion rules are strict and easy to misuse; monitor output depends on evolving kernel attrs.
- **Study notes:** Endpoint commands build nested `MPTCP_PM_ATTR_ADDR`; monitor decodes separate `MPTCP_ATTR_*` event schema.

## `sources/base-system/iproute2/ip/ipmroute.c`
- **Purpose:** Implements `ip mroute show` for multicast route cache entries.
- **Important symbols/config:** `mroute_list()`, `print_mroute()`, filter struct (`tb/af/iif/msrc/mdst`), route dump filter hook.
- **Dependencies:** rtnetlink route dumps, multicast route families (`RTNL_FAMILY_IPMR/IP6MR`), ll map and host formatting helpers.
- **Integration role:** Read-only multicast route inspection command.
- **Risks:** Family/table defaults are compatibility-driven and non-obvious (`RT_TABLE_DEFAULT` for IPv4 mroute path); parsing assumes multicast route message shape.
- **Study notes:** Output combines route core info, oif multipath list, and optional stats/expiry fields.

