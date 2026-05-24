# Research: sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/netlink_unspecified.go

Source group: `group-035522-81449a68910b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/link_linux.go`
- **Purpose:** Core Linux link-management implementation for `netlink`: create/modify/delete links, lookup/list/subscribe, and serialize/deserialize many link kinds and their attributes.
- **Important symbols/config:** `linkModify`, `LinkDeserialize`, `LinkSubscribeWithOptions`, many `LinkSet*` mutators, type-specific `add*Attrs`/`parse*Data` helpers (vlan/vxlan/bond/veth/macvlan/geneve/gre/tun/xfrm/bridge/etc.), `TUNTAP_*` constants, `macvlanModes`.
- **Dependencies:** Heavy use of `github.com/vishvananda/netlink/nl`, `golang.org/x/sys/unix`, `syscall`, `net`, `netns`; falls back to `/sys/class/net/...` reads for old tun drivers.
- **Integration role:** This is the central routing layer between high-level `Link` structs and kernel rtnetlink messages (`RTM_*`, `IFLA_*`), used throughout container/network stacks.
- **Risks:** Very large surface area with many kernel-version paths; several silent fallbacks (`lookupByDump`, sysfs reads), strict type assertions (e.g., bridge cast), and one explicit `panic` in `parseMacvlanData` on malformed nested attrs.
- **Study notes:** Track the repeated pattern: `ensureIndex` -> build `IfInfomsg` -> append `RtAttr` -> `Execute`; then study `LinkDeserialize` to understand reverse mapping from raw netlink payloads.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/link_tuntap_linux.go`
- **Purpose:** Extra TUN/TAP queue lifecycle helpers (`AddQueues`, `RemoveQueues`) for multi-queue tuntap devices.
- **Important symbols/config:** `ifReq`, `SizeOfIfReq`, `IFNAMSIZ`, `TUN`; checks `TUNTAP_MULTI_QUEUE`; sets nonblocking FDs before wrapping with `os.File`.
- **Dependencies:** `unix.Open`, `unix.IoctlIfreq`, `unix.SetNonblock`, `syscall.O_CLOEXEC`, shared `cleanupFds`.
- **Integration role:** Complements `link_linux.go` tuntap creation by allowing runtime queue attach/detach.
- **Risks:** Potential name-resolution bug: loop copies `localReq := req` but ioctl call uses `req`; `localReq.Name()` may not reflect kernel-updated interface name.
- **Study notes:** Compare implementation against tuntap branch in `linkModify` to validate consistency of ioctl/request object handling.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/neigh.go`
- **Purpose:** Data model for neighbor/FDB entries and update notifications.
- **Important symbols/config:** `Neigh` fields (IP/MAC/VLAN/VNI/master/timestamps), `NeighUpdate`, `String()`.
- **Dependencies:** Standard `net`, `fmt`.
- **Integration role:** Shared structure consumed by Linux neighbor CRUD/list/subscribe logic.
- **Risks:** Timestamp fields are clock ticks (not seconds), easy to misinterpret.
- **Study notes:** Keep in mind ARP/ND plus bridge FDB semantics are both represented here.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/neigh_linux.go`
- **Purpose:** Linux neighbor operations: add/set/append/delete, list/filter, deserialize, and subscription.
- **Important symbols/config:** `Ndmsg`, `NDA_*`, `NUD_*`, `NTF_*`, `NeighListExecute`, `NeighDeserialize`, `NeighSubscribeWithOptions`.
- **Dependencies:** `nl` netlink helpers, `netns`, `unix`, `syscall`, unsafe serialization for `Ndmsg`.
- **Integration role:** Implements `ip neigh` and `bridge fdb` style behavior over rtnetlink.
- **Risks:** Filter checks use exact flag equality (`ndm.Flags != msg.Flags`), which can drop entries with additional bits; `NeighDeserialize` may invoke `LinkByIndex` per entry for ambiguous LLADDR handling (extra cost/possible failure path).
- **Study notes:** The subscribe path performs two dumps (`AF_UNSPEC` then `AF_BRIDGE`) when listing existing entries; important for complete ARP+FDB visibility.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/netlink.go`
- **Purpose:** Small package-level utilities and base error.
- **Important symbols/config:** `ErrNotImplemented`, `ParseIPNet`, `NewIPNet`.
- **Dependencies:** `errors`, `net`.
- **Integration role:** Shared convenience helpers across OS-specific files.
- **Risks:** None significant; typo in package comment (“loosly”, “confiugre”) is cosmetic.
- **Study notes:** `ParseIPNet` preserves host IP from CIDR input (not network base), which is intentional.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/netlink_linux.go`
- **Purpose:** Linux constants/aliases bridge to `nl`.
- **Important symbols/config:** `FAMILY_ALL/V4/V6/MPLS`, `ErrDumpInterrupted` alias.
- **Dependencies:** `nl`.
- **Integration role:** Centralizes common family constants for Linux builds.
- **Risks:** Minimal.
- **Study notes:** `ErrDumpInterrupted` handling appears across list/subscribe APIs; callers should treat it as partial-data warning.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/netlink_unspecified.go`
- **Purpose:** Non-Linux stub implementations returning `ErrNotImplemented`.
- **Important symbols/config:** Large set of API-compatible no-op stubs for links/routes/neigh/xfrm/sockets.
- **Dependencies:** `net` for signatures.
- **Integration role:** Keeps package buildable on non-Linux while signaling unsupported runtime behavior.
- **Risks:** Silent portability trap if callers ignore returned errors.
- **Study notes:** Useful map of API surface expected by Linux backend.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/netns_linux.go`
- **Purpose:** Get/set Linux network namespace IDs (`RTM_GETNSID`/`RTM_NEWNSID`) by PID or namespace FD.
- **Important symbols/config:** `NETNSA_*` constants, `getNetNsId`, `setNetNsId`, public `Get/SetNetNsIdByPid/Fd`.
- **Dependencies:** `nl`, `unix`, shared `native` endianness.
- **Integration role:** Supports namespace-aware link/routing workflows and cross-netns references.
- **Risks:** Returns generic “unexpected empty result” when kernel response lacks expected attr.
- **Study notes:** Distinguish netns *ID* from namespace file handle/inode; comments explain this well.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/netns_unspecified.go`
- **Purpose:** Non-Linux stubs for netns ID APIs.
- **Important symbols/config:** `Get/SetNetNsIdByPid/Fd` all return `ErrNotImplemented`.
- **Dependencies:** none beyond package.
- **Integration role:** Cross-platform compile support.
- **Risks:** Same portability trap as other stubs.
- **Study notes:** Minimal.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/order.go`
- **Purpose:** Endianness helpers for host/network conversions.
- **Important symbols/config:** `native`, `networkOrder`, `htonl/htons/ntohl/ntohs`.
- **Dependencies:** `encoding/binary`, `nl.NativeEndian()`.
- **Integration role:** Widely used in link/qdisc/route attribute encoding.
- **Risks:** Functions allocate new slices each call; usually fine but hot loops may care.
- **Study notes:** Consistent use avoids subtle mixed-endian netlink bugs.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/proc_event_linux.go`
- **Purpose:** Process event monitoring via netlink connector (`NETLINK_CONNECTOR`, `CN_IDX_PROC`).
- **Important symbols/config:** `ProcEvent*` structs, `ProcEventMonitor`, `parseNetlinkMessage`, event constants (`PROC_EVENT_*`).
- **Dependencies:** `nl`, `netns`, `unix`, `syscall`, binary decoding.
- **Integration role:** Enables userspace consumers to observe fork/exec/exit/comm events from kernel.
- **Risks:** `binary.Read` errors are ignored in parser; goroutine writes to `errorChan` can block if receiver is absent/slow.
- **Study notes:** Only a subset of proc events is parsed into typed payloads.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/protinfo.go`
- **Purpose:** Bridge-port protocol info model and helpers.
- **Important symbols/config:** `Protinfo` fields (hairpin/guard/flood/proxyarp/etc.), `String()`, `boolToByte`, `byteToBool`.
- **Dependencies:** `strings`.
- **Integration role:** Shared representation used by link/protinfo Linux APIs.
- **Risks:** None significant.
- **Study notes:** `String()` lists only enabled flags, useful for quick diagnostics.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/protinfo_linux.go`
- **Purpose:** Linux retrieval/parsing of bridge-port protinfo (`RTM_GETLINK` with `AF_BRIDGE`).
- **Important symbols/config:** `LinkGetProtinfo`, `parseProtinfo`.
- **Dependencies:** `nl`, `unix`, `syscall`, `errors`.
- **Integration role:** Read path counterpart to link-side `LinkSet*` protinfo setters in `link_linux.go`.
- **Risks:** Dumps all bridge links then filters in userspace; can be costly and may return `ErrDumpInterrupted`.
- **Study notes:** Parse table maps directly from `IFLA_BRPORT_*` attrs to booleans.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/qdisc.go`
- **Purpose:** Type definitions for traffic-control qdiscs and shared qdisc utilities.
- **Important symbols/config:** `Qdisc` interface, `QdiscAttrs`, handle constants (`HANDLE_ROOT`, `HANDLE_INGRESS`, etc.), concrete qdisc structs (`Htb`, `Netem`, `Fq`, `FqCodel`, `Sfq`, ...), helper conversions (`MakeHandle`, `HandleStr`, `Percentage2u32`).
- **Dependencies:** `fmt`, `math`.
- **Integration role:** High-level object model used by Linux qdisc encode/decode logic.
- **Risks:** `Percentage2u32` is approximate and explicitly marked FIXME.
- **Study notes:** Distinguish classful vs classless qdiscs when reasoning about valid attrs/parents.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/qdisc_linux.go`
- **Purpose:** Linux qdisc CRUD/list and serialization/deserialization of qdisc options.
- **Important symbols/config:** `QdiscAdd/Del/Change/Replace`, `qdiscPayload`, `QdiscList`, parsers (`parse*Data`), timing conversion utilities (`TickInUsec`, `time2Tick`, `Xmittime`, etc.).
- **Dependencies:** `nl`, `unix`, `/proc/net/psched`, mutex-protected lazy clock init.
- **Integration role:** Implements `tc qdisc`-equivalent behavior for container/network policy engines.
- **Risks:** Several options are partially implemented (`TODO` branches), behavior can vary by kernel/qdisc type; conversion math depends on `/proc/net/psched` parsing.
- **Study notes:** Study `qdiscPayload` switch + `QdiscList` reverse switch together; they define supported feature symmetry.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/rdma_link_linux.go`
- **Purpose:** RDMA netlink support: list/query/manage RDMA links, namespace mode, resources, and stats.
- **Important symbols/config:** `RdmaLink*`, `RdmaResource*`, `RdmaPortStatistic*`, proto builder `getProtoField`, TLV parsers (`executeOneGet*`, `parseRdmaCounters`), `RdmaLinkAdd/Del/SetName/SetNsFd`.
- **Dependencies:** `nl` RDMA constants, `unix.NETLINK_RDMA`, binary/TLV parsing helpers (`parseNfAttrTLV`, `seekCurrent` from elsewhere in package).
- **Integration role:** Extends same handle/request machinery to RDMA subsystem beyond `NETLINK_ROUTE`.
- **Risks:** Many `binary.Read` calls ignore errors; parser strictness may fail on unknown/new attrs.
- **Study notes:** All operations are attribute-TLV driven; understanding attr IDs is key for extending this file.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/vishvananda/netlink/route.go`
- **Purpose:** Route and nexthop data model plus equality/string helpers and filter flags.
- **Important symbols/config:** `Route`, `NexthopInfo`, `Destination`/`Encap` interfaces, `RT_FILTER_*`, `RouteUpdate`, flag helpers, `ipNetEqual`.
- **Dependencies:** `net`, `fmt`, `strings`.
- **Integration role:** Shared schema used by Linux route encode/decode logic elsewhere in package.
- **Risks:** `Equal` semantics are strict and pointer-sensitive for some optional fields; callers should ensure normalized representations.
- **Study notes:** `Route` supports advanced constructs (MPLS dst, encapsulation, multipath, via), not only simple dst/gw routes.

