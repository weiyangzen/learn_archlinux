# Research: sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/netlink_unspecified.go

Source group: `group-034056-c7e52db36996`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/link_linux.go`
- **Purpose**: Core Linux link-layer control plane for this vendored netlink package: create/modify/delete/query interfaces, parse RTM link dumps, subscribe to link events, and handle many link kinds (veth/vlan/vxlan/bond/tun/vrf/xfrm/etc).
- **Important symbols/config**: `Handle.linkModify`, `LinkDeserialize`, `LinkList`, `LinkBy{Name,Alias,Index}`, many `LinkSet*` mutators, tuntap flags/modes, bridge protinfo setters, per-link-kind `add*Attrs`/`parse*Data`.
- **Dependencies**: Heavy use of `github.com/vishvananda/netlink/nl`, `golang.org/x/sys/unix`, `syscall`, `netns`; uses `/sys/class/net/...` fallback for older tun drivers.
- **Integration role**: This is the central implementation behind higher-level calls used by Moby networking; package-level helpers mostly delegate to `pkgHandle` methods here.
- **Risks**:
  - Very large switch/attr surface area; kernel attr drift can cause silent partial parsing.
  - Several decode paths assume byte lengths without explicit bounds checks.
  - `parseMacvlanData` can `panic` on malformed nested attrs.
  - Potential mapping/maintenance hazards in GRE/VLAN/bridge parsing due to many near-duplicate branches.
- **Study notes**: Best entry points are `linkModify` (write path), `LinkDeserialize` (read path), and `linkSubscribeAt` (event path). Track per-kind behavior via `add*Attrs` + matching `parse*Data`.

## `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/link_tuntap_linux.go`
- **Purpose**: Runtime queue management helpers for existing multi-queue TUN/TAP interfaces.
- **Important symbols/config**: `ifReq`, `TUN`, `(*Tuntap).AddQueues`, `(*Tuntap).RemoveQueues`; enforces `TUNTAP_MULTI_QUEUE`.
- **Dependencies**: `unix.Open`, `unix.IoctlIfreq(TUNSETIFF)`, `unix.SetNonblock`, `os.File` lifecycle.
- **Integration role**: Complements `link_linux.go` TUN/TAP creation logic with post-create queue attach/detach operations.
- **Risks**:
  - Partial failures close already-opened FDs; caller must handle returned state carefully.
  - `RemoveQueues` trusts caller-provided FDs belong to this tuntap.
- **Study notes**: Compare behavior with `linkModify` tuntap branch to understand queue ownership and persistence semantics.

## `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/neigh.go`
- **Purpose**: Data model for neighbor/FDB entries and update events.
- **Important symbols/config**: `Neigh`, timing fields (`Confirmed/Used/Updated`), `NeighUpdate`.
- **Dependencies**: `net.IP`, `net.HardwareAddr`.
- **Integration role**: Shared struct contract used by neighbor CRUD/list/subscribe Linux implementation.
- **Risks**: Timing fields are kernel tick-based, easy for consumers to misinterpret as seconds.
- **Study notes**: Keep this file as schema reference while reading `neigh_linux.go`.

## `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/neigh_linux.go`
- **Purpose**: Linux neighbor table + bridge FDB operations (add/set/append/del/list/subscribe) via RTM\_NEWNEIGH/DELNEIGH/GETNEIGH.
- **Important symbols/config**: `Ndmsg`, `neighHandle`, `NeighListExecute`, `NeighDeserialize`, `neighSubscribeAt`; constants for `NDA_*`, `NUD_*`, `NTF_*`.
- **Dependencies**: `nl` request building/parsing, `unix` netlink groups, `netns` subscriptions.
- **Integration role**: Backend for ARP/ND/FDB programming in container networking paths.
- **Risks**:
  - Deserialization heuristics for `NDA_LLADDR` are nuanced and can misclassify 16-byte payloads.
  - Filtering compares exact flag/state/type values; callers expecting mask semantics may be surprised.
  - Subscription path stops on first NLMSG_ERROR/non-recoverable parse error.
- **Study notes**: Read `neighHandle` and `NeighDeserialize` together; they define write/read attribute compatibility.

## `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/netlink.go`
- **Purpose**: Small package-level utilities and shared errors.
- **Important symbols/config**: `ErrNotImplemented`, `ParseIPNet`, `NewIPNet`.
- **Dependencies**: Go `net` parsing primitives.
- **Integration role**: Cross-platform helpers used throughout the package.
- **Risks**: Minimal; mostly straightforward utility wrappers.
- **Study notes**: `ParseIPNet` intentionally preserves host IP (not network base) after CIDR parse.

## `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/netlink_linux.go`
- **Purpose**: Linux family aliases and exported `ErrDumpInterrupted`.
- **Important symbols/config**: `FAMILY_ALL/V4/V6/MPLS`, `ErrDumpInterrupted`.
- **Dependencies**: `nl` constants.
- **Integration role**: Thin compatibility layer so callers consume package-level constants.
- **Risks**: None significant.
- **Study notes**: Error alias is central to “partial dump” semantics used across list/subscribe APIs.

## `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/netlink_unspecified.go`
- **Purpose**: Non-Linux stubs returning `ErrNotImplemented`.
- **Important symbols/config**: Large set of API shims for links/addrs/routes/xfrm/neigh/socket.
- **Dependencies**: Build tags `!linux`.
- **Integration role**: Keeps package buildable on non-Linux while clearly failing at runtime for unsupported ops.
- **Risks**: Feature parity expectations on non-Linux can be misleading for consumers.
- **Study notes**: Useful inventory of public API surface.

## `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/netns_linux.go`
- **Purpose**: Query/set kernel “network namespace ID” (nsid) via RTM\_GETNSID/NEWNSID.
- **Important symbols/config**: `Get/SetNetNsIdByPid`, `Get/SetNetNsIdByFd`, internal `getNetNsId`/`setNetNsId`.
- **Dependencies**: `nl.RtGenMsg`, route attrs, `unix` RTM constants.
- **Integration role**: Supports cross-namespace link semantics and netns-aware workflows.
- **Risks**:
  - Kernel nsid semantics are non-intuitive and mutable only once; caller misuse is common.
  - `getNetNsId` returns generic “unexpected empty result” on missing attrs.
- **Study notes**: Understand distinction between namespace file descriptor and kernel-assigned nsid.

## `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/netns_unspecified.go`
- **Purpose**: Non-Linux stubs for nsid APIs.
- **Important symbols/config**: `Get/SetNetNsIdByPid`, `Get/SetNetNsIdByFd`.
- **Dependencies**: Build tag `!linux`.
- **Integration role**: Cross-platform compile support.
- **Risks**: None beyond expected unimplemented behavior.
- **Study notes**: Mirrors Linux API shape.

## `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/order.go`
- **Purpose**: Byte-order helpers and package-global endian vars.
- **Important symbols/config**: `native`, `networkOrder`, `htonl/htons/ntohl/ntohs`.
- **Dependencies**: `encoding/binary`, `nl.NativeEndian`.
- **Integration role**: Shared primitive used throughout link/route/qdisc serializers/parsers.
- **Risks**: Misuse can silently corrupt netlink attrs; centralizing helpers reduces that risk.
- **Study notes**: Check call sites where protocol endianness differs from host endianness (ports, keys, VLAN proto).

## `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/proc_event_linux.go`
- **Purpose**: Process connector (`NETLINK_CONNECTOR`) subscriber for fork/exec/exit/comm events.
- **Important symbols/config**: `ProcEventMonitor`, `parseNetlinkMessage`, event structs implementing `ProcEventMsg`.
- **Dependencies**: `nl.SubscribeAt`, connector `CnMsg`, binary decoding with native endian.
- **Integration role**: Optional process lifecycle event stream in same package ecosystem.
- **Risks**:
  - Parsing ignores many connector event types.
  - Limited error handling/checks on binary reads.
  - Uses deprecated `NETLINK_CONNECTOR`-style interface (kernel/config availability dependent).
- **Study notes**: Flow is subscribe -> send multicast listen control msg -> receive loop -> type-dispatched decode.

## `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/protinfo.go`
- **Purpose**: Bridge port protection flags model + formatting + bool byte helpers.
- **Important symbols/config**: `Protinfo`, `String()`, `boolToByte`, `byteToBool`.
- **Dependencies**: `strings`.
- **Integration role**: Shared representation used by link protinfo get/set paths.
- **Risks**: None major; mostly data model.
- **Study notes**: `String()` only emits enabled flags, useful for debugging diffs.

## `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/protinfo_linux.go`
- **Purpose**: Fetch bridge-port protinfo from RTM\_GETLINK dumps and parse nested attrs.
- **Important symbols/config**: `LinkGetProtinfo`, `parseProtinfo`.
- **Dependencies**: `nl.ParseRouteAttr`, `unix.AF_BRIDGE`, `ErrDumpInterrupted` handling.
- **Integration role**: Read-side complement to `LinkSetHairpin/Guard/...` writers in `link_linux.go`.
- **Risks**:
  - Uses dump + client-side scan by index; can be expensive on large systems.
  - Returns “device not found” if protinfo attr absent even when link exists.
- **Study notes**: Pair with `setProtinfoAttrRawVal` in `link_linux.go` to verify round-trip behavior.

## `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/qdisc.go`
- **Purpose**: Qdisc type system, shared attrs, constructors, and formatting helpers.
- **Important symbols/config**: `Qdisc` interface, `QdiscAttrs`, handle constants, qdisc structs (`Htb`, `Netem`, `Fq`, `FqCodel`, etc.), `Percentage2u32`.
- **Dependencies**: basic `fmt`, `math`.
- **Integration role**: Schema layer consumed by Linux qdisc serializer/deserializer.
- **Risks**:
  - `Percentage2u32` approximation comment indicates known conversion caveat.
  - Several structs expose many kernel-tuned fields with minimal validation.
- **Study notes**: Treat this as API contract; Linux file is the behavior implementation.

## `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/qdisc_linux.go`
- **Purpose**: Linux qdisc add/change/replace/del/list plus encode/decode for supported qdisc kinds.
- **Important symbols/config**: `qdiscModify`, `qdiscPayload`, `QdiscList`, `NewNetem`, parsing helpers, clock/tick conversions via `/proc/net/psched`.
- **Dependencies**: `nl` tc structs/attrs, `unix` RTM qdisc messages, procfs parsing, sync mutex for lazy init.
- **Integration role**: Core traffic control integration used for shaping, scheduling, and test impairments.
- **Risks**:
  - Limited validation of user-provided params can push invalid combos to kernel.
  - Parser coverage is partial for some attrs (explicit TODOs).
  - Timing conversion relies on `/proc/net/psched`; fallback behavior if unreadable is implicit.
- **Study notes**: Read in two passes: write path (`qdiscPayload`) then read path (`QdiscList` + `parse*Data`) to verify field symmetry.

## `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/rdma_link_linux.go`
- **Purpose**: RDMA netlink operations: device list/get/set name, netns mode get/set, move to netns, add/del links, resource and port statistics.
- **Important symbols/config**: `RdmaLinkAttrs`, `RdmaLink*` methods, `getProtoField`, TLV parsers (`parseNfAttrTLV` usage), `RdmaResource`, `RdmaPortStatistic`.
- **Dependencies**: `unix.NETLINK_RDMA`, `nl` RDMA command/attr constants, binary TLV decoding.
- **Integration role**: Extends package beyond route netlink to RDMA subsystem management.
- **Risks**:
  - TLV decoding is manual; malformed payload handling is brittle.
  - String mode mappings (`exclusive/shared`) are fixed literals.
  - Some list methods rely on full dump then linear search.
- **Study notes**: Focus on `executeOneGet*` parsers; they are the correctness-critical layer.

## `sources/virtualization-containers/moby/vendor/github.com/vishvananda/netlink/route.go`
- **Purpose**: Route-domain data models and equality/string utilities.
- **Important symbols/config**: `Route`, `NexthopInfo`, `Destination`/`Encap` interfaces, route filter bitmasks, flag helpers, `RouteUpdate`.
- **Dependencies**: `net`, `fmt`, `strings`.
- **Integration role**: Core schema used by route add/list/update implementations elsewhere.
- **Risks**:
  - Equality depends on nil/interface semantics and ordering of multipath entries.
  - Many optional fields can lead to partial comparisons if callers assume stricter identity.
- **Study notes**: Use `Equal` methods as reference for what this package treats as route identity vs metadata.

