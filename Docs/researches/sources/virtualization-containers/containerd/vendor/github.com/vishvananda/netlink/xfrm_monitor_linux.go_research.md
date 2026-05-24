# Research: sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/xfrm_monitor_linux.go

Source group: `group-029027-15fc5aa7d322`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/route_linux.go`

- **Purpose:** Linux route control plane for `netlink`: add/change/delete/list/get/subscribe routes, plus (de)serialization of advanced route attrs (MPLS, SEG6, BPF, IP6 tunnel, multipath, metrics).
- **Important symbols/config:** `RouteAdd/Replace/Del/List/Get*`, `prepareRouteReq`, `deserializeRoute`; encap/destination types (`MPLSDestination`, `MPLSEncap`, `SEG6Encap`, `SEG6LocalEncap`, `BpfEncap`, `IP6tnlEncap`, `Via`); scope/flag enums.
- **Dependencies:** heavy use of `github.com/vishvananda/netlink/nl`, `golang.org/x/sys/unix`, `netns`; interacts with kernel route netlink families/groups.
- **Integration role:** core implementation behind high-level route APIs used by callers (including vendored containerd stack) for policy routing, SRv6, ECMP, LWT encap, route monitoring.
- **Risks/quirks:** very large attr surface; easy kernel/userspace mismatch. Notable suspicious code paths: `IP6tnlEncap.Decode` reads `ID` via `Uint64(attr.Value[0:4])`; `IP6tnlEncap.Equal` appears inverted for IP equality checks; `routeSubscribeAt(listExisting)` uses `IfInfomsg` for route dump.
- **Study notes:** trace flow as `Route* -> routeHandle -> prepareRouteReq -> req.Execute`; then reverse path `deserializeRoute` for parsing and filter behavior (`RouteListFilteredIter`).

## `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/route_unspecified.go`

- **Purpose:** non-Linux fallback stubs.
- **Important symbols/config:** `Route.ListFlags`, `NexthopInfo.ListFlags`, `Scope.String`, `RouteProtocol.String`.
- **Dependencies:** only `strconv`.
- **Integration role:** keeps cross-platform build compatibility with minimal behavior.
- **Risks:** behavior differences are silent (`unknown`/empty flags).
- **Study notes:** Linux-specific behavior must be tested on Linux files, not here.

## `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/rule.go`

- **Purpose:** shared data model for policy routing rules.
- **Important symbols/config:** `Rule`, `RulePortRange`, `RuleUIDRange`, constructors `NewRule*`.
- **Dependencies:** `net`, `fmt`.
- **Integration role:** typed input/output for Linux rule netlink operations.
- **Risks:** many optional fields; defaults (`-1` sentinels) are meaningful.
- **Study notes:** `String()` uses `typeString()` implemented per-OS file.

## `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/rule_linux.go`

- **Purpose:** Linux implementation for `ip rule` add/del/list/filter.
- **Important symbols/config:** `ruleHandle`, `RuleAdd/Del/ListFiltered`, `FibRuleInvert`, FRA attrs (`FRA_FWMARK`, `FRA_UID_RANGE`, ports/proto/goto).
- **Dependencies:** `nl`, `unix`, netlink route family.
- **Integration role:** policy-routing management including fwmark, uid ranges, iif/oif names, suppress settings.
- **Risks:** family consistency checks are strict; table handling split between `msg.Table` (<256) and `FRA_TABLE` (>=256); filtering compares string forms of CIDRs.
- **Study notes:** serialization and deserialization are mostly symmetric; check `filterMask` logic for expected selectivity.

## `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/rule_nonlinux.go`

- **Purpose:** non-Linux stub for rule type rendering.
- **Important symbols/config:** `Rule.typeString()`.
- **Integration role:** compile compatibility outside Linux.
- **Risks:** no semantic rule typing on non-Linux.

## `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/socket.go`

- **Purpose:** shared socket diagnostic structs (INET/UNIX/XDP).
- **Important symbols/config:** `SocketID`, `Socket`, `UnixSocket`, `XDPSocket`, `XDPInfo`, `XDPDiagUmem`, `XDPDiagStats`.
- **Dependencies:** `net`.
- **Integration role:** model layer consumed by Linux diagnostic/parsing code.
- **Risks:** field layout must exactly match kernel UAPI packing.
- **Study notes:** paired with `socket_linux.go`/`socket_xdp_linux.go` deserializers.

## `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/socket_linux.go`

- **Purpose:** Linux inet/unix socket diag and socket destroy/get APIs.
- **Important symbols/config:** request serializers (`socketRequest`, `unixSocketRequest`), parsers, `SocketGet`, `SocketDestroy`, `SocketDiagTCP/UDP`, `UnixSocketDiag*`, attr-to-response mappers.
- **Dependencies:** `nl`, `unix`, `syscall`.
- **Integration role:** runtime socket introspection used for debugging/observability and limited control (`SOCK_DESTROY`).
- **Risks:** strict size assumptions and manual byte parsing; errors in attr parsing can truncate diagnostic results; `SocketDestroy` only supports IPv4 TCP.
- **Study notes:** `ExecuteIter` pattern is used to tolerate dump interruption and stream results.

## `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/socket_xdp_linux.go`

- **Purpose:** AF_XDP socket diagnostics, filtering helper by inode/cookie.
- **Important symbols/config:** `xdpSocketRequest`, `SocketDiagXDP`, `SocketXDPGetInfo`, `socketDiagXDPExecutor`, `attrsToXDPDiagInfoResp`.
- **Dependencies:** `nl`, `unix`, `syscall`.
- **Integration role:** XDP observability path (rings, UMEM, stats) in same netlink library.
- **Risks:** `Serialize()` allocates `sizeofSocketRequest` not `sizeofXDPSocketRequest` (layout-size mismatch risk); dump-only query then client-side filtering can be costly.
- **Study notes:** unlike route/rule APIs, this path uses explicit `Subscribe/Send/Receive` loop and handles `NLMSG_DONE` manually.

## `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/tcp.go`

- **Purpose:** TCP-related constants and response structs for sock_diag attrs.
- **Important symbols/config:** TCP state constants, `TCPInfo`, `TCPBBRInfo`, `MemInfo`.
- **Integration role:** schema for decoded diagnostics.
- **Risks:** kernel may evolve struct tail fields; parser must remain tolerant.
- **Study notes:** parsed by `tcp_linux.go` and attached in `socket_linux.go`.

## `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/tcp_linux.go`

- **Purpose:** binary deserialization of TCP/BBR/mem sock_diag payloads.
- **Important symbols/config:** `TCPInfo.deserialize`, `TCPBBRInfo.deserialize`, `MemInfo.deserialize`, `checkDeserErr`.
- **Dependencies:** `bytes`, `io`.
- **Integration role:** converts raw netlink attrs to typed telemetry.
- **Risks:** sequential `Next()` parsing relies on exact field order; partial buffers silently accepted for `TCPInfo` (EOF treated as success), which can hide truncated payloads.
- **Study notes:** tolerant parsing is intentional for kernel version variance.

## `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/unix_diag.go`

- **Purpose:** UNIX diag constants and response wrapper types.
- **Important symbols/config:** `UNIX_DIAG_*`, `UnixDiagInfoResp`, `QueueInfo`.
- **Integration role:** constants shared by unix socket diag request/parse path.
- **Risks:** enum drift with kernel headers.

## `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/vdpa_linux.go`

- **Purpose:** generic-netlink client for vDPA device/mgmt/config/vstats operations.
- **Important symbols/config:** models (`VDPADev`, `VDPADevConfig`, `VDPAMGMTDev`, etc.), helpers `SetBits/IsBitSet`, request core `vdpaRequest`, public CRUD/query methods.
- **Dependencies:** `nl` generic netlink family lookup (`VDPA_GENL_NAME`), `unix`, `syscall`, `net`.
- **Integration role:** exposes `vdpa` CLI-like management through Go API.
- **Risks:** attribute parsing assumes expected payload sizes/order; vendor vstats pairing (`NAME` then `VALUE`) depends on message ordering.
- **Study notes:** all commands route through `vdpaRequest`; first inspect that when debugging failures.

## `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/virtio.go`

- **Purpose:** constants for virtio feature bits, status flags, config bits, and device IDs.
- **Important symbols/config:** `VIRTIO_NET_F_*`, `VIRTIO_F_*`, `VIRTIO_ID_*`, transitional IDs.
- **Integration role:** shared bit definitions consumed by vDPA/virtio-related logic.
- **Risks:** constants must track virtio spec/kernel additions.

## `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/xdp_diag.go`

- **Purpose:** shared XDP diag constants and response type.
- **Important symbols/config:** `SOCK_ANY_COOKIE`, `XDP_SHOW_*`, `XDP_DIAG_*`, `XDPDiagInfoResp`.
- **Dependencies:** `nl` for no-cookie constant.
- **Integration role:** contract between XDP request and parsing code.
- **Risks:** show flag/attr mismatch leads to missing parsed fields.

## `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/xdp_linux.go`

- **Purpose:** deserializers for XDP UMEM and XDP stats attrs.
- **Important symbols/config:** `XDPDiagUmem.deserialize`, `XDPDiagStats.deserialize`, length guards.
- **Dependencies:** `bytes`, `fmt`.
- **Integration role:** used by `socket_xdp_linux.go` attribute mapping.
- **Risks:** strict minimum lengths; extra trailing bytes are ignored.

## `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/xfrm_linux.go`

- **Purpose:** base XFRM/IPsec enums and shared types.
- **Important symbols/config:** `Proto`, `Mode`, `SADir`, `XfrmMark` and their `String()` methods.
- **Dependencies:** `unix`, `fmt`.
- **Integration role:** foundational typing for policy/state/monitor XFRM files.
- **Risks:** enum-string mapping must remain aligned with kernel UAPI.

## `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/xfrm_monitor_linux.go`

- **Purpose:** subscription/monitoring for XFRM events (currently expire events).
- **Important symbols/config:** `XfrmMsg` interface, `XfrmMsgExpire`, `XfrmMonitor`, `xfrmMcastGroups`.
- **Dependencies:** `nl`, `netns`, `unix`.
- **Integration role:** async event stream (channel-based) for SA expiry handling.
- **Risks:** `XfrmMonitor` returns `nil` when `xfrmMcastGroups` errors (likely bug: should return `err`); only supports `XFRM_MSG_EXPIRE`, other types treated as errors.
- **Study notes:** kernel sender PID check is strict; invalid sender aborts stream.

## `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/xfrm_policy_linux.go`

- **Purpose:** Linux IPsec policy lifecycle (add/update/get/list/delete/flush) and parse/serialize.
- **Important symbols/config:** `Dir`, `PolicyAction`, `XfrmPolicy`, `XfrmPolicyTmpl`, `selFromPolicy`, `parseXfrmPolicy`.
- **Dependencies:** `nl`, `unix`, `net`.
- **Integration role:** user-facing `ip xfrm policy` equivalent in Go.
- **Risks:** selector family/port-mask correctness critical; template serialization assumes fixed `SizeofXfrmUserTmpl` strides.
- **Study notes:** mark/ifid attrs are optional but important in multi-tenant routing contexts.

## `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/xfrm_state_linux.go`

- **Purpose:** Linux IPsec state (SA) lifecycle, SPI allocation, attr encoding/decoding, limits/stats conversion.
- **Important symbols/config:** `XfrmState*` structs, algo writers (`writeStateAlgo*`), replay helpers, `xfrmStateAddOrUpdate`, `parseXfrmState`, flush/get/list/delete.
- **Dependencies:** `nl`, `unix`, `unsafe`, `time`, `net`.
- **Integration role:** full `ip xfrm state` management path.
- **Risks:** many optional attrs/flags (`ESN`, replay, output mark, extra SA flags) with kernel-version sensitivity; `XfrmState.String()` dereferences `*sa.Pcpunum` without nil check (panic risk in formatting).
- **Study notes:** core conversion boundary is `xfrmUsersaInfoFromXfrmState` and `xfrmStateFromXfrmUsersaInfo`; verify these first during troubleshooting.

## `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/xfrm_unspecified.go`

- **Purpose:** non-Linux stubs for XFRM types.
- **Important symbols/config:** empty `XfrmPolicy`, `XfrmState` definitions.
- **Integration role:** allows non-Linux builds to type-check.
- **Risks:** no functionality; accidental use outside Linux yields no-op type surface only.

