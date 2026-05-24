# Research: sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/nl/xfrm_monitor_linux.go

Source group: `group-035524-85df2ee421c0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/nl/addr_linux.go`
- **Purpose:** Low-level wrappers for netlink address structs (`ifaddrmsg`, `ifa_cacheinfo`) with binary (de)serialization.
- **Important symbols/config:** `IfAddrmsg`, `IfaCacheInfo`, `NewIfAddrmsg`, `Deserialize*`, `Serialize`, `Len`; sizes from `unix.SizeofIfAddrmsg` / `unix.SizeofIfaCacheinfo`.
- **Dependencies:** `golang.org/x/sys/unix`, `unsafe`.
- **Integration role:** Used when building/parsing RTM address messages in higher-level link/addr APIs.
- **Risks:** Unsafe zero-copy casts require correctly sized buffers; no explicit length checks beyond slice bounds usage.
- **Study notes:** Pattern here (wrapper + `Serialize/Deserialize/Len`) repeats across most `nl` structs.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/nl/bridge_linux.go`
- **Purpose:** Bridge/VLAN netlink constants and compact VLAN/tunnel structs.
- **Important symbols/config:** `BRIDGE_FLAGS_*`, `IFLA_BRIDGE_*`, `BRIDGE_VLAN_INFO_*`, `BridgeVlanInfo`, `TunnelInfo`, `RTEXT_FILTER_*`; helpers `PortVID`, `EngressUntag`, `Serialize`.
- **Dependencies:** `fmt`, `unsafe`.
- **Integration role:** Encodes bridge AF_SPEC nested attrs (especially VLAN info) for bridge port operations.
- **Risks:** `EngressUntag` name appears misspelled (API legacy risk); unsafe struct casting assumes kernel layout stability.
- **Study notes:** Attribute IDs mirror Linux UAPI; needed when tracing bridge VLAN netlink payloads.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/nl/conntrack_linux.go`
- **Purpose:** Netfilter conntrack protocol constants and base nfnetlink header struct.
- **Important symbols/config:** `SizeofNfgenmsg`, many `CTA_*`/`IPCTNL_*` enums, TCP conntrack states, `Nfgenmsg`, `L4ProtoMap`.
- **Dependencies:** `unsafe`.
- **Integration role:** Shared numeric contract for conntrack message construction/parsing elsewhere in netlink package.
- **Risks:** Large constant surface can drift versus newer kernel headers; endian-sensitive fields (e.g., `ResId` big-endian).
- **Study notes:** This file is mostly protocol vocabulary; only concrete data type here is `Nfgenmsg`.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/nl/devlink_linux.go`
- **Purpose:** Devlink generic-netlink command/attribute/constants mirror.
- **Important symbols/config:** `GENL_DEVLINK_NAME/VERSION`, `DEVLINK_CMD_*`, `DEVLINK_ATTR_*`, eswitch modes, port flavours/types, param types/cmodes.
- **Dependencies:** None.
- **Integration role:** Defines IDs needed by devlink request/response handling in higher layers.
- **Risks:** Static IDs can become stale if kernel UAPI expands and callers expect newer attributes.
- **Study notes:** Pure constants file; no encoding logic.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/nl/genetlink_linux.go`
- **Purpose:** Generic-netlink core/GTP constants plus generic message header serialization.
- **Important symbols/config:** `Genlmsg` (`Command`, `Version`), `GENL_ID_CTRL`, `GENL_CTRL_ATTR_*`, `GENL_GTP_*`.
- **Dependencies:** `unsafe`.
- **Integration role:** Used as header payload for generic-netlink families (ctrl lookup, GTP ops, etc.).
- **Risks:** `SizeofGenlmsg=4` despite struct exposing 2 bytes relies on padding/layout assumptions.
- **Study notes:** Combines generic control family and specific GTP family constants in one place.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/nl/ip6tnl_linux.go`
- **Purpose:** IPv6 lightweight tunnel attribute IDs.
- **Important symbols/config:** `LWTUNNEL_IP6_*`, `__LWTUNNEL_IP6_MAX`.
- **Dependencies:** None.
- **Integration role:** Attribute key definitions for LWT encap route attrs.
- **Risks:** Minimal file; correctness depends entirely on matching kernel UAPI values.
- **Study notes:** No logic, only identifiers.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/nl/ipset_linux.go`
- **Purpose:** Ipset netlink protocol constants, error mapping, and command flag policy.
- **Important symbols/config:** `IPSET_CMD_*`, `IPSET_ATTR_*`, `IPSET_FLAG_*`, `IPSET_ERR_*`, `IPSetError.Error()`, `GetIpsetFlags`.
- **Dependencies:** `strconv`, `golang.org/x/sys/unix`.
- **Integration role:** Centralizes wire IDs and required netlink header flags per ipset command.
- **Risks:** `GetIpsetFlags` default `0` can hide unknown-command misuse; protocol constants fixed to v6.
- **Study notes:** Good entry point for understanding ipset request types and kernel error semantics.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/nl/link_linux.go`
- **Purpose:** Massive link-layer UAPI constant map plus SR-IOV VF/XDP struct encoders.
- **Important symbols/config:** Large `IFLA_*` families (VLAN, VXLAN, GRE, bridge, bond, tunnel, XDP, etc.), VF structs (`VfMac`, `VfVlanInfo`, `VfStats`, `VfRate`...), `DeserializeVfVlanList`.
- **Dependencies:** `bytes`, `encoding/binary`, `fmt`, `unsafe`; internal `ParseRouteAttr`, `NativeEndian`.
- **Integration role:** Shared foundational definitions for virtually all link create/update/list operations.
- **Risks:** Very broad constant surface can drift; many unsafe casts; mixed endianness handling (`VlanProto` big-endian) is easy to misuse.
- **Study notes:** Treat as reference catalog; follow specific constants by link type when debugging payloads.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/nl/lwt_linux.go`
- **Purpose:** LWT BPF attribute IDs and limits.
- **Important symbols/config:** `LWT_BPF_*`, `LWT_BPF_PROG_*`, `LWT_BPF_MAX_HEADROOM`.
- **Dependencies:** None.
- **Integration role:** Used when attaching BPF programs to lightweight tunnel actions.
- **Risks:** Pure constants; no runtime guards.
- **Study notes:** Small but essential for route encap with BPF.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/nl/mpls_linux.go`
- **Purpose:** Encode/decode MPLS label stacks for route attrs.
- **Important symbols/config:** `EncodeMPLSStack`, `DecodeMPLSStack`, bit shifts `MPLS_LS_LABEL_SHIFT`, `MPLS_LS_S_SHIFT`.
- **Dependencies:** `encoding/binary`.
- **Integration role:** Converts user label arrays to wire format (`RTA_ENCAP` MPLS) and back.
- **Risks:** `DecodeMPLSStack` returns `nil` on invalid length without error detail; BOS handling stops early.
- **Study notes:** Straightforward bit-packing logic, good for validating captured MPLS attr bytes.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/nl/nl_linux.go`
- **Purpose:** Core netlink transport/request framework for Linux.
- **Important symbols/config:** `NetlinkRequest`, `RtAttr`, `NetlinkSocket`, `Execute/ExecuteIter`, `ParseRouteAttr`, endian helpers, namespace helpers, timeout and ext-ack toggles.
- **Dependencies:** stdlib networking/syscall primitives, `github.com/vishvananda/netns`, `golang.org/x/sys/unix`, `unsafe`, `sync/atomic`.
- **Integration role:** Backbone used by all higher-level route/link/xfrm/conntrack modules to send/receive netlink messages.
- **Risks:** Threading/sequence correctness with shared sockets; callback in `ExecuteIter` must not recurse into netlink API; unsafe parsing and manual attr walking; partial-dump semantics (`ErrDumpInterrupted`) require caller awareness.
- **Study notes:** Most important file for behavior; understand request serialization, receive loop validation (`pid/seq/type`), and ext-ack parsing.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/nl/nl_unspecified.go`
- **Purpose:** Non-Linux stub build target.
- **Important symbols/config:** empty `SupportedNlFamilies`, `NativeEndian() nil`.
- **Dependencies:** `encoding/binary`.
- **Integration role:** Satisfies package compile on unsupported OSes.
- **Risks:** Any runtime use on non-Linux would break quickly (nil endianness).
- **Study notes:** Build-tag guard (`!linux`) indicates Linux-only functional support.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/nl/parse_attr_linux.go`
- **Purpose:** Generic rtattr parser with nested traversal helpers.
- **Important symbols/config:** `Attribute`, `ParseAttributes` (channel-based), `PrintAttributes`, `Uint32`/`Uint64` honoring `NLA_F_NET_BYTEORDER`.
- **Dependencies:** `encoding/binary`, `fmt`, `log`; uses `NativeEndian`, `rtaAlignOf`, `NLA_*`.
- **Integration role:** Debug/utility parser for netlink attribute blobs outside strict typed parsers.
- **Risks:** Spawns goroutine per parse call; malformed input logs and truncates silently rather than returning error.
- **Study notes:** Helpful for ad-hoc inspection of unknown nested attrs.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/nl/rdma_link_linux.go`
- **Purpose:** RDMA netlink command/attribute constants.
- **Important symbols/config:** `RDMA_NL_*`, `RDMA_NLDEV_CMD_*`, `RDMA_NLDEV_ATTR_*`.
- **Dependencies:** None.
- **Integration role:** ID mapping for RDMA device/link/stat operations via netlink.
- **Risks:** Constant-only file can lag kernel expansions.
- **Study notes:** Includes both device/port metadata and hwcounter attr IDs.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/nl/route_linux.go`
- **Purpose:** Route message structs (`rtmsg`, nexthop, rtgenmsg) and serializers.
- **Important symbols/config:** `RtMsg`, `NewRtMsg`, `NewRtDelMsg`, `RtNexthop` with child attrs, `RtGenMsg`.
- **Dependencies:** `golang.org/x/sys/unix`, `unsafe`.
- **Integration role:** Core payload types for route add/del/list and multipath nexthop encoding.
- **Risks:** Unsafe casts; nexthop child alignment correctness critical for kernel parse.
- **Study notes:** `RtNexthop.Len/Serialize` pattern mirrors nested attr composition used elsewhere.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/nl/seg6_linux.go`
- **Purpose:** SRv6 Segment Routing Header (SRH) encode/decode utilities.
- **Important symbols/config:** `IPv6SrHdr`, `EncodeSEG6Encap`, `DecodeSEG6Encap`, `EncodeSEG6Srh`, `DecodeSEG6Srh`, `SEG6_IPTUN_MODE_*`.
- **Dependencies:** `errors`, `fmt`, `net`; uses `NativeEndian`, `IPV6_SRCRT_TYPE_4`.
- **Integration role:** Builds/reads SRv6 route encapsulation attributes for seg6/seg6local route operations.
- **Risks:** Assumes caller provides valid 16-byte IPv6 segments; limited validation of header semantics beyond length.
- **Study notes:** Distinguish two formats: encap includes leading `mode` u32, bare SRH does not.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/nl/seg6local_linux.go`
- **Purpose:** seg6local parameter/action constants plus action-to-string helper.
- **Important symbols/config:** `SEG6_LOCAL_*` attrs, `SEG6_LOCAL_ACTION_*`, `SEG6LocalActionString`.
- **Dependencies:** None.
- **Integration role:** Used to encode local SRv6 behaviors (End, End.X, End.DX4, End.BPF, etc.).
- **Risks:** `SEG6_LOCAL_MAX` equals `__SEG6_LOCAL_MAX` (not minus one), so callers must follow kernel expectations carefully.
- **Study notes:** Useful lookup for human-readable action names in logs/UI.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/nl/syscall.go`
- **Purpose:** Missing syscall/UAPI constants replicated locally (rules, sock_diag, lwt encap, IPv6 routing header types).
- **Important symbols/config:** `FRA_*`, `FR_ACT_*`, `SOCK_DIAG_BY_FAMILY`, `LWTUNNEL_ENCAP_*`, `IPV6_SRCRT_TYPE_*`.
- **Dependencies:** None.
- **Integration role:** Fills gaps in Go syscall packages for routing rule and tunnel APIs.
- **Risks:** Needs maintenance with kernel header evolution.
- **Study notes:** Pure compatibility shim/constants.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/nl/tc_linux.go`
- **Purpose:** Traffic-control (qdisc/filter/action) UAPI constants and binary struct codecs.
- **Important symbols/config:** Huge set of `TCA_*` enums; structs for `TcMsg`, `TcRateSpec`, `TcNetem*`, `TcHtb*`, `TcU32*`, actions (`TcConnmark`, `TcMirred`, `TcVlan`, `TcPolice`), and `TcPedit` encode helpers.
- **Dependencies:** `bytes`, `encoding/binary`, `fmt`, `net`, `unsafe`, `golang.org/x/sys/unix`; uses core `RtAttr`, endian helpers.
- **Integration role:** Primary low-level serialization layer for tc operations across qdiscs, classifiers, and actions.
- **Risks:** Extremely broad surface, heavy unsafe usage, multiple endian-sensitive fields; pedit offset/header semantics are easy to misconfigure.
- **Study notes:** Focus first on commonly used families (`netem`, `htb`, `u32`, `flower`, `mirred`, `pedit`) when onboarding.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/nl/vdpa_linux.go`
- **Purpose:** vDPA generic-netlink command/attribute constants.
- **Important symbols/config:** `VDPA_GENL_NAME/VERSION`, `VDPA_CMD_*`, `VDPA_ATTR_*`.
- **Dependencies:** None.
- **Integration role:** IDs for management/device/config/stats operations in vdpa modules.
- **Risks:** Constant-only; version mismatch possible as kernel evolves.
- **Study notes:** Includes both mgmtdev and data-plane device attributes.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/nl/xfrm_linux.go`
- **Purpose:** Core XFRM/IPsec message/attribute constants and shared structs (addresses, selectors, lifetimes, IDs, marks).
- **Important symbols/config:** `XFRM_MSG_*`, `XFRMA_*`, `XfrmAddress`, `XfrmSelector`, `XfrmLifetimeCfg/Cur`, `XfrmId`, `XfrmMark`, conversion helpers `ToIP/FromIP/ToIPNet`.
- **Dependencies:** `bytes`, `net`, `unsafe`.
- **Integration role:** Base schema used by xfrm state/policy/monitor request and parse paths.
- **Risks:** IPv4-in-IPv6 mapping assumptions and family/prefix interplay can be subtle; unsafe casts across fixed-size blobs.
- **Study notes:** `XfrmAddress` conversion behavior is key for interpreting kernel-reported selectors.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/nl/xfrm_monitor_linux.go`
- **Purpose:** Struct definition for XFRM expire event payload.
- **Important symbols/config:** `XfrmUserExpire`, `SizeofXfrmUserExpire`.
- **Dependencies:** `unsafe`; embeds `XfrmUsersaInfo`.
- **Integration role:** Used when decoding XFRM monitor notifications (`EXPIRE` events).
- **Risks:** Layout must exactly match kernel event struct; fixed size constant critical.
- **Study notes:** Small adapter file bridging monitor events to existing state info type.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/nl/xfrm_policy_linux.go`
- **Purpose:** XFRM policy netlink structs and serializers.
- **Important symbols/config:** `XfrmUserpolicyId`, `XfrmUserpolicyInfo`, `XfrmUserTmpl`, corresponding size constants.
- **Dependencies:** `unsafe`; relies on types from `xfrm_linux.go`.
- **Integration role:** Encodes/decodes policy CRUD payloads and policy templates.
- **Risks:** Padding fields must remain accurate across architectures/kernel ABI expectations.
- **Study notes:** `Dir`, `Action`, `Flags`, `Share` are compact policy control points to map to higher-level API options.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/nl/xfrm_state_linux.go`
- **Purpose:** XFRM SA/state structs, algorithm blocks, replay state, and serializers.
- **Important symbols/config:** `XfrmUsersaId`, `XfrmUsersaInfo`, `XfrmUserSpiInfo`, `XfrmAlgo*`, `XfrmEncapTmpl`, `XfrmReplayState*`, state flags (`XFRM_STATE_*`, `XFRM_SA_XFLAG_*`).
- **Dependencies:** `unsafe`; depends on base XFRM types.
- **Integration role:** Core binary schema for SA create/update/get/delete and crypto parameter transport.
- **Risks:** Variable-length algo key parsing relies on trusted lengths (`AlgKeyLen`); endian-sensitive SPI/ports; unsafe binary slicing.
- **Study notes:** Distinguish fixed header vs variable key material (`XfrmAlgo`, `XfrmAlgoAuth`, `XfrmAlgoAEAD`) when debugging decode issues.

