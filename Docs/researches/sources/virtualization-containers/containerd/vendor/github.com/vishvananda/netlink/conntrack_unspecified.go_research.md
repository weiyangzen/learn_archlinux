# Research: sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/conntrack_unspecified.go

Source group: `group-029025-e9762c734f50`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/.gitignore`
- **Purpose:** Excludes editor project artifacts.
- **Key config:** `.idea/`, `.vscode/`.
- **Dependencies:** None.
- **Integration role:** Keeps vendored tree clean from local IDE metadata.
- **Risks/study notes:** Minimal; only affects contributor hygiene.

### `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/CHANGELOG.md`
- **Purpose:** Release history marker.
- **Key symbols/config:** `1.0.0 (2018-03-15) Initial release tagging`.
- **Dependencies:** None.
- **Integration role:** Provenance/version context for vendored library.
- **Risks/study notes:** Extremely sparse; not useful for feature-level archaeology.

### `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/LICENSE`
- **Purpose:** Apache-2.0 license grant and conditions.
- **Key config:** Standard Apache sections (copyright, patent, redistribution).
- **Dependencies:** Legal artifact.
- **Integration role:** Defines reuse/distribution obligations in containerd vendor tree.
- **Risks/study notes:** Ensure NOTICE/attribution requirements are met downstream.

### `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/Makefile`
- **Purpose:** Local test/format/dependency bootstrap for netlink.
- **Key symbols/config:** `DEPS` (`netns`, `x/sys/unix`), `go test -test.exec sudo`, `fmt` target via `gofmt -l`.
- **Dependencies:** Go toolchain, root privileges for tests.
- **Integration role:** Maintainer workflow; not runtime.
- **Risks/study notes:** Tests require `sudo`; can fail in CI/sandbox without elevated permissions.

### `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/README.md`
- **Purpose:** High-level API intent and usage examples.
- **Key symbols/config:** `LinkAdd`, `AddrAdd`, `NewLinkAttrs`, root-required note.
- **Dependencies:** Linux netlink kernel interfaces.
- **Integration role:** Maps API philosophy to `iproute2` commands.
- **Risks/study notes:** Examples assume privileged execution and Linux semantics.

### `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/addr.go`
- **Purpose:** Core address model and parsing helpers.
- **Key symbols/config:** `Addr`, `ParseAddr`, `Equal`, `PeerEqual`.
- **Dependencies:** `net`, `fmt`, `strings`, internal `ParseIPNet`.
- **Integration role:** Shared value object used by Linux address operations.
- **Risks/study notes:** `PeerEqual` assumes non-nil `Peer`; caller must guard.

### `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/addr_linux.go`
- **Purpose:** Linux netlink address CRUD/list/subscribe implementation.
- **Key symbols/config:** `AddrAdd/Replace/Del/List`, `addrHandle`, `parseAddr`, `AddrSubscribeWithOptions`.
- **Dependencies:** `nl` package, `netns`, `x/sys/unix`, kernel RTNETLINK.
- **Integration role:** Binds high-level address API to rtnetlink request/response encoding.
- **Risks/study notes:** Broadcast auto-computation mutates input `Addr`; handle pointer side effects carefully.

### `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/bpf_linux.go`
- **Purpose:** Minimal BPF program loader used for testing.
- **Key symbols/config:** `BpfProgType`, `BPFAttr`, `loadSimpleBpf`.
- **Dependencies:** raw `unix.Syscall(SYS_BPF)`, `unsafe`.
- **Integration role:** Supplies lightweight BPF fixture support for tc/link features.
- **Risks/study notes:** Uses hardcoded BPF command number and unsafe pointers; kernel/API compatibility sensitivity.

### `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/bridge_linux.go`
- **Purpose:** Bridge VLAN and VLAN-tunnel query/mutation APIs.
- **Key symbols/config:** `BridgeVlanList`, `BridgeVlanTunnelShow`, `bridgeVlanModify`, range flags.
- **Dependencies:** `nl`, rtnetlink bridge attributes, `x/sys/unix`.
- **Integration role:** Implements `bridge vlan ...`-equivalent operations.
- **Risks/study notes:** Range expansion in `parseTunnelInfo` assumes prior element exists when `RANGE_END` appears.

### `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/chain.go`
- **Purpose:** Traffic-control chain data model.
- **Key symbols/config:** `Chain{Parent, Chain}`, `NewChain`.
- **Dependencies:** `fmt`.
- **Integration role:** Shared DTO for tc chain APIs.
- **Risks/study notes:** Pure model; no validation logic.

### `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/chain_linux.go`
- **Purpose:** Linux tc chain add/del/list operations.
- **Key symbols/config:** `ChainAdd`, `ChainDel`, `ChainList`, `chainModify`.
- **Dependencies:** `nl.TcMsg`, `x/sys/unix`, rtnetlink tc message types.
- **Integration role:** Maps chain model to RTM_*CHAIN operations.
- **Risks/study notes:** `ChainList` sets `Parent` from input filter, not from parsed attrs; expected but filter-dependent.

### `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/class.go`
- **Purpose:** Traffic-control class interfaces and class type structs.
- **Key symbols/config:** `Class`, `ClassAttrs`, `HtbClass`, `HfscClass`, `ServiceCurve`, stats structs.
- **Dependencies:** `fmt`.
- **Integration role:** Core in-memory representation for tc class manipulation.
- **Risks/study notes:** Several comments mention bits/ms semantics; easy to misconfigure units.

### `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/class_linux.go`
- **Purpose:** Linux tc class CRUD and serialization/parsing.
- **Key symbols/config:** `ClassAdd/Replace/Change/Del/List`, `classPayload`, `parseTcStats2`.
- **Dependencies:** `nl`, binary decoding, rtnetlink tc attrs.
- **Integration role:** Converts `HtbClass`/`HfscClass` to kernel payloads and back.
- **Risks/study notes:** Type assertions assume `Type()` and concrete struct match; malformed caller input can panic.

### `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/conntrack_linux.go`
- **Purpose:** Conntrack table list/create/update/delete/filter plus parser/encoder.
- **Key symbols/config:** `ConntrackFlow`, `IPTuple`, `ConntrackFilter`, `ConntrackDeleteFilters`, `parseRawData`.
- **Dependencies:** netfilter netlink (`NETLINK_NETFILTER`), `nl` constants, binary parsing.
- **Integration role:** Implements user-facing conntrack management and filtering logic in Go.
- **Risks/study notes:** Parser is complex and alignment-sensitive; protocol-specific branches (TCP/UDP focus) can miss uncommon attrs.

### `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/conntrack_unspecified.go`
- **Purpose:** Non-Linux stubs for conntrack API.
- **Key symbols/config:** placeholder types and methods returning `ErrNotImplemented`.
- **Dependencies:** build tags `!linux`.
- **Integration role:** Preserves cross-platform compilation.
- **Risks/study notes:** Behavior intentionally no-op/error; callers must gate by platform.

### `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/devlink_linux.go`
- **Purpose:** Devlink device/port/eswitch/resource/param/info operations.
- **Key symbols/config:** `DevlinkDevice`, `DevlinkPort`, `DevlinkResource`, `DevlinkParam`, many `DevLink*` and `Devlink*` methods.
- **Dependencies:** generic netlink family discovery (`GENL_DEVLINK_NAME`), nested attr parsing.
- **Integration role:** Hardware/network-device management surface beyond basic links (eswitch, SFs, params, firmware info).
- **Risks/study notes:** Very nested parsing; malformed or evolving kernel attrs may be silently ignored or partially parsed.

### `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/filter.go`
- **Purpose:** Tc filter/action type system and shared constants.
- **Key symbols/config:** `Filter`, `FilterAttrs`, many `Action` structs (`MirredAction`, `PoliceAction`, `BpfAction`, etc.), `TcAct`.
- **Dependencies:** `fmt`, `net`.
- **Integration role:** Frontend object model used by Linux encoder/decoder.
- **Risks/study notes:** Defaults matter (e.g., action defaults to `PIPE`/`STOLEN`); incorrect defaults can alter packet path.

### `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/filter_linux.go`
- **Purpose:** Tc filter/action netlink encode/decode plus list/add/del/replace.
- **Key symbols/config:** `filterModify`, `EncodeActions`, `parseActions`, parsers for `u32/fw/bpf/matchall/flower`.
- **Dependencies:** `nl` tc structs/constants, endian helpers, rtnetlink tc messages.
- **Integration role:** Main execution layer for tc filter programming.
- **Risks/study notes:** Endianness handling is explicit and easy to regress; action parsing has many type-specific branches.

### `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/fou.go`
- **Purpose:** Data model for FOU/GUE tunnel endpoint config.
- **Key symbols/config:** `Fou` struct fields (`Port`, `Protocol`, `EncapType`, `Local/Peer`, etc.).
- **Dependencies:** `net`.
- **Integration role:** Shared DTO for Linux FOU ops.
- **Risks/study notes:** Model only; validation happens in Linux implementation.

### `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/fou_linux.go`
- **Purpose:** Linux generic-netlink operations for FOU add/del/list.
- **Key symbols/config:** FOU command/attr constants, `FouFamilyId`, `FouAdd/Del/List`, `deserializeFouMsg`.
- **Dependencies:** generic netlink family `"fou"`, `nl.ParseAttributes`, `x/sys/unix`.
- **Integration role:** Enables UDP encapsulation endpoint management.
- **Risks/study notes:** `FouList` checks `errors.Is(err, ErrDumpInterrupted)` against wrong variable (`err` vs `executeErr`); potential error-handling bug.

### `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/fou_unspecified.go`
- **Purpose:** Non-Linux FOU stubs.
- **Key symbols/config:** `FouAdd/Del/List` return `ErrNotImplemented`.
- **Dependencies:** build tags `!linux`.
- **Integration role:** Cross-platform compile compatibility.
- **Risks/study notes:** Expected runtime unavailability on non-Linux.

### `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/genetlink_linux.go`
- **Purpose:** Generic netlink family discovery/listing and parser.
- **Key symbols/config:** `GenlFamily`, `GenlOp`, `GenlMulticastGroup`, `GenlFamilyList/Get`.
- **Dependencies:** netlink control family (`GENL_ID_CTRL`), nested attr parsing.
- **Integration role:** Foundation used by devlink/fou/gtp and other generic-netlink modules.
- **Risks/study notes:** Parsing assumes expected attr structures; unknown fields dropped.

### `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/genetlink_unspecified.go`
- **Purpose:** Non-Linux generic-netlink stubs.
- **Key symbols/config:** empty structs, methods returning `ErrNotImplemented`.
- **Dependencies:** build tags `!linux`.
- **Integration role:** Keeps APIs present across platforms.
- **Risks/study notes:** Non-functional by design off Linux.

### `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/gtp_linux.go`
- **Purpose:** GTP PDP context list/get/add/del via generic netlink.
- **Key symbols/config:** `PDP` struct, `GTPPDPList`, `GTPPDPByTID/ITEI/MSAddress`, `GTPPDPAdd/Del`.
- **Dependencies:** `GENL_GTP_NAME` family, `nl` GTP attrs/commands.
- **Integration role:** Mobile networking tunnel endpoint management.
- **Risks/study notes:** `GTPPDPList` dump-interruption check references `err` instead of `executeErr` (same pattern risk as FOU).

### `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/handle_linux.go`
- **Purpose:** Netlink handle/socket lifecycle and shared request construction.
- **Key symbols/config:** `Handle{sockets, lookupByDump}`, `NewHandle*`, `SetSocketTimeout`, `newNetlinkRequest`, global `pkgHandle`.
- **Dependencies:** `nl` socket wrappers, `netns`, `unix` socket options.
- **Integration role:** Central transport abstraction used by nearly all package operations.
- **Risks/study notes:** Shared/global `pkgHandle` pattern is convenient but can hide namespace/socket-context assumptions.

### `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/handle_unspecified.go`
- **Purpose:** Non-Linux handle and large API stub surface.
- **Key symbols/config:** many methods returning `ErrNotImplemented`.
- **Dependencies:** build tags `!linux`.
- **Integration role:** Compile-time API completeness.
- **Risks/study notes:** Extensive stubs can mask missing platform guards in callers until runtime.

### `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/inet_diag.go`
- **Purpose:** INET_DIAG constants and minimal response wrappers.
- **Key symbols/config:** `INET_DIAG_*` enum, `InetDiagTCPInfoResp`, `InetDiagUDPInfoResp`.
- **Dependencies:** package-local `Socket`, `TCPInfo`, `TCPBBRInfo`, `MemInfo` types.
- **Integration role:** Shared type declarations for socket diagnostics features.
- **Risks/study notes:** No logic here; correctness depends on producer/consumer files.

### `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/ioctl_linux.go`
- **Purpose:** ioctl request structs/constants for ethtool and bond operations.
- **Key symbols/config:** `Ifreq`, `IfreqSlave`, `ethtoolSset`, `ETHTOOL_*`, `SIOCETHTOOL`.
- **Dependencies:** `syscall`, `unsafe`, `x/sys/unix`.
- **Integration role:** Supports legacy ioctl-based paths where netlink is not used.
- **Risks/study notes:** Unsafe pointer/struct layout must match kernel ABI exactly.

### `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/ipset_linux.go`
- **Purpose:** IPSet protocol operations: protocol/query/create/destroy/flush/swap/list/add/del/test.
- **Key symbols/config:** `IPSetEntry`, `IPSetResult`, `IpsetCreateOptions`, `newIpsetRequest`, `buildEntryData`, `ipsetUnserialize`.
- **Dependencies:** netfilter netlink IPSet subsystem, `nl` ipset constants, binary/net encoding.
- **Integration role:** Firewall set management used by higher-level networking stacks.
- **Risks/study notes:** Revision-selection logic is type/feature-sensitive and hardcoded; new set types/features may require updates.

### `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/link.go`
- **Purpose:** Core link/device model definitions and many concrete link types.
- **Key symbols/config:** `Link` interface, `LinkAttrs`, huge set of types (`Bridge`, `Veth`, `Vxlan`, `Bond`, `Geneve`, `GTP`, etc.) and enums.
- **Dependencies:** `net`, `os`, `strconv`, package helper maps/constants.
- **Integration role:** Canonical type layer consumed by Linux link encode/decode codepaths.
- **Risks/study notes:** Large polymorphic surface; many per-type defaults/unit conventions require careful caller configuration.

