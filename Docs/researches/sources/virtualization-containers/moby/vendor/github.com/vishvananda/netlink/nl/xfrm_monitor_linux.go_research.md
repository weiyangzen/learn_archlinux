# Research: sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/nl/xfrm_monitor_linux.go

Source group: `group-034058-2927e691a9ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/nl/addr_linux.go`
- **Purpose:** Wrap Linux `ifaddrmsg`/`ifa_cacheinfo` netlink payloads with Go helpers for create/serialize/deserialize.
- **Key symbols:** `IfAddrmsg`, `NewIfAddrmsg`, `DeserializeIfAddrmsg`, `IfaCacheInfo`; `Len()` uses `unix.Sizeof*`.
- **Dependencies:** `golang.org/x/sys/unix`, `unsafe`.
- **Integration role:** Building/parsing RTM address messages in higher-level netlink link/address APIs.
- **Risks:** `unsafe` casts and direct `b[0:...]` slicing panic on undersized buffers; struct layout must match kernel ABI exactly.
- **Study notes:** Compare with Linux `struct ifaddrmsg` and `ifa_cacheinfo` definitions when debugging decode mismatches.

### `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/nl/bridge_linux.go`
- **Purpose:** Defines bridge/VLAN-related netlink constants and small structs.
- **Key symbols:** `BridgeVlanInfo`, `TunnelInfo`, flags like `BRIDGE_VLAN_INFO_PVID`, attrs `IFLA_BRIDGE_*`, ext mask `RTEXT_FILTER_*`.
- **Dependencies:** `fmt`, `unsafe`.
- **Integration role:** Used when adding/querying bridge VLAN and AF-spec nested attributes.
- **Risks:** Typo method name `EngressUntag()` may propagate confusing API usage; unsafe decode assumptions.
- **Study notes:** Keep flag meanings aligned with `include/uapi/linux/if_bridge.h`.

### `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/nl/conntrack_linux.go`
- **Purpose:** Netfilter conntrack constants, protocol/state enums, and `nfgenmsg` wire struct.
- **Key symbols:** `CTA_*`, `IPCTNL_MSG_*`, TCP conntrack states, `Nfgenmsg`, `L4ProtoMap`.
- **Dependencies:** `unsafe`.
- **Integration role:** Foundation for conntrack request/response attribute encoding in netlink netfilter family.
- **Risks:** Many hardcoded numeric constants can drift from kernel headers; unsafe deserialization panics on short input.
- **Study notes:** Verify against `nfnetlink_conntrack.h` when upgrading vendored code.

### `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/nl/devlink_linux.go`
- **Purpose:** Enumerates devlink generic netlink commands/attributes and mode/type constants.
- **Key symbols:** `GENL_DEVLINK_NAME`, `DEVLINK_CMD_*`, `DEVLINK_ATTR_*`, eswitch/port/param enums.
- **Dependencies:** none.
- **Integration role:** Shared ID map for devlink message construction/parsing elsewhere in netlink package.
- **Risks:** Pure constant file; main risk is stale IDs vs kernel UAPI.
- **Study notes:** Good reference table for interpreting devlink dumps.

### `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/nl/genetlink_linux.go`
- **Purpose:** Generic netlink control and GTP family constants plus `Genlmsg` wire header.
- **Key symbols:** `GENL_ID_CTRL`, `GENL_CTRL_ATTR_*`, `GENL_GTP_*`, `Genlmsg`.
- **Dependencies:** `unsafe`.
- **Integration role:** Used by generic-netlink discovery (`nlctrl`) and GTP operations.
- **Risks:** `SizeofGenlmsg=4` while struct has 2 bytes (padding reliance); unsafe deserialization requires exact layout assumptions.
- **Study notes:** Understand netlink+genl header stacking when troubleshooting command routing.

### `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/nl/ip6tnl_linux.go`
- **Purpose:** Defines LWT IPv6 tunnel attribute IDs.
- **Key symbols:** `LWTUNNEL_IP6_*`.
- **Dependencies:** none.
- **Integration role:** Attribute keys for route encap operations with `LWTUNNEL_ENCAP_IP6`.
- **Risks:** Minimal logic; risk is stale constants.
- **Study notes:** Pairs with `lwt_linux.go`/`syscall.go` for lightweight tunnel handling.

### `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/nl/ipset_linux.go`
- **Purpose:** ipset protocol/command/attribute/error constants, error string mapping, and command->netlink flag policy.
- **Key symbols:** `IPSET_CMD_*`, `IPSET_ATTR_*`, `IPSetError.Error()`, `GetIpsetFlags`.
- **Dependencies:** `strconv`, `golang.org/x/sys/unix`.
- **Integration role:** Canonical policy layer for ipset netlink request assembly.
- **Risks:** Unknown error codes degrade to `"errno N"`; command flag mapping correctness is critical for behavior.
- **Study notes:** `GetIpsetFlags` is key to understanding why specific operations are dump vs ack vs create.

### `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/nl/link_linux.go`
- **Purpose:** Large catalog of link-related attribute enums (VLAN/VXLAN/BOND/XDP/etc.) and VF/XDP/bridge helper structs.
- **Key symbols:** `IFLA_*` families, VF structs (`VfMac`, `VfVlanInfo`, ...), `DeserializeVfStats`, XDP flags/states.
- **Dependencies:** `bytes`, `encoding/binary`, `fmt`, `unsafe`; internal `ParseRouteAttr`, `NativeEndian`.
- **Integration role:** Core low-level schema for link creation/configuration and SR-IOV/XDP parsing.
- **Risks:** Extensive unsafe decoding; parser silently drops stats on parse/read error; endian handling must match kernel for VLAN proto and stats.
- **Study notes:** This file is mostly UAPI mirroring; when investigating link issues, first verify correct attribute IDs and expected binary sizes.

### `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/nl/lwt_linux.go`
- **Purpose:** Constants for LWT BPF attributes and limits.
- **Key symbols:** `LWT_BPF_*`, `LWT_BPF_MAX_HEADROOM`.
- **Dependencies:** none.
- **Integration role:** Used for route lightweight-tunnel BPF encap encoding.
- **Risks:** Constant drift only.
- **Study notes:** Read alongside route encap attr builders using `LWTUNNEL_ENCAP_BPF`.

### `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/nl/mpls_linux.go`
- **Purpose:** Encode/decode MPLS label stacks to/from 32-bit wire entries.
- **Key symbols:** `EncodeMPLSStack`, `DecodeMPLSStack`, shifts `MPLS_LS_LABEL_SHIFT`, `MPLS_LS_S_SHIFT`.
- **Dependencies:** `encoding/binary`.
- **Integration role:** Used for route MPLS encap/decap attributes.
- **Risks:** Decode returns partial stack until BOS bit; malformed stream (missing BOS) accepted if buffer ends.
- **Study notes:** BOS bit handling is central; labels are big-endian on wire.

### `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/nl/nl_linux.go`
- **Purpose:** Core netlink transport/request framework: socket lifecycle, serialization, rtattr building/parsing, message iteration, netns-aware socket creation.
- **Key symbols:** `NetlinkRequest`, `RtAttr`, `NetlinkSocket`, `Execute/ExecuteIter`, `ParseRouteAttr`, `NativeEndian`, `ErrDumpInterrupted`.
- **Dependencies:** stdlib networking/syscall/runtime/sync; `github.com/vishvananda/netns`; `golang.org/x/sys/unix`.
- **Integration role:** Central backbone used by all protocol-specific files in this package.
- **Risks:** Concurrency caveat in callbacks (socket lock held); heavy unsafe casting; `BytesToString` can panic if NUL absent; strict PID/seq checks can reject unexpected messages; namespace thread locking correctness is critical.
- **Study notes:** Understand request serialization + attribute alignment (`nlmAlignOf`, `rtaAlignOf`) before changing any protocol-specific encoding.

### `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/nl/nl_unspecified.go`
- **Purpose:** Non-Linux stub for build compatibility.
- **Key symbols:** empty `SupportedNlFamilies`, `NativeEndian() nil`.
- **Dependencies:** `encoding/binary`.
- **Integration role:** Prevents Linux-only code from compiling on other OSes.
- **Risks:** Any accidental runtime use on non-linux will fail (nil byte order).
- **Study notes:** Guard higher-level calls with build tags/runtime OS checks.

### `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/nl/parse_attr_linux.go`
- **Purpose:** Generic parser/debug printer for nested netlink attributes with channel-based iteration.
- **Key symbols:** `Attribute`, `ParseAttributes`, `PrintAttributes`, `Attribute.Uint32/Uint64`.
- **Dependencies:** `encoding/binary`, `fmt`, `log`; uses `rtaAlignOf`, `NLA_*`.
- **Integration role:** Utility for decoding unknown/variable attr sets and debugging.
- **Risks:** Spawns goroutine per parse; caller must drain channel to avoid goroutine leak/stall.
- **Study notes:** Honors `NLA_F_NET_BYTEORDER`, useful for robust attribute-value extraction.

### `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/nl/rdma_link_linux.go`
- **Purpose:** RDMA netlink command/attribute constants.
- **Key symbols:** `RDMA_NL_*`, `RDMA_NLDEV_CMD_*`, `RDMA_NLDEV_ATTR_*`.
- **Dependencies:** none.
- **Integration role:** Numeric schema for RDMA link/system/resource/stat requests.
- **Risks:** Constant drift with kernel RDMA nl API.
- **Study notes:** `RDMA_NL_GET_CLIENT_SHIFT` is key when constructing composite nl type values.

### `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/nl/route_linux.go`
- **Purpose:** Route message and nexthop wire structs with serialization helpers.
- **Key symbols:** `RtMsg`, `NewRtMsg`, `NewRtDelMsg`, `RtNexthop`, `RtGenMsg`.
- **Dependencies:** `unsafe`, `golang.org/x/sys/unix`.
- **Integration role:** Used by route add/del/list code to build RTM messages and multipath nexthop payloads.
- **Risks:** Unsafe deserialization; route defaults (`RTPROT_BOOT`, `RT_SCOPE_UNIVERSE`) affect behavior if not overridden.
- **Study notes:** `RtNexthop.Children` and alignment logic are crucial for multipath route encoding.

### `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/nl/seg6_linux.go`
- **Purpose:** Encode/decode SRv6 encap and SRH segment lists.
- **Key symbols:** `IPv6SrHdr`, `EncodeSEG6Encap`, `DecodeSEG6Encap`, `EncodeSEG6Srh`, mode constants.
- **Dependencies:** `errors`, `fmt`, `net`; uses `NativeEndian`, `IPV6_SRCRT_TYPE_4`.
- **Integration role:** Supports SRv6 route attributes (`SEG6_IPTUNNEL_*`) in route programming.
- **Risks:** No minimum-length checks before indexing fixed header bytes can panic on short buffers.
- **Study notes:** Header fields (`segmentsLeft`, `firstSegment`) are derived from list length; verify segment order expectations.

### `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/nl/seg6local.go`
- **Purpose:** Constants for `seg6local` actions/attrs plus action-to-string helper.
- **Key symbols:** `SEG6_LOCAL_*`, `SEG6LocalActionString`.
- **Dependencies:** none.
- **Integration role:** Symbol table for SRv6 local processing route behaviors.
- **Risks:** Mostly constant maintenance.
- **Study notes:** String helper is useful for diagnostics/logging decoded actions.

### `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/nl/syscall.go`
- **Purpose:** Missing syscall/UAPI constants for rules, sock_diag, lwt encap types, IPv6 routing header types.
- **Key symbols:** `FRA_*`, `FR_ACT_*`, `SOCK_DIAG_BY_FAMILY`, `LWTUNNEL_ENCAP_*`, `IPV6_SRCRT_TYPE_4`.
- **Dependencies:** none.
- **Integration role:** Fills gaps not exposed by Go syscall/unix packages.
- **Risks:** Incorrect/stale constants directly break interoperability with kernel APIs.
- **Study notes:** Cross-check with kernel headers when bumping dependencies.

### `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/nl/tc_linux.go`
- **Purpose:** Massive Traffic Control UAPI mirror: qdisc/class/filter/action constants and many wire structs + serializers.
- **Key symbols:** `TcMsg`, `TcRateSpec`, netem/htb/u32/pedit structs, `TcPedit.Encode`, `IPProto`, many `TCA_*`.
- **Dependencies:** `bytes`, `encoding/binary`, `fmt`, `net`, `unsafe`, `golang.org/x/sys/unix`.
- **Integration role:** Core binary schema and helpers for tc manipulation across qdiscs, classifiers, and actions.
- **Risks:** Very high maintenance surface; unsafe casts everywhere; endian-sensitive fields; potential size inconsistency (`TcNetemRate.Len()` vs serialize size constants) can cause subtle encoding bugs.
- **Study notes:** Treat as ABI map; validate struct sizes against kernel C structs before refactors.

### `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/nl/vdpa_linux.go`
- **Purpose:** vDPA generic netlink family/command/attribute constants.
- **Key symbols:** `VDPA_GENL_NAME`, `VDPA_CMD_*`, `VDPA_ATTR_*`.
- **Dependencies:** none.
- **Integration role:** Enables construction/parsing of vDPA management/device queries.
- **Risks:** Pure constant drift risk.
- **Study notes:** Useful when decoding vendor/device capability attrs in vDPA tooling.

### `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/nl/xfrm_linux.go`
- **Purpose:** Base XFRM message/attribute constants and common structs (`XfrmAddress`, selectors, lifetimes, IDs, marks).
- **Key symbols:** `XFRM_MSG_*`, `XFRMA_*`, `XfrmAddress.ToIP/FromIP`, `XfrmSelector`, `XfrmLifetime*`, `XfrmId`.
- **Dependencies:** `bytes`, `net`, `unsafe`.
- **Integration role:** Shared primitives for IPsec state/policy/migrate/event handling files.
- **Risks:** IPv4-mapped/zero-address handling is nuanced; unsafe decodes require strict buffer lengths.
- **Study notes:** `XfrmAddress` conversion rules are key to correct family/prefix interpretation.

### `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/nl/xfrm_monitor_linux.go`
- **Purpose:** Struct for XFRM expire event payload.
- **Key symbols:** `XfrmUserExpire`, `SizeofXfrmUserExpire`.
- **Dependencies:** `unsafe`.
- **Integration role:** Used by monitor/subscription code to decode SA expiry notifications.
- **Risks:** Struct packing/padding mismatch would corrupt event decode.
- **Study notes:** `Hard` flag differentiates soft vs hard expiration.

### `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/nl/xfrm_policy_linux.go`
- **Purpose:** XFRM policy wire structs and sizes (policy id/info/template).
- **Key symbols:** `XfrmUserpolicyId`, `XfrmUserpolicyInfo`, `XfrmUserTmpl`.
- **Dependencies:** `unsafe`.
- **Integration role:** Binary payloads for policy add/get/delete/update operations.
- **Risks:** Padding/alignment correctness is critical; endian-sensitive subfields inherited from embedded structs.
- **Study notes:** `Dir/Action/Flags/Share` encode policy semantics and should be validated against kernel expectations.

### `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/nl/xfrm_state_linux.go`
- **Purpose:** XFRM SA/state wire structs (SA IDs/info/spi, algos, encap, replay state, flush).
- **Key symbols:** `XfrmUsersaInfo`, `XfrmAlgo/Auth/AEAD`, `XfrmEncapTmpl`, `XfrmReplayStateEsn`.
- **Dependencies:** `unsafe`.
- **Integration role:** Primary serialization layer for IPsec SA lifecycle and crypto parameter transport.
- **Risks:** Variable-length algo key handling depends on `AlgKeyLen`; malformed lengths can mis-slice; unsafe casts and big-endian fields need careful handling.
- **Study notes:** `Serialize` for replay ESN intentionally omits bitmap payload (kernel-filled), which is important for expectations in callers.

