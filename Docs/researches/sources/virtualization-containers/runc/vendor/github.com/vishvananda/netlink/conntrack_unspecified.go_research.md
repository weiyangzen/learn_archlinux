# Research: sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/conntrack_unspecified.go

Source group: `group-037133-ec1f634d79bc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/.gitignore`
- **Purpose:** Ignore local IDE/editor metadata.
- **Important config:** `.idea/`, `.vscode/`.
- **Dependencies:** None.
- **Integration role:** Keeps vendored tree clean/reproducible across contributors.
- **Risks / study notes:** No runtime impact; only affects developer workflow hygiene.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/CHANGELOG.md`
- **Purpose:** Release history marker.
- **Important symbols/config:** `1.0.0 (2018-03-15)` initial tag.
- **Dependencies:** None.
- **Integration role:** Version provenance for the vendored snapshot.
- **Risks / study notes:** Very sparse; for behavior changes, rely on git history/tests rather than this file.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/LICENSE`
- **Purpose:** Apache-2.0 license terms.
- **Important symbols/config:** Redistribution conditions, patent grant/termination, NOTICE handling, warranty disclaimer.
- **Dependencies:** Legal metadata only.
- **Integration role:** Governs reuse/distribution of this vendored package in runc.
- **Risks / study notes:** Downstream modifications must preserve notices and comply with Apache-2.0 requirements.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/Makefile`
- **Purpose:** Local test/format/dependency bootstrap for netlink package.
- **Important symbols/config:** `DIRS`, `DEPS`, `testdirs` macro, `fmt` target, `test` target runs `go test` via `sudo`.
- **Dependencies:** `github.com/vishvananda/netns`, `golang.org/x/sys/unix`, `gofmt`.
- **Integration role:** Encodes expected dev/test flow for privileged netlink tests.
- **Risks / study notes:** Uses `go get` (legacy style) and root-required tests; less relevant in modern module workflows.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/README.md`
- **Purpose:** Package overview and quick usage.
- **Important symbols/config:** API modeled after `iproute2`; examples `LinkAdd`, `AddrAdd`, `NewLinkAttrs`.
- **Dependencies:** Linux netlink privileges/root, `netns` for tests.
- **Integration role:** Conceptual map for high-level API and design intent.
- **Risks / study notes:** Docs mention future gaps; validate unsupported areas before relying in production paths.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/addr.go`
- **Purpose:** Core address model/parsing/comparison helpers.
- **Important symbols/config:** `Addr`, `ParseAddr`, `Equal`, `PeerEqual`.
- **Dependencies:** `net`, `strings`, `fmt`, and `ParseIPNet` from package.
- **Integration role:** Shared value object for addr add/del/list/subscribe APIs.
- **Risks / study notes:** `PeerEqual` assumes non-nil peers and can panic if `Peer` is unset.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/addr_linux.go`
- **Purpose:** Linux addr CRUD, listing, parsing, and subscription via rtnetlink.
- **Important symbols/config:** `AddrAdd/Replace/Del/List`, `addrHandle`, `parseAddr`, `AddrSubscribe*`, `AddrSubscribeOptions`.
- **Dependencies:** `nl` marshaling layer, `netns`, `unix` constants/syscalls.
- **Integration role:** Implements `ip addr`-equivalent behavior for callers and handle-scoped operations.
- **Risks / study notes:** Mutates `addr.Broadcast` during add; subscription goroutine closes channel and depends on caller handling backpressure/done lifecycle.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/bpf_linux.go`
- **Purpose:** Minimal helper to load a trivial BPF program for tests.
- **Important symbols/config:** `BpfProgType` enum, `BPFAttr`, `loadSimpleBpf`.
- **Dependencies:** raw `SYS_BPF` syscall via `x/sys/unix`, `unsafe`.
- **Integration role:** Test/support primitive for BPF-related paths.
- **Risks / study notes:** Hard-coded command number and raw pointers are kernel/ABI sensitive.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/bridge_linux.go`
- **Purpose:** Bridge VLAN and VLAN-tunnel list/add/del/range operations.
- **Important symbols/config:** `BridgeVlanList`, `BridgeVlanTunnelShow`, `bridgeVlanModify`, tunnel/VLAN range flags.
- **Dependencies:** rtnetlink `RTM_GETLINK/SETLINK/DELLINK`, `nl` bridge constants.
- **Integration role:** Maps `bridge vlan ...` operations to typed API.
- **Risks / study notes:** `parseTunnelInfo` assumes prior entry when handling `RANGE_END`; malformed order could panic on `results[len(results)-1]`.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/chain.go`
- **Purpose:** Traffic-control chain value object.
- **Important symbols/config:** `Chain{Parent, Chain}`, `NewChain`, `String`.
- **Dependencies:** `fmt`.
- **Integration role:** Shared argument/result type for tc chain APIs.
- **Risks / study notes:** Pure data type; no validation on handles/parents.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/chain_linux.go`
- **Purpose:** Linux tc chain add/del/list.
- **Important symbols/config:** `ChainAdd`, `ChainDel`, `ChainList`, `chainModify`, `TCA_CHAIN`.
- **Dependencies:** `nl.TcMsg`, rtnetlink chain message types, `ErrDumpInterrupted` handling.
- **Integration role:** Provides `tc chain` parity through Handle/global entrypoints.
- **Risks / study notes:** List sets `chain.Parent = parent` from request context; ensure caller filter parent matches expected semantics.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/class.go`
- **Purpose:** TC class models and class statistics types.
- **Important symbols/config:** `Class` interface, `ClassAttrs`, `HtbClass`, `HfscClass`, `ServiceCurve`, `ClassStatistics`.
- **Dependencies:** `fmt`; Linux numeric semantics are encoded in field comments and setters.
- **Integration role:** Frontend representations consumed/produced by class Linux serializers.
- **Risks / study notes:** Unit conversions (bits vs bytes, ms vs seconds in comments) require careful cross-check when populating curves/rates.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/class_linux.go`
- **Purpose:** Linux tc class add/change/replace/del/list and stats parsing.
- **Important symbols/config:** `NewHtbClass`, `classModify`, `classPayload`, `parseHtbClassData`, `parseHfscClassData`, `parseTcStats*`.
- **Dependencies:** `nl` tc structs/attrs, binary parsing, rate table helpers from filter code.
- **Integration role:** Serialization/deserialization backbone for class operations.
- **Risks / study notes:** HTB/HFSC conversions divide/multiply by 8; incorrect caller assumptions on units can misconfigure bandwidth.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/conntrack_linux.go`
- **Purpose:** Conntrack table list/flush/create/update/delete and flow/filter parsing.
- **Important symbols/config:** `ConntrackFlow`, `IPTuple`, `ConntrackFilter`, `ConntrackDeleteFilters`, netfilter attr parsers.
- **Dependencies:** netfilter netlink (`NETLINK_NETFILTER`), `nl` CTA constants, binary readers.
- **Integration role:** User-space control plane for conntrack state via netlink.
- **Risks / study notes:** Parser is complex and partially protocol-specific (full write support only for TCP protoinfo); malformed attrs or alignment assumptions can break decode.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/conntrack_unspecified.go`
- **Purpose:** Non-Linux stubs.
- **Important symbols/config:** placeholder types and methods returning `ErrNotImplemented`.
- **Dependencies:** package-level `ErrNotImplemented`.
- **Integration role:** Maintains cross-platform buildability.
- **Risks / study notes:** API compiles on non-Linux but is functionally unavailable.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/devlink_linux.go`
- **Purpose:** Devlink device/port/eswitch/resource/param/info management.
- **Important symbols/config:** `DevlinkDevice`, `DevlinkPort`, `DevlinkResource`, `DevlinkParam`, `DevlinkSetDeviceParam`, parse helpers.
- **Dependencies:** generic netlink family discovery (`GENL_DEVLINK_NAME`), nested attr parsing in `nl`.
- **Integration role:** High-level coverage of `devlink` CLI operations for NIC/switch features.
- **Risks / study notes:** Large surface with deep nesting; several type/field quirks (e.g., bool param encoding by empty payload, typo’d “Boundle” fields) merit targeted tests.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/filter.go`
- **Purpose:** TC filter/action type system and common constants.
- **Important symbols/config:** `FilterAttrs`, `ActionAttrs`, action structs (`MirredAction`, `PoliceAction`, etc.), `TcAct`/`TcPolAct`.
- **Dependencies:** `net`, `fmt`; concrete encode/decode in Linux file.
- **Integration role:** Canonical in-memory model for tc filter APIs.
- **Risks / study notes:** Defaults in `New*Action` constructors affect runtime behavior if caller omits explicit action code.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/filter_linux.go`
- **Purpose:** Linux tc filter/action encode/decode, CRUD/list, and rate-table math helpers.
- **Important symbols/config:** `filterModify`, `FilterList`, `EncodeActions`, `parseActions`, `parseU32Data`, `Flower.encode/decode`, `CalcRtable`.
- **Dependencies:** rtnetlink tc attrs, `nl` serializers, endian conversions.
- **Integration role:** Critical path for configuring qdisc filter rules and actions.
- **Risks / study notes:** Notable edge risk in `Flower.encode` using `EncSrcIPMask` for destination encapsulation mask; verify behavior against kernel expectations.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/fou.go`
- **Purpose:** Data model for FOU/GUE endpoint config.
- **Important symbols/config:** `Fou` fields (family/port/protocol/encap/local/peer/ifindex).
- **Dependencies:** `net.IP`.
- **Integration role:** Shared DTO for Linux/non-Linux FOU APIs.
- **Risks / study notes:** Struct-only file; validation is enforced in Linux implementation.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/fou_linux.go`
- **Purpose:** Generic netlink operations for FOU add/del/list.
- **Important symbols/config:** `FouFamilyId`, `FOU_CMD_*`, `FOU_ATTR_*`, `FouAdd/Del/List`, `deserializeFouMsg`.
- **Dependencies:** `GenlFamilyGet("fou")`, `nl` attr serialize/parse.
- **Integration role:** Exposes kernel UDP encapsulation endpoint management.
- **Risks / study notes:** `FouList` checks `errors.Is(err, ErrDumpInterrupted)` against stale `err` variable instead of `executeErr`; interruption handling likely incorrect.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/fou_unspecified.go`
- **Purpose:** Non-Linux FOU stubs.
- **Important symbols/config:** `FouAdd`, `FouDel`, `FouList` return `ErrNotImplemented`.
- **Dependencies:** none beyond package error.
- **Integration role:** Cross-platform compile guard.
- **Risks / study notes:** No functionality outside Linux.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/genetlink_linux.go`
- **Purpose:** Generic netlink family discovery/listing/parsing.
- **Important symbols/config:** `GenlFamily`, `GenlOp`, `GenlMulticastGroup`, `GenlFamilyList`, `GenlFamilyGet`.
- **Dependencies:** netlink control family attrs (`GENL_CTRL_*`), `nl.ParseRouteAttr`.
- **Integration role:** Foundational utility used by devlink/fou/gtp and other generic-netlink modules.
- **Risks / study notes:** `GenlFamilyGet` expects exactly one parsed family; unusual kernel replies become hard errors.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/genetlink_unspecified.go`
- **Purpose:** Non-Linux generic-netlink stubs.
- **Important symbols/config:** empty struct placeholders and `ErrNotImplemented` methods.
- **Dependencies:** none beyond package error.
- **Integration role:** Preserves API shape off Linux.
- **Risks / study notes:** Any code path requiring family discovery must gate on OS.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/gtp_linux.go`
- **Purpose:** GTP PDP context query/add/delete via generic netlink.
- **Important symbols/config:** `PDP`, `GTPPDPList/ByTID/ByITEI/ByMSAddress/Add/Del`, `parsePDP`.
- **Dependencies:** `GENL_GTP_NAME` family, link index from `Link.Attrs()`, netlink attrs.
- **Integration role:** Enables control-plane operations for kernel GTP tunneling interfaces.
- **Risks / study notes:** `GTPPDPList` interruption check uses wrong variable (`err` vs `executeErr`), mirroring a likely bug pattern seen elsewhere.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/handle_linux.go`
- **Purpose:** Core `Handle` lifecycle/socket management and request creation.
- **Important symbols/config:** `pkgHandle`, `Handle{sockets}`, `NewHandle*`, `SetSocketTimeout`, `SetSocketReceiveBufferSize`, `SetStrictCheck`, `newNetlinkRequest`.
- **Dependencies:** `nl` socket abstraction, `netns`, `unix` socket options/timevals.
- **Integration role:** Central plumbing layer all feature modules rely on for namespace-scoped netlink I/O.
- **Risks / study notes:** If `h.sockets == nil`, falls back to global request sequence path; behavior differs between package-global and explicit handles.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/handle_unspecified.go`
- **Purpose:** Non-Linux handle API stubs.
- **Important symbols/config:** broad method surface returning `ErrNotImplemented`.
- **Dependencies:** placeholder `Handle` type and package error.
- **Integration role:** Keeps large API compile-compatible off Linux.
- **Risks / study notes:** Consumers should treat successful compile on non-Linux as non-functional unless OS-gated.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/inet_diag.go`
- **Purpose:** INET_DIAG constants and response container structs.
- **Important symbols/config:** `INET_DIAG_*` enum, `InetDiagTCPInfoResp`, `InetDiagUDPInfoResp`.
- **Dependencies:** package types `Socket`, `TCPInfo`, `TCPBBRInfo`, `MemInfo`.
- **Integration role:** Typed wrappers for inet_diag query responses in other files.
- **Risks / study notes:** Constant naming typo (`constatns`) is cosmetic; verify enum parity with kernel headers when extending.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/ioctl_linux.go`
- **Purpose:** Low-level ioctl request structs/helpers for ethtool/bond operations.
- **Important symbols/config:** `Ifreq`, `IfreqSlave`, ethtool command constants, `newIoclt*Req`, `getSocketUDP`.
- **Dependencies:** `syscall`, `x/sys/unix`, `unsafe`.
- **Integration role:** Supports legacy ioctl-based features where rtnetlink/generic netlink is not used.
- **Risks / study notes:** ABI/layout sensitive; interface name truncation to `IFNAMSIZ-1` is intentional but should be remembered.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/ipset_linux.go`
- **Purpose:** ipset protocol integration over NETLINK_NETFILTER.
- **Important symbols/config:** `IPSetEntry`, `IPSetResult`, `IpsetCreateOptions`, CRUD/list/test methods, `newIpsetRequest`, `buildEntryData`, `getIpsetDefaultRevision`.
- **Dependencies:** `nl` ipset constants/parsers, binary endian handling, netfilter header.
- **Integration role:** Provides programmatic equivalent of `ipset` CLI management.
- **Risks / study notes:** Revision auto-selection is type/feature specific and incomplete by design; unsupported set types may require explicit revision handling.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/link.go`
- **Purpose:** Primary link model layer defining interface/device types, attributes, enums, and helper mappings.
- **Important symbols/config:** `Link` interface, massive `LinkAttrs`, concrete link structs (`Bridge`, `Veth`, `Vxlan`, `Bond`, `Geneve`, etc.), enum/string maps (bond/vlan/oper states).
- **Dependencies:** `net`, `os`, `strconv`, `fmt`.
- **Integration role:** Core schema used across link add/set/list APIs and higher-level networking features.
- **Risks / study notes:** Very broad surface with many mode enums and sentinel defaults (`-1` patterns); callers must set only supported fields per link type to avoid kernel rejection.

