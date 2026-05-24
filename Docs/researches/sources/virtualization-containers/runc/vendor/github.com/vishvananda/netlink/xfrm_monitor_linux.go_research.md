# Research: sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/xfrm_monitor_linux.go

Source group: `group-037135-e5b1dae3795a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/route_linux.go`
- **Purpose:** Linux route control plane for add/change/delete/get/list/subscribe, plus serialization/deserialization for advanced route attrs (MPLS, SEG6, BPF, IP6 tunnel, metrics, multipath).
- **Important symbols/config:** `RouteAdd/Replace/Del`, `prepareRouteReq`, `deserializeRoute`, `RouteListFilteredIter`, `RouteGetWithOptions`, `RouteSubscribeWithOptions`; encapsulation types `MPLSEncap`, `SEG6Encap`, `SEG6LocalEncap`, `BpfEncap`, `IP6tnlEncap`, `Via`.
- **Dependencies:** heavy use of internal `nl` marshaling helpers, `golang.org/x/sys/unix` constants/RT attrs, `netns` for namespace subscriptions.
- **Integration role:** core backend used by higher-level callers (including container runtimes) to map Go `Route` objects to kernel rtnetlink messages and back.
- **Risks:** several sharp edges: unsupported/partial decode paths (IP6 tc/flags/opts), limited multipath encap decode coverage, many attr slice reads without explicit length checks, and likely logic defects in `IP6tnlEncap.Equal` and `IP6tnlEncap.Decode` (`Uint64` from 4-byte slice).
- **Study notes:** start from `prepareRouteReq` (encode path) and `deserializeRoute` (decode path); trace `RTA_ENCAP(_TYPE)`, `RTA_MULTIPATH`, and `RTA_METRICS` handling to understand feature completeness.

### FILE: `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/route_unspecified.go`
- **Purpose:** non-Linux fallback implementations for route-related string/flag helpers.
- **Important symbols/config:** `Route.ListFlags`, `NexthopInfo.ListFlags`, `Scope.String`, `RouteProtocol.String`.
- **Dependencies:** only `strconv`.
- **Integration role:** compile-time portability shim so package builds on non-Linux.
- **Risks:** behavior is intentionally minimal (`unknown`/numeric), so feature parity is absent outside Linux.
- **Study notes:** treat as API compatibility scaffolding, not functional routing logic.

### FILE: `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/rule.go`
- **Purpose:** data model for policy routing rules and helper constructors.
- **Important symbols/config:** `Rule`, `NewRule`, `RulePortRange`, `RuleUIDRange`, `String()`.
- **Dependencies:** `net`, `fmt`.
- **Integration role:** shared object used by Linux rule handlers for request construction/filtering.
- **Risks:** defaults in `NewRule` use sentinel values (`-1`, nil) that callers must preserve/understand.
- **Study notes:** read this before `rule_linux.go`; it defines semantic fields mapped to FRA attrs.

### FILE: `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/rule_linux.go`
- **Purpose:** Linux rtnetlink implementation for `ip rule` add/delete/list/filter operations.
- **Important symbols/config:** `ruleHandle`, `RuleAdd/Del`, `RuleListFiltered`, `FibRuleInvert`, `typeString`, `toRtAttrData`.
- **Dependencies:** `nl` attribute encoding/parsing, `unix` rtnetlink constants.
- **Integration role:** converts `Rule` structs to/from FRA_* attributes and kernel `RtMsg`.
- **Risks:** parser assumes expected attr lengths (direct slicing), and filtering compares `String()` for IPNets (simple but not canonicalization-aware).
- **Study notes:** key mapping table is in `ruleHandle` (encode) and `RuleListFiltered` switch (decode); compare both for round-trip coverage.

### FILE: `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/rule_nonlinux.go`
- **Purpose:** non-Linux stub for rule type rendering.
- **Important symbols/config:** `Rule.typeString()`.
- **Dependencies:** none.
- **Integration role:** keeps non-Linux build path compiling.
- **Risks:** always empty type string; no behavior parity.
- **Study notes:** pure portability stub.

### FILE: `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/socket.go`
- **Purpose:** socket diagnostic data types (INET/UNIX/XDP and related info blocks).
- **Important symbols/config:** `SocketID`, `Socket`, `UnixSocket`, `XDPSocket`, `XDPInfo`, `XDPDiagUmem`, `XDPDiagStats`.
- **Dependencies:** `net`.
- **Integration role:** shared structs populated by Linux diag query code.
- **Risks:** plain structs; correctness depends on deserializers elsewhere.
- **Study notes:** use as schema reference when reading `socket_linux.go` and `socket_xdp_linux.go`.

### FILE: `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/socket_linux.go`
- **Purpose:** Linux `sock_diag` querying/destruction for TCP/UDP/UNIX sockets with optional extended diagnostics.
- **Important symbols/config:** `socketRequest`, `unixSocketRequest`, `SocketGet`, `SocketDestroy`, `SocketDiagTCP/UDP`, `UnixSocketDiag`, attr parsers `attrsTo*Resp`.
- **Dependencies:** `nl` netlink transport/parsing, `unix` socket diag constants.
- **Integration role:** runtime introspection path for connection/socket metadata and tcp/mem details.
- **Risks:** partial protocol support (`SocketDestroy` IPv4 TCP only), parse failures inside iterators return `false` without surfaced parse detail, strict assumptions on message counts in `SocketGet`.
- **Study notes:** serialization uses mixed byte orders (native + network) per kernel UAPI; verify with `sizeof*` constants and struct layouts.

### FILE: `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/socket_xdp_linux.go`
- **Purpose:** Linux AF_XDP diagnostics collection and filtering.
- **Important symbols/config:** `xdpSocketRequest`, `SocketDiagXDP`, `SocketXDPGetInfo`, `socketDiagXDPExecutor`, `attrsToXDPDiagInfoResp`.
- **Dependencies:** `nl` subscribe/send/receive helpers, `unix` diag constants.
- **Integration role:** obtains XDP socket inventory + UMEM/ring/stats info and offers post-filter by inode/cookie.
- **Risks:** request serializer allocates `sizeofSocketRequest` instead of `sizeofXDPSocketRequest` (likely over-allocation/maintenance bug), no kernel-side filtering so lookup scales by full dump.
- **Study notes:** executor loop mirrors raw netlink receive patterns (`NLMSG_DONE`, `NLMSG_ERROR`, `NLM_F_DUMP_INTR`), useful template for other streaming dumps.

### FILE: `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/tcp.go`
- **Purpose:** definitions for TCP state constants and diag payload structs.
- **Important symbols/config:** `TCP_*` states, `TCPInfo`, `TCPBBRInfo`, `MemInfo`.
- **Dependencies:** none.
- **Integration role:** model consumed by socket diag parsers.
- **Risks:** struct tracks kernel layout evolution; field drift across kernel versions can silently affect decode completeness.
- **Study notes:** pair with `tcp_linux.go` to see truncation-tolerant decode behavior.

### FILE: `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/tcp_linux.go`
- **Purpose:** binary deserialization for TCP/BBR/memory diag payloads.
- **Important symbols/config:** `TCPInfo.deserialize`, `TCPBBRInfo.deserialize`, `MemInfo.deserialize`, `checkDeserErr`.
- **Dependencies:** `bytes`, `io`.
- **Integration role:** decodes optional sock_diag attributes used by TCP/UDP info APIs.
- **Risks:** `TCPInfo.deserialize` tolerates short buffers by returning nil on exhaustion, which is robust but may hide partial-data situations.
- **Study notes:** bit extraction for `Snd_wscale/Rcv_wscale` and fastopen/rate-limit flags is a key detail.

### FILE: `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/unix_diag.go`
- **Purpose:** UNIX socket diag attribute constants and response model.
- **Important symbols/config:** `UNIX_DIAG_*`, `UnixDiagInfoResp`, `QueueInfo`.
- **Dependencies:** none.
- **Integration role:** schema for UNIX diag parsing results.
- **Risks:** constants reflect kernel UAPI; version skew can introduce unknown attrs.
- **Study notes:** used directly in `attrsToUnixDiagInfoResp`.

### FILE: `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/vdpa_linux.go`
- **Purpose:** Generic-netlink client for VDPA device/mgmt/config/vstats CRUD and queries.
- **Important symbols/config:** `VDPADev*` structs, `VDPANewDevParams`, bit helpers `SetBits`/`IsBitSet`, `vdpaRequest`, `VDPA*` API surface.
- **Dependencies:** `nl` generic-netlink family/attrs, `unix`, `net`.
- **Integration role:** bridges userspace automation to `vdpa` kernel generic-netlink interface.
- **Risks:** attr parsing is optimistic on value lengths; caller-facing “not found” semantics are message-count based; typo-heavy comments indicate lower polish area.
- **Study notes:** follow flow `VDPA*` API → `vdpa*Get` helpers → `vdpaRequest` to understand uniform request pipeline.

### FILE: `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/virtio.go`
- **Purpose:** virtio feature/status/device-ID constant catalog.
- **Important symbols/config:** `VIRTIO_NET_F_*`, `VIRTIO_NET_S_*`, generic `VIRTIO_F_*`, `VIRTIO_ID_*`.
- **Dependencies:** none.
- **Integration role:** shared symbolic constants for VDPA/virtio-related configuration logic.
- **Risks:** static constants need periodic sync with kernel/virtio specs.
- **Study notes:** frequently combined with bit helpers (`SetBits`, `IsBitSet`) in VDPA flows.

### FILE: `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/xdp_diag.go`
- **Purpose:** XDP diag show flags, attr IDs, and response wrapper.
- **Important symbols/config:** `SOCK_ANY_COOKIE`, `XDP_SHOW_*`, `XDP_DIAG_*`, `XDPDiagInfoResp`.
- **Dependencies:** `nl` for cookie constant composition.
- **Integration role:** constant layer used by XDP diag request/response code.
- **Risks:** correctness depends on staying aligned with kernel XDP diag UAPI.
- **Study notes:** `SOCK_ANY_COOKIE` matches dual-uint32 no-cookie representation used in filters.

### FILE: `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/xdp_linux.go`
- **Purpose:** deserializers for XDP UMEM and XDP stats diagnostic payloads.
- **Important symbols/config:** `XDPDiagUmem.deserialize`, `XDPDiagStats.deserialize`, `xdrDiagUmemLen`, `xdrDiagStatsLen`.
- **Dependencies:** `bytes`, `fmt`.
- **Integration role:** downstream decoder used by XDP diag attribute parsing.
- **Risks:** only validates minimum length (`<`), not exact length; trailing bytes ignored.
- **Study notes:** compact and direct mapping to fixed-size kernel structs.

### FILE: `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/xfrm_linux.go`
- **Purpose:** core XFRM/IPsec enums and shared types (`Proto`, `Mode`, `SADir`, `XfrmMark`) with stringers.
- **Important symbols/config:** `XFRM_PROTO_*`, `XFRM_MODE_*`, `XFRM_SA_DIR_*`, `XfrmMark`.
- **Dependencies:** `unix`, `fmt`.
- **Integration role:** foundational type layer reused by xfrm policy/state modules.
- **Risks:** minimal; mostly constant mappings.
- **Study notes:** these enums are the vocabulary for the rest of XFRM code.

### FILE: `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/xfrm_monitor_linux.go`
- **Purpose:** asynchronous XFRM netlink monitor (currently expire events).
- **Important symbols/config:** `XfrmMonitor`, `XfrmMsg` interface, `XfrmMsgExpire`, `xfrmMcastGroups`.
- **Dependencies:** `nl` subscribe APIs, `netns`, `unix`.
- **Integration role:** event-stream hook for SA lifecycle notifications.
- **Risks:** error handling bug: if `xfrmMcastGroups` fails, function returns `nil` instead of error; also sends to `errorChan` without nil guard.
- **Study notes:** message coverage is narrow (`XFRM_MSG_EXPIRE` only); extending monitor requires both group mapping and decode branches.

### FILE: `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/xfrm_policy_linux.go`
- **Purpose:** XFRM policy add/update/delete/get/list/flush and selector/template marshaling.
- **Important symbols/config:** `XfrmPolicy`, `XfrmPolicyTmpl`, `Dir`, `PolicyAction`, `selFromPolicy`, `parseXfrmPolicy`, `xfrmPolicyAddOrUpdate`.
- **Dependencies:** `nl` XFRM structs/attrs, `unix`, `net`.
- **Integration role:** policy-plane management for IPsec routing/security domains.
- **Risks:** template decode loops assume `attr.Value` aligned to `SizeofXfrmUserTmpl`; malformed payloads could panic/slice invalidly.
- **Study notes:** `selFromPolicy` is central for matching semantics (prefixes, ports, proto, ifindex).

### FILE: `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/xfrm_state_linux.go`
- **Purpose:** XFRM state (SA) lifecycle APIs plus full encode/decode of algos/marks/encap/replay/flags/statistics.
- **Important symbols/config:** `XfrmState`, `XfrmStateAlgo`, `XfrmStateEncap`, `xfrmStateAddOrUpdate`, `parseXfrmState`, `xfrmUsersaInfoFromXfrmState`, `writeReplayEsn`.
- **Dependencies:** `nl` XFRM wire structs, `unix`, `net`, `time`, `unsafe`.
- **Integration role:** main SA-plane engine for creating/updating/querying/deleting IPsec state in kernel.
- **Risks:** `XfrmState.String()` dereferences `*sa.Pcpunum` unconditionally (nil-pointer panic risk); multiple attr decodes assume valid lengths.
- **Study notes:** ESN handling is important: sets flag, zeroes legacy replay window, and sends `XFRMA_REPLAY_ESN_VAL`.

### FILE: `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/xfrm_unspecified.go`
- **Purpose:** non-Linux placeholder types for XFRM API compatibility.
- **Important symbols/config:** empty `XfrmPolicy`, `XfrmState` type definitions.
- **Dependencies:** none.
- **Integration role:** allows package compilation where Linux XFRM functionality is unavailable.
- **Risks:** non-functional stubs can mislead callers expecting runtime behavior on non-Linux.
- **Study notes:** these are compile-time shims only; all real behavior is Linux-specific.

