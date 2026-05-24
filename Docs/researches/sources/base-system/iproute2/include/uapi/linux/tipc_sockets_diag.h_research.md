# Research: sources/base-system/iproute2/include/uapi/linux/tipc_sockets_diag.h

Source group: `group-003327-3e8b4293ca18`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/iproute2/include/uapi/linux/ppp_defs.h`
- **Purpose:** UAPI constants/structs for PPP framing, protocol IDs, NP handling modes, and PPP/VJ/compression stats.
- **Key symbols:** `PPP_HDRLEN`, `PPP_PROTOCOL()`, protocol IDs (`PPP_IP`, `PPP_LCP`, `PPP_CHAP`, etc.), `enum NPmode`, `struct pppstat/vjstat/compstat`, `ppp_idle{,32,64}`.
- **Dependencies & integration:** Uses `linux/types.h`; consumed by PPP kernel/userspace tooling for packet parsing, counters, and ioctl data layouts.
- **Risks / study notes:** ABI-sensitive struct layouts; mixed legacy naming/typos (`ppp_ioctects`); `PPP_CCP` and `PPP_MPLSCP` share `0x80fd` (intentional historical overlap, easy to misread).

### `sources/base-system/iproute2/include/uapi/linux/rpl.h`
- **Purpose:** Defines IPv6 RPL Source Routing Header wire layout.
- **Key symbols:** `struct ipv6_rpl_sr_hdr`, bitfields (`cmpri/cmpre/pad`), flexible segment payload aliases `rpl_segaddr`, `rpl_segdata`.
- **Dependencies & integration:** Depends on endian macros and `in6_addr`; used by RPL-SR packet construction/parsing paths.
- **Risks / study notes:** Packed bitfields are endian-sensitive; parsing code must honor `hdrlen` and compressed-address semantics.

### `sources/base-system/iproute2/include/uapi/linux/rpl_iptunnel.h`
- **Purpose:** Netlink attribute IDs and size helper for RPL SRH tunnel encapsulation.
- **Key symbols:** `RPL_IPTUNNEL_SRH`, `RPL_IPTUNNEL_SRH_SIZE(srh)`.
- **Dependencies & integration:** Used with RPL tunnel netlink attrs in route/tunnel config.
- **Risks / study notes:** `hdrlen` is in 8-byte units-minus-one; incorrect size math causes malformed attributes.

### `sources/base-system/iproute2/include/uapi/linux/rtnetlink.h`
- **Purpose:** Core RTNETLINK UAPI for links, addrs, routes, neigh, tc, nexthops, tunnel ops, multicast groups.
- **Key symbols:** `RTM_*` message IDs, `struct rtattr/rtmsg/rtnexthop/ifinfomsg/tcmsg`, `RTA_*`/`RTNH_*` macros, `RTNLGRP_*`.
- **Dependencies & integration:** Depends on netlink/if/neigh headers; foundational for `iproute2` message encoding/decoding.
- **Risks / study notes:** Heavy ABI surface; wrong alignment (`RTA_ALIGN`, `RTNH_ALIGN`) or payload walking is a common parser bug source.

### `sources/base-system/iproute2/include/uapi/linux/sctp.h`
- **Purpose:** Full SCTP sockets API/UAPI: socket options, ancillary types, notifications, association/address/stream controls.
- **Key symbols:** `SCTP_*` sockopts, `sctp_sndinfo/rcvinfo/prinfo`, `union sctp_notification`, many event structs/enums.
- **Dependencies & integration:** Uses `linux/types.h`, `linux/socket.h`; shared contract with kernel SCTP stack and userspace libs/tools.
- **Risks / study notes:** Very large, versioned ABI; packed/aligned structs and flexible arrays must be handled carefully across 32/64-bit userspace.

### `sources/base-system/iproute2/include/uapi/linux/seg6.h`
- **Purpose:** SRv6 Segment Routing Header and TLV definitions.
- **Key symbols:** `struct ipv6_sr_hdr`, `SR6_FLAG1_*`, TLV types (`SR6_TLV_*`), `struct sr6_tlv`.
- **Dependencies & integration:** Depends on `in6_addr`; used in SRv6 encapsulation/decapsulation control paths.
- **Risks / study notes:** Segment list and `hdrlen` unit handling are critical; TLV parsing must be bounds-checked.

### `sources/base-system/iproute2/include/uapi/linux/seg6_genl.h`
- **Purpose:** Generic Netlink family/commands/attrs for SRv6 HMAC and tunnel source management.
- **Key symbols:** `SEG6_GENL_NAME`, `SEG6_CMD_*`, `SEG6_ATTR_*`.
- **Dependencies & integration:** Generic netlink control-plane contract for SRv6 runtime config.
- **Risks / study notes:** Attr type/length mismatches can silently fail command handling.

### `sources/base-system/iproute2/include/uapi/linux/seg6_hmac.h`
- **Purpose:** SRv6 HMAC TLV data model and algorithm IDs.
- **Key symbols:** `SEG6_HMAC_SECRET_LEN`, `SEG6_HMAC_FIELD_LEN`, `struct sr6_tlv_hmac`, `SEG6_HMAC_ALGO_*`.
- **Dependencies & integration:** Builds on `seg6.h`; used by SEG6 genl commands for keying/auth config.
- **Risks / study notes:** Fixed-size HMAC field vs algorithm choice must stay consistent with kernel validation.

### `sources/base-system/iproute2/include/uapi/linux/seg6_iptunnel.h`
- **Purpose:** SRv6 tunnel netlink attrs, encapsulation container, modes.
- **Key symbols:** `SEG6_IPTUNNEL_SRH/SRC`, `struct seg6_iptunnel_encap`, `SEG6_IPTUN_ENCAP_SIZE`, mode enums.
- **Dependencies & integration:** Couples route/tunnel netlink payloads to SRH format.
- **Risks / study notes:** Flexible-array size computation and mode semantics (inline vs encap variants) are easy misconfiguration points.

### `sources/base-system/iproute2/include/uapi/linux/seg6_local.h`
- **Purpose:** SRv6 local behavior (`End*`) netlink attrs/actions, counters, flavors.
- **Key symbols:** `SEG6_LOCAL_ACTION_*`, `SEG6_LOCAL_CNT_*`, `SEG6_LOCAL_FLV_*`, BPF sub-attrs.
- **Dependencies & integration:** Used by route entries with `encap seg6local`; key for SRv6 endpoint behaviors.
- **Risks / study notes:** Action-specific required attrs differ; flavor fields (e.g., `NEXT_CSID`) require strict bit-width interpretation.

### `sources/base-system/iproute2/include/uapi/linux/snmp.h`
- **Purpose:** Enumerated indices for kernel SNMP/MIB counters across IP/ICMP/TCP/UDP/Linux/XFRM/TLS.
- **Key symbols:** `IPSTATS_MIB_*`, `TCP_MIB_*`, `LINUX_MIB_*`, etc.
- **Dependencies & integration:** Index contract for procfs/netlink stats exposure and userspace decoders.
- **Risks / study notes:** Index ordering is ABI-like; reordering would break readers. Comments note fast-path cacheline grouping.

### `sources/base-system/iproute2/include/uapi/linux/sock_diag.h`
- **Purpose:** Base socket-diagnostic request/enum definitions and memory info indices.
- **Key symbols:** `SOCK_DIAG_BY_FAMILY`, `SOCK_DESTROY`, `struct sock_diag_req`, `SK_MEMINFO_*`, BPF storage enums.
- **Dependencies & integration:** Shared base for family-specific diag headers (unix/tipc/vsock/xdp).
- **Risks / study notes:** Contains `SK_DIAB_BPF_STORAGE_REP_MAX` typo-like macro name; consumers must match exported symbol exactly.

### `sources/base-system/iproute2/include/uapi/linux/socket.h`
- **Purpose:** Minimal kernel socket UAPI types/constants (`__kernel_sockaddr_storage`, buffer lock flags).
- **Key symbols:** `_K_SS_MAXSIZE`, `__kernel_sa_family_t`, `SOCK_*BUF_LOCK`, `SOCK_TXREHASH_*`.
- **Dependencies & integration:** Included by many protocol headers; provides ABI-stable sockaddr storage.
- **Risks / study notes:** Anonymous union/struct alignment behavior matters for cross-language bindings.

### `sources/base-system/iproute2/include/uapi/linux/sockios.h`
- **Purpose:** Socket/network ioctl number definitions, including timestamp ioctls and legacy interface controls.
- **Key symbols:** `SIOCGSTAMP{,NS}`, `SIOC*IF*`, `SIOCETHTOOL`, `SIOCBOND*`, `SIOCBR*`.
- **Dependencies & integration:** Pulls arch-specific ioctl base definitions from `asm/sockios.h`.
- **Risks / study notes:** 32-bit vs 64-bit `timeval/timespec` ioctl selection logic is compatibility-critical.

### `sources/base-system/iproute2/include/uapi/linux/stddef.h`
- **Purpose:** Kernel UAPI helper macros for inline, struct-grouping, flexible arrays, and counted-by annotations.
- **Key symbols:** `__struct_group`, `__DECLARE_FLEX_ARRAY`, `__counted_by*`, `__kernel_nonstring`.
- **Dependencies & integration:** Included by other UAPI headers to express layout and safer flexible-array semantics.
- **Risks / study notes:** C vs C++ macro behavior diverges intentionally; bindings generators may mis-handle these helpers.

### `sources/base-system/iproute2/include/uapi/linux/sysinfo.h`
- **Purpose:** `struct sysinfo` ABI and load scaling constant for system memory/load reporting.
- **Key symbols:** `SI_LOAD_SHIFT`, `struct sysinfo` fields (`loads`, `totalram`, `mem_unit`, padding).
- **Dependencies & integration:** Used by `sysinfo(2)` userspace/kernel boundary.
- **Risks / study notes:** Legacy padding field `_f[...]` must remain stable for old libc expectations.

### `sources/base-system/iproute2/include/uapi/linux/tcp.h`
- **Purpose:** TCP wire header, socket options, TCP_INFO telemetry structs, MD5/AO auth structures, repair/zerocopy APIs.
- **Key symbols:** `struct tcphdr`, `TCP_FLAG_*`, `TCP_*` sockopts, `struct tcp_info`, `tcp_md5sig`, `tcp_ao_*`.
- **Dependencies & integration:** Uses `types`, byteorder, socket storage; central for TCP getsockopt/setsockopt and diagnostics.
- **Risks / study notes:** Endian bitfields and large evolving structs are ABI-sensitive; AO/MD5 key structs require exact alignment/length handling.

### `sources/base-system/iproute2/include/uapi/linux/tcp_metrics.h`
- **Purpose:** Generic netlink interface for cached per-destination TCP metrics.
- **Key symbols:** `TCP_METRICS_GENL_NAME`, metric index enums, attrs (`TCP_METRICS_ATTR_*`), commands (`GET/DEL`).
- **Dependencies & integration:** Netlink control interface for reading/flushing TCP metrics cache.
- **Risks / study notes:** Includes historical typo `REODERING` in attr enum name; must preserve for ABI compatibility.

### `sources/base-system/iproute2/include/uapi/linux/tipc.h`
- **Purpose:** TIPC socket/addressing UAPI, service publication/subscription/event model, socket opts, legacy helpers.
- **Key symbols:** `sockaddr_tipc`, `tipc_subscr/event`, `TIPC_*` service/scope/options, crypto key structs.
- **Dependencies & integration:** Includes `sockios.h`; consumed by TIPC socket applications and control utilities.
- **Risks / study notes:** Mix of modern and deprecated APIs/macros; userspace should prefer non-deprecated paths where possible.

### `sources/base-system/iproute2/include/uapi/linux/tipc_netlink.h`
- **Purpose:** TIPC v2 generic netlink command and attribute taxonomy for bearer/link/node/net/monitor/socket management.
- **Key symbols:** `TIPC_GENL_V2_NAME`, `TIPC_NL_*` commands, many nested `TIPC_NLA_*` enums.
- **Dependencies & integration:** Control-plane schema for `tipc` netlink tooling.
- **Risks / study notes:** Deep nesting demands strict attr-policy parsing; typo in comment (`propreties`) is non-functional.

### `sources/base-system/iproute2/include/uapi/linux/tipc_sockets_diag.h`
- **Purpose:** AF_TIPC sock_diag request structure.
- **Key symbols:** `struct tipc_sock_diag_req`.
- **Dependencies & integration:** Extends `sock_diag` infra for querying TIPC sockets.
- **Risks / study notes:** Minimal ABI; reserved/pad fields must be zeroed by clients.

### `sources/base-system/iproute2/include/uapi/linux/tls.h`
- **Purpose:** Kernel TLS ULP socket options, version/cipher IDs, crypto context structs, info attrs.
- **Key symbols:** `TLS_TX/TLS_RX`, `TLS_1_2_VERSION`, `TLS_CIPHER_*`, `struct tls_crypto_info` and per-cipher structs.
- **Dependencies & integration:** Used with `SOL_TLS` sockopts for kTLS configuration and telemetry.
- **Risks / study notes:** Per-cipher struct shape must match negotiated suite/version; wrong `rec_seq`/key sizes break record processing.

### `sources/base-system/iproute2/include/uapi/linux/typelimits.h`
- **Purpose:** Kernel-exported integer limit macros.
- **Key symbols:** `__KERNEL_INT_MAX`, `__KERNEL_INT_MIN`.
- **Dependencies & integration:** Lightweight compatibility helper.
- **Risks / study notes:** Minimal surface; intended for internal/uapi consistency, not full libc limits replacement.

### `sources/base-system/iproute2/include/uapi/linux/types.h`
- **Purpose:** Fundamental Linux UAPI type layer and endian/bitwise-qualified aliases.
- **Key symbols:** `__le16/__be16/...`, `__sum16`, `__aligned_u64` family, optional `__s128/__u128`.
- **Dependencies & integration:** Pulls `asm/types.h` and `posix_types`; foundational include for nearly all UAPI headers.
- **Risks / study notes:** `__bitwise` qualifiers rely on sparse/static analysis; bindings often drop this semantic information.

### `sources/base-system/iproute2/include/uapi/linux/udp.h`
- **Purpose:** UDP header and UDP socket option / encapsulation-type constants.
- **Key symbols:** `struct udphdr`, `UDP_ENCAP`, `UDP_SEGMENT`, `UDP_GRO`, `UDP_ENCAP_*`.
- **Dependencies & integration:** Used by UDP stack controls and tunnel encapsulation configuration.
- **Risks / study notes:** Option IDs are stable ABI; note mixed naming includes `TCP_ENCAP_ESPINTCP` in UDP encaps block (historical xfrm crossover).

### `sources/base-system/iproute2/include/uapi/linux/unix_diag.h`
- **Purpose:** AF_UNIX socket diagnostics request/response and attribute IDs.
- **Key symbols:** `unix_diag_req/msg`, `UDIAG_SHOW_*`, `UNIX_DIAG_*` attrs, `unix_diag_vfs/rqlen`.
- **Dependencies & integration:** Netlink diag interface for `ss`-style UNIX socket introspection.
- **Risks / study notes:** Optional attrs gated by `udiag_show`; parser must handle absent attrs robustly.

### `sources/base-system/iproute2/include/uapi/linux/veth.h`
- **Purpose:** VETH-specific netlink info attr enum.
- **Key symbols:** `VETH_INFO_PEER`.
- **Dependencies & integration:** Used under linkinfo/data nesting for veth peer creation/introspection.
- **Risks / study notes:** Tiny ABI surface; correct nesting with `ifinfomsg` attrs matters.

### `sources/base-system/iproute2/include/uapi/linux/virtio_config.h`
- **Purpose:** Virtio core device status bits and transport/global feature IDs.
- **Key symbols:** `VIRTIO_CONFIG_S_*`, `VIRTIO_F_VERSION_1`, `VIRTIO_F_ACCESS_PLATFORM`, ring/notification/admin-vq flags.
- **Dependencies & integration:** Base contract for all virtio devices and transports.
- **Risks / study notes:** Some bits have legacy polarity/semantics (`ACCESS_PLATFORM`); negotiation logic must respect legacy guards.

### `sources/base-system/iproute2/include/uapi/linux/virtio_ids.h`
- **Purpose:** Virtio device and transitional device ID registry.
- **Key symbols:** `VIRTIO_ID_*`, `VIRTIO_TRANS_ID_*`.
- **Dependencies & integration:** Device identification across virtio bus/probing/userspace tooling.
- **Risks / study notes:** IDs are protocol registry values; collisions or reinterpretation are not permissible.

### `sources/base-system/iproute2/include/uapi/linux/virtio_net.h`
- **Purpose:** Virtio-net feature bits, config structs, virtqueue headers, control-VQ command payloads, RSS/hash/stats schemas.
- **Key symbols:** `VIRTIO_NET_F_*`, `struct virtio_net_config`, `virtio_net_hdr_v1*`, `VIRTIO_NET_CTRL_*` classes/commands.
- **Dependencies & integration:** Builds on virtio core/types + ethernet types; central ABI for guest/host virtio-net interoperability.
- **Risks / study notes:** Extensive feature-conditional layout differences (legacy vs modern, hash/tunnel extensions); strict packing and endianness required.

### `sources/base-system/iproute2/include/uapi/linux/virtio_types.h`
- **Purpose:** Virtio-endian abstract integer types.
- **Key symbols:** `__virtio16/__virtio32/__virtio64`.
- **Dependencies & integration:** Wraps `linux/types.h`; used by virtio headers to model legacy/native vs modern little-endian access.
- **Risks / study notes:** Semantics depend on negotiated virtio mode; tooling must not assume plain LE always.

### `sources/base-system/iproute2/include/uapi/linux/vm_sockets_diag.h`
- **Purpose:** AF_VSOCK socket diag request/response ABI.
- **Key symbols:** `vsock_diag_req`, `vsock_diag_msg`.
- **Dependencies & integration:** Netlink-based vsock introspection similar to other `sock_diag` families.
- **Risks / study notes:** Reserved fields documented as zero; state bitmap uses TCP state constants semantics.

### `sources/base-system/iproute2/include/uapi/linux/wwan.h`
- **Purpose:** WWAN link netlink attribute IDs.
- **Key symbols:** `IFLA_WWAN_LINK_ID`.
- **Dependencies & integration:** Used in rtnetlink link attributes for WWAN interfaces.
- **Risks / study notes:** Minimal interface; future attr additions should preserve enum ordering rules.

### `sources/base-system/iproute2/include/uapi/linux/xdp_diag.h`
- **Purpose:** XDP socket (`AF_XDP`) diagnostic request/response and optional detail attrs.
- **Key symbols:** `xdp_diag_req/msg`, `XDP_SHOW_*`, `XDP_DIAG_*`, `xdp_diag_umem/stats`.
- **Dependencies & integration:** `sock_diag`-style introspection for XDP sockets, rings, UMEM, and counters.
- **Risks / study notes:** Optional sections gated by `xdiag_show`; consumers must handle partial responses and evolving attrs.

### `sources/base-system/iproute2/include/uapi/linux/xfrm.h`
- **Purpose:** IPsec/XFRM UAPI: SA/policy identifiers, lifetimes, algorithms, replay state, netlink messages and attrs.
- **Key symbols:** `xfrm_id/selector/usersa_info/userpolicy_info`, `XFRM_MSG_*`, `XFRMA_*`, `XFRM_MODE_*`, groups.
- **Dependencies & integration:** Depends on IPv6/types/stddef helpers; backbone ABI for `ip xfrm` and key management daemons.
- **Risks / study notes:** Explicitly size-stable structs; any parser/encoder must honor strict netlink attr typing, alignment, and mode/flag semantics.

