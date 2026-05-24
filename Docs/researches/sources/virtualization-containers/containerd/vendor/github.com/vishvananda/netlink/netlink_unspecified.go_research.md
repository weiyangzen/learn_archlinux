# Research: sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/netlink_unspecified.go

Source group: `group-029026-da0166757146`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/link_linux.go`
- **Purpose:** Core Linux rtnetlink implementation for link lifecycle and link attributes: create/modify/delete links, query/list/subscribe, bridge port flags, VF/SR-IOV controls, namespace moves, and serialization/deserialization for many link types (veth, vlan, vxlan, bond, macvlan, geneve, gre, ip tunnels, vrf, bridge, xfrm, bareudp, etc.).
- **Important symbols/config:** `Handle.linkModify`, `LinkDeserialize`, `LinkList`, `LinkByName/Index/Alias`, `LinkSubscribe*`, `TUNTAP_*` flags/modes, `VF_LINK_STATE_*`, `add*Attrs`/`parse*Data` families, `setProtinfoAttr*`.
- **Dependencies:** Heavy use of `github.com/vishvananda/netlink/nl` (message/attr encoding), `golang.org/x/sys/unix` (RTM/IFLA constants, syscalls), `github.com/vishvananda/netns`, plus `syscall`/`unsafe`.
- **Integration role:** This is the package’s central “ip link” engine; most high-level link APIs in this vendor module are thin wrappers around these request builders/parsers.
- **Risks:** Large surface area with manual attribute packing/parsing; frequent `unsafe`/binary offsets; compatibility branches for old kernels (`IFLA_IFNAME` fallback, sysfs tuntap fallback); one hard `panic` path in `parseMacvlanData` on malformed attrs; many type assertions (e.g., `link.(*Bridge)`) can panic if misused.
- **Study notes:** Start with `linkModify` and `LinkDeserialize`; then trace one link type end-to-end via `addXxxAttrs` + `parseXxxData`; finally review async flow in `linkSubscribeAt` for dump interruption and kernel sender validation.

## `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/link_tuntap_linux.go`
- **Purpose:** Extra TUN/TAP queue management on Linux for existing multiqueue interfaces (`AddQueues`, `RemoveQueues`).
- **Important symbols/config:** `ifReq` struct shape (`IFNAMSIZ`, `SizeOfIfReq`), `TUN` path, `TUNTAP_MULTI_QUEUE` requirement.
- **Dependencies:** `unix` ioctls/open/nonblock, `os.File`, shared `cleanupFds`.
- **Integration role:** Complements tuntap creation logic in `link_linux.go` by allowing runtime queue attach/detach.
- **Risks:** `AddQueues` builds `localReq` but calls `IoctlIfreq` with `req`; name extraction from `localReq.Name()` may not reflect kernel-returned name. Also `RemoveQueues` trusts caller-provided fds belong to this interface.
- **Study notes:** Compare ioctl path here vs tuntap path in `linkModify` to understand differences and potential drift.

## `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/neigh.go`
- **Purpose:** Data model for neighbor entries (ARP/ND/FDB-like) and update envelope.
- **Important symbols/config:** `Neigh` fields (`State`, `Flags`, `FlagsExt`, `Vlan`, `VNI`, `MasterIndex`, cache timestamps), `NeighUpdate`.
- **Dependencies:** `net` types and simple formatting.
- **Integration role:** Shared DTO between neighbor CRUD/list/subscribe APIs and callers.
- **Risks:** Timestamp units are kernel clock ticks, not seconds.
- **Study notes:** Treat this as schema reference when reading `neigh_linux.go` serialization/parsing logic.

## `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/neigh_linux.go`
- **Purpose:** Linux implementation of neighbor table operations: add/replace/append/delete/list/deserialize/subscribe.
- **Important symbols/config:** Neighbor attr constants (`NDA_*`), states (`NUD_*`), flags (`NTF_*`, `NTF_EXT_MANAGED`), `Ndmsg`, `neighHandle`, `NeighListExecute`, `neighSubscribeAt`.
- **Dependencies:** `nl` request/attr parsing, `netns` subscription namespace support, `unix` rtnetlink groups/types.
- **Integration role:** Implements `ip neigh`/bridge FDB style flows used by higher-level networking components.
- **Risks:** Uses equality checks for filtering flags/state/type that may be strict for bitmask use-cases; `NeighDeserialize` may call `LinkByIndex` to disambiguate 16-byte LLADDR (extra lookup cost/race window).
- **Study notes:** Follow write path (`neighHandle`) and read path (`NeighDeserialize`) together to map NDA fields to `Neigh`.

## `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/netlink.go`
- **Purpose:** Package-level basics: exported `ErrNotImplemented`, IPNet helper constructors.
- **Important symbols/config:** `ParseIPNet`, `NewIPNet`.
- **Dependencies:** standard `net`, `errors`.
- **Integration role:** Utility entrypoint shared across OS-specific implementations.
- **Risks:** None major; helpers are straightforward.
- **Study notes:** `ParseIPNet` intentionally preserves host IP from CIDR parse (not network base).

## `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/netlink_linux.go`
- **Purpose:** Linux aliases/re-exports for family constants and dump interruption error.
- **Important symbols/config:** `FAMILY_*`, `ErrDumpInterrupted`.
- **Dependencies:** `nl` constants/errors.
- **Integration role:** Normalizes linux-specific constants into top-level API.
- **Risks:** Minimal.
- **Study notes:** Useful when reading APIs that accept `family int`.

## `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/netlink_unspecified.go`
- **Purpose:** Non-Linux stubs returning `ErrNotImplemented` for broad API surface.
- **Important symbols/config:** Stubbed link/addr/route/xfrm/neigh/socket functions.
- **Dependencies:** `net` types.
- **Integration role:** Keeps package buildable cross-platform while making capability explicit.
- **Risks:** Large stub surface can hide portability gaps until runtime.
- **Study notes:** Useful checklist of Linux-only functionality.

## `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/netns_linux.go`
- **Purpose:** Get/set Linux network namespace IDs (`RTM_GETNSID`/`RTM_NEWNSID`) by PID or namespace FD.
- **Important symbols/config:** `NETNSA_*` attr constants, `getNetNsId`, `setNetNsId`.
- **Dependencies:** `nl` netlink message helpers, `unix` route netlink commands.
- **Integration role:** Supports namespace-aware link operations and cross-namespace metadata workflows.
- **Risks:** Returns generic “unexpected empty result” on malformed response; relies on kernel support.
- **Study notes:** Distinguish namespace *ID* from namespace file handle semantics.

## `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/netns_unspecified.go`
- **Purpose:** Non-Linux stubs for netns ID APIs.
- **Important symbols/config:** `Get/SetNetNsIdByPid/Fd` return `ErrNotImplemented`.
- **Dependencies:** none beyond package.
- **Integration role:** Platform guard companion to `netns_linux.go`.
- **Risks:** None beyond portability expectations.
- **Study notes:** Confirms API is Linux-only.

## `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/order.go`
- **Purpose:** Byte-order helpers for host/network conversions.
- **Important symbols/config:** `native`, `networkOrder`, `htonl/htons/ntohl/ntohs`.
- **Dependencies:** `encoding/binary`, `nl.NativeEndian`.
- **Integration role:** Central utility used across link/route/qdisc encoders/parsers.
- **Risks:** Callers must choose correct conversion for each kernel attribute.
- **Study notes:** Scan call sites for protocol-endian fields (GRE keys, VLAN proto, ports).

## `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/proc_event_linux.go`
- **Purpose:** Process connector (`NETLINK_CONNECTOR`) monitor producing typed process lifecycle events.
- **Important symbols/config:** `PROC_EVENT_*` constants, `ProcEvent*` structs, `ProcEventMonitor`, `parseNetlinkMessage`.
- **Dependencies:** `nl.SubscribeAt`, connector message format (`CnMsg`), `unix`.
- **Integration role:** Optional event stream API adjacent to networking primitives.
- **Risks:** Limited event decoding set; no `binary.Read` error checks in parser; monitor goroutine sends on `errorChan` and exits on first receive error/sender mismatch.
- **Study notes:** This is connector-specific, not rtnetlink; separate socket family and message framing.

## `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/protinfo.go`
- **Purpose:** Bridge port protection/info flags data model and conversions.
- **Important symbols/config:** `Protinfo` booleans, `String()`, `boolToByte`, `byteToBool`.
- **Dependencies:** basic `strings`.
- **Integration role:** Shared representation for bridge port settings manipulated in link/protinfo Linux code.
- **Risks:** String output only includes enabled flags (absence is implicit false).
- **Study notes:** Used by `LinkGetProtinfo` and `LinkSet*` bridge-port helpers.

## `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/protinfo_linux.go`
- **Purpose:** Linux read path for bridge port protinfo attributes.
- **Important symbols/config:** `LinkGetProtinfo`, `parseProtinfo`.
- **Dependencies:** `nl` parsing, `unix` bridge family/protinfo attrs.
- **Integration role:** Complements setters in `link_linux.go` (`setProtinfoAttr*`).
- **Risks:** Uses dump + client-side index match; if dump interrupted, result may be partial/stale.
- **Study notes:** Bridge-specific query path (`AF_BRIDGE`) differs from generic link queries.

## `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/qdisc.go`
- **Purpose:** Type definitions for traffic control qdiscs and shared helpers/constants.
- **Important symbols/config:** `Qdisc` interface, `QdiscAttrs`, handles (`HANDLE_ROOT`, `HANDLE_INGRESS`), concrete qdisc structs (`Htb`, `Netem`, `Tbf`, `Fq`, `FqCodel`, `Sfq`, etc.), handle conversion helpers.
- **Dependencies:** `fmt`, `math`.
- **Integration role:** Schema layer consumed by qdisc Linux add/change/list code.
- **Risks:** `MajorMinor` mask uses `0x0000FFFFF` (extra hex digit) though truncation to `uint16` masks impact; percentage conversion is approximate.
- **Study notes:** Understand which fields are “configuration inputs” vs read-only decoded stats.

## `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/qdisc_linux.go`
- **Purpose:** Linux TC qdisc operations: add/change/replace/delete, payload encoding, listing and decoding, plus psched time conversion utilities.
- **Important symbols/config:** `qdiscModify`, `qdiscPayload`, per-type parse helpers, `NewNetem`, psched globals (`tickInUsec`, `clockFactor`, `hz`), `Xmittime/Xmitsize`.
- **Dependencies:** `nl` tc structs/constants, `unix` RTM_*QDISC, `/proc/net/psched`.
- **Integration role:** Implements `tc qdisc` semantics behind netlink API; key for bandwidth/latency simulation and queueing control.
- **Risks:** Parser silently skips some attrs (TODOs); kernel/version variability in tc options; global psched init relies on proc format.
- **Study notes:** Pair each qdisc type in `qdisc.go` with encode/decode branches here for full lifecycle understanding.

## `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/rdma_link_linux.go`
- **Purpose:** Linux RDMA netlink APIs for RDMA devices: list/get/set/delete/add links, namespace mode control, resource/statistics queries.
- **Important symbols/config:** `RdmaLink*`, `getProtoField` (RDMA client/op encoding), `RdmaSystemGet/SetNetnsMode`, `RdmaResourceList`, `RdmaPortStatisticList`, TLV parsing via `parseNfAttrTLV`.
- **Dependencies:** `nl` RDMA constants, `unix.NETLINK_RDMA`, binary/TLV parsing.
- **Integration role:** Extends package beyond rtnetlink to RDMA subsystem management.
- **Risks:** Manual TLV parsing with limited validation; several `binary.Read` return values ignored; string-mode API is strict (`exclusive`/`shared` only).
- **Study notes:** RDMA path uses different protocol family and command namespace than regular link APIs.

## `sources/virtualization-containers/containerd/vendor/github.com/vishvananda/netlink/route.go`
- **Purpose:** Route and nexthop domain model, flags/filter constants, equality/string helpers.
- **Important symbols/config:** `Route`, `NexthopInfo`, `Destination`/`Encap` interfaces, `RT_FILTER_*`, `RouteUpdate`, `SetFlag/ClearFlag`.
- **Dependencies:** `net`, `fmt`, `strings`.
- **Integration role:** Shared route schema consumed by Linux route encode/decode code elsewhere in the package.
- **Risks:** Equality is strict and pointer-sensitive for some nested fields if interfaces aren’t deeply comparable through `Equal`.
- **Study notes:** Key reference for how multipath, encapsulation, and policy fields are represented at API level.

