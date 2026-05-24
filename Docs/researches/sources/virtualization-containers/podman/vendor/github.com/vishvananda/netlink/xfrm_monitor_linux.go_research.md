# Research: sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/xfrm_monitor_linux.go

Source group: `group-035523-fd588ddcfb80`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/route_linux.go`
- **Purpose**: Linux route control/inspection via rtnetlink (`RTM_NEWROUTE/DELROUTE/GETROUTE`), including advanced encapsulations (MPLS, SRv6, BPF, IP6 tunnel), multipath, metrics, subscriptions, and route lookup.
- **Important symbols/config**:
  - Route mutation APIs: `RouteAdd/Append/AddEcmp/Change/Replace/Del`.
  - Query APIs: `RouteList*`, `RouteGetWithOptions`, `RouteSubscribe*`.
  - Core builders/parsers: `prepareRouteReq`, `deserializeRoute`.
  - Encap/destination types: `MPLSDestination`, `MPLSEncap`, `SEG6Encap`, `SEG6LocalEncap`, `BpfEncap`, `IP6tnlEncap`, `Via`.
  - Constants for scope/flags (`SCOPE_*`, `FLAG_ONLINK`, `FLAG_PERVASIVE`).
- **Dependencies**: heavy use of `github.com/vishvananda/netlink/nl`, `golang.org/x/sys/unix`, `net`, `syscall`, `netns`.
- **Integration role**: central routing backend used by higher-level consumers (here vendored under Podman) to mirror `ip route` behavior programmatically.
- **Risks/quirks**:
  - `IP6tnlEncap.Decode` uses `native.Uint64(attr.Value[0:4])` (4-byte slice for 8-byte read) and appears unsafe.
  - `IP6tnlEncap.Equal` logic appears inverted for `Src/Dst` equality checks.
  - `SEG6LocalEncap.String` does live `LinkByIndex` lookups, adding runtime dependency/error paths during string formatting.
  - Encap support is selective in decode paths (unknown types can be silently unparsed).
- **Study notes**: read this file with `route.go`/type definitions and `nl` attribute constants side-by-side; `prepareRouteReq` and `deserializeRoute` are the two critical symmetry points.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/route_unspecified.go`
- **Purpose**: non-Linux stub implementations for route-related string/flag helpers.
- **Important symbols/config**: `Route.ListFlags`, `NexthopInfo.ListFlags`, `Scope.String`, `RouteProtocol.String`.
- **Dependencies**: only `strconv`.
- **Integration role**: keeps cross-platform builds compiling while disabling Linux-specific semantics.
- **Risks**: behavior is intentionally lossy (`unknown`/empty flags), so tests must be OS-aware.
- **Study notes**: confirms Linux-only behavior boundary for route introspection.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/rule.go`
- **Purpose**: core policy-routing rule data model.
- **Important symbols/config**: `Rule`, `NewRule`, `RulePortRange`, `RuleUIDRange`, constructors.
- **Dependencies**: `net`, `fmt`.
- **Integration role**: shared schema consumed by Linux implementation in `rule_linux.go`.
- **Risks**: sentinel defaults (`-1`, `nil`) drive encode decisions; misuse can add unintended attrs.
- **Study notes**: `NewRule` defaults are semantic, not cosmetic.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/rule_linux.go`
- **Purpose**: Linux rule CRUD/list/filter via rtnetlink (`RTM_NEWRULE/DELRULE/GETRULE`).
- **Important symbols/config**:
  - Mutations: `RuleAdd`, `RuleDel`, `ruleHandle`.
  - Queries: `RuleList`, `RuleListFiltered`.
  - Attr serialization helpers: `RulePortRange.toRtAttrData`, `RuleUIDRange.toRtAttrData`.
  - `FibRuleInvert` and rule `Type` handling (`goto`, `unicast`, etc.).
- **Dependencies**: `nl`, `unix`, `net`, `bytes`.
- **Integration role**: policy routing equivalent of `ip rule`, including advanced selectors (fwmark/mask, uid range, proto, ports).
- **Risks**:
  - `msg.Type` gets changed to `FR_ACT_GOTO` when `Goto` is set; callers must understand this side effect.
  - Filter matching for IP nets uses `.String()` equality, which is simple but representation-sensitive.
- **Study notes**: compare write path (`ruleHandle`) vs parse path (`RuleListFiltered`) to verify attribute parity.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/rule_nonlinux.go`
- **Purpose**: non-Linux fallback for rule type string.
- **Important symbols/config**: `Rule.typeString()`.
- **Dependencies**: none.
- **Integration role**: compile-time portability stub.
- **Risks**: hides type detail on non-Linux.
- **Study notes**: minimal by design.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/socket.go`
- **Purpose**: shared socket diagnosis data structures.
- **Important symbols/config**: `SocketID`, `Socket`, `UnixSocket`, `XDPSocket`, `XDPInfo`, `XDPDiagUmem`, `XDPDiagStats`, `XDP_DU_F_ZEROCOPY`.
- **Dependencies**: `net`.
- **Integration role**: model layer consumed by Linux diag implementations.
- **Risks**: structs mirror kernel ABI; field-size drift would break decode logic.
- **Study notes**: keep aligned with kernel headers referenced in comments.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/socket_linux.go`
- **Purpose**: INET/UNIX socket diagnostic and destroy operations using `NETLINK_INET_DIAG`.
- **Important symbols/config**:
  - Request/parse internals: `socketRequest`, `unixSocketRequest`, serializers/deserializers.
  - APIs: `SocketGet/Destroy`, `SocketDiagTCP*`, `SocketDiagUDP*`, `UnixSocketDiag*`.
  - Attr translators: `attrsToInetDiagTCPInfoResp`, `attrsToInetDiagUDPInfoResp`, `attrsToUnixDiagInfoResp`.
- **Dependencies**: `nl`, `unix`, `syscall`, `net`, `errors`.
- **Integration role**: runtime observability/introspection endpoint for connection-level diagnostics.
- **Risks**:
  - `SocketGet` expects <=2 messages and treats more as error; dump race/duplicates can surface as failures.
  - `UNIX_DIAG_NAME` extraction uses `a.Attr.Len` for slicing, which may include header/padding semantics.
- **Study notes**: execution paths generally tolerate `ErrDumpInterrupted`; caller should retry when needed.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/socket_xdp_linux.go`
- **Purpose**: AF_XDP socket diagnostics and filtered lookup by inode/cookie.
- **Important symbols/config**:
  - `xdpSocketRequest`, `SocketDiagXDP`, `SocketXDPGetInfo`, `socketDiagXDPExecutor`.
  - Decoding pipeline into `XDPDiagInfoResp`.
- **Dependencies**: `nl`, `unix`, `syscall`, `errors`.
- **Integration role**: extends socket diagnostics to XDP datapath sockets.
- **Risks**:
  - No kernel-side filtering support; code dumps all XDP sockets then filters client-side (scalability cost).
  - `xdpSocketRequest.Serialize` allocates `sizeofSocketRequest` instead of `sizeofXDPSocketRequest` (over-allocation/consistency concern).
- **Study notes**: good candidate for performance review on hosts with many AF_XDP sockets.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/tcp.go`
- **Purpose**: TCP diagnostic constants and metric structs.
- **Important symbols/config**: `TCP_*` state constants, `TCPInfo`, `TCPBBRInfo`, `MemInfo`.
- **Dependencies**: none.
- **Integration role**: schema for inet_diag attribute decoding.
- **Risks**: must track kernel struct evolution; field order is ABI-sensitive.
- **Study notes**: comments tie fields to RFC/kernel semantics.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/tcp_linux.go`
- **Purpose**: binary deserialization for `TCPInfo`, `TCPBBRInfo`, `MemInfo`.
- **Important symbols/config**: `deserialize` methods, `tcpBBRInfoLen`, `memInfoLen`, `checkDeserErr`.
- **Dependencies**: `bytes`, `io`, `errors`.
- **Integration role**: decoding backend used by socket diag info APIs.
- **Risks**:
  - `TCPInfo.deserialize` tolerates truncated buffers (returns partial struct on EOF), which is pragmatic but can mask schema mismatch.
  - strict fixed-length checks for BBR/meminfo may reject compatible future/extended payloads.
- **Study notes**: decoder is intentionally linear and version-tolerant only for `TCPInfo`.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/unix_diag.go`
- **Purpose**: UNIX socket diag constants and response container types.
- **Important symbols/config**: `UNIX_DIAG_*`, `UnixDiagInfoResp`, `QueueInfo`.
- **Dependencies**: none.
- **Integration role**: shared definitions for `UnixSocketDiagInfo`.
- **Risks**: enum drift vs kernel headers would mis-map attributes.
- **Study notes**: kept intentionally small; parsing lives in `socket_linux.go`.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/vdpa_linux.go`
- **Purpose**: generic-netlink client for vDPA device/mgmt/config/vstats operations.
- **Important symbols/config**:
  - Domain models: `VDPADev`, `VDPADevConfig`, `VDPADevVStats`, `VDPAMGMTDev`, `VDPANewDevParams`.
  - Utility bit ops: `SetBits`, `IsBitSet`.
  - Request core: `vdpaRequest`, plus typed getters/add/del wrappers.
- **Dependencies**: `nl`, `unix`, `syscall`, `net`, `errors`.
- **Integration role**: programmatic equivalent of `vdpa` CLI workflows.
- **Risks**:
  - Attribute parsing assumes value widths/types by constant; malformed kernel/user payload would panic or misparse.
  - Vendor vstats pair parsing depends on name preceding value.
- **Study notes**: this file is the high-level orchestration; inspect `nl` for command/attribute IDs when debugging compatibility.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/virtio.go`
- **Purpose**: virtio feature/status/device ID constants.
- **Important symbols/config**: `VIRTIO_NET_F_*`, `VIRTIO_NET_S_*`, `VIRTIO_F_*`, `VIRTIO_ID_*`.
- **Dependencies**: none.
- **Integration role**: shared constants used by vDPA and virtio-related feature negotiation logic.
- **Risks**: correctness depends on staying in sync with virtio spec/kernel UAPI.
- **Study notes**: purely declarative; no runtime behavior.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/xdp_diag.go`
- **Purpose**: AF_XDP diag constants and response wrapper.
- **Important symbols/config**: `SOCK_ANY_COOKIE`, `XDP_SHOW_*`, `XDP_DIAG_*`, `XDPDiagInfoResp`.
- **Dependencies**: `nl`.
- **Integration role**: config/enum layer for XDP diag request+decode path.
- **Risks**: enum mismatch breaks decode switches.
- **Study notes**: used directly by `socket_xdp_linux.go`.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/xdp_linux.go`
- **Purpose**: deserializers for XDP UMEM and stats structures.
- **Important symbols/config**: `xdrDiagUmemLen`, `xdrDiagStatsLen`, `deserialize` methods.
- **Dependencies**: `bytes`, `fmt`.
- **Integration role**: low-level decode helpers for XDP diag attrs.
- **Risks**: minimum-length checks allow trailing bytes (forward-compatible, but may hide unexpected layout changes).
- **Study notes**: straightforward fixed-order decoding.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/xfrm_linux.go`
- **Purpose**: shared XFRM enums/types for IPsec protocol/mode/marks.
- **Important symbols/config**: `Proto`, `Mode`, `SADir`, `XfrmMark`, stringers.
- **Dependencies**: `unix`, `fmt`.
- **Integration role**: base type vocabulary for XFRM policy/state/monitor modules.
- **Risks**: minor; mostly enum definitions.
- **Study notes**: this is the common semantic layer for XFRM files.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/xfrm_monitor_linux.go`
- **Purpose**: subscribe to XFRM netlink multicast events (currently expire events).
- **Important symbols/config**:
  - Interface: `XfrmMsg`, concrete `XfrmMsgExpire`.
  - APIs: `XfrmMonitor`, `xfrmMcastGroups`, parser `parseXfrmMsgExpire`.
- **Dependencies**: `nl`, `netns`, `unix`, `fmt`.
- **Integration role**: async event path complementing CRUD/list APIs.
- **Risks**:
  - Unsupported message types currently reported as errors and can terminate usefulness.
  - In `XfrmMonitor`, group selection error path returns `nil` instead of `err` (likely bug).
- **Study notes**: narrow scope now; extend `switch` + groups map for richer monitoring.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/xfrm_policy_linux.go`
- **Purpose**: XFRM policy add/update/delete/get/list/flush and selector/template marshalling.
- **Important symbols/config**:
  - Policy model: `XfrmPolicy`, `XfrmPolicyTmpl`, enums `Dir`, `PolicyAction`.
  - Write/read core: `xfrmPolicyAddOrUpdate`, `xfrmPolicyGetOrDelete`, `parseXfrmPolicy`, `selFromPolicy`.
- **Dependencies**: `nl`, `unix`, `net`, `errors`, `fmt`.
- **Integration role**: policy-plane management for IPsec.
- **Risks**:
  - Family coupling between selector, src/dst templates, and caller-provided filter can be subtle.
  - Template parsing assumes `XFRMA_TMPL` payload is properly sized multiple.
- **Study notes**: treat `selFromPolicy` as canonical selector encoding reference.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/xfrm_state_linux.go`
- **Purpose**: XFRM state (SA) lifecycle, serialization/parsing, replay/limits/stats handling.
- **Important symbols/config**:
  - State model: `XfrmState`, `XfrmStateAlgo`, `XfrmStateEncap`, limits/stats/replay structs.
  - APIs: `XfrmStateAdd/Update/AllocSpi/Del/Get/List/Flush`.
  - Core internals: `xfrmStateAddOrUpdate`, `xfrmStateGetOrDelete`, `parseXfrmState`, `xfrmUsersaInfoFromXfrmState`.
- **Dependencies**: `nl`, `unix`, `net`, `time`, `unsafe`, `errors`, `fmt`.
- **Integration role**: SA-plane companion to policy module; required for actual crypto transform setup.
- **Risks**:
  - `XfrmState.String()` dereferences `*sa.Pcpunum` unconditionally; nil pointer panic risk.
  - Many optional attrs/flags (ESN, output mark, replay) require coherent combinations; invalid combos fail late at kernel.
- **Study notes**: focus on write/read symmetry for algos, marks, replay, and interface attributes when debugging.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/xfrm_unspecified.go`
- **Purpose**: non-Linux stubs for XFRM types.
- **Important symbols/config**: empty `XfrmPolicy`, `XfrmState`.
- **Dependencies**: none.
- **Integration role**: build portability guard for unsupported platforms.
- **Risks**: non-Linux consumers get type presence but no behavior.
- **Study notes**: confirms all functional XFRM logic is Linux-only.

