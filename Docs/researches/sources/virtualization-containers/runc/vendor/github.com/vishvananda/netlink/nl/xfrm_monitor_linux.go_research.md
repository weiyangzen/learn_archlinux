# Research: sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/nl/xfrm_monitor_linux.go

Source group: `group-037136-228286f81675`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/nl/addr_linux.go`
- **Purpose:** Low-level wrappers for Linux `ifaddrmsg` and `ifa_cacheinfo` netlink payloads.
- **Important symbols/config:** `IfAddrmsg`, `IfaCacheInfo`, `NewIfAddrmsg`, `Deserialize*`, `Serialize`, `Len`, `unix.SizeofIfAddrmsg`, `unix.SizeofIfaCacheinfo`.
- **Dependencies:** `golang.org/x/sys/unix`, `unsafe`.
- **Integration role:** Used by higher netlink address operations to build/parse address-related messages.
- **Risks:** Unsafe zero-copy casting assumes buffer length/alignment; callers must validate sizes before deserializing.
- **Study notes:** Trace callsites that pass raw buffers into `DeserializeIfAddrmsg`/`DeserializeIfaCacheInfo` for bounds safety.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/nl/bridge_linux.go`
- **Purpose:** Constants and tiny structs for bridge VLAN/tunnel netlink attributes.
- **Important symbols/config:** `BridgeVlanInfo`, `TunnelInfo`, `IFLA_BRIDGE_*`, `BRIDGE_VLAN_INFO_*`, `RTEXT_FILTER_*`, `PortVID`, `EngressUntag`.
- **Dependencies:** `fmt`, `unsafe`.
- **Integration role:** Shared schema for bridge link attribute construction/parsing across package.
- **Risks:** Typo-like API name `EngressUntag`; unsafe cast deserialization has same bounds assumptions.
- **Study notes:** Confirm attribute IDs against kernel headers used by target runtime kernels.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/nl/conntrack_linux.go`
- **Purpose:** Netfilter conntrack netlink constants and base `Nfgenmsg` wire struct.
- **Important symbols/config:** CTA/IPCTNL/PROTOINFO constants, TCP conntrack states, `NLA_F_*`, `Nfgenmsg`, `L4ProtoMap`.
- **Dependencies:** `unsafe`.
- **Integration role:** Canonical numeric vocabulary for conntrack requests/responses in higher layers.
- **Risks:** Constant drift with newer kernel UAPI; endianness-sensitive fields (`ResId`) depend on caller handling.
- **Study notes:** Compare with `nfnetlink_conntrack.h` version used by production kernels.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/nl/devlink_linux.go`
- **Purpose:** Devlink generic-netlink command/attribute/type constants.
- **Important symbols/config:** `GENL_DEVLINK_NAME`, `GENL_DEVLINK_VERSION`, `DEVLINK_CMD_*`, `DEVLINK_ATTR_*`, eswitch/port/param enums.
- **Dependencies:** None beyond package scope.
- **Integration role:** Static mapping layer for devlink operations elsewhere in vendor package.
- **Risks:** Pure constant file can silently age as kernel adds attrs/commands.
- **Study notes:** Check whether missing newer devlink attrs affect desired device management features.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/nl/genetlink_linux.go`
- **Purpose:** Generic netlink control/GTP constants plus `Genlmsg` wire struct.
- **Important symbols/config:** `GENL_ID_CTRL`, `GENL_CTRL_ATTR_*`, `GENL_GTP_*`, `Genlmsg` serialize/deserialize.
- **Dependencies:** `unsafe`.
- **Integration role:** Base message header for generic netlink families and discovery.
- **Risks:** `SizeofGenlmsg=4` with struct fields totaling 2 bytes relies on padding assumptions.
- **Study notes:** Validate struct layout assumptions across Go/compiler/arch combinations.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/nl/ip6tnl_linux.go`
- **Purpose:** LWT IPv6 tunnel attribute IDs.
- **Important symbols/config:** `LWTUNNEL_IP6_*` enum values.
- **Dependencies:** None.
- **Integration role:** Shared constants for route lightweight tunnel encoding.
- **Risks:** Minimal file; missing helper encode/decode means correctness is enforced in other files.
- **Study notes:** Pair with route/lwt usage to verify value-size handling noted in comments.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/nl/ipset_linux.go`
- **Purpose:** IPSet netlink protocol constants, error mapping, and message flag selection.
- **Important symbols/config:** `IPSET_CMD_*`, `IPSET_ATTR_*`, CADT/ADT attrs, `IPSetError.Error()`, `GetIpsetFlags`.
- **Dependencies:** `strconv`, `golang.org/x/sys/unix`.
- **Integration role:** Policy layer that standardizes command flags and converts kernel ipset errors to readable strings.
- **Risks:** Unknown/new error codes fall through to generic `errno`; command-flag logic must match kernel expectations.
- **Study notes:** Review higher-level ipset API to ensure command-specific flags (e.g. dump/list) are always sourced here.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/nl/link_linux.go`
- **Purpose:** Large catalog of link-related netlink constants and VF/XDP struct encoders.
- **Important symbols/config:** Extensive `IFLA_*` enums, VF structs (`VfMac`, `VfVlanInfo`, etc.), `DeserializeVfStats`, `XDP_*`.
- **Dependencies:** `bytes`, `encoding/binary`, `fmt`, `unsafe`, and internal `ParseRouteAttr`, `NativeEndian`.
- **Integration role:** Core schema backing link creation/configuration/parsing for VLAN, VXLAN, bridge port, bond, VF, tunnels, XDP, etc.
- **Risks:** Heavy unsafe struct casts; endianness mix (some fields BE via explicit calls); broad constant surface prone to kernel drift.
- **Study notes:** Prioritize tests around VF VLAN list parsing and endian-sensitive fields (`VlanProto`, stats values).

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/nl/lwt_linux.go`
- **Purpose:** Constants for lightweight tunnel BPF attribute hierarchy.
- **Important symbols/config:** `LWT_BPF_*`, `LWT_BPF_PROG_*`, `LWT_BPF_MAX_HEADROOM`.
- **Dependencies:** None.
- **Integration role:** Shared IDs for building nested lwtunnel BPF attributes.
- **Risks:** No validation helpers here; correctness depends on external builders.
- **Study notes:** Inspect where `LWT_BPF_MAX_HEADROOM` is enforced before request emission.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/nl/mpls_linux.go`
- **Purpose:** Encode/decode MPLS label stacks to/from 32-bit entries.
- **Important symbols/config:** `EncodeMPLSStack`, `DecodeMPLSStack`, shifts `MPLS_LS_LABEL_SHIFT`, `MPLS_LS_S_SHIFT`.
- **Dependencies:** `encoding/binary`.
- **Integration role:** Utility for route encapsulation attributes needing MPLS stack serialization.
- **Risks:** Decoder returns partial stack until BOS bit; malformed stacks may look valid if length is multiple of 4.
- **Study notes:** Verify caller expectations when BOS missing or extra labels follow BOS.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/nl/nl_linux.go`
- **Purpose:** Core netlink transport/runtime: request construction, socket lifecycle, attr parsing, namespace execution, send/receive loop.
- **Important symbols/config:** `NetlinkRequest`, `NetlinkSocket`, `RtAttr`, `Execute/ExecuteIter`, `ParseRouteAttr`, `SocketTimeoutTv`, `EnableErrorMessageReporting`, `ErrDumpInterrupted`.
- **Dependencies:** stdlib (`syscall`, `sync`, `runtime`, etc.), `golang.org/x/sys/unix`, `github.com/vishvananda/netns`, `unsafe`.
- **Integration role:** Central engine used by almost every higher-level netlink domain in this package.
- **Risks:** Concurrency/sequence handling complexity on shared sockets; unsafe casting; strict sender/seq checks can fail under misuse; callback in `ExecuteIter` must not re-enter API.
- **Study notes:** This is the highest-value file for deep understanding; trace `ExecuteIter` error paths and ACK TLV parsing first.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/nl/nl_unspecified.go`
- **Purpose:** Non-Linux stub implementation.
- **Important symbols/config:** Empty `SupportedNlFamilies`, `NativeEndian() -> nil`.
- **Dependencies:** `encoding/binary`.
- **Integration role:** Build-tag fallback to satisfy package API on unsupported platforms.
- **Risks:** Any accidental runtime use would break quickly (`nil` byte order).
- **Study notes:** Ensure Linux build tags isolate real consumers from this file.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/nl/parse_attr_linux.go`
- **Purpose:** Generic attribute parser emitting parsed TLVs via channel and debug printer.
- **Important symbols/config:** `Attribute`, `ParseAttributes`, `PrintAttributes`, `Uint32`, `Uint64`.
- **Dependencies:** `encoding/binary`, `fmt`, `log`, internal `NativeEndian`, `rtaAlignOf`, `NLA_F_*`.
- **Integration role:** Convenience parser for nested netlink attributes and diagnostics.
- **Risks:** Goroutine/channel API can leak if consumer stops reading early; logs on malformed data but no structured error return.
- **Study notes:** Prefer explicit error-return parsers on critical paths; use this mainly for inspection tooling.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/nl/rdma_link_linux.go`
- **Purpose:** RDMA netlink command and attribute constants.
- **Important symbols/config:** `RDMA_NLDEV_CMD_*`, `RDMA_NLDEV_ATTR_*`, `RDMA_NL_GET_CLIENT_SHIFT`.
- **Dependencies:** None.
- **Integration role:** Numeric contract for RDMA link/resource/stat operations elsewhere.
- **Risks:** Constant-only maintenance burden with evolving RDMA UAPI.
- **Study notes:** Match against kernel versions if adding newer RDMA management features.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/nl/route_linux.go`
- **Purpose:** Route message primitives (`RtMsg`, `RtNexthop`, `RtGenMsg`) with serialization.
- **Important symbols/config:** `NewRtMsg`, `NewRtDelMsg`, `RtNexthop.Children`, aligned length handling.
- **Dependencies:** `golang.org/x/sys/unix`, `unsafe`, internal `rtaAlignOf`.
- **Integration role:** Base payloads for route add/del/list and multipath nexthop encoding.
- **Risks:** Unsafe casts and manual alignment; incorrect child lengths can corrupt message layout.
- **Study notes:** Follow multipath route builders that populate `RtNexthop.Children`.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/nl/seg6_linux.go`
- **Purpose:** SRv6 (SEG6) header/encap encode-decode helpers and mode constants.
- **Important symbols/config:** `IPv6SrHdr`, `EncodeSEG6Encap`, `DecodeSEG6Encap`, `EncodeSEG6Srh`, `SEG6_IPTUN_MODE_*`.
- **Dependencies:** `errors`, `fmt`, `net`, internal `NativeEndian`, `IPV6_SRCRT_TYPE_4`.
- **Integration role:** Converts high-level segment lists into netlink payload bytes for SEG6 route attrs.
- **Risks:** Functions assume minimally valid buffer lengths before indexing; callers must prevalidate.
- **Study notes:** Audit callers for length checks prior to `Decode*` to avoid panics on malformed kernel/user input.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/nl/seg6local_linux.go`
- **Purpose:** SEG6 local action/parameter constants and action-to-string helper.
- **Important symbols/config:** `SEG6_LOCAL_*`, `SEG6_LOCAL_ACTION_*`, `SEG6LocalActionString`.
- **Dependencies:** None.
- **Integration role:** Shared enum table for SRv6 local processing route attributes.
- **Risks:** `SEG6_LOCAL_MAX = __SEG6_LOCAL_MAX` differs from common `-1` style; check intended kernel semantics.
- **Study notes:** Validate max constant usage at callsites to avoid off-by-one mistakes.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/nl/syscall.go`
- **Purpose:** Supplemental constants missing in Go `syscall`/`unix` packages.
- **Important symbols/config:** `FRA_*`, `FR_ACT_*`, `SOCK_DIAG_*`, `LWTUNNEL_ENCAP_*`, IPv6 SR routing type constants.
- **Dependencies:** None.
- **Integration role:** Compatibility shim so higher layers can encode rules/diagnostics/tunnel attrs without local redefinitions.
- **Risks:** Potential overlap/divergence if upstream Go packages add different definitions later.
- **Study notes:** Good reference point when decoding routing-rule and LWT netlink payloads.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/nl/tc_linux.go`
- **Purpose:** Massive traffic-control schema layer: qdisc/filter/action constants, structs, and encoders (including pedit helpers).
- **Important symbols/config:** `TcMsg`, `TcRateSpec`, `TcNetem*`, `TcHtb*`, `TcU32*`, `TcPolice`, `TcPedit` APIs, `IPProto`.
- **Dependencies:** `bytes`, `encoding/binary`, `fmt`, `net`, `unsafe`, `golang.org/x/sys/unix`, internal attr builders.
- **Integration role:** Core wire-format implementation for tc operations throughout netlink package.
- **Risks:** Very large unsafe surface with many size constants; endian correctness varies by field; easy regression area when kernel adds attrs.
- **Study notes:** Focus review/testing on composite encoders (`TcPedit.Encode`, `TcU32Sel.Serialize`) and known size constants.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/nl/vdpa_linux.go`
- **Purpose:** vDPA generic-netlink command/attribute constants.
- **Important symbols/config:** `VDPA_GENL_NAME`, `VDPA_CMD_*`, `VDPA_ATTR_*`.
- **Dependencies:** None.
- **Integration role:** Shared identifiers for vDPA device and mgmt-device operations.
- **Risks:** Constant set may lag newer kernel vDPA API.
- **Study notes:** Cross-check with target kernel if exposing advanced vDPA features.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/nl/xfrm_linux.go`
- **Purpose:** Common XFRM/IPsec message types, attribute constants, and foundational wire structs (`XfrmAddress`, selector/lifetime/id/mark).
- **Important symbols/config:** `XFRM_MSG_*`, `XFRMA_*`, `XfrmAddress.ToIP/FromIP/ToIPNet`, `XfrmSelector`, `XfrmLifetime*`, `XfrmId`, `XfrmMark`.
- **Dependencies:** `bytes`, `net`, `unsafe`, internal family helpers.
- **Integration role:** Base IPsec schema used by xfrm state, policy, monitor files.
- **Risks:** IPv4-mapped handling and family inference can be subtle; unsafe casts require strict buffer sizing.
- **Study notes:** Understand `XfrmAddress` conversion semantics before debugging policy/state matching issues.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/nl/xfrm_monitor_linux.go`
- **Purpose:** XFRM expire-event payload struct for monitor path.
- **Important symbols/config:** `XfrmUserExpire`, `SizeofXfrmUserExpire`, serialize/deserialize.
- **Dependencies:** `unsafe`, plus `XfrmUsersaInfo` type from state file.
- **Integration role:** Decodes asynchronous SA expiration notifications.
- **Risks:** Fixed size constant must stay aligned with kernel structure changes.
- **Study notes:** Pair with subscription/monitor code to see how `Hard` is interpreted for soft vs hard expiry.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/nl/xfrm_policy_linux.go`
- **Purpose:** XFRM policy request/response structs and sizes.
- **Important symbols/config:** `XfrmUserpolicyId`, `XfrmUserpolicyInfo`, `XfrmUserTmpl`, corresponding `Sizeof*` constants.
- **Dependencies:** `unsafe`, plus shared xfrm types.
- **Integration role:** Wire payload definitions for policy CRUD and template configuration.
- **Risks:** Padding/size correctness is critical for kernel parsing; unsafe conversion assumes exact layout.
- **Study notes:** Validate template fields (`Mode`, `Share`, `Optional`, alg masks) against intended IPsec behavior.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/nl/xfrm_state_linux.go`
- **Purpose:** XFRM state (SA) structs, flags, algorithms, replay state, and serialization logic.
- **Important symbols/config:** `XfrmUsersaInfo`, `XfrmUsersaId`, `XfrmAlgo*`, `XfrmEncapTmpl`, `XfrmReplayState*`, `XFRM_STATE_*`, `XFRM_SA_XFLAG_*`.
- **Dependencies:** `unsafe`, shared xfrm types/constants.
- **Integration role:** Primary wire-format implementation for IPsec SA create/get/update/delete paths.
- **Risks:** Variable-length algo structs require precise `AlgKeyLen` handling; extensive unsafe parsing can panic on short buffers.
- **Study notes:** High-priority audit area for key-length validation and replay/encap field endianness correctness.

