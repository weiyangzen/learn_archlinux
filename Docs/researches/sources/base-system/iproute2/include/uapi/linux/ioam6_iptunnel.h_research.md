# Research: sources/base-system/iproute2/include/uapi/linux/ioam6_iptunnel.h

Source group: `group-003326-300da3bdbb49`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/iproute2/include/uapi/linux/if_link.h`
- **Purpose/role:** Master rtnetlink UAPI for link-layer devices: base link attributes (`IFLA_*`), per-link-type nested attrs (bridge, vlan, vxlan, geneve, bond, xdp, stats, etc.), and public link stats structs.
- **Key symbols/config:** `rtnl_link_stats{,64}`, `rtnl_hw_stats64`, `IFLA_*` enums (with many aliases), bridge/bridge-port enums, per-device-family enums, `XDP_FLAGS_*`, `IFLA_STATS_*`, per-link sub-attribute trees.
- **Dependencies/integration/risk notes:** Depends on `<linux/types.h>` and `<linux/netlink.h>`; consumed by `iproute2` and kernel rtnetlink handlers. High ABI fragility: enum ordering, `*_MAX` definitions, and struct layout must stay stable; comments encode semantic constraints (e.g., bridge timers in `USER_HZ`) that tooling must honor.

## `sources/base-system/iproute2/include/uapi/linux/if_macsec.h`
- **Purpose/role:** Generic-netlink UAPI for configuring/dumping MACsec SecY, SC, SA, stats, and offload state.
- **Key symbols/config:** `MACSEC_GENL_NAME`, cipher IDs, key/ICV lengths, `macsec_*_attrs` enums, `macsec_nl_commands`.
- **Dependencies/integration/risk notes:** Depends on `<linux/types.h>`; integrates with netlink family `"macsec"`. Risk centers on nested attribute typing (u32/u64 differences for PN/XPN) and keeping command/attr numbers stable for userspace compatibility.

## `sources/base-system/iproute2/include/uapi/linux/if_packet.h`
- **Purpose/role:** AF_PACKET socket UAPI, including sockaddr types, packet socket options, and mmap ring (TPACKET v1/v2/v3) layouts.
- **Key symbols/config:** `sockaddr_ll`, `PACKET_*` sockopts, `tpacket_*` structs, `TP_STATUS_*`, `PACKET_FANOUT_*`.
- **Dependencies/integration/risk notes:** Depends on `<asm/byteorder.h>`, `<linux/types.h>`; used by libpcap/sniffers/high-rate capture. Major risk is strict memory layout/alignment (`TPACKET_ALIGN`) and version-specific struct interpretation.

## `sources/base-system/iproute2/include/uapi/linux/if_tun.h`
- **Purpose/role:** Userspace control ABI for TUN/TAP devices (ioctls, flags, offload feature bits, PI/filter structs).
- **Key symbols/config:** `TUNSETIFF` and related ioctl constants, `IFF_TUN/IFF_TAP/...`, `TUN_F_*` offload bits, `tun_pi`, `tun_filter`.
- **Dependencies/integration/risk notes:** Depends on `<linux/if_ether.h>`, `<linux/filter.h>`; used by VPNs/virt stacks. Risk: ioctl numeric ABI is immutable; several flags are legacy/deprecated/contextual and easy to misuse.

## `sources/base-system/iproute2/include/uapi/linux/if_tunnel.h`
- **Purpose/role:** IPv4/GRE/VTI tunnel UAPI: legacy `SIOC*` ioctl IDs, tunnel parameter structs, netlink attrs, and tunnel flag bits.
- **Key symbols/config:** `ip_tunnel_parm`, `IFLA_IPTUN_*`, `IFLA_GRE_*`, `IFLA_VTI_*`, `tunnel_encap_types`, `IP_TUNNEL_*_BIT`.
- **Dependencies/integration/risk notes:** Includes IP and IPv6 headers; integrated by `ip tunnel` and rtnetlink tunnel drivers. Risk: old `__be16` flag model vs newer bit-index model can cause endian/width bugs if mixed.

## `sources/base-system/iproute2/include/uapi/linux/if_vlan.h`
- **Purpose/role:** Legacy VLAN ioctl command/argument UAPI (pre-netlink style control surface).
- **Key symbols/config:** `vlan_ioctl_cmds`, `vlan_flags`, `vlan_name_types`, `struct vlan_ioctl_args`.
- **Dependencies/integration/risk notes:** Minimal standalone definitions; mainly compatibility path. Risk is reliance on old ioctl interface and fixed-size name fields.

## `sources/base-system/iproute2/include/uapi/linux/ife.h`
- **Purpose/role:** Minimal definitions for IFE metadata types.
- **Key symbols/config:** `IFE_METAHDRLEN`, `IFE_META_*`, `IFE_META_MAX`.
- **Dependencies/integration/risk notes:** No includes; used by tc/IFE action plumbing. Risk is tiny but ABI numbering must remain stable.

## `sources/base-system/iproute2/include/uapi/linux/ila.h`
- **Purpose/role:** Generic-netlink UAPI for Identifier-Locator Addressing mappings and policy.
- **Key symbols/config:** `ILA_GENL_NAME`, `ILA_ATTR_*`, `ILA_CMD_*`, direction/checksum/address-type/hook enums.
- **Dependencies/integration/risk notes:** Standalone constants for family `"ila"`; integrated with lightweight tunnel (`LWTUNNEL_ENCAP_ILA`) workflows. Risk: semantic correctness of direction/checksum modes is policy-sensitive.

## `sources/base-system/iproute2/include/uapi/linux/in.h`
- **Purpose/role:** Core IPv4 socket/protocol UAPI: protocol numbers, sockaddr/in_addr, multicast APIs, and IPv4 sockopts.
- **Key symbols/config:** `IPPROTO_*`, `struct in_addr`, `struct sockaddr_in`, `IP_*` option constants, `ip_mreq*`, `group_*`, classful address macros.
- **Dependencies/integration/risk notes:** Uses `libc-compat` guards (`__UAPI_DEF_*`) to avoid clashes with libc headers. Risk: include-order dependent visibility and legacy/classful macros that are historical but still ABI-visible.

## `sources/base-system/iproute2/include/uapi/linux/in6.h`
- **Purpose/role:** Core IPv6 socket UAPI: address/sockaddr structures, flowlabel API, extension header IDs, and IPv6 socket options.
- **Key symbols/config:** `struct in6_addr`, `sockaddr_in6`, `ipv6_mreq`, `IPV6_*` sockopts, PMTU modes, source-preference flags.
- **Dependencies/integration/risk notes:** Uses libc-compat guards; tightly coupled with user-space socket APIs. Risk: conditional macro exposure and many legacy option aliases.

## `sources/base-system/iproute2/include/uapi/linux/in_route.h`
- **Purpose/role:** IPv4 route flag aliases/macros.
- **Key symbols/config:** `RTCF_*` mappings, `RT_TOS`.
- **Dependencies/integration/risk notes:** Implicitly depends on route and TOS macros from other headers; include-order sensitivity is the key risk.

## `sources/base-system/iproute2/include/uapi/linux/inet_diag.h`
- **Purpose/role:** Sock-diag UAPI for inet sockets (TCP/UDP/etc) query/filter/dump and cc-specific telemetry.
- **Key symbols/config:** `inet_diag_req{,_v2,_raw}`, bytecode filter ops (`INET_DIAG_BC_*`), `inet_diag_msg`, extension attrs (`INET_DIAG_*`), cc structs (`tcpvegas_info`, `tcp_dctcp_info`, `tcp_bbr_info`).
- **Dependencies/integration/risk notes:** Netlink-based introspection path (`NETLINK_SOCK_DIAG`). Risks: mixed request versions, extension-bit limits, and per-protocol extension interpretation.

## `sources/base-system/iproute2/include/uapi/linux/ioam6.h`
- **Purpose/role:** On-wire/data-structure UAPI for IPv6 IOAM option and trace headers.
- **Key symbols/config:** `ioam6_hdr`, `ioam6_trace_hdr`, default/unavailable constants, bitfield layout by endianness.
- **Dependencies/integration/risk notes:** Packed structs + endian-conditional bitfields are fragile; strict compiler/ABI behavior and byte-order correctness are critical.

## `sources/base-system/iproute2/include/uapi/linux/ioam6_genl.h`
- **Purpose/role:** Generic-netlink control/event API for IOAM6 namespaces and schemas.
- **Key symbols/config:** `IOAM6_GENL_NAME`, `IOAM6_ATTR_*`, `IOAM6_CMD_*`, event group and event attrs.
- **Dependencies/integration/risk notes:** Integrates management plane with IOAM runtime; risks are nested attr validation and schema size bounds (`IOAM6_MAX_SCHEMA_DATA_LEN`).

## `sources/base-system/iproute2/include/uapi/linux/ioam6_iptunnel.h`
- **Purpose/role:** LWTunnel attribute schema for IOAM6 tunnel insertion behavior.
- **Key symbols/config:** mode enums (`INLINE/ENCAP/AUTO`), trace/dst/src attrs, frequency controls (`K/N`) and min/max bounds.
- **Dependencies/integration/risk notes:** Consumed under route encapsulation context; risk: invalid mode/address/frequency combinations.

## `sources/base-system/iproute2/include/uapi/linux/ip.h`
- **Purpose/role:** IPv4 header and option definitions plus ancillary IPsec-related header structs and IPv4 devconf indices.
- **Key symbols/config:** `struct iphdr`, `IPTOS_*`, `IPOPT_*`, auth/esp/comp/beet/iptfs headers, `IPV4_DEVCONF_*`.
- **Dependencies/integration/risk notes:** Endian-dependent bitfields and packed wire formats require strict layout handling; devconf enum values are index ABI for sysctl-like arrays.

## `sources/base-system/iproute2/include/uapi/linux/ip6_tunnel.h`
- **Purpose/role:** IPv6 tunnel device parameter structures and tunnel behavior flags.
- **Key symbols/config:** `ip6_tnl_parm`, `ip6_tnl_parm2`, `IP6_TNL_F_*`, encapsulation limit constants.
- **Dependencies/integration/risk notes:** Depends on `in6`/`if` definitions; shared by tunnel ioctls/netlink pathways. Risk: flag semantics and backward compatibility between `parm` and `parm2`.

## `sources/base-system/iproute2/include/uapi/linux/ipsec.h`
- **Purpose/role:** High-level IPsec policy/mode/direction constants aligned with PF_KEY ecosystem.
- **Key symbols/config:** `IPSEC_MODE_*`, `IPSEC_DIR_*`, `IPSEC_POLICY_*`, `IPSEC_LEVEL_*`, replay/request limits.
- **Dependencies/integration/risk notes:** Includes `pfkeyv2.h`; integration is with XFRM/PF_KEY userspace. Risk: legacy compatibility expectations vs modern XFRM netlink usage.

## `sources/base-system/iproute2/include/uapi/linux/kernel.h`
- **Purpose/role:** Thin umbrella UAPI include for kernel-adjacent generic constants/types.
- **Key symbols/config:** Re-exports via `<linux/sysinfo.h>` and `<linux/const.h>`.
- **Dependencies/integration/risk notes:** Low complexity; mainly include indirection.

## `sources/base-system/iproute2/include/uapi/linux/l2tp.h`
- **Purpose/role:** L2TP socket sockaddr types and generic-netlink control plane for tunnel/session management and stats.
- **Key symbols/config:** `sockaddr_l2tpip{,6}`, `L2TP_CMD_*`, `L2TP_ATTR_*`, stats attrs, pw/l2spec/encap enums, family metadata (`L2TP_GENL_NAME`).
- **Dependencies/integration/risk notes:** Uses IPv4/IPv6/socket headers; nested attributes drive all create/modify/get operations. Risk: many attrs marked “not used” or mode-specific; user/kernel mismatch is easy.

## `sources/base-system/iproute2/include/uapi/linux/libc-compat.h`
- **Purpose/role:** Coordination layer preventing symbol/type conflicts between Linux UAPI headers and libc headers.
- **Key symbols/config:** `__UAPI_DEF_*` macro matrix, glibc include-detection branches, fallback defaults for non-glibc.
- **Dependencies/integration/risk notes:** Critical integration glue for `in.h`, `in6.h`, `if.h` family. Risk: include-order dependent behavior; wrong guard settings cause duplicate or missing ABI definitions.

## `sources/base-system/iproute2/include/uapi/linux/lwtunnel.h`
- **Purpose/role:** Lightweight tunnel encapsulation type IDs and per-encap attribute enums.
- **Key symbols/config:** `LWTUNNEL_ENCAP_*`, IP/IP6 option trees, BPF (`LWT_BPF_*`) and XFRM nested attrs.
- **Dependencies/integration/risk notes:** Used under route `RTA_ENCAP` flows; risk is strict nesting/type interpretation per encap kind.

## `sources/base-system/iproute2/include/uapi/linux/magic.h`
- **Purpose/role:** Canonical filesystem/special-fs magic-number constants.
- **Key symbols/config:** `*_SUPER_MAGIC`, miscellaneous fs IDs.
- **Dependencies/integration/risk notes:** Broadly used for fs type identification (`statfs` consumers). Risk is mostly stale assumptions in userspace if new IDs are not recognized.

## `sources/base-system/iproute2/include/uapi/linux/mpls.h`
- **Purpose/role:** MPLS label-stack encoding masks/constants plus AF_MPLS stats schema.
- **Key symbols/config:** `struct mpls_label`, `MPLS_LS_*` masks/shifts, reserved labels, `mpls_link_stats`.
- **Dependencies/integration/risk notes:** Endianness and bit extraction correctness are central risks; integrated with route/link stats AF-specific dumps.

## `sources/base-system/iproute2/include/uapi/linux/mpls_iptunnel.h`
- **Purpose/role:** MPLS tunnel encapsulation attribute IDs under route encap.
- **Key symbols/config:** `MPLS_IPTUNNEL_DST`, `MPLS_IPTUNNEL_TTL`.
- **Dependencies/integration/risk notes:** Small but strict nested attr ABI for MPLS LWT/encap operations.

## `sources/base-system/iproute2/include/uapi/linux/mptcp.h`
- **Purpose/role:** MPTCP socket-level UAPI: flags, per-connection info structs, subflow/full-info dump structures, socket options.
- **Key symbols/config:** `mptcp_info`, `mptcp_full_info`, subflow structs, `MPTCP_INFO/MPTCP_FULL_INFO` sockopts, PM group names/flags.
- **Dependencies/integration/risk notes:** Includes both libc and linux sockaddr headers plus `mptcp_pm.h`; struct size/version fields are explicitly negotiated. Risk: userspace/kernel size mismatches and pointer-sized buffer handling.

## `sources/base-system/iproute2/include/uapi/linux/mptcp_pm.h`
- **Purpose/role:** Auto-generated netlink spec header for MPTCP path-manager commands/events and attribute taxonomy.
- **Key symbols/config:** `MPTCP_PM_CMD_*`, `MPTCP_EVENT_*`, `MPTCP_ATTR_*`, address/subflow attribute enums.
- **Dependencies/integration/risk notes:** Generated from YAML spec; integration relies on numeric stability with kernel YNL-generated behavior. Risk: regenerated enum drift if userspace pins old values.

## `sources/base-system/iproute2/include/uapi/linux/neighbour.h`
- **Purpose/role:** Neighbor table and FDB rtnetlink UAPI: entry attrs/states/flags and neigh table parameter/stat schemas.
- **Key symbols/config:** `ndmsg`, `NDA_*`, `NUD_*`, `NTF_*`, `ndt_*` structs, `NDTPA_*`, `NDTA_*`, FDB ext attrs (`NFEA_*`).
- **Dependencies/integration/risk notes:** Depends on netlink types; central for `ip neigh`/bridge FDB management. Risk: state/flag semantics are nuanced (managed/offloaded/locked/ext-learned) and can be misinterpreted.

## `sources/base-system/iproute2/include/uapi/linux/net.h`
- **Purpose/role:** Core networking syscall ordinal constants and socket state enum.
- **Key symbols/config:** `SYS_SOCKET..SYS_SENDMMSG`, `socket_state`, `NPROTO`.
- **Dependencies/integration/risk notes:** Mostly historical ABI surface; modern libc wrappers typically hide these details.

## `sources/base-system/iproute2/include/uapi/linux/net_namespace.h`
- **Purpose/role:** RTM NSID message attribute IDs for namespace ID translation/query.
- **Key symbols/config:** `NETNSA_*`, `NETNSA_NSID_NOT_ASSIGNED`.
- **Dependencies/integration/risk notes:** Used with rtnetlink NSID operations; risks are namespace-target confusion and sentinel handling.

## `sources/base-system/iproute2/include/uapi/linux/net_shaper.h`
- **Purpose/role:** Auto-generated generic-netlink API for hierarchical network shaper objects/capabilities.
- **Key symbols/config:** `NET_SHAPER_FAMILY_NAME`, scope/metric enums, handle/caps attrs, `NET_SHAPER_CMD_*`.
- **Dependencies/integration/risk notes:** Spec-driven API; nested handle semantics (`scope` + `id`) are central integration points. Risk: capability discovery must precede assumptions about supported knobs.

## `sources/base-system/iproute2/include/uapi/linux/netconf.h`
- **Purpose/role:** Netconf rtnetlink message/attribute definitions for per-interface/global network config toggles.
- **Key symbols/config:** `netconfmsg`, `NETCONFA_*`, all/default ifindex sentinels.
- **Dependencies/integration/risk notes:** Used for forwarding/rp_filter/etc reporting/control; risk is confusion between “all”, “default”, and concrete ifindex targets.

## `sources/base-system/iproute2/include/uapi/linux/netdevice.h`
- **Purpose/role:** High-level netdevice UAPI constants and aggregate includes for interface/link definitions.
- **Key symbols/config:** `MAX_ADDR_LEN`, name assignment types (`NET_NAME_*`), media/port enums, address assignment types (`NET_ADDR_*`).
- **Dependencies/integration/risk notes:** Pulls in `if.h`, `if_packet.h`, `if_link.h`; central include hub. Risk: indirect include side effects and assumptions about address length limits.

## `sources/base-system/iproute2/include/uapi/linux/netfilter.h`
- **Purpose/role:** Netfilter core verdicts, hook namespaces, protocol families, and generic address union.
- **Key symbols/config:** `NF_*` verdict macros, verdict bit packing (`NF_VERDICT_QMASK`), `nf_inet_hooks`, `NFPROTO_*`, `union nf_inet_addr`.
- **Dependencies/integration/risk notes:** Shared by IPv4/IPv6/netdev/bridge filtering UAPIs. Risk: packed verdict encoding and queue/errno overloading semantics.

## `sources/base-system/iproute2/include/uapi/linux/netfilter_ipv4.h`
- **Purpose/role:** IPv4-specific netfilter hook IDs and hook priority ordering.
- **Key symbols/config:** `NF_IP_*`, `nf_ip_hook_priorities`, `SO_ORIGINAL_DST`.
- **Dependencies/integration/risk notes:** Extends netfilter core; ordering is behavior-critical for conntrack/NAT/filter interactions.

## `sources/base-system/iproute2/include/uapi/linux/netfilter_ipv6.h`
- **Purpose/role:** IPv6-specific netfilter hook IDs and priority ordering.
- **Key symbols/config:** `NF_IP6_*`, `nf_ip6_hook_priorities`.
- **Dependencies/integration/risk notes:** Mirrors IPv4 structure with IPv6 pipeline specifics; priority misuse can alter packet processing semantics.

## `sources/base-system/iproute2/include/uapi/linux/netlink.h`
- **Purpose/role:** Foundational netlink ABI: protocol IDs, message headers/flags/macros, attribute format, mmap rings, policy metadata enums.
- **Key symbols/config:** `nlmsghdr`, `nlattr`, `NLM_F_*`, `NLMSG_*` macros, `NLA_*` macros/flags, `nlmsgerr` attrs, `netlink_attribute_type`.
- **Dependencies/integration/risk notes:** Core dependency for nearly all rtnetlink/genl APIs. Highest risk area: alignment/length arithmetic and strict attr parsing rules.

## `sources/base-system/iproute2/include/uapi/linux/netlink_diag.h`
- **Purpose/role:** Sock-diag interface for netlink socket introspection.
- **Key symbols/config:** `netlink_diag_req/msg`, ring info structs, `NDIAG_SHOW_*`, diag attrs/flags.
- **Dependencies/integration/risk notes:** Built atop sock_diag; useful for debugging netlink consumers. Risk: deprecated flags and partial kernel support across versions.

## `sources/base-system/iproute2/include/uapi/linux/nexthop.h`
- **Purpose/role:** Nexthop object/group rtnetlink UAPI, including resilient group controls and stats.
- **Key symbols/config:** `nhmsg`, `nexthop_grp`, `NHA_*` attrs, resilient group/bucket attrs, op flags and group stats enums.
- **Dependencies/integration/risk notes:** Integrates with route resolution and optional HW stats/offload paths. Risk: nested group semantics (weights, resilient timers) and mode-dependent attr validity.

## `sources/base-system/iproute2/include/uapi/linux/packet_diag.h`
- **Purpose/role:** Sock-diag UAPI for AF_PACKET sockets and ring/fanout/filter diagnostics.
- **Key symbols/config:** `packet_diag_req/msg`, `PACKET_SHOW_*`, `PACKET_DIAG_*` attrs, info/mclist/ring structs.
- **Dependencies/integration/risk notes:** Complements `if_packet.h`; risk is version/feature mismatch when interpreting diagnostic attrs.

## `sources/base-system/iproute2/include/uapi/linux/param.h`
- **Purpose/role:** Thin wrapper exposing architecture-specific parameter constants.
- **Key symbols/config:** includes `<asm/param.h>`.
- **Dependencies/integration/risk notes:** Simple include indirection; portability depends on arch header definitions.

## `sources/base-system/iproute2/include/uapi/linux/pfkeyv2.h`
- **Purpose/role:** RFC2367 PF_KEY v2 ABI definitions for key management/security association messaging.
- **Key symbols/config:** `sadb_*` message/extension structs (packed), `SADB_*` message/alg/extension enums/constants, NAT-T and policy extensions.
- **Dependencies/integration/risk notes:** Strict wire ABI with fixed sizes/comments; any layout/packing drift is breaking. High complexity and legacy breadth increase parser robustness requirements.

## `sources/base-system/iproute2/include/uapi/linux/pkt_cls.h`
- **Purpose/role:** Traffic-control classifier/action UAPI (filters, actions, match keys, and per-classifier attribute trees).
- **Key symbols/config:** action enums/flags (`TCA_ACT_*`, `TC_ACT_*`), classifier sections (`u32`, `route`, `flower`, `bpf`, `matchall`, ematch), many nested attr IDs.
- **Dependencies/integration/risk notes:** Depends on `pkt_sched.h`; central to `tc` and hardware offload control. Risk: very large attribute space with mode-specific constraints and offload flag interactions.

## `sources/base-system/iproute2/include/uapi/linux/pkt_sched.h`
- **Purpose/role:** Traffic-control qdisc/scheduler UAPI for queueing algorithms and their parameters/stats.
- **Key symbols/config:** generic handles (`TC_H_*`), ratespec/estimator, and extensive qdisc attrs/structs (TBF/RED/HTB/NETEM/FQ/FQ_CODEL/CAKE/TAPRIO/ETS/etc).
- **Dependencies/integration/risk notes:** Core ABI for `tc qdisc`; many fixed-point/time-unit conventions and per-qdisc nested schemas. Risk: unit confusion (bytes/packets/us/ns), handle semantics, and versioned option structs.

## `sources/base-system/iproute2/include/uapi/linux/posix_types.h`
- **Purpose/role:** Kernel-side POSIX-compatible base type definitions for userspace UAPI.
- **Key symbols/config:** `__FD_SETSIZE`, `__kernel_fd_set`, `__kernel_sighandler_t`, `__kernel_key_t`, arch import via `<asm/posix_types.h>`.
- **Dependencies/integration/risk notes:** Fundamental type layer; ABI-sensitive typedef sizes and arch coupling are primary considerations.

