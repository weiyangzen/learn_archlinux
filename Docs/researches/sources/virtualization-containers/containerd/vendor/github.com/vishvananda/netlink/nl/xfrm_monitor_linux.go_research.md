# Research: sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/nl/xfrm_monitor_linux.go

Source group: `group-029028-e552d1f13a3a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/nl/addr_linux.go`
- **Purpose:** Thin wrappers for Linux `ifaddrmsg` and `ifa_cacheinfo` netlink payloads, with fixed-size serialize/deserialize helpers.
- **Important symbols/config:** `IfAddrmsg`, `IfaCacheInfo`, `NewIfAddrmsg`, `Deserialize*`, `Serialize`, `Len`; relies on `unix.SizeofIfAddrmsg` and `unix.SizeofIfaCacheinfo`.
- **Dependencies:** `golang.org/x/sys/unix`, `unsafe`.
- **Integration role:** Used by higher-level address add/list/delete calls to encode/decode route netlink messages.
- **Risks/study notes:** Unsafe slice-to-struct casts require correct buffer length/alignment; no explicit bounds checks beyond slicing expression panic behavior.

## `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/nl/bridge_linux.go`
- **Purpose:** Bridge/VLAN-related constants and small structs for AF_SPEC bridge attributes.
- **Important symbols/config:** `BridgeVlanInfo`, `TunnelInfo`, `IFLA_BRIDGE_*`, `BRIDGE_VLAN_INFO_*`, `RTEXT_FILTER_*`; helpers `PortVID`, `EngressUntag`, `Serialize/Deserialize`.
- **Dependencies:** `fmt`, `unsafe`.
- **Integration role:** Supports bridge VLAN configuration parsing/building in link operations.
- **Risks/study notes:** Typo in method name `EngressUntag` (spelling); unsafe fixed-size decode assumes exact 4-byte payload.

## `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/nl/conntrack_linux.go`
- **Purpose:** Netfilter conntrack protocol constants and `nfgenmsg` struct serialization.
- **Important symbols/config:** Many `CTA_*`, `IPCTNL_*`, `TCP_CONNTRACK_*`, `NLA_*` constants; `L4ProtoMap`; `Nfgenmsg`.
- **Dependencies:** `unsafe`.
- **Integration role:** Shared numeric contract for conntrack netlink requests/responses in other package layers.
- **Risks/study notes:** Constant drift risk vs kernel headers; only partial struct/types implemented here (mostly constants).

## `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/nl/devlink_linux.go`
- **Purpose:** Devlink generic-netlink command and attribute constants.
- **Important symbols/config:** `GENL_DEVLINK_NAME/VERSION`, `DEVLINK_CMD_*`, `DEVLINK_ATTR_*`, eswitch modes, port flavours/types, param type/cmode enums.
- **Dependencies:** None.
- **Integration role:** Numeric IDs used by devlink request builders/parsers elsewhere.
- **Risks/study notes:** Pure constants file, so maintenance burden is keeping parity with `uapi/linux/devlink.h`.

## `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/nl/genetlink_linux.go`
- **Purpose:** Generic netlink header (`Genlmsg`) and control/GTP constants.
- **Important symbols/config:** `SizeofGenlmsg`, `GENL_ID_CTRL`, `GENL_CTRL_*`, `GENL_GTP_*`, `Genlmsg` with `Command` and `Version`.
- **Dependencies:** `unsafe`.
- **Integration role:** Base framing for all generic-netlink families (devlink, vdpa, gtp, etc.).
- **Risks/study notes:** `SizeofGenlmsg=4` while struct exposes 2 bytes; padding semantics rely on wire layout assumptions.

## `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/nl/ip6tnl_linux.go`
- **Purpose:** Constants for lightweight tunnel IPv6 encapsulation attributes (`LWTUNNEL_IP6_*`).
- **Important symbols/config:** Attribute IDs including `DST`, `SRC`, `HOPLIMIT`, `TC`, `FLAGS`.
- **Dependencies:** None.
- **Integration role:** Attribute IDs for route/lwtunnel encoding.
- **Risks/study notes:** Only constants; comments indicate some attrs “not implemented” in this package.

## `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/nl/ipset_linux.go`
- **Purpose:** Ipset protocol constants, error mapping, and request-flag policy per command.
- **Important symbols/config:** `IPSET_CMD_*`, `IPSET_ATTR_*`, `IPSET_FLAG_*`, `IPSET_ERR_*`, `IPSetError.Error()`, `GetIpsetFlags`.
- **Dependencies:** `strconv`, `golang.org/x/sys/unix`.
- **Integration role:** Drives userspace<->kernel ipset netlink command encoding/flag selection and human-readable error output.
- **Risks/study notes:** `GetIpsetFlags` default returns `0` for unknown cmd (silent misconfiguration risk); constant compatibility with kernel/ipset revisions is important.

## `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/nl/link_linux.go`
- **Purpose:** Large catalog of link-related netlink constants and VF/XDP helper structs.
- **Important symbols/config:** `IFLA_*` trees (VLAN/VXLAN/BOND/GENEVE/GRE/XDP/BR/etc.), SR-IOV structs (`VfMac`, `VfVlan`, `VfRate`, `VfStats`, etc.), deserializers, `DeserializeVfVlanList`.
- **Dependencies:** `bytes`, `encoding/binary`, `fmt`, `unsafe`; internal `ParseRouteAttr`, `NativeEndian`.
- **Integration role:** Core type/constant layer for link create/set/show operations in higher package APIs.
- **Risks/study notes:** Extensive unsafe casting; some methods assume valid buffer sizes; `DeserializeVfStats` ignores parse errors by returning zeroed struct on failure.

## `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/nl/lwt_linux.go`
- **Purpose:** Constants for LWT BPF encap attributes and limits.
- **Important symbols/config:** `LWT_BPF_PROG_*`, `LWT_BPF_*`, `LWT_BPF_MAX_HEADROOM`.
- **Dependencies:** None.
- **Integration role:** Used when encoding route lightweight tunnel BPF configuration.
- **Risks/study notes:** Constant-only file; keep in sync with kernel UAPI.

## `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/nl/mpls_linux.go`
- **Purpose:** Encode/decode MPLS label stacks to/from wire format.
- **Important symbols/config:** `EncodeMPLSStack`, `DecodeMPLSStack`, `MPLS_LS_LABEL_SHIFT`, `MPLS_LS_S_SHIFT`.
- **Dependencies:** `encoding/binary`.
- **Integration role:** Supports MPLS route encapsulation attributes.
- **Risks/study notes:** `DecodeMPLSStack` returns partial stack until bottom-of-stack bit; malformed stacks without BOS still decode all 4-byte chunks.

## `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/nl/nl_linux.go`
- **Purpose:** Core netlink transport/request framework for Linux.
- **Important symbols/config:** `NetlinkRequest`, `RtAttr`, `NetlinkSocket`, `Execute/ExecuteIter`, timeout globals, `ErrDumpInterrupted`, endian utilities, attribute builders/parsers.
- **Dependencies:** `syscall`, `golang.org/x/sys/unix`, `github.com/vishvananda/netns`, concurrency/time/os/runtime packages.
- **Integration role:** Foundation used by virtually all higher-level netlink ops in this vendored library.
- **Risks/study notes:** Concurrency is subtle (`ExecuteIter` socket locking and sequence checks); callback must not re-enter netlink API on shared socket; many unsafe casts and manual parsing paths need careful fuzz/robustness testing.

## `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/nl/nl_unspecified.go`
- **Purpose:** Non-Linux stub build target.
- **Important symbols/config:** Empty `SupportedNlFamilies`, `NativeEndian() nil`.
- **Dependencies:** `encoding/binary`.
- **Integration role:** Satisfies package API under `!linux` build tag.
- **Risks/study notes:** Any runtime use on non-Linux would fail for endian-dependent callers; intended mostly for build compatibility.

## `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/nl/parse_attr_linux.go`
- **Purpose:** Generic netlink attribute stream parser and debug printer.
- **Important symbols/config:** `Attribute`, `ParseAttributes` (channel-based), `PrintAttributes`, `Uint32/Uint64` with `NLA_F_NET_BYTEORDER`.
- **Dependencies:** `encoding/binary`, `fmt`, `log`; internal `NativeEndian`, `rtaAlignOf`.
- **Integration role:** Utility parser for nested attributes and diagnostics.
- **Risks/study notes:** Spawns goroutine per parse call; consumer must drain channel to completion; parser logs malformed data rather than returning explicit error.

## `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/nl/rdma_link_linux.go`
- **Purpose:** RDMA netlink command and attribute constants.
- **Important symbols/config:** `RDMA_NL_*`, `RDMA_NLDEV_CMD_*`, `RDMA_NLDEV_ATTR_*`.
- **Dependencies:** None.
- **Integration role:** IDs for rdma-link request/response handling.
- **Risks/study notes:** Constant-only; compatibility depends on kernel header alignment.

## `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/nl/route_linux.go`
- **Purpose:** Route message structs and nexthop/genmsg serialization helpers.
- **Important symbols/config:** `RtMsg`, `NewRtMsg`, `NewRtDelMsg`, `RtNexthop` with child attrs, `RtGenMsg`.
- **Dependencies:** `golang.org/x/sys/unix`, `unsafe`.
- **Integration role:** Used for route CRUD requests and parsing route-related payload blocks.
- **Risks/study notes:** Unsafe deserialization, and child alignment logic must remain consistent with kernel `RTA_ALIGNTO`.

## `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/nl/seg6_linux.go`
- **Purpose:** Segment Routing v6 (SRH/encap) encode/decode helpers plus mode constants.
- **Important symbols/config:** `IPv6SrHdr`, `EncodeSEG6Encap`, `DecodeSEG6Encap`, `EncodeSEG6Srh`, `DecodeSEG6Srh`, `SEG6_IPTUN_MODE_*`.
- **Dependencies:** `net`, `errors`, `fmt`; internal `NativeEndian`, `IPV6_SRCRT_TYPE_4`.
- **Integration role:** Builds/parses route attrs for SEG6 tunnel and local behaviors.
- **Risks/study notes:** Functions assume minimum buffer lengths before indexing; malformed short buffers can panic if not validated by caller.

## `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/nl/seg6local_linux.go`
- **Purpose:** Constants and string mapping for SEG6 local actions.
- **Important symbols/config:** `SEG6_LOCAL_*` params, `SEG6_LOCAL_ACTION_*`, `SEG6LocalActionString`.
- **Dependencies:** None.
- **Integration role:** Human-readable/action ID mapping for seg6local route configuration.
- **Risks/study notes:** `SEG6_LOCAL_MAX` equals `__SEG6_LOCAL_MAX` (not `-1`), which differs from some enum max patterns; verify caller expectations.

## `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/nl/syscall.go`
- **Purpose:** Missing syscall/uapi constants replicated for rules, sock_diag, lwtunnel, and IPv6 routing headers.
- **Important symbols/config:** `FRA_*`, `FR_ACT_*`, `SOCK_DIAG_BY_FAMILY`, `LWTUNNEL_ENCAP_*`, `IPV6_SRCRT_TYPE_*`.
- **Dependencies:** None.
- **Integration role:** Fills gaps not exposed by Go `syscall` package.
- **Risks/study notes:** Manual constant maintenance risk across kernel updates.

## `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/nl/tc_linux.go`
- **Purpose:** Comprehensive Traffic Control netlink constants plus encode/decode structs for qdiscs, filters, and actions.
- **Important symbols/config:** `TcMsg`, `TcRateSpec`, `TcNetem*`, `TcHtb*`, `TcU32*`, `TcGen`-based actions, `TcPedit` builder methods, large `TCA_*` enums.
- **Dependencies:** `bytes`, `encoding/binary`, `fmt`, `net`, `unsafe`, `golang.org/x/sys/unix`; internal helpers like `RtAttr`, `Swap16`, `NativeEndian`.
- **Integration role:** Core ABI layer for tc manipulation (qdisc/class/filter/action) in higher netlink package code.
- **Risks/study notes:** Very high surface area and unsafe casting; endian-sensitive fields (notably `be16/be32`) are easy to misuse; `DeserializeTcPedit` starts parsing keys at `SizeOfPeditKey` offset, worth extra verification against kernel layout assumptions.

## `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/nl/vdpa_linux.go`
- **Purpose:** vDPA generic-netlink family constants.
- **Important symbols/config:** `VDPA_GENL_NAME/VERSION`, `VDPA_CMD_*`, `VDPA_ATTR_*`.
- **Dependencies:** None.
- **Integration role:** IDs used by vdpa query/configuration code.
- **Risks/study notes:** Constant-only mapping; must track kernel `vdpa` UAPI evolution.

## `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/nl/xfrm_linux.go`
- **Purpose:** Base XFRM/IPsec message, attribute, and struct definitions plus address conversion helpers.
- **Important symbols/config:** `XFRM_MSG_*`, `XFRMA_*`, `XfrmAddress`, `XfrmSelector`, `XfrmLifetime*`, `XfrmId`, `XfrmMark`, `ToIP/FromIP`.
- **Dependencies:** `bytes`, `net`, `unsafe`.
- **Integration role:** Shared foundation for xfrm state/policy/monitor modules.
- **Risks/study notes:** IPv4-in-IPv6 mapping behavior in `ToIP`/`FromIP` is subtle; many fields marked big-endian require caller discipline.

## `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/nl/xfrm_monitor_linux.go`
- **Purpose:** XFRM expire event payload struct.
- **Important symbols/config:** `XfrmUserExpire`, `SizeofXfrmUserExpire`, standard `Len/Serialize/Deserialize`.
- **Dependencies:** `unsafe`; depends on `XfrmUsersaInfo`.
- **Integration role:** Decoding monitor/multicast expire notifications.
- **Risks/study notes:** Fixed-size unsafe decode; correctness tied to exact kernel struct packing.

## `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/nl/xfrm_policy_linux.go`
- **Purpose:** XFRM policy-related user structs.
- **Important symbols/config:** `XfrmUserpolicyId`, `XfrmUserpolicyInfo`, `XfrmUserTmpl`, size constants and serializers.
- **Dependencies:** `unsafe`; uses base xfrm types.
- **Integration role:** Policy CRUD request/response payload definitions.
- **Risks/study notes:** Padding fields are explicit; any ABI mismatch would break unsafe reinterpretation.

## `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/nl/xfrm_state_linux.go`
- **Purpose:** XFRM state (SA) structs, algorithms, replay state, and flags.
- **Important symbols/config:** `XfrmUsersaInfo`, `XfrmUsersaId`, `XfrmAlgo*`, `XfrmEncapTmpl`, `XfrmReplayState*`, `XFRM_STATE_*`, size constants.
- **Dependencies:** `unsafe`; depends on base xfrm types.
- **Integration role:** Core SA add/get/update/flush message bodies and crypto parameter encoding.
- **Risks/study notes:** Variable-length key handling in `XfrmAlgo*` depends on `AlgKeyLen` consistency; replay ESN serializer intentionally omits bitmap payload (caller should understand kernel-filled semantics).

