# Research: sources/virtualization-containers/libvirt/src/util/virnetdevopenvswitch.h

Source group: `group-029660-c77563d3d7d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/src/util/virnetdevbandwidth.c`
- **Purpose**: Implements Linux traffic shaping/QoS for interfaces and bridges using `tc` (HTB/SFQ/ingress policing), including setup, teardown, per-interface guaranteed floor classes, and filter updates.
- **Important symbols/config**: `virNetDevBandwidthSet`, `Clear`, `Plug`, `Unplug`, `UpdateRate`, `UpdateFilter`; flags `VIR_NETDEV_BANDWIDTH_SET_*`; helper `virNetDevBandwidthManipulateFilter` (u32 MAC matching), `virNetDevBandWidthAddTxFilterParentQdisc`; quantum tuning via `virNetDevBandwidthCmdAddOptimalQuantum`.
- **Dependencies**: `virCommand` process execution, `virMacAddr`, glib alloc/autoptr, `tc` userspace tool, root privileges (`geteuid()==0`).
- **Integration role**: Core bandwidth backend used by higher-level network drivers; supports both simple per-NIC caps and hierarchical class layout for floor/guaranteed throughput on shared bridge egress.
- **Risks**: Heavy reliance on external `tc` syntax/output; partial rollback behavior can leave intermediate state; hard-coded filter conventions (`800::`, u32 offsets); root-only behavior; unit/scale conversions (kbps/kib) are easy to misuse.
- **Study notes**: Trace call flow `Set` → parent qdisc/class/qdisc/filter; understand `DIR_SWAPPED` semantics; compare bridge floor path (`Plug/Unplug`) vs plain TX/RX shaping.

### FILE: `sources/virtualization-containers/libvirt/src/util/virnetdevbandwidth.h`
- **Purpose**: Public API/types for bandwidth shaping.
- **Important symbols/config**: `virNetDevBandwidthRate` (`average/peak/floor/burst`), `virNetDevBandwidth` (`in/out`), set flags enum, API entrypoints for set/clear/plug/update/equality/copy.
- **Dependencies**: `virmacaddr.h`, libvirt attribute macros, GLib autoptr cleanup.
- **Integration role**: Contract shared by drivers (bridge/OVS/tap paths) to express QoS policy.
- **Risks**: Commented units must be respected consistently across backends.
- **Study notes**: Distinguish `in/out` from host-vs-guest direction swapping done in callers.

### FILE: `sources/virtualization-containers/libvirt/src/util/virnetdevbridge.c`
- **Purpose**: Bridge lifecycle and bridge-port management across Linux/BSD, including STP, VLAN filtering, per-port knobs, and FDB operations.
- **Important symbols/config**: `virNetDevBridgeCreate/Delete/AddPort/RemovePort`; STP getters/setters; `virNetDevBridgeSet/Get`; Linux sysfs+ioctl fallback; VLAN setup via netlink (`virNetDevBridgeSetupVlans`); FDB add/del (`virNetDevBridgeFDBAddDel` with `RTM_NEWNEIGH/DELNEIGH`).
- **Dependencies**: platform `#ifdef`s, `virnetlink`, `virfile`, ioctl sockets, sysfs paths under `/sys/class/net/...`.
- **Integration role**: Main L2 bridge primitive used by tap attach flows and network XML features (learning, isolation, VLAN trunk/native, FDB pinning).
- **Risks**: OS feature matrix complexity; partial behavior differences between sysfs/ioctl/netlink; VLAN default removal (VID 1) assumptions; netlink response parsing robustness.
- **Study notes**: Follow Linux path first (`WITH_LIBNL` + `WITH_STRUCT_IFREQ`), then read BSD stubs/fallbacks for behavior gaps.

### FILE: `sources/virtualization-containers/libvirt/src/util/virnetdevbridge.h`
- **Purpose**: Declarations for bridge/device-port/FDB APIs and FDB flag enums.
- **Important symbols/config**: `virNetDevBridgeFDBFlags` (`ROUTER/SELF/MASTER/PERMANENT/TEMP`), full bridge and per-port control API.
- **Dependencies**: `virnetdevvlan.h`, `virmacaddr.h`.
- **Integration role**: Shared header for network backends that attach/detach interfaces and manage bridge semantics.
- **Risks**: Caller must handle ENOSYS on unsupported platforms.
- **Study notes**: Map each function to corresponding Linux sysfs/ioctl/netlink branch in `.c`.

### FILE: `sources/virtualization-containers/libvirt/src/util/virnetdevip.c`
- **Purpose**: IP address/route manipulation and lookup for net devices, with netlink-first implementation and command fallback.
- **Important symbols/config**: `virNetDevIPAddrAdd/Del/Get`, `virNetDevIPRouteAdd`, `virNetDevIPInfoAddToDev`, `virNetDevIPCheckIPv6Forwarding`; helpers for prefix/metric and route object accessors.
- **Dependencies**: `virsocketaddr`, `virnetlink`, `vircommand`, Linux `/proc/net/ipv6_route` and `/proc/sys/net/ipv6/conf/*/accept_ra`.
- **Integration role**: Applies per-interface addressing/routing during network setup; safety check prevents enabling forwarding in configs that would flush autoconf IPv6 routes.
- **Risks**: Mixed backend behavior (netlink vs shell tools); IPv4 broadcast/peer edge cases; route prefix derivation subtleties; large proc parsing path.
- **Study notes**: Study `virNetDevCreateNetlinkAddressMessage` and route creation attrs (`RTA_DST`, `RTA_GATEWAY`, `RTA_OIF`, `RTA_PRIORITY`) for exact kernel contract.

### FILE: `sources/virtualization-containers/libvirt/src/util/virnetdevip.h`
- **Purpose**: IP config data models (`virNetDevIPAddr`, `virNetDevIPRoute`, `virNetDevIPInfo`) plus API declarations.
- **Important symbols/config**: route fields (`netmask` vs `prefix`, `has_*` flags, `metric` default handling), add/del/get/check APIs.
- **Dependencies**: `virsocketaddr.h`.
- **Integration role**: Structured representation of interface IP and static routes consumed by device setup logic.
- **Risks**: Caller must maintain family-consistent addresses and netmask/prefix semantics.
- **Study notes**: `virNetDevIPRouteGetPrefix` logic is central for default route and zero-address handling.

### FILE: `sources/virtualization-containers/libvirt/src/util/virnetdevmacvlan.c`
- **Purpose**: macvlan/macvtap creation/deletion, tap FD handling, vnet_hdr/multiqueue setup, and 802.1Qbg/port-profile event integration.
- **Important symbols/config**: `virNetDevMacVLanCreate*`, `Delete*`, `TapOpen`, `TapSetup`, mode map (`VEPA/PRIVATE/BRIDGE/PASSTHRU`), callback registration for netlink events from `lldpad/virip`.
- **Dependencies**: `WITH_LIBNL`, netlink link creation/deletion, tun ioctls, `/dev/tapN`, vport profile APIs, persisted net config for passthru restore.
- **Integration role**: Used when domain interfaces are backed by macvtap/macvlan rather than Linux bridge TAP.
- **Risks**: Complex multi-step lifecycle with partial cleanup paths; passthru mode mutates underlying PF/VF config and requires reliable restore; callback logic depends on external daemons/PID files.
- **Study notes**: Focus on `CreateWithVPortProfile` happy-path + error unwinding labels; then review callback parser only if debugging 802.1Qbg behavior.

### FILE: `sources/virtualization-containers/libvirt/src/util/virnetdevmacvlan.h`
- **Purpose**: macvlan/macvtap API and enums.
- **Important symbols/config**: `virNetDevMacVLanMode`, create flags (`WITH_TAP`, `IFUP`, `VNET_HDR`), create/delete/restart/register interfaces.
- **Dependencies**: vport profile and VLAN headers.
- **Integration role**: Defines interface for domain NIC setup paths selecting macvtap backend.
- **Risks**: Flag combinations imply different device type/lifecycle responsibilities.
- **Study notes**: Match flags with behavior in `CreateWithVPortProfile`.

### FILE: `sources/virtualization-containers/libvirt/src/util/virnetdevmidonet.c`
- **Purpose**: Minimal Midonet binding wrapper.
- **Important symbols/config**: `virNetDevMidonetBindPort`, `UnbindPort`; builds UUID string and runs `mm-ctl --bind-port/--unbind-port`.
- **Dependencies**: external `mm-ctl`, `virUUIDFormat`, `virCommand`.
- **Integration role**: Specialized virtualport backend used by tap attach when port profile type is Midonet.
- **Risks**: Hard dependency on `mm-ctl` availability/behavior; limited diagnostics beyond command failure.
- **Study notes**: Straightforward shim; main value is where it is conditionally invoked (`virnetdevtap.c`).

### FILE: `sources/virtualization-containers/libvirt/src/util/virnetdevmidonet.h`
- **Purpose**: Midonet bind/unbind API declaration.
- **Important symbols/config**: two exported functions, nonnull contracts.
- **Dependencies**: `virnetdevvportprofile.h`.
- **Integration role**: Small abstraction boundary for Midonet-specific operation.
- **Risks**: None beyond runtime external dependency.
- **Study notes**: No hidden logic; implementation entirely in `.c`.

### FILE: `sources/virtualization-containers/libvirt/src/util/virnetdevopenvswitch.c`
- **Purpose**: OVS integration: add/remove ports, migrate metadata, get master bridge, stats parsing, vhostuser interface lookup, VLAN updates, QoS setup/clear.
- **Important symbols/config**: `virNetDevOpenvswitchCreateCmd` with global timeout; `AddPort` external-ids population; `InterfaceParseStats`; `GetVhostuserIfname`; QoS helpers (`SetTxQos`, `SetRxQos`, clear paths), conversion macros `KBYTE_TO_BITS` etc.
- **Dependencies**: external `ovs-vsctl`, JSON parsing (`virjson`), bandwidth/VLAN models, UUID/MAC utilities.
- **Integration role**: Backend for `<virtualport type='openvswitch'>` and OVS-managed tap/port lifecycle.
- **Risks**: Strong CLI/output coupling; escaped string handling across OVS versions; QoS cleanup relies on external-ids lookup consistency; partial failures may leave orphan QoS/queue rows.
- **Study notes**: Map OVS DB objects touched (`Port`, `Interface`, `qos`, `queue`) and how libvirt tags records with `external-ids:vm-id/ifname`.

### FILE: `sources/virtualization-containers/libvirt/src/util/virnetdevopenvswitch.h`
- **Purpose**: OVS API surface and default timeout constant.
- **Important symbols/config**: `VIR_NETDEV_OVS_DEFAULT_TIMEOUT`, functions for port ops, stats, VLAN, migrate data, QoS, vhostuser lookup.
- **Dependencies**: bandwidth/vport/VLAN headers.
- **Integration role**: Consumed by tap/network drivers for OVS-specific paths.
- **Risks**: Caller must pass VM UUID for QoS tagging/cleanup consistency.
- **Study notes**: Use as index of OVS features libvirt supports without reading full `.c` first.

### FILE: `sources/virtualization-containers/libvirt/src/util/virnetdevpriv.h`
- **Purpose**: Private/test-only declarations for VF configuration internals.
- **Important symbols/config**: include guard gate `LIBVIRT_VIRNETDEVPRIV_H_ALLOW`; APIs `virNetDevSendVfSetLinkRequest`, `SetVfVlan`, `SetVfMac`, `SetVfConfig`.
- **Dependencies**: `virnetdev.h`.
- **Integration role**: Enables unit tests (and `virnetdev.c`) to reach internal VF helpers without exposing publicly.
- **Risks**: Misuse outside allowed compilation units blocked by preprocessor error.
- **Study notes**: Useful when writing tests around SR-IOV VF programming behavior.

### FILE: `sources/virtualization-containers/libvirt/src/util/virnetdevtap.c`
- **Purpose**: TAP device lifecycle, bridge/OVS/Midonet attachment, reattachment logic, and interface stats retrieval.
- **Important symbols/config**: `virNetDevTapCreate/Delete`, `AttachBridge`, `ReattachBridge`, `CreateInBridgePort`, `InterfaceStats`; flags handling (`IFUP`, `VNET_HDR`, `PERSIST`, `ALLOW_EXISTING`); MAC adjustment to avoid bridge MAC/source-address issues.
- **Dependencies**: tun ioctls (`TUNSETIFF`, `TUNSETPERSIST`), `virnetdevbridge`, `virnetdevopenvswitch`, `virnetdevmidonet`, platform-specific stats sources (`/proc/net/dev`, `getifaddrs`).
- **Integration role**: Central path for creating VM-facing tap devices and connecting them to chosen virtual switch backend.
- **Risks**: Multi-step operations have failure windows (device created but attach fails); backend-dependent master detection (`ovs-system` special case); queue/multiqueue mismatches produce confusing operator errors.
- **Study notes**: Critical flow is `CreateInBridgePort` → set MAC/MTU → attach backend → bring up → coalesce; inspect cleanup behavior for operational debugging.

### FILE: `sources/virtualization-containers/libvirt/src/util/virnetdevtap.h`
- **Purpose**: TAP APIs, create flags, and FreeBSD manual cleanup marker.
- **Important symbols/config**: `virNetDevTapCreateFlags`, attach/reattach/create-in-bridge/stats declarations.
- **Dependencies**: base netdev, vport profile, VLAN.
- **Integration role**: Public contract for all tap orchestration consumers.
- **Risks**: Semantics of `ALLOW_EXISTING`/queue count must align with XML/device state.
- **Study notes**: Read alongside `.c` to understand platform-specific behavior differences.

### FILE: `sources/virtualization-containers/libvirt/src/util/virnetdevveth.c`
- **Purpose**: Create/delete veth pairs.
- **Important symbols/config**: `virNetDevVethCreate`, `virNetDevVethDelete`; netlink implementation when available, `ip link` fallback.
- **Dependencies**: `virnetlink` or external `ip`, name generation via `virNetDevGenerateName`.
- **Integration role**: Utility for namespace/container networking paths requiring veth pairs.
- **Risks**: Name allocation/race caveats described in comments; fallback delete handles already-removed peer edge case.
- **Study notes**: Keep in mind one-side delete removes full pair; caller ownership is mainly naming and lifecycle sequencing.

### FILE: `sources/virtualization-containers/libvirt/src/util/virnetdevveth.h`
- **Purpose**: veth API declarations.
- **Important symbols/config**: create/delete prototypes with nonnull + warn-unused contracts.
- **Dependencies**: `internal.h`.
- **Integration role**: Small utility header for components that need veth management.
- **Risks**: None beyond runtime backend/tool availability.
- **Study notes**: No extra behavior beyond `.c`.

### FILE: `sources/virtualization-containers/libvirt/src/util/virnetdevvlan.c`
- **Purpose**: In-memory VLAN struct lifecycle/comparison/copy helpers.
- **Important symbols/config**: `virNetDevVlanClear`, `Free`, `Equal`, `Copy`.
- **Dependencies**: glib alloc + libvirt free macros.
- **Integration role**: Shared data helper used by bridge/OVS/macvlan/tap config paths.
- **Risks**: Equality ignores tag order (set-like comparison) intentionally; callers must know this semantic.
- **Study notes**: `Equal` behavior is important when diffing desired vs current config.

### FILE: `sources/virtualization-containers/libvirt/src/util/virnetdevvlan.h`
- **Purpose**: VLAN data model and enum for native VLAN mode.
- **Important symbols/config**: `virNativeVlanMode` (`DEFAULT/TAGGED/UNTAGGED`), `virNetDevVlan` fields (`trunk`, `nTags`, `tag[]`, `nativeMode`, `nativeTag`), helper declarations.
- **Dependencies**: `virenum.h`, GLib autoptr macro.
- **Integration role**: Canonical VLAN representation propagated into bridge and OVS command construction.
- **Risks**: `int nTags` and dynamic `tag` array require disciplined memory handling.
- **Study notes**: Pair with OVS/bridge VLAN application code to understand trunk/native translation to backend-specific knobs.

