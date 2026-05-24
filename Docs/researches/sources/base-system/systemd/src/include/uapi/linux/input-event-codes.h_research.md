# Research: sources/base-system/systemd/src/include/uapi/linux/input-event-codes.h

Source group: `group-008671-bcf27d206386`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/include/uapi/linux/fs.h`
- **Purpose:** Core Linux filesystem/block/procfs UAPI constants, structs, and ioctl numbers.
- **Important symbols/config:** `SEEK_*`, `RENAME_*`, `FS_IOC_*`, `BLK*` ioctls, inode flags (`FS_*_FL`), per-I/O flags (`RWF_*`), dedupe/clone structs, `pm_scan_arg`, `procmap_query`.
- **Dependencies:** `linux/ioctl.h`, `linux/types.h`, `linux/fscrypt.h`, `linux/mount.h`.
- **Integration role:** Shared ABI for libc/tools (`mount`, `chattr`, `blkid`, filesystem utilities, procfs scanners).
- **Risks:** Extremely ABI-sensitive; reserved/padding fields must be zeroed; mixed legacy/new interfaces (`FS_IOC_GETFLAGS` vs `file_attr`) can cause compatibility bugs.
- **Study notes:** Track ioctl direction macros (`_IOW/_IOR/_IOWR`) and variable-sized structs (`file_dedupe_range`, `procmap_query`) carefully.

### `sources/base-system/systemd/src/include/uapi/linux/fscrypt.h`
- **Purpose:** UAPI for fscrypt policies and key lifecycle management.
- **Important symbols/config:** `fscrypt_policy_v1/v2`, `FSCRYPT_MODE_*`, key specifiers, `FS_IOC_ADD/REMOVE/GET_ENCRYPTION_*`.
- **Dependencies:** `linux/ioctl.h`, `linux/types.h`.
- **Integration role:** Used by encrypted-filesystem tooling and key management daemons.
- **Risks:** v1 policy is legacy; key descriptor vs key identifier confusion is common; variable tail data (`raw[]`) requires strict sizing.
- **Study notes:** Prefer v2 policy path and treat legacy alias macros as compatibility-only.

### `sources/base-system/systemd/src/include/uapi/linux/fsverity.h`
- **Purpose:** UAPI for fs-verity enable/measure/read-metadata operations.
- **Important symbols/config:** `fsverity_enable_arg`, `fsverity_digest`, `fsverity_descriptor`, `FS_IOC_ENABLE_VERITY`, `FS_IOC_MEASURE_VERITY`.
- **Dependencies:** `linux/ioctl.h`, `linux/types.h`.
- **Integration role:** File integrity/signing workflows.
- **Risks:** Struct fields with reserved bytes must be zero; digest buffer sizing is caller-managed.
- **Study notes:** Understand distinction between enabling verity and computing/signing digest formats.

### `sources/base-system/systemd/src/include/uapi/linux/genetlink.h`
- **Purpose:** Generic Netlink base and controller ABI.
- **Important symbols/config:** `genlmsghdr`, `GENL_*` IDs/flags, `CTRL_CMD_*`, `CTRL_ATTR_*`.
- **Dependencies:** `linux/netlink.h`, `linux/types.h`.
- **Integration role:** Discovery and control plane for many kernel subsystems using Generic Netlink families.
- **Risks:** Attribute enum evolution requires robust parsing; family/ops policy querying differs by kernel support.
- **Study notes:** Learn controller (`GENL_ID_CTRL`) flow first: resolve family ID, then send family-specific messages.

### `sources/base-system/systemd/src/include/uapi/linux/hid.h`
- **Purpose:** Basic USB HID class constants and report/request enums.
- **Important symbols/config:** HID class/subclass/protocol constants, `hid_report_type`, `hid_class_request`, descriptor types.
- **Dependencies:** Relies on USB class macro context (`USB_TYPE_CLASS`).
- **Integration role:** Foundation for HID parsing and hidraw interfaces.
- **Risks:** Report type numbering differs from HID spec numbering conventions in comments.
- **Study notes:** Pair with `hidraw.h` and USB HID spec tables when decoding traffic.

### `sources/base-system/systemd/src/include/uapi/linux/hidraw.h`
- **Purpose:** Raw HID userspace API (`/dev/hidraw*`) and ioctls.
- **Important symbols/config:** `hidraw_report_descriptor`, `hidraw_devinfo`, `HIDIOC*` ioctls, `HIDRAW_BUFFER_SIZE`.
- **Dependencies:** `linux/hid.h`, `linux/types.h`.
- **Integration role:** Direct device report exchange without input stack translation.
- **Risks:** Variable-length ioctls (`_IOC(..., len)`) require caller buffer discipline; feature/input/output report first byte is report ID.
- **Study notes:** Always query descriptor size first (`HIDIOCGRDESCSIZE`) then fetch descriptor.

### `sources/base-system/systemd/src/include/uapi/linux/if.h`
- **Purpose:** Core netdevice userspace ABI (flags, `ifreq`, `ifconf`, interface settings).
- **Important symbols/config:** `IFNAMSIZ`, `enum net_device_flags`, `struct ifreq`, `struct ifconf`, `IFF_VOLATILE`.
- **Dependencies:** `linux/socket.h`, `sys/socket.h`, `linux/hdlc/ioctl.h`, libc-compat macros.
- **Integration role:** Socket ioctl control path (`SIOCGIFFLAGS`, etc.) and legacy tooling.
- **Risks:** Union-heavy structures are arch/ABI sensitive; `__UAPI_DEF_*` guards affect duplicate type definitions with libc.
- **Study notes:** Distinguish mutable sysfs flags from volatile runtime flags.

### `sources/base-system/systemd/src/include/uapi/linux/if_addr.h`
- **Purpose:** RTNL address message format and attributes.
- **Important symbols/config:** `ifaddrmsg`, `IFA_*` attrs, `IFA_F_*` flags, `ifa_cacheinfo`, `IFAPROT_*`.
- **Dependencies:** `linux/netlink.h`, `linux/types.h`.
- **Integration role:** `RTM_NEWADDR/DELADDR/GETADDR` netlink operations.
- **Risks:** `ifa_flags` in header can be overridden by 32-bit `IFA_FLAGS` attribute.
- **Study notes:** For P2P links, `IFA_ADDRESS` is peer/prefix; local endpoint is `IFA_LOCAL`.

### `sources/base-system/systemd/src/include/uapi/linux/if_addrlabel.h`
- **Purpose:** Netlink ABI for IPv6 address labeling policy.
- **Important symbols/config:** `ifaddrlblmsg`, `IFAL_ADDRESS`, `IFAL_LABEL`.
- **Dependencies:** `linux/types.h`.
- **Integration role:** Source address selection policy configuration.
- **Risks:** Small ABI; correctness depends on netlink family usage elsewhere.
- **Study notes:** Read together with kernel addrlabel policy behavior (RFC 6724 context).

### `sources/base-system/systemd/src/include/uapi/linux/if_arp.h`
- **Purpose:** ARP hardware type/opcode constants and ARP ioctl structures.
- **Important symbols/config:** `ARPHRD_*`, `ARPOP_*`, `struct arpreq`, `ATF_*`, `struct arphdr`.
- **Dependencies:** `linux/netdevice.h` (for interface name sizing/types).
- **Integration role:** Neighbor/ARP configuration and packet parsing.
- **Risks:** Large historical constant set includes many legacy/non-Ethernet media.
- **Study notes:** Keep `ARPHRD_*` (link type) separate from Ethertype (`ETH_P_*` in `if_ether.h`).

### `sources/base-system/systemd/src/include/uapi/linux/if_bonding.h`
- **Purpose:** Bonding driver userspace ABI (legacy ioctl + config enums/stats).
- **Important symbols/config:** `BOND_MODE_*`, `BOND_XMIT_POLICY_*`, `ifbond`, `ifslave`, `ad_info`.
- **Dependencies:** `linux/if.h`, `linux/if_ether.h`, `linux/types.h`.
- **Integration role:** ifenslave/bond management and reporting.
- **Risks:** Contains old ioctl ABI and compatibility paths; modern control is mostly netlink (`if_link.h` bond attrs).
- **Study notes:** Treat as compatibility header plus constants mirrored by rtnetlink equivalents.

### `sources/base-system/systemd/src/include/uapi/linux/if_bridge.h`
- **Purpose:** Bridge UAPI (legacy `brctl` + extensive rtnetlink nested attributes).
- **Important symbols/config:** `BRCTL_*`, `__bridge_info`, `bridge_vlan_info`, large `IFLA_BRIDGE_*`, MDB/VLAN DB/MRP/CFM/MST enums.
- **Dependencies:** `linux/if_ether.h`, `linux/in6.h`, `linux/types.h`.
- **Integration role:** Bridge, VLAN filtering, MDB multicast snooping, STP/MSTP-related control.
- **Risks:** Very large evolving netlink schema; nested attributes and enum drift are common parser failure points.
- **Study notes:** Separate old ioctl-era structs from modern netlink path; focus on MDB and VLANDB trees.

### `sources/base-system/systemd/src/include/uapi/linux/if_ether.h`
- **Purpose:** Ethernet frame constants, Ethertypes, and Ethernet header struct.
- **Important symbols/config:** `ETH_*` sizes/MTU limits, `ETH_P_*` protocol IDs, `struct ethhdr`.
- **Dependencies:** `linux/types.h`.
- **Integration role:** Packet socket parsers, drivers, filters, and protocol demux.
- **Risks:** Mixes official and unofficial Ethertype assignments; some are deprecated/internal.
- **Study notes:** Distinguish DIX Ethertype values from 802.3 length-field behavior (`ETH_P_802_3_MIN`).

### `sources/base-system/systemd/src/include/uapi/linux/if_infiniband.h`
- **Purpose:** Minimal IPoIB address-length constant.
- **Important symbols/config:** `INFINIBAND_ALEN`.
- **Dependencies:** None beyond header guard.
- **Integration role:** Shared constant for AF_PACKET/lladdr formatting.
- **Risks:** Minimal surface; low risk.
- **Study notes:** Usually consumed with broader RDMA/IB headers elsewhere.

### `sources/base-system/systemd/src/include/uapi/linux/if_link.h`
- **Purpose:** Central rtnetlink link-layer UAPI for link creation/config/stats.
- **Important symbols/config:** `rtnl_link_stats64`, `IFLA_*` top-level attrs, per-kind sections (bridge, vlan, vxlan, geneve, bond, xdp, vf, tun, etc.).
- **Dependencies:** `linux/netlink.h`, `linux/types.h` and many sibling UAPI headers conceptually.
- **Integration role:** Primary API used by `iproute2` and network orchestrators.
- **Risks:** Massive evolving namespace; nested attr contract and per-kind semantics are complex; strict NLA typing/parsing required.
- **Study notes:** Build a map from `IFLA_INFO_KIND` to its `IFLA_INFO_DATA` schema; version-tolerant parsing is essential.

### `sources/base-system/systemd/src/include/uapi/linux/if_macsec.h`
- **Purpose:** Generic netlink schema for MACsec configuration and statistics.
- **Important symbols/config:** `MACSEC_GENL_NAME`, cipher IDs, `MACSEC_ATTR_*`, `MACSEC_CMD_*`, SA/RXSC/SecY attrs/stats enums.
- **Dependencies:** `linux/types.h`.
- **Integration role:** Userspace MACsec managers configure keys/SAs/offload and retrieve counters.
- **Risks:** Nested attribute validation and XPN-specific fields (`SSCI`, `SALT`, 64-bit PN) must match cipher mode.
- **Study notes:** Track command-to-attribute expectations (add/update/delete TXSA/RXSA/RXSC).

### `sources/base-system/systemd/src/include/uapi/linux/if_packet.h`
- **Purpose:** AF_PACKET socket ABI including mmap rings (TPACKET v1/v2/v3) and fanout.
- **Important symbols/config:** `sockaddr_ll`, `PACKET_*` sockopts, `tpacket_*` structs/status bits, `packet_mreq`, `fanout_args`.
- **Dependencies:** `asm/byteorder.h`, `linux/types.h`.
- **Integration role:** High-performance packet capture/transmit (tcpdump/libpcap/suricata-style paths).
- **Risks:** Alignment/version mismatches in ring layout cause corruption; status-bit lifecycle must be exact.
- **Study notes:** Understand per-version header formats and block vs frame ownership transitions.

### `sources/base-system/systemd/src/include/uapi/linux/if_tun.h`
- **Purpose:** TUN/TAP character device ioctl and feature ABI.
- **Important symbols/config:** `TUNSETIFF`/`TUNSETOFFLOAD` ioctls, `IFF_TUN/IFF_TAP` flags, `tun_pi`, GSO feature bits `TUN_F_*`.
- **Dependencies:** `linux/if_ether.h`, `linux/filter.h`, `linux/types.h`.
- **Integration role:** VPNs, virtual networking, containers, user-space network stacks.
- **Risks:** Flag overlap/legacy quirks (`IFF_NO_PI`, deprecated type flags); multiqueue lifecycle errors are common.
- **Study notes:** Distinguish device creation flags from runtime offload features and queue attach/detach control.

### `sources/base-system/systemd/src/include/uapi/linux/if_tunnel.h`
- **Purpose:** IPv4 tunnel/GRE ioctl and rtnetlink attribute definitions.
- **Important symbols/config:** `ip_tunnel_parm`, `IFLA_IPTUN_*`, `IFLA_GRE_*`, GRE flag macros, `TUNNEL_*` and new `IP_TUNNEL_*_BIT`.
- **Dependencies:** `linux/if.h`, `linux/ip.h`, `linux/in6.h`, `asm/byteorder.h`.
- **Integration role:** ipip/gre/sit/vti tunnel configuration and compatibility ioctls.
- **Risks:** Old `__be16` tunnel flags are exhausted; mixed old/new flag APIs can break on LE systems.
- **Study notes:** Prefer bit-index flag model for new code paths.

### `sources/base-system/systemd/src/include/uapi/linux/if_vlan.h`
- **Purpose:** Legacy VLAN ioctl command/argument interface.
- **Important symbols/config:** `vlan_ioctl_cmds`, `vlan_flags`, `vlan_name_types`, `struct vlan_ioctl_args`.
- **Dependencies:** None heavy in-header.
- **Integration role:** Backward-compatible VLAN configuration (superseded by rtnetlink).
- **Risks:** Legacy ioctl interface has tight fixed-size fields and naming quirks.
- **Study notes:** Modern implementations should favor rtnetlink VLAN attrs in `if_link.h`.

### `sources/base-system/systemd/src/include/uapi/linux/in.h`
- **Purpose:** IPv4 socket/protocol UAPI: protocol numbers, socket options, address structs.
- **Important symbols/config:** `IPPROTO_*`, `struct in_addr`, `sockaddr_in`, `IP_*` sockopts, multicast request structs (`ip_mreq*`, `group_*`).
- **Dependencies:** `linux/socket.h`, `linux/libc-compat.h`, byteorder headers.
- **Integration role:** Base ABI for IPv4 sockets and multicast group management.
- **Risks:** `__UAPI_DEF_*` interplay with libc headers; many socket options have subtle semantics.
- **Study notes:** Map PMTU/multicast options carefully (`IP_PMTUDISC_*`, group-source APIs).

### `sources/base-system/systemd/src/include/uapi/linux/in6.h`
- **Purpose:** IPv6 address/socket structs and IPv6 socket options/constants.
- **Important symbols/config:** `in6_addr`, `sockaddr_in6`, `ipv6_mreq`, `in6_flowlabel_req`, `IPV6_*` sockopts and PMTU modes.
- **Dependencies:** `linux/types.h`, `linux/libc-compat.h`.
- **Integration role:** Core IPv6 userspace socket ABI.
- **Risks:** Option set includes legacy RFC2292 names and newer RFC3542 names; compatibility confusion is common.
- **Study notes:** Track dual-stack behavior controls (`IPV6_V6ONLY`, `IPV6_UNICAST_IF`, PMTU options).

### `sources/base-system/systemd/src/include/uapi/linux/input-event-codes.h`
- **Purpose:** Canonical numeric constants for Linux input event types/codes.
- **Important symbols/config:** `EV_*`, `SYN_*`, `KEY_*`, `BTN_*`, `REL_*`, `ABS_*`, `SW_*`, `MSC_*`, `LED_*`, `FF_*` ranges.
- **Dependencies:** None (defines-only by design; also used in devicetree).
- **Integration role:** Shared codepoint map for kernel drivers, userspace input stacks, and DTS.
- **Risks:** Numeric ABI is frozen; accidental reuse/conflict is high-impact.
- **Study notes:** This header must stay “comments + defines only”; no structs/enums.

### `sources/base-system/systemd/src/include/uapi/linux/input.h`
- **Purpose:** Linux input subsystem UAPI structs and ioctls (`/dev/input/event*`).
- **Important symbols/config:** `struct input_event`, `EVIOC*` ioctls, `input_id`, `input_absinfo`, keymap/mask structs, force-feedback effect structs.
- **Dependencies:** `input-event-codes.h`, libc time/ioctl/types headers, `linux/types.h`.
- **Integration role:** Runtime event streaming and device capability/configuration.
- **Risks:** Timestamp layout changes with 32/64-bit time ABI; ioctl buffer sizes and variable payloads must match exactly.
- **Study notes:** Handle `EVIOCGMTSLOTS` and force-feedback upload/update semantics carefully.

### `sources/base-system/systemd/src/include/uapi/linux/ioprio.h`
- **Purpose:** I/O priority encoding/decoding, classes, levels, and hints.
- **Important symbols/config:** `IOPRIO_CLASS_*`, `IOPRIO_PRIO_*` macros, `IOPRIO_WHO_*`, hint bits, `ioprio_value()` inline helper.
- **Dependencies:** `linux/types.h`, `linux/stddef.h`.
- **Integration role:** ABI consumed by `ioprio_set/get` syscall users and schedulers.
- **Risks:** Bitfield packing mistakes can yield invalid class value; hint support is scheduler/device dependent.
- **Study notes:** Distinguish ordering controls (class/level) from optional hints.

### `sources/base-system/systemd/src/include/uapi/linux/ip.h`
- **Purpose:** IPv4 packet header and option definitions, plus related protocol header structs.
- **Important symbols/config:** `struct iphdr`, `IPOPT_*`, TOS/precedence macros, auth/esp/comp/beet/iptfs headers, `IPV4_DEVCONF_*` indexes.
- **Dependencies:** `linux/types.h`, `asm/byteorder.h`, `linux/stddef.h`.
- **Integration role:** Low-level packet crafting/parsing and per-device IPv4 sysctl index mapping.
- **Risks:** Bitfield endianness and packed protocol layout are architecture-sensitive.
- **Study notes:** Keep `iphdr` parsing aligned with network byte order and fragmentation semantics.

### `sources/base-system/systemd/src/include/uapi/linux/ip6_tunnel.h`
- **Purpose:** IPv6 tunnel parameter structs and tunnel flag constants.
- **Important symbols/config:** `IP6_TNL_F_*`, `ip6_tnl_parm`, `ip6_tnl_parm2`, encapsulation limit defaults.
- **Dependencies:** `linux/if.h`, `linux/in6.h`, `linux/types.h`.
- **Integration role:** UAPI for IPv6 tunnel device configuration (including keyed variants in `parm2`).
- **Risks:** Multiple flag fields and protocol-specific behavior can be misconfigured; `parm` vs `parm2` compatibility matters.
- **Study notes:** Verify which structure variant a caller/kernel path expects before marshalling.

