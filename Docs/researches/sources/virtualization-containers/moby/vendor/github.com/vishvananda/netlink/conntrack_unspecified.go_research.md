# Research: sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/conntrack_unspecified.go

Source group: `group-034055-406f9678d037`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/.gitignore`
- **Purpose/role:** excludes local IDE metadata from the vendored `netlink` subtree.
- **Key config:** ignores `.idea/` and `.vscode/`.
- **Risk/study note:** no runtime impact; only hygiene for contributors editing vendored code.

## `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/CHANGELOG.md`
- **Purpose/role:** minimal release history marker for upstream `netlink`.
- **Key symbols/config:** one entry: `1.0.0 (2018-03-15) Initial release tagging`.
- **Risk/study note:** not useful for feature-level provenance; use git history/tags for deeper change tracing.

## `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/LICENSE`
- **Purpose/role:** legal terms for redistribution/modification of vendored `netlink`.
- **Key config:** Apache License 2.0; includes copyright attribution for Vishvananda Ishaya and Docker.
- **Risk/study note:** downstream distribution must preserve license/notice obligations.

## `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/Makefile`
- **Purpose/role:** local dev/test automation for upstream package.
- **Key symbols/config:** `DEPS` (`netns`, `x/sys/unix`), `test` target runs `go test -test.exec sudo`, `fmt` enforces `gofmt`, dynamic test dir discovery.
- **Dependencies/integration/risk:** assumes root/sudo for tests and legacy `go get` flow; not directly used by Moby build pipeline but useful for validating vendor behavior.

## `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/README.md`
- **Purpose/role:** package-level overview and usage examples (link/address operations).
- **Key symbols/config:** root privileges required; API modeled after `iproute2`; highlights `NewLinkAttrs()` default `TxQLen=-1`.
- **Risk/study note:** examples are high-level only; feature coverage and edge behavior live in Linux-specific files.

## `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/addr.go`
- **Purpose/role:** core address model (`Addr`) and parsing/comparison helpers.
- **Key symbols/config:** `Addr` fields (`IPNet`, `Peer`, `Broadcast`, lifetimes), `ParseAddr`, `Equal`, `PeerEqual`.
- **Dependencies/integration/risk:** depends on `net` and package `ParseIPNet`; `PeerEqual` assumes non-nil `Peer` and can panic if callers don’t guard.

## `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/addr_linux.go`
- **Purpose/role:** Linux netlink implementation for address add/replace/del/list/subscribe.
- **Key symbols/config:** `AddrAdd/Replace/Del`, `AddrList`, `AddrSubscribe*`, `addrHandle`, `parseAddr`; uses `RTM_*ADDR`, `IFA_*`, lifetime/cache attrs, namespace-aware subscriptions.
- **Dependencies/integration/risk:** depends on `nl`, `netns`, `x/sys/unix`; central for container interface IP management. Risks: subtle IPv4/IPv6 peer/local interpretation, mutable `addr.Broadcast` side effect, and partial-list semantics via `ErrDumpInterrupted`.

## `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/bpf_linux.go`
- **Purpose/role:** low-level helper to load a trivial BPF program (mostly test/support utility).
- **Key symbols/config:** `BpfProgType` enum, `BPFAttr`, `loadSimpleBpf` invoking `SYS_BPF`.
- **Dependencies/integration/risk:** depends on raw syscall ABI and `unsafe`; kernel-version/permission sensitive and intentionally minimal (not a full BPF management API).

## `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/bridge_linux.go`
- **Purpose/role:** bridge VLAN and VLAN-tunnel show/add/del/range operations.
- **Key symbols/config:** `BridgeVlanList`, `BridgeVlanTunnelShow`, `BridgeVlanAdd/Del/Range`, `bridgeVlanModify`, `parseTunnelInfo`; `self/master`, `pvid`, `untagged`, range flags.
- **Dependencies/integration/risk:** uses bridge-specific `IFLA_AF_SPEC` nested attrs; important for bridged container networking. Risk: `parseTunnelInfo` assumes prior element exists when handling `RANGE_END` (potential panic if malformed ordering).

## `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/chain.go`
- **Purpose/role:** small model for tc chain identity (`Parent`, `Chain`).
- **Key symbols/config:** `Chain`, `NewChain`, `String`.
- **Integration/risk:** data container consumed by `chain_linux.go`; low risk.

## `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/chain_linux.go`
- **Purpose/role:** Linux tc chain CRUD/list wrappers.
- **Key symbols/config:** `ChainAdd`, `ChainDel`, `ChainList`, `chainModify`; uses `RTM_NEWCHAIN/DELCHAIN/GETCHAIN` and `TCA_CHAIN`.
- **Dependencies/integration/risk:** depends on `nl` tc message encoding; integrates with advanced traffic-control pipelines. `ChainList` preserves `ErrDumpInterrupted` as partial-result signal.

## `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/class.go`
- **Purpose/role:** class model layer for tc (`Class`, `ClassAttrs`, HTB/HFSC structs, stats structs).
- **Key symbols/config:** `HtbClass`, `HfscClass`, `ServiceCurve`, `ClassStatistics`, helper setters (`SetSC/UL/LS`), `GenericClass`.
- **Dependencies/integration/risk:** mostly type definitions used by Linux serializer/parser; note bit-vs-byte conversions are split across files and easy to misuse without reading `class_linux.go`.

## `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/class_linux.go`
- **Purpose/role:** Linux implementation for class add/change/replace/del/list and stats parsing.
- **Key symbols/config:** `classModify`, `classPayload`, `ClassList`, HTB/HFSC parsers, `parseTcStats/parseTcStats2`, rate table helpers via `CalcRtable`.
- **Dependencies/integration/risk:** heavy dependency on `nl` tc structs/attrs. Risks: type assertions rely on `TCA_KIND` coherence; mixed legacy/new stats formats; unit conversions (bits/bytes) must be tracked carefully.

## `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/conntrack_linux.go`
- **Purpose/role:** conntrack table list/flush/create/update/delete plus flow parsing and filter matching.
- **Key symbols/config:** `ConntrackFlow`, `IPTuple`, `ProtoInfo*`, `ConntrackFilter`, `ConntrackDeleteFilters`, extensive nfattr parsing helpers.
- **Dependencies/integration/risk:** depends on netfilter netlink (`NETLINK_NETFILTER`) and manual binary parsing; used by firewall/NAT-aware tooling. Risks: parser alignment complexity, protocol-limited field handling, and best-effort delete behavior when dumps are interrupted.

## `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/conntrack_unspecified.go`
- **Purpose/role:** non-Linux stubs returning `ErrNotImplemented`.
- **Key symbols/config:** placeholder types and method signatures for API compatibility.
- **Integration/risk:** keeps cross-platform builds compiling; behavior intentionally non-functional off Linux.

## `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/devlink_linux.go`
- **Purpose/role:** broad devlink API surface (devices, ports, eswitch, resources, params, function attrs, info).
- **Key symbols/config:** `DevlinkDevice`, `DevlinkPort`, `DevlinkResource`, `DevlinkParam`, `createCmdReq`, parsers for nested attributes and typed param values.
- **Dependencies/integration/risk:** uses generic netlink family `devlink`; critical for smart-NIC/SR-IOV style integrations. Risks: many kernel-attribute assumptions, partial silent parse failures in some helpers, and type-sensitive parameter set paths.

## `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/filter.go`
- **Purpose/role:** filter/action model definitions for tc.
- **Key symbols/config:** `FilterAttrs`, `ActionAttrs`, action/filter structs (`U32` companion types in linux file, `BpfAction`, `MirredAction`, `PoliceAction`, `Flower` model pieces, etc.), `TcAct` helpers.
- **Integration/risk:** shared schema for encode/decode logic in `filter_linux.go`; defaults (e.g., `TC_ACT_PIPE`) matter for behavior and should be explicitly reviewed when composing actions.

## `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/filter_linux.go`
- **Purpose/role:** Linux encode/decode for tc filters/actions, plus policing/rate-table utilities.
- **Key symbols/config:** `filterModify`, `FilterList`, `EncodeActions`, `parseActions`, `parseU32Data/fw/bpf/matchall/flower`, `CalcRtable`, `SerializeRtab`.
- **Dependencies/integration/risk:** central traffic-control integration path. Risks: high complexity in nested attrs, endian conversions, and protocol-specific encoding; careful review needed for Flower mask/flag handling and action parsing coverage.

## `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/fou.go`
- **Purpose/role:** simple data model for FOU/GUE tunnel endpoint configuration.
- **Key symbols/config:** `Fou` fields (`Port`, `Protocol`, `EncapType`, peer/local addresses, interface index).
- **Integration/risk:** consumed by Linux implementation; no behavior here.

## `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/fou_linux.go`
- **Purpose/role:** generic-netlink operations for FOU add/delete/list.
- **Key symbols/config:** `FouFamilyId`, `FouAdd`, `FouDel`, `FouList`, `deserializeFouMsg`; command/attr constants and raw generic-netlink payload assembly.
- **Dependencies/integration/risk:** depends on `fou` genl family availability and kernel support. Notable risk: `FouList` interrupted-dump check references `err` instead of `executeErr`, which can mask intended partial-dump logic.

## `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/fou_unspecified.go`
- **Purpose/role:** non-Linux stubs for FOU API.
- **Key symbols/config:** `FouAdd/Del/List` return `ErrNotImplemented`.
- **Integration/risk:** compile-time portability shim.

## `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/genetlink_linux.go`
- **Purpose/role:** generic netlink family discovery/introspection.
- **Key symbols/config:** `GenlFamily`, `GenlOp`, `GenlMulticastGroup`, `GenlFamilyList`, `GenlFamilyGet`, nested attr parsers.
- **Dependencies/integration/risk:** foundational dependency for feature modules that need family IDs (`devlink`, `gtp`, `fou`); parse failures here block those modules.

## `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/genetlink_unspecified.go`
- **Purpose/role:** non-Linux placeholders for generic-netlink API.
- **Key symbols/config:** empty structs and methods returning `ErrNotImplemented`.
- **Integration/risk:** preserves API shape across build tags.

## `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/gtp_linux.go`
- **Purpose/role:** GTP PDP context list/get/add/delete via generic netlink.
- **Key symbols/config:** `PDP` model, `GTPPDPList`, lookup helpers (`ByTID/ITEI/MSAddress`), `GTPPDPAdd/Del`.
- **Dependencies/integration/risk:** depends on `GENL_GTP` kernel support and link indices; mostly IPv4-oriented attribute usage (`To4`). Similar interrupted-dump check pattern appears with `err` vs `executeErr` in list path.

## `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/handle_linux.go`
- **Purpose/role:** core handle/socket lifecycle for all netlink operations.
- **Key symbols/config:** global `pkgHandle`, `Handle` socket map, `NewHandle*`, `Close`, timeout/buffer/strict-check setters, `newNetlinkRequest`.
- **Dependencies/integration/risk:** central integration point for namespace-scoped operations via `netns` and `nl` sockets. Risks include partial resource leak on constructor failure and caller misuse after `Close`.

## `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/handle_unspecified.go`
- **Purpose/role:** extensive non-Linux stubs for `Handle` methods.
- **Key symbols/config:** methods mirror Linux API but return `ErrNotImplemented`.
- **Integration/risk:** important for cross-platform compile compatibility; behavior intentionally absent.

## `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/inet_diag.go`
- **Purpose/role:** constants and response structs for inet_diag socket diagnostics.
- **Key symbols/config:** `INET_DIAG_*` constants, `InetDiagTCPInfoResp`, `InetDiagUDPInfoResp`.
- **Integration/risk:** model-only file used by diagnostic request/parse logic elsewhere; note minor spelling typo in comment (`constatns`).

## `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/ioctl_linux.go`
- **Purpose/role:** ioctl-related constants and request structs for ethtool/bond interactions.
- **Key symbols/config:** `SIOCETHTOOL`, `ETHTOOL_*`, `Ifreq`, `IfreqSlave`, helper constructors and UDP socket helper.
- **Dependencies/integration/risk:** unsafe pointer-based ABI packing, kernel/ioctl sensitive; correctness depends on exact struct layout and interface name sizing.

## `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/ipset_linux.go`
- **Purpose/role:** full ipset management (protocol/query/create/list/add/del/test/flush/swap) over netfilter netlink.
- **Key symbols/config:** `IPSetEntry`, `IPSetResult`, `IpsetCreateOptions`, `buildEntryData`, `ipsetExecute`, extensive unserialization of nested attrs.
- **Dependencies/integration/risk:** tightly coupled to kernel ipset protocol revisions and set-type feature flags. Risks: revision-selection complexity, broad unknown-attr logging, and errno casting assumptions in error translation.

## `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/link.go`
- **Purpose/role:** primary data-model layer for link types and shared attributes across the library.
- **Key symbols/config:** `Link` interface, `LinkAttrs`, `LinkStatistics*`, many concrete link structs (`Bridge`, `Veth`, `Vxlan`, `Bond`, `Vrf`, `GTP`, etc.), enums/string maps for modes/policies.
- **Dependencies/integration/risk:** foundational for link CRUD in Linux-specific files and for caller type assertions. Risks: very broad surface with many per-type defaults/sentinels; downstream code must set compatible fields per link type/kernel expectations.

