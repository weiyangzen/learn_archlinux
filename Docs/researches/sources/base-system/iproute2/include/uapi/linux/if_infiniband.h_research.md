# Research: sources/base-system/iproute2/include/uapi/linux/if_infiniband.h

Source group: `group-003325-7155fad0ac05`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/iproute2/include/uapi/linux/amt.h`
- **Purpose:** UAPI for AMT (Automatic Multicast Tunneling) link attributes and mode selection.
- **Key symbols/config:** `enum ifla_amt_mode` (`AMT_MODE_GATEWAY`, `AMT_MODE_RELAY`), rtnetlink attrs `IFLA_AMT_*` (ports, local/remote/discovery IP, link, max tunnels).
- **Dependencies:** Standalone header; consumed via rtnetlink link creation/config paths.
- **Integration role:** Defines netlink contract between userspace (`ip link ... type amt`) and kernel AMT driver.
- **Risks/study notes:** Mode-dependent semantics are easy to misuse (same attr means different local/remote role by mode); note typo in comment (`etier`) is cosmetic.

### `sources/base-system/iproute2/include/uapi/linux/atm.h`
- **Purpose:** Core ATM user/kernel ABI: constants, QoS structs, addressing structs, socket opts, header/PTI bitfields.
- **Key symbols/config:** `ATM_*` sizes/ranges, `SO_ATM*` encoded sockopts, `struct atm_trafprm`, `struct atm_qos`, `sockaddr_atmpvc`, `sockaddr_atmsvc`, inline `*_addr_in_use`.
- **Dependencies:** Includes `atmapi.h`, `atmsap.h`, `atmioc.h`, `types.h`.
- **Integration role:** Central protocol contract for ATM sockets, QoS negotiation, PVC/SVC addressing.
- **Risks/study notes:** Heavy legacy ABI surface and bitfields; portability/alignment and endianness assumptions matter; comments warn userspace should include `<atm.h>` wrapper, not this file directly.

### `sources/base-system/iproute2/include/uapi/linux/atmapi.h`
- **Purpose:** ATM API compatibility glue (alignment + opaque kernel-pointer carrier).
- **Key symbols/config:** `__ATM_API_ALIGN`, `atm_kptr_t` opaque 8-byte pointer representation.
- **Dependencies:** Architecture macros (`__sparc__`, `__ia64__`).
- **Integration role:** Shared low-level ABI building block used by ATM UAPI structs.
- **Risks/study notes:** Misinterpreting `atm_kptr_t` as real pointer type is unsafe; alignment differences can break cross-arch binary compatibility.

### `sources/base-system/iproute2/include/uapi/linux/atmarp.h`
- **Purpose:** ATM ARP protocol daemon/control interface.
- **Key symbols/config:** Retry/queue constants, ioctls `ATMARPD_CTRL`, `ATMARP_MKIP`, `ATMARP_SETENTRY`, `ATMARP_ENCAP`; `enum atmarp_ctrl_type`; `struct atmarp_ctrl`.
- **Dependencies:** `types.h`, `atmapi.h`, `atmioc.h`.
- **Integration role:** ABI between kernel CLIP/ATMARP handling and userspace resolver daemon.
- **Risks/study notes:** ioctl-number coupling is strict; incorrect `act_*` handling can desync ARP resolution workflow.

### `sources/base-system/iproute2/include/uapi/linux/atmdev.h`
- **Purpose:** ATM device-driver/ioctl ABI, stats, loopback modes, backend selection.
- **Key symbols/config:** `ATM_GET*`/`ATM_SET*` ioctls, `struct atm_dev_stats`, `struct atm_iobuf`, `struct atm_cirange`, loopback macros, backend IDs (`ATM_BACKEND_PPP`, `ATM_BACKEND_BR2684`).
- **Dependencies:** `atmapi.h`, `atm.h`, `atmioc.h`.
- **Integration role:** Management/diagnostic control plane for ATM interfaces and VC behavior.
- **Risks/study notes:** Large ioctl namespace with legacy semantics; multiple bitmask conventions (loopback/local/remote) can be miscombined.

### `sources/base-system/iproute2/include/uapi/linux/atmioc.h`
- **Purpose:** Canonical ioctl-number range partitioning for ATM subsystems.
- **Key symbols/config:** `ATMIOC_*` start/end blocks (PHY, SAR, ITF, BACKEND, CLIP, SPECIAL, etc.).
- **Dependencies:** `asm/ioctl.h`.
- **Integration role:** Prevents ioctl collisions across ATM drivers/components.
- **Risks/study notes:** ABI-sensitive “magic” values; extending ranges requires strict coordination.

### `sources/base-system/iproute2/include/uapi/linux/atmsap.h`
- **Purpose:** ATM Service Access Point (SAP) addressing/protocol identifiers.
- **Key symbols/config:** L2/L3/HL enums (`ATM_L2_*`, `ATM_L3_*`, `ATM_HL_*`), mode codes, `struct atm_blli`, `atm_bhli`, `atm_sap`, inline `blli_in_use`.
- **Dependencies:** `atmapi.h`.
- **Integration role:** Encodes low/high-layer service descriptors used in ATM signaling.
- **Risks/study notes:** Union-overloaded fields depend on proto selectors; invalid combinations are easy to encode unless validated.

### `sources/base-system/iproute2/include/uapi/linux/batman_adv.h`
- **Purpose:** UAPI for batman-adv generic netlink and rtnetlink attrs.
- **Key symbols/config:** Netlink family/group names, large `enum batadv_nl_attrs`, `batadv_nl_commands`, TT/multicast/gateway flags, tp-meter reasons, `IFLA_BATADV_*`.
- **Dependencies:** Standalone UAPI enum/macro definitions.
- **Integration role:** Contract for mesh configuration, telemetry, translation table dumps, and feature toggles.
- **Risks/study notes:** Extensible enum ABI requires strict append-only discipline; many flags have nuanced local-vs-remote semantics.

### `sources/base-system/iproute2/include/uapi/linux/bpf_common.h`
- **Purpose:** Shared classic BPF opcode/class/mode macro definitions.
- **Key symbols/config:** `BPF_CLASS`, `BPF_SIZE`, `BPF_MODE`, `BPF_OP`, `BPF_SRC`, opcode constants, `BPF_MAXINSNS`.
- **Dependencies:** None beyond consumers.
- **Integration role:** Foundation macros used by socket filter and other classic-BPF interfaces.
- **Risks/study notes:** Primarily classic BPF; mixed cBPF/eBPF assumptions can cause confusion (e.g., `BPF_DW` commented).

### `sources/base-system/iproute2/include/uapi/linux/btf.h`
- **Purpose:** BTF binary format ABI definitions for type metadata.
- **Key symbols/config:** `BTF_MAGIC`, `btf_header`, `btf_type`, kind enums (`BTF_KIND_*`), per-kind trailing structs (`btf_member`, `btf_param`, `btf_enum64`, etc.), decoding macros.
- **Dependencies:** `linux/types.h`.
- **Integration role:** Used by BPF tooling/kernel for typed introspection, CO-RE, verifier/type linkage.
- **Risks/study notes:** Parsing must honor bounds (`BTF_MAX_*`) and kind-specific payload rules; malformed info/vlen fields are common parser attack surface.

### `sources/base-system/iproute2/include/uapi/linux/can.h`
- **Purpose:** Core CAN/CAN FD/CAN XL socket ABI: IDs, frame structs, protocol numbers, sockaddr/filter.
- **Key symbols/config:** `canid_t` flags/masks, `struct can_frame`, `canfd_frame`, `canxl_frame`, MTU constants, protocol IDs (`CAN_RAW`, `CAN_ISOTP`, `CAN_J1939`), `sockaddr_can`, `can_filter`.
- **Dependencies:** `types.h`, `socket.h`, `stddef.h`.
- **Integration role:** Primary UAPI for PF_CAN applications and driver/userspace interoperability.
- **Risks/study notes:** Struct layout compatibility is intentional but subtle; CAN XL introduces size/flag semantics that can break older assumptions.

### `sources/base-system/iproute2/include/uapi/linux/capability.h`
- **Purpose:** Linux capability ABI and namespace/file capability encodings.
- **Key symbols/config:** capability versions v1/v2/v3, `__user_cap_*` structs, VFS cap revisions and xattr sizes, full `CAP_*` list through `CAP_CHECKPOINT_RESTORE`, helpers `CAP_TO_INDEX/MASK`.
- **Dependencies:** `linux/types.h`.
- **Integration role:** Kernel/userspace privilege model contract (process caps + file xattr caps).
- **Risks/study notes:** Versioned structs and little-endian xattr fields are easy to mishandle; security-sensitive mapping must follow kernel expectations exactly.

### `sources/base-system/iproute2/include/uapi/linux/const.h`
- **Purpose:** Cross C/asm constant/type macros and generic alignment/rounding helpers.
- **Key symbols/config:** `_AC`, `_AT`, `_UL`, `_ULL`, `_BITUL`, `_BITULL`, `_BIT128`, `__ALIGN_KERNEL*`, `__KERNEL_DIV_ROUND_*`.
- **Dependencies:** Preprocessor context (`__ASSEMBLY__`).
- **Integration role:** Fundamental macro utility imported by many UAPI/kernel headers (e.g., bitmask definitions).
- **Risks/study notes:** Type behavior differs in asm vs C; signedness in rounding macro can surprise if operand types are mismatched.

### `sources/base-system/iproute2/include/uapi/linux/dcbnl.h`
- **Purpose:** Netlink ABI for Data Center Bridging (IEEE/CEE DCBX, ETS/PFC/QCN/APP).
- **Key symbols/config:** Rich structs (`ieee_ets`, `ieee_pfc`, `ieee_qcn`, `dcb_app`, etc.), command enums `dcbnl_commands`, nested attr enums across IEEE/CEE/PG/PFC/CAP/APP/FEATCFG.
- **Dependencies:** `linux/types.h`.
- **Integration role:** Configuration/status exchange between user tools and NIC drivers for QoS/DCB features.
- **Risks/study notes:** Deeply nested attributes and dual IEEE/CEE semantics increase parser and validation complexity; field units vary (Kbps, Mbps, bits, percentages).

### `sources/base-system/iproute2/include/uapi/linux/devlink.h`
- **Purpose:** Large generic-netlink ABI for device-level network hardware management.
- **Key symbols/config:** `DEVLINK_GENL_NAME`, extensive `devlink_command` and `devlink_attr` enums, eswitch/rate/reload/trap/region/param/resource/selftest models, many bitmask helpers via `_BITUL`.
- **Dependencies:** `linux/const.h`.
- **Integration role:** Unified control/telemetry plane for smart NICs/switch ASICs from userspace (`devlink` tool) to kernel drivers.
- **Risks/study notes:** Explicit ABI order constraints (“don’t change order”) are critical; evolving enum spaces require append-only discipline and matching spec regeneration.

### `sources/base-system/iproute2/include/uapi/linux/dpll.h`
- **Purpose:** Auto-generated generic-netlink UAPI for DPLL devices/pins configuration and monitoring.
- **Key symbols/config:** Family constants, enums for mode/lock/type/pin state/capabilities, attribute sets `dpll_a` and `dpll_a_pin`, commands `DPLL_CMD_*`, scaling constants/dividers.
- **Dependencies:** Generated from YAML netlink spec.
- **Integration role:** Provides standard interface for synchronization/clocking hardware management.
- **Risks/study notes:** Generated ABI implies spec-first workflow; userspace must apply divider/scaling constants correctly for physical units.

### `sources/base-system/iproute2/include/uapi/linux/elf-em.h`
- **Purpose:** ELF machine (`e_machine`) numeric constants for many architectures.
- **Key symbols/config:** `EM_*` values including modern (`EM_RISCV`, `EM_BPF`, `EM_LOONGARCH`) and legacy/interim aliases.
- **Dependencies:** None.
- **Integration role:** Shared architecture ID mapping for loaders/toolchains/kernel module checks.
- **Risks/study notes:** Contains historical aliases/obsolete values; duplicate/interim constants can confuse strict validation logic.

### `sources/base-system/iproute2/include/uapi/linux/fib_rules.h`
- **Purpose:** Routing policy database (RPDB) rule UAPI for rtnetlink.
- **Key symbols/config:** `struct fib_rule_hdr`, rule/action flags (`FIB_RULE_*`, `FR_ACT_*`), attribute enums `FRA_*`, UID/port range structs.
- **Dependencies:** `types.h`, `rtnetlink.h`.
- **Integration role:** Defines message format for `ip rule` operations and kernel route policy matching.
- **Risks/study notes:** Multiple overlapping match dimensions (fwmark, ports, dscp, flowlabel) make precedence/priority errors likely.

### `sources/base-system/iproute2/include/uapi/linux/filter.h`
- **Purpose:** Classic socket filter (cBPF) program representation and ancillary-data offsets.
- **Key symbols/config:** `struct sock_filter`, `sock_fprog`, `BPF_STMT/JUMP`, `BPF_MEMWORDS`, `SKF_AD_*` negative offsets.
- **Dependencies:** `types.h`, `bpf_common.h`.
- **Integration role:** ABI for `SO_ATTACH_FILTER` and legacy packet filtering paths.
- **Risks/study notes:** cBPF-only instruction model; ancillary negative offsets are Linux-specific and easy to miscompile in custom filter generators.

### `sources/base-system/iproute2/include/uapi/linux/fou.h`
- **Purpose:** Auto-generated netlink UAPI for Foo-over-UDP/GUE endpoint management.
- **Key symbols/config:** Family constants, encapsulation types (`FOU_ENCAP_DIRECT/GUE`), attrs `FOU_ATTR_*`, commands `FOU_CMD_*`.
- **Dependencies:** Generated from `fou.yaml`.
- **Integration role:** Userspace config API for UDP encapsulation listener/peer settings.
- **Risks/study notes:** Attribute combinations are mode/address-family sensitive; invalid local/peer tuple mixes must be rejected by tooling.

### `sources/base-system/iproute2/include/uapi/linux/gen_stats.h`
- **Purpose:** Generic traffic-control statistics and estimator structs/attrs.
- **Key symbols/config:** `TCA_STATS_*`, `gnet_stats_basic`, `gnet_stats_rate_est(64)`, `gnet_stats_queue`, `gnet_estimator`.
- **Dependencies:** `linux/types.h`.
- **Integration role:** Shared tc netlink statistics payload format across qdiscs/classes/actions.
- **Risks/study notes:** 32-bit vs 64-bit estimator variants can cause truncation if consumers pick wrong attr.

### `sources/base-system/iproute2/include/uapi/linux/genetlink.h`
- **Purpose:** Generic netlink core message/header and controller-family schema.
- **Key symbols/config:** `struct genlmsghdr`, `GENL_*` IDs/capability flags, controller commands (`CTRL_CMD_*`) and attrs (`CTRL_ATTR_*` and nested op/mcast/policy attrs).
- **Dependencies:** `types.h`, `netlink.h`.
- **Integration role:** Base ABI for all generic-netlink families (including many headers in this work item).
- **Risks/study notes:** Family/op discovery depends on controller schema correctness; policy attrs are subtle and version-dependent.

### `sources/base-system/iproute2/include/uapi/linux/icmpv6.h`
- **Purpose:** ICMPv6 packet header/constant definitions, including ND/RA bitfields and filter API.
- **Key symbols/config:** `struct icmp6hdr` unions/macros, type/code constants (`ICMPV6_*`), router preference values, `struct icmp6_filter`, MLDv2 constants.
- **Dependencies:** `types.h`, `asm/byteorder.h`.
- **Integration role:** Shared wire-format definitions for ICMPv6-capable stack/tooling.
- **Risks/study notes:** Endianness-conditional bitfields are fragile; field aliases via macros can hide semantic differences between message types.

### `sources/base-system/iproute2/include/uapi/linux/if.h`
- **Purpose:** Core network-interface UAPI: flags, ioctl request structs, operational states, interface/protocol settings.
- **Key symbols/config:** `IFNAMSIZ`, `enum net_device_flags` + `IFF_VOLATILE`, `struct ifreq`, `ifconf`, HDLC-related proto/iface constants, `IF_OPER_*`.
- **Dependencies:** libc-compat/types/socket headers, hdlc ioctl header.
- **Integration role:** Legacy + foundational ioctl interface used broadly by net tools and libc wrappers.
- **Risks/study notes:** Conditional `__UAPI_DEF_*` blocks for libc compatibility can create subtle ABI/header differences across libcs.

### `sources/base-system/iproute2/include/uapi/linux/if_addr.h`
- **Purpose:** rtnetlink interface-address message schema and flags.
- **Key symbols/config:** `struct ifaddrmsg`, attrs `IFA_*` (incl. extended `IFA_FLAGS`), `ifa_cacheinfo`, `IFA_F_*`, `IFAPROT_*`.
- **Dependencies:** `types.h`, `netlink.h`.
- **Integration role:** Core address add/del/list contract for `RTM_NEWADDR/DELADDR/GETADDR`.
- **Risks/study notes:** `IFA_ADDRESS` vs `IFA_LOCAL` semantics differ on P2P interfaces; mixing u8 `ifa_flags` and u32 `IFA_FLAGS` requires precedence handling.

### `sources/base-system/iproute2/include/uapi/linux/if_addrlabel.h`
- **Purpose:** Netlink schema for IPv6 address label policy entries.
- **Key symbols/config:** `struct ifaddrlblmsg`, attrs `IFAL_ADDRESS`, `IFAL_LABEL`.
- **Dependencies:** `linux/types.h`.
- **Integration role:** Supports source-address selection policy configuration via address labels.
- **Risks/study notes:** Small ABI surface but sequence/index/prefix correctness is essential for deterministic policy behavior.

### `sources/base-system/iproute2/include/uapi/linux/if_arp.h`
- **Purpose:** ARP protocol and hardware-type constants plus ARP ioctl structs.
- **Key symbols/config:** `ARPHRD_*`, `ARPOP_*`, `struct arpreq`, `arpreq_old`, flags `ATF_*`, wire `struct arphdr`.
- **Dependencies:** `linux/netdevice.h` (for `IFNAMSIZ`).
- **Integration role:** Legacy ARP control plane and link-layer type taxonomy used across networking stack/tools.
- **Risks/study notes:** Extremely broad hardware ID namespace with legacy values; user code must avoid assuming Ethernet-only behavior.

### `sources/base-system/iproute2/include/uapi/linux/if_bonding.h`
- **Purpose:** Bonding driver userspace ABI (modes, ioctls, status structs, xstats enums).
- **Key symbols/config:** `BOND_MODE_*`, link/state constants, transmit hash policies, legacy ioctl IDs, `ifbond`, `ifslave`, `ad_info`, `BOND_XSTATS_*`.
- **Dependencies:** `if.h`, `types.h`, `if_ether.h`.
- **Integration role:** Interface for bonding control and status queries (`ifenslave`/iproute tooling compatibility).
- **Risks/study notes:** Mix of deprecated and current ioctls; mode/hash policy semantics can materially affect traffic distribution and failover behavior.

### `sources/base-system/iproute2/include/uapi/linux/if_bridge.h`
- **Purpose:** Very large bridge UAPI covering legacy `brctl`, rtnetlink AF_SPEC attrs, VLAN/MDB/MRP/CFM/MST, and xstats.
- **Key symbols/config:** `BRCTL_*` ioctls, bridge/port/fdb structs, `IFLA_BRIDGE_*` trees, VLANDB/MDB nested attr enums, `br_mdb_entry`, multicast stats, boolean options.
- **Dependencies:** `types.h`, `if_ether.h`, `in6.h`.
- **Integration role:** Primary userspace/kernel ABI for Linux bridge feature management and state dumping.
- **Risks/study notes:** Deeply nested and feature-rich attribute model is error-prone; many flags are orthogonal and must be validated together.

### `sources/base-system/iproute2/include/uapi/linux/if_ether.h`
- **Purpose:** Ethernet L2 constants, Ethertype catalog, and `struct ethhdr`.
- **Key symbols/config:** frame sizes (`ETH_*LEN/MTU`), extensive `ETH_P_*` protocol IDs, optional `__UAPI_DEF_ETHHDR` guard.
- **Dependencies:** `linux/types.h`.
- **Integration role:** Canonical Ethernet protocol/format constants reused across networking subsystems.
- **Risks/study notes:** Includes both official and non-official Ethertypes; tooling should not assume all IDs are standards-registered.

### `sources/base-system/iproute2/include/uapi/linux/if_infiniband.h`
- **Purpose:** Minimal InfiniBand link-layer address length constant.
- **Key symbols/config:** `INFINIBAND_ALEN` = 20.
- **Dependencies:** None.
- **Integration role:** Shared compile-time constant for IPoIB hardware address sizing.
- **Risks/study notes:** Tiny surface, but hard-coded address length must match other structures/formatting code paths.

