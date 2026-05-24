# Research: sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/conntrack_unspecified.go

Source group: `group-035521-f0f817afb295`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/.gitignore`
- **Purpose:** Excludes local IDE metadata (`.idea/`, `.vscode/`) from VCS.
- **Config/symbols:** Only two ignore entries.
- **Dependencies:** None.
- **Integration role:** Keeps vendored tree clean and reproducible.
- **Risks:** Minimal; ignores only editor state.
- **Study notes:** No runtime impact.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/CHANGELOG.md`
- **Purpose:** Minimal release history.
- **Config/symbols:** `1.0.0 (2018-03-15)` initial tag.
- **Dependencies:** None.
- **Integration role:** Version provenance for vendored snapshot.
- **Risks:** Sparse changelog limits upgrade impact analysis.
- **Study notes:** Need upstream git history for finer-grained behavior changes.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/LICENSE`
- **Purpose:** Apache-2.0 license text and copyright notices.
- **Config/symbols:** Standard Apache terms; copyright Vishvananda + Docker.
- **Dependencies:** Legal compliance artifact.
- **Integration role:** Governs redistribution/modification of vendored code.
- **Risks:** Must preserve notices/attribution on redistribution.
- **Study notes:** Check for `NOTICE` obligations in downstream packaging.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/Makefile`
- **Purpose:** Local test/format orchestration.
- **Important symbols/config:** `DIRS`, `DEPS`, `fmt`, `test`; tests run with `sudo` and `go test -test.exec sudo`.
- **Dependencies:** `github.com/vishvananda/netns`, `golang.org/x/sys/unix`.
- **Integration role:** Developer workflow for vendored module, not Podman runtime.
- **Risks:** Uses legacy `go get`; root-required tests may fail in CI/sandbox.
- **Study notes:** Formatting gate checks `gofmt -l` output empty.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/README.md`
- **Purpose:** High-level library scope and usage examples.
- **Important symbols/config:** Root privileges required; API modeled after `iproute2`; `NewLinkAttrs` default `TxQLen=-1`.
- **Dependencies:** Linux netlink/kernel APIs.
- **Integration role:** Maps user-facing operations (`ip link/addr`) to Go calls.
- **Risks:** Examples ignore some errors; privileged operations can disrupt host networking.
- **Study notes:** Useful for semantic intent of API wrappers.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/addr.go`
- **Purpose:** Core address model and parsing helpers.
- **Important symbols/config:** `Addr` struct (`IPNet`, `Peer`, lifetimes, labels), `ParseAddr`, `Equal`, `PeerEqual`.
- **Dependencies:** `net`, `strings`, `fmt`.
- **Integration role:** Shared data type for address CRUD/list/subscribe paths.
- **Risks:** `PeerEqual` assumes non-nil `Peer` and can panic.
- **Study notes:** `Equal` intentionally ignores label and compares IP + prefix length.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/addr_linux.go`
- **Purpose:** Linux netlink implementation for address add/replace/del/list/subscribe.
- **Important symbols/config:** `AddrAdd/Replace/Del/List`, `addrHandle`, `parseAddr`, `AddrSubscribe*`, `AddrSubscribeOptions`.
- **Dependencies:** `nl`, `netns`, `x/sys/unix`, kernel RTM/IFA attrs.
- **Integration role:** Core IP management and event streaming used by higher-level networking logic.
- **Risks:**  
  - Mutates input `Addr` (`Broadcast`) in `addrHandle` (side effect).  
  - Broadcast auto-calc only for IPv4 `/30` or broader.  
  - Subscription goroutine closes channel and exits on receive errors; consumers must handle closure.
- **Study notes:** Correctly preserves `ErrDumpInterrupted` as partial-result signal.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/bpf_linux.go`
- **Purpose:** Minimal eBPF program loading helper for tests.
- **Important symbols/config:** `BpfProgType` enum, `BPFAttr`, `loadSimpleBpf`.
- **Dependencies:** raw `unix.Syscall(SYS_BPF)`, `unsafe`.
- **Integration role:** Supports tc/bpf related tests and action wiring.
- **Risks:** Raw syscall/unsafe pointers; hard-coded BPF cmd value (`5`) is brittle.
- **Study notes:** Loads trivial program returning constant `ret`.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/bridge_linux.go`
- **Purpose:** Bridge VLAN and VLAN tunnel list/modify operations.
- **Important symbols/config:** `BridgeVlanList`, `BridgeVlanTunnelShow`, `BridgeVlanAdd/Del/Range`, tunnel-info variants, `bridgeVlanModify`.
- **Dependencies:** `nl`, `x/sys/unix`.
- **Integration role:** Implements `bridge vlan ...` parity through RTM link attrs.
- **Risks:** `parseTunnelInfo` may panic on `RANGE_END` if prior start entry missing.
- **Study notes:** `self/master` flags and range begin/end encoding mirror kernel API expectations.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/chain.go`
- **Purpose:** Traffic-control chain value object.
- **Important symbols/config:** `Chain{Parent, Chain}`, `NewChain`, `String`.
- **Dependencies:** `fmt`.
- **Integration role:** Shared argument/result type for tc chain operations.
- **Risks:** None obvious.
- **Study notes:** Pure model file; Linux behavior in `chain_linux.go`.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/chain_linux.go`
- **Purpose:** tc chain add/delete/list over netlink.
- **Important symbols/config:** `ChainAdd/Del/List`, `chainModify`, `TCA_CHAIN`.
- **Dependencies:** `nl`, `x/sys/unix`.
- **Integration role:** Enables chain-scoped filter plumbing (`tc chain` equivalents).
- **Risks:** `ChainList` sets returned `Parent` from function argument, not parsed attr.
- **Study notes:** Supports link-scoped and global chain listing via `Ifindex=0`.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/class.go`
- **Purpose:** tc class domain models and stats structs.
- **Important symbols/config:** `Class` interface, `ClassAttrs`, `HtbClass`, `HfscClass`, `ServiceCurve`, stats structs.
- **Dependencies:** `fmt`.
- **Integration role:** Type layer consumed by class encode/decode logic.
- **Risks:** Comments mention units; misuse (bits vs bytes) can cause misconfiguration.
- **Study notes:** HFSC helpers (`SetSC/UL/LS`) map to tc CLI concepts.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/class_linux.go`
- **Purpose:** Linux tc class add/change/replace/delete/list + stat parsing.
- **Important symbols/config:** `ClassAdd/Change/Replace/Del/List`, `classPayload`, `parseTcStats{,2}`, HTB/HFSC encoders.
- **Dependencies:** `nl`, `x/sys/unix`, `encoding/binary/hex`.
- **Integration role:** Main class control path for shaping/qdisc trees.
- **Risks:**  
  - Type assertions (`class.(*HtbClass)` etc.) assume caller matched `Type()`.  
  - Complex rate-table math sensitive to units/Hz/MTU defaults.
- **Study notes:** Supports 64-bit HTB rates via `TCA_HTB_RATE64/CEIL64`.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/conntrack_linux.go`
- **Purpose:** Netfilter conntrack list/create/update/delete/filter plus parser/serializer.
- **Important symbols/config:** `ConntrackFlow`, `IPTuple`, `ProtoInfo*`, `ConntrackFilter`, `ConntrackDeleteFilters`, many `CTA_*` parsers.
- **Dependencies:** `nl`, `x/sys/unix`, `net`, `encoding/binary`, `bytes`, `fs`.
- **Integration role:** Stateful flow introspection/manipulation for firewall/NAT tooling.
- **Risks:**  
  - Binary parsing is alignment-sensitive; malformed attrs can degrade parsing.  
  - Delete-by-filter does best-effort on interrupted dumps and may partially delete.  
  - `ConntrackFilter` empty filter intentionally matches nothing (caller surprise risk).
- **Study notes:** Supports TCP protoinfo state; SCTP/DCCP only protocol tagging.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/conntrack_unspecified.go`
- **Purpose:** Non-Linux stubs.
- **Important symbols/config:** Placeholder types; all methods return `ErrNotImplemented`.
- **Dependencies:** package-level `ErrNotImplemented`.
- **Integration role:** Cross-platform compile compatibility.
- **Risks:** API available but non-functional off Linux.
- **Study notes:** Type shapes differ from Linux (placeholder structs), so behavior portability is intentionally limited.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/devlink_linux.go`
- **Purpose:** Generic-netlink devlink device/port/resource/param/info management.
- **Important symbols/config:** `DevlinkDevice`, `DevlinkPort`, `DevlinkResource(s)`, `DevlinkParam`, eswitch mode setters/getters, port add/del/fn-set, info parsers.
- **Dependencies:** `nl`, `x/sys/unix`, generic netlink family discovery.
- **Integration role:** NIC/switchdev orchestration layer for advanced hardware networking.
- **Risks:**  
  - Several typoed fields (`Boundle`) propagate API quirks.  
  - Bool param decode uses presence (`rawData != nil`) semantics; may not capture explicit false encodings uniformly.  
  - Some helper methods silently return on parse/get-eswitch errors (reduced observability).
- **Study notes:** Good example of nested attribute recursion (`resource list`, `info version`).

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/filter.go`
- **Purpose:** tc filter/action type definitions and enums.
- **Important symbols/config:** `FilterAttrs`, `ActionAttrs`, action structs (`Mirred`, `Vlan`, `TunnelKey`, `Police`, `Bpf`, etc.), `TcAct` semantics including ext/goto handling.
- **Dependencies:** `fmt`, `net`.
- **Integration role:** Common schema shared by filter encode/decode and callers.
- **Risks:** Wrong default `Action` values can cause packet-drop/redirect side effects.
- **Study notes:** Constructors (`New*Action`) set pragmatic default actions (`PIPE`/`STOLEN`).

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/filter_linux.go`
- **Purpose:** Linux implementation for tc filter CRUD and action encoding/decoding.
- **Important symbols/config:** `U32`, `Flower`, `FilterAdd/Replace/Del/List`, `EncodeActions`, `parseActions`, `encodePolice`, rate table helpers.
- **Dependencies:** `nl`, `x/sys/unix`, net/byte encoding.
- **Integration role:** Central packet classification/action programming path.
- **Risks:**  
  - Complex type switches + assertions can fail if type/kind mismatched.  
  - Endianness conversions are subtle (u32 keys, flower fields).  
  - Unknown action kinds are rejected in `EncodeActions`.
- **Study notes:** `FilterList` only returns “detailed” parsed filters; unknown/partial entries may be dropped.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/fou.go`
- **Purpose:** Data model for FOU/GUE tunnel endpoint configuration.
- **Important symbols/config:** `Fou` struct (family, port, protocol, encap, local/peer, ifindex).
- **Dependencies:** `net`.
- **Integration role:** Input/output object for FOU netlink APIs.
- **Risks:** None in model itself.
- **Study notes:** Behavior implemented in Linux file.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/fou_linux.go`
- **Purpose:** FOU generic-netlink add/del/list and family discovery.
- **Important symbols/config:** `FouFamilyId`, `FouAdd/Del/List`, command/attr constants, `deserializeFouMsg`.
- **Dependencies:** `nl`, `x/sys/unix`, generic netlink.
- **Integration role:** Controls FOU/GUE kernel offload/endpoints.
- **Risks:**  
  - `FouList` dump-interrupted check compares wrong variable (`err` vs `executeErr`).  
  - `FOU_ATTR_IFINDEX` decoded with `Uint16` (possible truncation if kernel sends u32).  
  - Global cached `fouFamilyId` not synchronized (concurrency edge case).
- **Study notes:** Assembles generic-netlink payload manually (`raw := []byte{cmd,1,0,0}`).

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/fou_unspecified.go`
- **Purpose:** Non-Linux stubs for FOU API.
- **Important symbols/config:** `FouAdd/Del/List` -> `ErrNotImplemented`.
- **Dependencies:** none beyond package error.
- **Integration role:** Build portability.
- **Risks:** Runtime unsupported on non-Linux.
- **Study notes:** Minimal placeholder surface.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/genetlink_linux.go`
- **Purpose:** Generic netlink family discovery/introspection.
- **Important symbols/config:** `GenlFamily`, `GenlOp`, `GenlMulticastGroup`, `GenlFamilyList/Get`, parsers for ops/groups.
- **Dependencies:** `nl`, `x/sys/unix`.
- **Integration role:** Foundation used by devlink/fou/gtp and other generic-netlink modules.
- **Risks:** `GenlFamilyGet` expects exactly one response; strictness may break on unusual kernels.
- **Study notes:** Handles nested attrs cleanly and preserves `ErrDumpInterrupted` on list.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/genetlink_unspecified.go`
- **Purpose:** Non-Linux generic-netlink stubs.
- **Important symbols/config:** Empty structs, all calls return `ErrNotImplemented`.
- **Dependencies:** none.
- **Integration role:** Compile-time API parity.
- **Risks:** No functionality off Linux.
- **Study notes:** Keeps call sites buildable with conditional behavior.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/gtp_linux.go`
- **Purpose:** GTP PDP context list/get/add/del via generic netlink.
- **Important symbols/config:** `PDP` struct, `GTPPDPList/ByTID/ByITEI/ByMSAddress/Add/Del`.
- **Dependencies:** `nl`, `x/sys/unix`, `net`.
- **Integration role:** Mobile core tunneling control (GTPv0/v1).
- **Risks:**  
  - `GTPPDPList` checks `errors.Is(err, ErrDumpInterrupted)` using wrong `err` variable (likely bug).  
  - API assumes IPv4 for peer/MS address serialization (`To4()`).
- **Study notes:** Version-dependent keying: v0 uses `TID`, v1 uses `I_TEI/O_TEI`.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/handle_linux.go`
- **Purpose:** Netlink handle lifecycle/socket management.
- **Important symbols/config:** `pkgHandle`, `Handle{sockets,lookupByDump}`, `NewHandle*`, timeout/buffer/strict-check setters, `newNetlinkRequest`.
- **Dependencies:** `nl`, `netns`, `x/sys/unix`.
- **Integration role:** Core transport abstraction used by almost every API.
- **Risks:**  
  - `Close` nils socket map; subsequent use falls back to package-global seq/socket behavior in `newNetlinkRequest`.  
  - Typo in error text (“minimul”).
- **Study notes:** Supports per-family sockets and namespace-scoped handles.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/handle_unspecified.go`
- **Purpose:** Non-Linux Handle API stubs.
- **Important symbols/config:** Large method surface all returning `ErrNotImplemented`/nil.
- **Dependencies:** `net`, `time`, `netns`.
- **Integration role:** Keeps cross-platform compile for callers referencing many methods.
- **Risks:** Very broad API appears available but is non-operational off Linux.
- **Study notes:** Useful map of package public methods.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/inet_diag.go`
- **Purpose:** INET_DIAG constants and response wrapper structs.
- **Important symbols/config:** `INET_DIAG_*` constants, `InetDiagTCPInfoResp`, `InetDiagUDPInfoResp`.
- **Dependencies:** internal `Socket`, `TCPInfo`, `MemInfo` types (defined elsewhere).
- **Integration role:** Typed containers for socket diagnostics.
- **Risks:** Typo in comment (“constatns”) only cosmetic.
- **Study notes:** No logic here; enum alignment with kernel is key.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/ioctl_linux.go`
- **Purpose:** ioctl-oriented helpers for ethtool stats/string sets and bond slave requests.
- **Important symbols/config:** ioctl constants (`SIOCETHTOOL`, `ETHTOOL_G*`), `Ifreq`, `IfreqSlave`, request builders, UDP socket opener.
- **Dependencies:** `syscall`, `unsafe`, `x/sys/unix`.
- **Integration role:** Supports link-stat/features paths where netlink is insufficient.
- **Risks:** Unsafe pointer/ioctl ABI sensitivity; interface name truncation at `IFNAMSIZ-1`.
- **Study notes:** Helpers only; actual ioctl invocation likely elsewhere.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/ipset_linux.go`
- **Purpose:** Netfilter ipset protocol/create/list/add/del/test and result parsing.
- **Important symbols/config:** `IPSetEntry`, `IPSetResult`, `IpsetCreateOptions`, `newIpsetRequest`, `buildEntryData`, `getIpsetDefaultRevision`.
- **Dependencies:** `nl`, `x/sys/unix`, netfilter netlink, `encoding/binary`.
- **Integration role:** Programmatic ipset management for firewall rule orchestration.
- **Risks:**  
  - `ipsetExecute` asserts `err.(syscall.Errno)`; non-errno error could panic.  
  - Logging unknown attrs instead of failing may hide protocol drift.  
  - Revision inference is manual and type-specific; incomplete mapping risks incompatible creates.
- **Study notes:** Handles nested NLA parsing extensively; supports counters/comments/skbinfo flags.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/link.go`
- **Purpose:** Primary link model layer for many Linux interface types.
- **Important symbols/config:** `Link` interface, `LinkAttrs`, many concrete link structs (`Bridge`, `Veth`, `Vxlan`, `Bond`, `Geneve`, `Wireguard`, etc.), enums for mode/protocol/state.
- **Dependencies:** `net`, `os`, `strconv`, `fmt`.
- **Integration role:** Canonical type system consumed by link CRUD/set/list code across module.
- **Risks:**  
  - Very wide surface; defaults and unit semantics vary by link type.  
  - Some string maps have subtle inconsistencies (e.g., `BOND_ARP_VALIDATE_ALL` string map points to `"none"`).
- **Study notes:** `NewLinkAttrs()` defaults `TxQLen=-1`, `NetNsID=-1`; many types rely on this sentinel behavior.

