# Research: sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/xfrm_monitor_linux.go

Source group: `group-034057-ffa190f6a8cd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/route_linux.go`
- **Purpose:** Linux route control plane for `Route` objects: add/change/delete/list/get/subscribe, plus encode/decode of advanced route attrs (MPLS, SEG6, BPF, IP6 tunnel, multipath, metrics, via/newdst).
- **Important symbols/config:** `Scope` and route flags; encapsulation types (`MPLSEncap`, `SEG6Encap`, `SEG6LocalEncap`, `BpfEncap`, `IP6tnlEncap`); `prepareRouteReq`, `deserializeRoute`, `RouteGetWithOptions`, `RouteSubscribeWithOptions`.
- **Dependencies:** Heavy use of `github.com/vishvananda/netlink/nl` serializers/parsers and `golang.org/x/sys/unix` constants; namespace subscription via `github.com/vishvananda/netns`.
- **Integration role:** Core translation layer between high-level netlink structs and raw rtnetlink messages used by Docker/moby networking internals.
- **Risks:** Large manual binary parsing/packing surface; many attr slice reads without per-attr length guards; subtle logic issues likely present (notably `IP6tnlEncap.Equal` compares `Src/Dst` with reversed condition, `IP6tnlEncap.Encode` writes zero ID, decode path uses suspicious ID width handling); route subscription/listing may surface `ErrDumpInterrupted` partial results.
- **Study notes:** Start from `prepareRouteReq` and `deserializeRoute`; treat `Encap`/`Destination` interfaces as extension points; verify family consistency checks and multipath nesting rules carefully.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/route_unspecified.go`
- **Purpose:** Non-Linux fallback stubs.
- **Important symbols/config:** `Route.ListFlags`, `NexthopInfo.ListFlags`, `Scope.String`, `RouteProtocol.String`.
- **Dependencies:** Only `strconv`.
- **Integration role:** Keeps cross-platform builds compiling with minimal behavior.
- **Risks:** Silent “unknown/empty” behavior can hide feature absence if caller expects Linux semantics.
- **Study notes:** Use build tags to confirm Linux-only functionality before relying on route flags/protocol naming.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/rule.go`
- **Purpose:** Data model for routing policy rules (`ip rule`) and helpers.
- **Important symbols/config:** `Rule`, `RulePortRange`, `RuleUIDRange`, `NewRule` default sentinel values, `String()`.
- **Dependencies:** `net`, `fmt`.
- **Integration role:** Shared rule representation consumed by Linux implementation (`rule_linux.go`).
- **Risks:** Sentinel defaults (`-1`, `nil`) are semantically significant and easy to misuse.
- **Study notes:** Understand which fields are optional vs “set to zero” before issuing add/delete ops.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/rule_linux.go`
- **Purpose:** Linux rule CRUD/list/filter encode/decode over rtnetlink.
- **Important symbols/config:** `RuleAdd/Del/List/ListFiltered`; `ruleHandle`; `FibRuleInvert`; FRA attribute mappings (`FRA_PRIORITY`, `FRA_FWMARK`, `FRA_UID_RANGE`, etc.).
- **Dependencies:** `nl` serialization/parsing, `unix` routing constants.
- **Integration role:** Implements policy routing management equivalent to `ip rule`.
- **Risks:** Attr parsing assumes fixed lengths; filter comparisons sometimes string-based (`IPNet.String()`), which can be brittle; table semantics split between header table (<256) and `FRA_TABLE` (>=256).
- **Study notes:** Follow `ruleHandle` for write path and `RuleListFiltered` for decode+filter path symmetry.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/rule_nonlinux.go`
- **Purpose:** Non-Linux stub for `Rule.typeString`.
- **Important symbols/config:** `typeString()` returns empty.
- **Dependencies:** None.
- **Integration role:** Build compatibility only.
- **Risks:** No rule type rendering outside Linux.
- **Study notes:** Treat as placeholder; no runtime rule logic.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/socket.go`
- **Purpose:** Socket diagnosis data structures (INET/UNIX/XDP).
- **Important symbols/config:** `SocketID`, `Socket`, `UnixSocket`, `XDPSocket`, `XDPInfo`, `XDPDiagUmem`, `XDPDiagStats`, `XDP_DU_F_ZEROCOPY`.
- **Dependencies:** `net`.
- **Integration role:** Common typed output for socket diag APIs in Linux files.
- **Risks:** Struct layout must stay aligned with kernel UAPI expectations.
- **Study notes:** Pair with deserializers in `socket_linux.go` and `xdp_linux.go`.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/socket_linux.go`
- **Purpose:** INET/UNIX socket diagnostic queries and socket destruction via `NETLINK_INET_DIAG`.
- **Important symbols/config:** `socketRequest`, `unixSocketRequest`, serializers/deserializers; `SocketGet`, `SocketDestroy`, `SocketDiagTCP/UDP`, `UnixSocketDiag`, and `*Info` helpers.
- **Dependencies:** `nl`, `unix`, `syscall`, `net`.
- **Integration role:** Provides inspection primitives used for live socket introspection.
- **Risks:** Manual byte offsets are fragile; API support is partial (`SocketDestroy` only IPv4 TCP); some parse paths abort iteration without surfacing detailed decode errors.
- **Study notes:** Understand extension bitmasks (`INET_DIAG_*`, `UNIX_DIAG_*`) and attribute mapping helpers at file end.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/socket_xdp_linux.go`
- **Purpose:** AF_XDP socket diagnostics and lookup by inode/cookie.
- **Important symbols/config:** `xdpSocketRequest`, `SocketDiagXDP`, `SocketXDPGetInfo`, `socketDiagXDPExecutor`, `attrsToXDPDiagInfoResp`.
- **Dependencies:** `nl`, `unix`, `syscall`.
- **Integration role:** Specialized diag path for XDP sockets and ring/umem/stats extraction.
- **Risks:** No kernel-side filtering support leads to full dump then client-side filter; serializer allocates buffer using `sizeofSocketRequest` instead of XDP-specific constant (works if oversized buffer tolerated but suspicious).
- **Study notes:** Review dump loop handling (`NLMSG_DONE`, `NLMSG_ERROR`, `NLM_F_DUMP_INTR`) for partial-result semantics.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/tcp.go`
- **Purpose:** TCP/BBR/memory diagnostic type definitions and TCP state constants.
- **Important symbols/config:** `TCPInfo` (large kernel mirror), `TCPBBRInfo`, `MemInfo`, TCP state enum.
- **Dependencies:** None.
- **Integration role:** Parsed payload target for socket diag info responses.
- **Risks:** Kernel field evolution can desync with struct assumptions.
- **Study notes:** Validate field ordering against kernel `tcp_info` versions when upgrading vendor.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/tcp_linux.go`
- **Purpose:** Binary deserialization for `TCPInfo`, `TCPBBRInfo`, `MemInfo`.
- **Important symbols/config:** `TCPInfo.deserialize` incremental reads; `checkDeserErr`; fixed-length guards for BBR/mem.
- **Dependencies:** `bytes`, `io`, `errors`.
- **Integration role:** Converts `INET_DIAG_INFO` attributes to typed metrics.
- **Risks:** Partial buffers are accepted (EOF -> nil), which may hide truncated data; strict equality checks for BBR/mem lengths can reject kernel variants.
- **Study notes:** Read path is intentionally tolerant for backward compatibility; consumers should handle partially populated structs.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/unix_diag.go`
- **Purpose:** UNIX socket diag constants and response model.
- **Important symbols/config:** `UNIX_DIAG_*` constants, `UnixDiagInfoResp`, `QueueInfo`.
- **Dependencies:** None.
- **Integration role:** Shared types for UNIX socket diag parser in `socket_linux.go`.
- **Risks:** Attribute coverage is limited (some diag attrs modeled, others ignored).
- **Study notes:** Extend here first when adding more UNIX diag fields.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/vdpa_linux.go`
- **Purpose:** Generic netlink client for vDPA device/mgmt/config/vstats operations.
- **Important symbols/config:** `VDPADev`, `VDPADevConfig`, `VDPADevVStats`, `VDPAMGMTDev`, `VDPANewDevParams`, `SetBits/IsBitSet`, `vdpaRequest`.
- **Dependencies:** `nl` generic netlink family lookup (`VDPA_GENL_NAME`), `unix`, `syscall`, `net`.
- **Integration role:** High-level vDPA management API equivalent to `vdpa` CLI operations.
- **Risks:** Attr parsing assumes expected lengths/order; vendor stats name/value pairing is positional and can desync if attrs are malformed.
- **Study notes:** Central flow is `vdpaRequest` -> parse attr slice into typed structs; dump operations may return `ErrDumpInterrupted`.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/virtio.go`
- **Purpose:** Virtio feature/status/device ID constants used by vDPA and related callers.
- **Important symbols/config:** `VIRTIO_NET_F_*`, `VIRTIO_NET_S_*`, `VIRTIO_F_*`, `VIRTIO_ID_*`, transitional IDs.
- **Dependencies:** None.
- **Integration role:** Canonical bit positions/IDs for feature negotiation and capability checks.
- **Risks:** Constant drift vs kernel/uapi spec can break interpretation.
- **Study notes:** `SetBits/IsBitSet` in `vdpa_linux.go` are intended companions.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/xdp_diag.go`
- **Purpose:** XDP diag constants and response wrapper types.
- **Important symbols/config:** `SOCK_ANY_COOKIE`, `XDP_SHOW_*`, `XDP_DIAG_*`, `XDPDiagInfoResp`.
- **Dependencies:** `nl` for `TCPDIAG_NOCOOKIE`.
- **Integration role:** Protocol constants consumed by XDP socket diag request/parser code.
- **Risks:** Cookie semantics are special; wrong sentinel handling causes false matches.
- **Study notes:** Keep show flags and diag element IDs synchronized with kernel headers.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/xdp_linux.go`
- **Purpose:** Deserializers for XDP UMEM and stats payloads.
- **Important symbols/config:** `xdrDiagUmemLen`, `xdrDiagStatsLen`, `XDPDiagUmem.deserialize`, `XDPDiagStats.deserialize`.
- **Dependencies:** `bytes`, `fmt`.
- **Integration role:** Low-level parser used by XDP diag response assembly.
- **Risks:** Requires minimum byte length but allows extra bytes silently.
- **Study notes:** Straightforward field order mapping; verify against kernel struct revisions.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/xfrm_linux.go`
- **Purpose:** Shared XFRM enums and basic mark type.
- **Important symbols/config:** `Proto`, `Mode`, `SADir`, `XfrmMark` plus stringers.
- **Dependencies:** `unix`, `fmt`.
- **Integration role:** Foundational type definitions for XFRM policy/state modules.
- **Risks:** Mostly low; correctness depends on constant mapping.
- **Study notes:** Read first before policy/state files to understand enum semantics.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/xfrm_monitor_linux.go`
- **Purpose:** Subscribe to XFRM multicast events (currently expire events) and decode into typed messages.
- **Important symbols/config:** `XfrmMsg` interface, `XfrmMsgExpire`, `XfrmMonitor`, `xfrmMcastGroups`.
- **Dependencies:** `nl`, `netns`, `unix`.
- **Integration role:** Event-driven XFRM monitoring path.
- **Risks:** On invalid group mapping error, `XfrmMonitor` currently returns `nil` instead of error (likely bug); assumes non-nil `errorChan`; only supports `XFRM_MSG_EXPIRE`.
- **Study notes:** Useful pattern for netlink subscription lifecycle (`done` channel closes socket).

## FILE: `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/xfrm_policy_linux.go`
- **Purpose:** Full XFRM policy CRUD/list/get/flush with template, mark, and interface-id support.
- **Important symbols/config:** `Dir`, `PolicyAction`, `XfrmPolicyTmpl`, `XfrmPolicy`; `selFromPolicy`; `xfrmPolicyAddOrUpdate`; `parseXfrmPolicy`.
- **Dependencies:** `nl` XFRM structs/attrs, `unix`, `net`.
- **Integration role:** Maps high-level policy objects to `NETLINK_XFRM` messages.
- **Risks:** Family-sensitive parsing/filtering (`familyError`) must be handled correctly; template serialization relies on strict fixed-size layout.
- **Study notes:** Compare selector construction and parse inversion for troubleshooting policy mismatch issues.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/xfrm_state_linux.go`
- **Purpose:** Full XFRM SA/state lifecycle: add/update/delete/get/list/flush plus SPI allocation and rich algo/encap/replay handling.
- **Important symbols/config:** `XfrmState`, `XfrmStateAlgo`, `XfrmStateEncap`, limits/stats/replay structs; `xfrmStateAddOrUpdate`; `parseXfrmState`; conversion helpers (`writeStateAlgo*`, `writeMark`, `writeReplayEsn`).
- **Dependencies:** `nl`, `unix`, `net`, `unsafe`, `time`.
- **Integration role:** Core SA programming layer behind IPSec state manipulation.
- **Risks:** High complexity in attribute packing/unpacking; `XfrmState.String()` dereferences `*Pcpunum` without nil check (panic risk); ESN/replay fields must be consistent or kernel rejects requests.
- **Study notes:** Track lifecycle by operation type (`NEWSA/UPDSA/GETSA/DELSA/ALLOCSPI`); verify mark/output-mark semantics and byte-order conversions (`Swap16/Swap32`).

## FILE: `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/xfrm_unspecified.go`
- **Purpose:** Non-Linux stubs for XFRM types.
- **Important symbols/config:** Empty `XfrmPolicy`, `XfrmState` types.
- **Dependencies:** None.
- **Integration role:** Build compatibility for non-Linux targets.
- **Risks:** No behavior, only type placeholders.
- **Study notes:** Any real XFRM functionality is Linux-only.

