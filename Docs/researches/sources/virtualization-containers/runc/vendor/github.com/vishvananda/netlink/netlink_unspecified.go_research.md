# Research: sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/netlink_unspecified.go

Source group: `group-037134-34763b81d94c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/link_linux.go`
- **Purpose:** Core Linux implementation for link lifecycle and configuration (create/modify/delete/list/subscribe), covering many device types (veth/vxlan/vlan/bond/macvlan/tuntap/geneve/gre/ipip/vrf/bridge/xfrm/ipoib/can/bareudp/netkit, etc.).
- **Important symbols/config:** `ensureIndex`, `LinkSet*` mutators, `linkModify`, `LinkDeserialize`, per-type `add*Attrs`/`parse*Data`, `LinkSubscribe*`, `VF_LINK_STATE_*`, TUN/TAP flags/modes, `macvlanModes`.
- **Dependencies:** Heavy use of `nl` helper package, `unix/syscall` netlink + ioctl constants, `netns` for namespace-aware subscriptions, `/sys/class/net/*` fallback reads for old tuntap drivers.
- **Integration role:** This is the primary adapter between high-level `Link` structs and raw RTNL messages; many other features depend on `LinkBy*`, `LinkList`, and typed attribute parsing.
- **Risks:** Kernel/version sensitivity and large type-switch surface; several paths silently ignore partial failures (e.g., dump interruptions returned with results). Notable sharp edges: `parseMacvlanData` can `panic` on malformed attrs; GRE parse/add asymmetry should be reviewed; TUN/TAP multi-queue fd ownership/cleanup is complex and easy to leak if callers misuse.
- **Study notes:** Trace `linkModify` + `LinkDeserialize` first, then per-type add/parse pairs; this gives the full encode/decode model of the package.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/link_tuntap_linux.go`
- **Purpose:** Extra TUN/TAP queue management for existing multi-queue interfaces (`AddQueues`, `RemoveQueues`).
- **Important symbols/config:** `ifReq` layout (`IFNAMSIZ`, `SizeOfIfReq`), `TUN` path, `TUNTAP_MULTI_QUEUE` requirement, nonblocking setup.
- **Dependencies:** `unix.Open`, `unix.IoctlIfreq`, `unix.SetNonblock`, shared `cleanupFds`.
- **Integration role:** Complements `link_linux.go` creation path by allowing dynamic queue attach/detach later.
- **Risks:** `AddQueues` creates `localReq` but calls ioctl with `req`, so kernel-returned name may not be read as intended; queue removal decrements `Queues` per close and assumes all passed fds belong to this object.
- **Study notes:** Compare this flow with `linkModify`’s tuntap branch to verify consistency and potential duplication/bug drift.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/neigh.go`
- **Purpose:** Data model for neighbor/FDB entries and update payloads.
- **Important symbols/config:** `Neigh` fields (L2+L3 identity, VLAN/VNI/master, cache timestamps), `NeighUpdate`, `String()`.
- **Dependencies:** Standard `net` types only.
- **Integration role:** Shared schema used by `neigh_linux.go` for CRUD/list/subscribe.
- **Risks:** `String()` omits many important fields (state/flags/vlan/vni), so debug output can be misleading.
- **Study notes:** Treat this as the canonical struct contract when auditing deserialization.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/neigh_linux.go`
- **Purpose:** Linux netlink implementation for neighbor and bridge FDB operations, listing, deserialization, and event subscription.
- **Important symbols/config:** `NDA_*`, `NUD_*`, `NTF_*`, `Ndmsg`, `neighHandle`, `NeighListExecute`, `NeighDeserialize`, `NeighSubscribeWithOptions`.
- **Dependencies:** `nl` for message/attr helpers, `netns` for namespace subscription, `unix` RTNL groups/constants.
- **Integration role:** Handles ARP/ND/FDB control plane for containers/bridges/overlay networks.
- **Risks:** `NeighDeserialize` may call `LinkByIndex` for 16-byte `NDA_LLADDR` disambiguation (extra syscall and possible race); attribute parse errors in list path are sometimes skipped (`continue`) and can hide corruption.
- **Study notes:** Understand `NDA_LLADDR` interpretation and AF_BRIDGE listing path; these are common failure/debug hotspots.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/netlink.go`
- **Purpose:** Small package-level utilities and cross-platform sentinel error.
- **Important symbols/config:** `ErrNotImplemented`, `ParseIPNet`, `NewIPNet`.
- **Dependencies:** `net`, `errors`.
- **Integration role:** Basic helpers used across route/address code to normalize IPNet semantics.
- **Risks:** None major; comments contain minor typos only.
- **Study notes:** `ParseIPNet` preserving host bits is intentional and differs from raw `net.ParseCIDR` expectations.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/netlink_linux.go`
- **Purpose:** Linux-specific exports/aliases for address family constants and dump-interruption error.
- **Important symbols/config:** `FAMILY_*`, `ErrDumpInterrupted`.
- **Dependencies:** `nl` package constants.
- **Integration role:** Keeps higher-level code OS-agnostic while exposing Linux behavior.
- **Risks:** None substantial.
- **Study notes:** Treat `ErrDumpInterrupted` as a soft error with partial data in callers.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/netlink_unspecified.go`
- **Purpose:** Non-Linux stubs returning `ErrNotImplemented` for a large API surface.
- **Important symbols/config:** Build tag `!linux`, wide set of `Link/Addr/Route/Xfrm/Neigh/Socket` placeholders.
- **Dependencies:** minimal (`net`).
- **Integration role:** Enables cross-platform compile while explicitly refusing runtime operations.
- **Risks:** API coverage drift risk (new Linux APIs may be missing stubs, breaking non-linux builds).
- **Study notes:** If adding Linux methods, ensure matching stub signatures here.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/netns_linux.go`
- **Purpose:** Get/set kernel network namespace IDs (`RTM_GETNSID` / `RTM_NEWNSID`) by pid or ns fd.
- **Important symbols/config:** `NETNSA_*` constants, `getNetNsId`, `setNetNsId`, `Get/SetNetNsIdByPid/Fd`.
- **Dependencies:** `nl` route-gen message/attrs, `unix` RTNL constants.
- **Integration role:** Supports cross-namespace link metadata workflows (especially veth and namespace mappings).
- **Risks:** Returns generic “unexpected empty result” on unusual kernel responses; limited validation around attr combinations.
- **Study notes:** Distinguish kernel nsid from `/proc/.../ns/net` inode/file identity.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/netns_unspecified.go`
- **Purpose:** Non-Linux stubs for netns-id functions.
- **Important symbols/config:** `Get/SetNetNsIdByPid/Fd` all return `ErrNotImplemented`.
- **Dependencies:** none.
- **Integration role:** Cross-platform compatibility surface.
- **Risks:** Same API drift risk as other `!linux` stubs.
- **Study notes:** Keep in sync with Linux additions.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/order.go`
- **Purpose:** Byte-order helpers and shared endianness variables.
- **Important symbols/config:** `native`, `networkOrder`, `htonl/htons/ntohl/ntohs`.
- **Dependencies:** `encoding/binary`, `nl.NativeEndian`.
- **Integration role:** Used broadly when encoding netlink attributes that are network byte order vs native order.
- **Risks:** Misuse of native/network order is a subtle correctness class across the repo.
- **Study notes:** Audit tunnel/VLAN/VXLAN ports and keys with these helpers when debugging interoperability.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/proc_event_linux.go`
- **Purpose:** Subscribes to process connector (`NETLINK_CONNECTOR`, `CN_IDX_PROC`) and decodes fork/exec/exit/comm events.
- **Important symbols/config:** `PROC_EVENT_*`, `ProcEvent{Header,Msg}`, `ProcEventMonitor`, `parseNetlinkMessage`.
- **Dependencies:** `nl.SubscribeAt`, connector message helpers (`nl.CnMsg`), `unix` netlink constants.
- **Integration role:** Optional process-lifecycle event feed for consumers needing kernel process notifications.
- **Risks:** Uses many unchecked `binary.Read` calls; malformed payloads can produce silent zero-values; only handles subset of proc event types.
- **Study notes:** Event type gating is in `parseNetlinkMessage`; adding UID/GID/PTRACE support requires extending that switch and event structs.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/protinfo.go`
- **Purpose:** Bridge-port protection info model and bool conversion helpers.
- **Important symbols/config:** `Protinfo` flags (hairpin/guard/learning/flood/proxyarp/etc.), `String`, `boolToByte`, `byteToBool`.
- **Dependencies:** `strings`.
- **Integration role:** Shared representation used by link and protinfo Linux code for bridge slave settings.
- **Risks:** `String()` is enabled-flags-only; absent flags are implicit.
- **Study notes:** `boolToByte` is reused for several bridge netlink attrs.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/protinfo_linux.go`
- **Purpose:** Fetch and parse per-port bridge protinfo via `RTM_GETLINK`/`AF_BRIDGE`.
- **Important symbols/config:** `LinkGetProtinfo`, `parseProtinfo`.
- **Dependencies:** `nl.ParseRouteAttr`, `unix.IFLA_PROTINFO|NLA_F_NESTED`.
- **Integration role:** Read counterpart to write-side bridge-port setters in `link_linux.go`.
- **Risks:** Dump-based lookup may return `ErrDumpInterrupted` with partial info; not-found path returns explicit error by index.
- **Study notes:** Pairs tightly with `Handle.setProtinfoAttr*` write methods.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/qdisc.go`
- **Purpose:** Qdisc domain model, constants, constructors, and helper math/string methods.
- **Important symbols/config:** `Qdisc` interface, `QdiscAttrs`, handles (`HANDLE_ROOT/INGRESS`), concrete qdiscs (`Htb`, `Netem`, `Fq`, `FqCodel`, `Sfq`, etc.), `Percentage2u32`.
- **Dependencies:** `fmt`, `math`.
- **Integration role:** Type system consumed by `qdisc_linux.go` encode/decode logic.
- **Risks:** `MajorMinor` mask uses `0x0000FFFFF` (20-bit mask) which looks suspicious for 16-bit minor extraction; `Percentage2u32` is approximate mapping and noted as FIXME.
- **Study notes:** This file is schema/defaults; operational behavior is in Linux implementation.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/qdisc_linux.go`
- **Purpose:** Linux qdisc CRUD, encoding payloads for many qdisc types, listing/parsing, and scheduler time/tick conversions from `/proc/net/psched`.
- **Important symbols/config:** `NewNetem`, `QdiscAdd/Replace/Change/Del`, `qdiscPayload`, `QdiscList`, `parse*Data`, clock globals (`tickInUsec`, `clockFactor`, `hz`) and converters.
- **Dependencies:** `nl` tc structs/attrs, `unix` RTM commands, `/proc/net/psched`, `sync.Mutex`.
- **Integration role:** Traffic-control control plane backend for this netlink package.
- **Risks:** Many kernel-version-dependent attrs; parse paths assume expected binary sizes; wrong parent/handle semantics can yield kernel errors; `/proc/net/psched` parsing fallbacks may hide timing miscalculation.
- **Study notes:** For debugging tc mismatches, inspect `qdiscPayload` and corresponding `parse*Data` pair for the qdisc type.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/rdma_link_linux.go`
- **Purpose:** RDMA netlink operations: list/get/set name, set netns mode, move device to netns, add/del links, and query resource/stat counters.
- **Important symbols/config:** `RdmaLink{Attrs}`, `getProtoField`, `RdmaLink*` APIs, `RdmaSystem*NetnsMode`, `RdmaResourceList`, `RdmaStatistic/RdmaPortStatisticList`, TLV parsers.
- **Dependencies:** `nl` RDMA constants, `NETLINK_RDMA`, custom TLV parsing (`parseNfAttrTLV`, `seekCurrent` from elsewhere in package).
- **Integration role:** Extends package beyond RTNL to RDMA subsystem management.
- **Risks:** Extensive unchecked `binary.Read`; parser correctness relies on external TLV helpers and proper alignment skipping; many operations assume single/valid kernel response shape.
- **Study notes:** RDMA command id = `(client<<shift)|op`; understanding this mapping is key to extending commands.

## `sources/virtualization-containers/runc/vendor/github.com/vishvananda/netlink/route.go`
- **Purpose:** Route and nexthop data models, equality logic, filters, and string helpers.
- **Important symbols/config:** `Route`, `NexthopInfo`, `Destination`/`Encap` interfaces, `RT_FILTER_*`, `RouteUpdate`, flag mutators, `ipNetEqual`.
- **Dependencies:** `net`, `fmt`, `strings`.
- **Integration role:** Core schema consumed by Linux route encode/decode paths (in other files) and subscription/update APIs.
- **Risks:** `Equal` depends on interface `Equal` implementations; nil-handling is careful but callers must set fields consistently (e.g., family/table defaults).
- **Study notes:** This file defines semantic equality expectations for route reconciliation logic.

