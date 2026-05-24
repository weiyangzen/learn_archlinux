# Research: sources/base-system/systemd/src/include/uapi/linux/netfilter_ipv4.h

Source group: `group-008672-37e8be2706d4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/include/uapi/linux/ipv6.h`
- **Purpose:** Core IPv6 UAPI definitions: packet/header structs, routing header variants, and device config index enum.
- **Important symbols/config:** `IPV6_MIN_MTU`, `struct ipv6hdr`, `struct ipv6_rt_hdr`, `struct ipv6_opt_hdr`, `in6_pktinfo`/`ip6_mtuinfo` (guarded by `__UAPI_DEF_*`), `DEVCONF_*` enum.
- **Dependencies:** `linux/libc-compat.h`, `linux/in6.h`, `linux/stddef.h`, `asm/byteorder.h`.
- **Integration role:** Shared ABI for sockets, ancillary data, netlink/sysctl-facing IPv6 config indexing.
- **Risks:** Bitfield endianness in `ipv6hdr`; deprecated source-route constants; strict ABI layout (`packed`, flexible members) must not change.
- **Study notes:** Track how `DEVCONF_*` indexes map to proc/sysctl knobs in kernel networking docs.

### `sources/base-system/systemd/src/include/uapi/linux/ipv6_route.h`
- **Purpose:** IPv6 route flag and route message ABI.
- **Important symbols/config:** `RTF_*` flags, `RTF_PREF()`, `struct in6_rtmsg`, `RTMSG_*`, route priorities.
- **Dependencies:** `linux/in6.h`, `linux/types.h`.
- **Integration role:** Legacy ioctl-style IPv6 route operations and route metadata.
- **Risks:** Some flags are deprecated/read-only; consumers must not set unsupported bits.

### `sources/base-system/systemd/src/include/uapi/linux/kexec.h`
- **Purpose:** Userspace ABI for `kexec_load`/`kexec_file_load`.
- **Important symbols/config:** `KEXEC_ON_CRASH`, `KEXEC_FILE_*`, `KEXEC_ARCH_*`, `KEXEC_SEGMENT_MAX`, `struct kexec_segment`.
- **Dependencies:** `linux/types.h`.
- **Integration role:** Boot handoff/crash kernel tooling interface.
- **Risks:** Architecture mask correctness is critical; segment count capped at 16; unsafe if caller assumes fs sync/unmount behavior.

### `sources/base-system/systemd/src/include/uapi/linux/keyctl.h`
- **Purpose:** Command IDs and structs for key management (`keyctl(2)`).
- **Important symbols/config:** `KEY_SPEC_*`, `KEYCTL_*` command IDs, DH/public-key structs, capability bits (`KEYCTL_CAPS*`).
- **Dependencies:** `linux/types.h`.
- **Integration role:** Keyring lifecycle, crypto operations, notifications, and capability discovery.
- **Risks:** Command-number ABI is fixed; struct spare fields imply forward-compat patterns callers must respect.

### `sources/base-system/systemd/src/include/uapi/linux/l2tp.h`
- **Purpose:** L2TP socket address ABI + Generic Netlink control plane schema.
- **Important symbols/config:** `sockaddr_l2tpip{,6}`, `L2TP_CMD_*`, `L2TP_ATTR_*`, pw/encap enums, stats attributes, `L2TP_GENL_NAME`.
- **Dependencies:** socket/inet headers and netlink attribute conventions.
- **Integration role:** Userspace tunnel/session create/delete/query via netlink.
- **Risks:** Many attrs marked unused/deprecated; message validation must follow declared TLV types/lengths.

### `sources/base-system/systemd/src/include/uapi/linux/libc-compat.h`
- **Purpose:** Coordination layer to avoid UAPI/libc redefinition conflicts.
- **Important symbols/config:** `__UAPI_DEF_*` macros for `if.h`, `in.h`, `in6.h`, `xattr.h`.
- **Dependencies:** libc preprocessor markers (`__GLIBC__`, header guards).
- **Integration role:** Gatekeeping of struct/define emission in many UAPI headers.
- **Risks:** Inclusion order sensitive by design; wrong macro values can silently break ABI visibility.

### `sources/base-system/systemd/src/include/uapi/linux/limits.h`
- **Purpose:** Kernel-exported POSIX-like limits constants.
- **Important symbols/config:** `NR_OPEN`, `PATH_MAX`, `NAME_MAX`, `ARG_MAX`, xattr limits, `RTSIG_MAX`.
- **Integration role:** Compile-time limits for userspace/kernel API compatibility.
- **Risks:** Some are historical defaults, not runtime truth in all contexts.

### `sources/base-system/systemd/src/include/uapi/linux/liveupdate.h`
- **Purpose:** `/dev/liveupdate` ioctl ABI for live kernel update session/FD preservation.
- **Important symbols/config:** ioctl type `0xBA`, `LIVEUPDATE_SESSION_NAME_LENGTH`, create/retrieve session structs, preserve/retrieve FD by opaque token, finish ioctl.
- **Dependencies:** `linux/ioctl.h`, `linux/types.h`.
- **Integration role:** Stateful userspace orchestrator contract across kernel update boundary.
- **Risks:** Strict size-and-zero-extension contract (`E2BIG` semantics); sequencing errors (preserve/retrieve/finish order) can leak preserved resources.

### `sources/base-system/systemd/src/include/uapi/linux/loop.h`
- **Purpose:** Loop block-device UAPI structs/flags/ioctls.
- **Important symbols/config:** `loop_info`, `loop_info64`, `loop_config`, `LO_FLAGS_*`, `LOOP_*` and `LOOP_CTL_*` ioctls.
- **Dependencies:** posix type defs + `linux/types.h`.
- **Integration role:** Backing-file association and runtime loop device configuration.
- **Risks:** Legacy fields marked obsolete but ABI-fixed; only certain flags are settable/clearable per ioctl path.

### `sources/base-system/systemd/src/include/uapi/linux/magic.h`
- **Purpose:** Filesystem/special superblock magic numbers.
- **Important symbols/config:** `*_SUPER_MAGIC`, namespace/special fs magic constants.
- **Integration role:** `statfs`/mount inspection, fs identification in tools.
- **Risks:** Pure constants but easy to misuse if confused with on-disk format versions.

### `sources/base-system/systemd/src/include/uapi/linux/mempolicy.h`
- **Purpose:** NUMA memory policy mode/flag ABI (`set_mempolicy`, `mbind`, `get_mempolicy`).
- **Important symbols/config:** `MPOL_*` modes, `MPOL_F_*`, `MPOL_MF_*`, `RECLAIM_*`.
- **Dependencies:** `linux/errno.h`.
- **Integration role:** Policy control for NUMA placement/migration and zone reclaim.
- **Risks:** Some flags internal/unsupported (`MPOL_MF_LAZY` comment); callers must separate API flags vs internal flags semantics.

### `sources/base-system/systemd/src/include/uapi/linux/mount.h`
- **Purpose:** Mount API constants/structs across old and new interfaces.
- **Important symbols/config:** `MS_*`, `OPEN_TREE_*`, `MOVE_MOUNT_*`, `fsconfig_command`, `mount_attr`, `statmount`, `mnt_id_req`, `STATMOUNT_*`.
- **Dependencies:** `linux/types.h` (+ `O_CLOEXEC` expectation from fcntl context).
- **Integration role:** Modern mount API (`open_tree`, `move_mount`, `fsopen`, `mount_setattr`, `statmount`, `listmount`) plus legacy flags.
- **Risks:** Mixed legacy/new semantics in one header; many bitmasks/versioned struct sizes require strict caller negotiation.

### `sources/base-system/systemd/src/include/uapi/linux/mrp_bridge.h`
- **Purpose:** Media Redundancy Protocol bridge constants/enums.
- **Important symbols/config:** ring/interconnect roles/states, TLV/sub-TLV enum IDs, protocol constants.
- **Dependencies:** `linux/types.h`, `linux/if_ether.h`.
- **Integration role:** Netlink/bridge configuration and MRP frame interpretation.
- **Risks:** Enum value mismatches break wire/control-plane compatibility.

### `sources/base-system/systemd/src/include/uapi/linux/neighbour.h`
- **Purpose:** Neighbor table/entry netlink ABI.
- **Important symbols/config:** `struct ndmsg`, `NDA_*`, `NTF_*`, `NUD_*`, `ndt_*` structs, `NDTA_*`/`NDTPA_*`, FDB ext attrs (`NFEA_*`).
- **Dependencies:** `linux/netlink.h`.
- **Integration role:** ARP/ND/FDB add/dump/manage and table parameter tuning.
- **Risks:** State/flag semantics are nuanced (especially bridge/FDB extensions); wrong mask handling can corrupt control-plane logic.

### `sources/base-system/systemd/src/include/uapi/linux/net_namespace.h`
- **Purpose:** Net namespace ID message attribute definitions (`RTM_NEWNSID/GETNSID`).
- **Important symbols/config:** `NETNSA_*`, `NETNSA_NSID_NOT_ASSIGNED`.
- **Integration role:** Namespace mapping/discovery through rtnetlink.
- **Risks:** Minimal header; correctness depends on rtnetlink message context.

### `sources/base-system/systemd/src/include/uapi/linux/netdevice.h`
- **Purpose:** Small UAPI subset for generic netdevice metadata.
- **Important symbols/config:** `MAX_ADDR_LEN`, name assignment types (`NET_NAME_*`), media enums (`IF_PORT_*`), addr assignment types (`NET_ADDR_*`).
- **Dependencies:** `if.h`, `if_ether.h`, `if_packet.h`, `if_link.h`.
- **Integration role:** Shared constants used by netlink/ioctl consumers.
- **Risks:** Mostly stable constants; semantic drift occurs if tools assume obsolete media/address models.

### `sources/base-system/systemd/src/include/uapi/linux/netfilter.h`
- **Purpose:** Core netfilter verdict/hook/protocol UAPI.
- **Important symbols/config:** `NF_*` verdicts, verdict encoding macros, `nf_inet_hooks`, `NFPROTO_*`, `union nf_inet_addr`.
- **Dependencies:** `linux/in.h`, `linux/in6.h`.
- **Integration role:** Packet filtering hook contract across kernel/userspace components.
- **Risks:** Bit-packed verdict encoding (`QMASK/QBITS`) is error-prone.

### `sources/base-system/systemd/src/include/uapi/linux/netfilter_ipv4.h`
- **Purpose:** IPv4-specific netfilter hooks/priorities and socket option constants.
- **Important symbols/config:** `NF_IP_*` hooks, `nf_ip_hook_priorities`, `SO_ORIGINAL_DST`.
- **Dependencies:** `linux/netfilter.h`, `linux/typelimits.h`.
- **Integration role:** iptables/nft compatibility and hook ordering semantics.
- **Risks:** Priority ordering is behavior-critical; misuse changes packet path outcomes.

### `sources/base-system/systemd/src/include/uapi/linux/netlink.h`
- **Purpose:** Base netlink socket/message/attribute ABI.
- **Important symbols/config:** `NETLINK_*` families, `sockaddr_nl`, `nlmsghdr`, `NLM_F_*`, `NLMSG_*` macros, `nlmsgerr` attrs, `nlattr` and `NLA_*`, policy type enums.
- **Dependencies:** `linux/socket.h`, `linux/types.h`, `linux/const.h`.
- **Integration role:** Foundational transport for rtnetlink/genl/etc.
- **Risks:** Alignment/length macros must be used correctly; malformed parsing is a common bug/security source.

### `sources/base-system/systemd/src/include/uapi/linux/nexthop.h`
- **Purpose:** Netlink nexthop object/group ABI.
- **Important symbols/config:** `struct nhmsg`, `struct nexthop_grp`, `NHA_*` attrs, resilient-group attrs, group stats attrs.
- **Dependencies:** `linux/types.h` (and bit macros via broader include context).
- **Integration role:** Route indirection and advanced ECMP/resilient nexthop management.
- **Risks:** Group types and nested attrs are strict; weight encoding (`weight` + `weight_high`) can be misread.

### `sources/base-system/systemd/src/include/uapi/linux/nsfs.h`
- **Purpose:** Namespace filesystem ioctls, IDs, and related structs.
- **Important symbols/config:** `NS_GET_*` ioctls, `mnt_ns_info`, init namespace inode/ID enums, `nsfs_file_handle`, `ns_id_req`.
- **Dependencies:** `linux/ioctl.h`, `linux/types.h`.
- **Integration role:** Namespace introspection, translation, traversal (`NS_MNT_GET_NEXT/PREV`), and ID-based APIs.
- **Risks:** Versioned struct sizes (`*_SIZE_VER*`) must match caller expectations.

### `sources/base-system/systemd/src/include/uapi/linux/openat2.h`
- **Purpose:** `openat2(2)` argument struct and path-resolution policy flags.
- **Important symbols/config:** `struct open_how`, `RESOLVE_*` constraints (`BENEATH`, `IN_ROOT`, `NO_SYMLINKS`, `CACHED`).
- **Dependencies:** `linux/types.h`.
- **Integration role:** Hardened path resolution interface for sandbox/security-sensitive opens.
- **Risks:** Invalid flags return `EINVAL` (stricter than `openat`); comments mention typo-like `OEXT_NO_MAGICLINKS` implication text.

### `sources/base-system/systemd/src/include/uapi/linux/pkt_sched.h`
- **Purpose:** Traffic control qdisc/class/filter UAPI schema (very broad).
- **Important symbols/config:** common stats/handles (`tc_stats`, `TC_H_*`), many qdisc option structs/enums (`TBF`, `RED`, `HTB`, `FQ`, `CAKE`, `TAPRIO`, `DUALPI2`, etc.).
- **Dependencies:** `linux/types.h`, `linux/const.h`.
- **Integration role:** `tc` netlink configuration and stats ABI for scheduler modules.
- **Risks:** Large heterogeneous ABI with mixed units (bytes, packets, usec, nsec); easy to misconfigure due to per-qdisc semantic differences.

### `sources/base-system/systemd/src/include/uapi/linux/prctl.h`
- **Purpose:** Central command/flag namespace for `prctl(2)`.
- **Important symbols/config:** `PR_SET/GET_*` IDs, `struct prctl_mm_map`, architecture-specific controls (SVE/SME, PAC, RISC-V, PPC), security controls (`NO_NEW_PRIVS`, speculation, MDWE, CFI, shadow stack).
- **Dependencies:** `linux/types.h`.
- **Integration role:** Per-process/thread behavior control surface across security, memory, arch features.
- **Risks:** Command IDs are stable but availability is kernel/arch-dependent; userspace must probe and handle `EINVAL/EOPNOTSUPP`.

### `sources/base-system/systemd/src/include/uapi/linux/rtnetlink.h`
- **Purpose:** Routing netlink message types, core structs, attrs, and multicast groups.
- **Important symbols/config:** `RTM_*` message enum, `rtmsg/ifinfomsg/tcmsg`, `rtattr` and `RTA_*`, route types/protocols/scopes, `rtnexthop`, `RTNLGRP_*`.
- **Dependencies:** `netlink.h`, `if_link.h`, `if_addr.h`, `neighbour.h`.
- **Integration role:** Primary control plane for links, addresses, routes, neighbors, qdisc, nexthop, namespaces, stats.
- **Risks:** Dense ABI with nested attributes; incorrect parsing/serialization causes silent kernel rejection or wrong network state.

### `sources/base-system/systemd/src/include/uapi/linux/socket.h`
- **Purpose:** Kernel socket ABI primitives for address storage and socket buffer lock flags.
- **Important symbols/config:** `__kernel_sa_family_t`, `__kernel_sockaddr_storage`, `SOCK_*_LOCK`, `SOCK_TXREHASH_*`.
- **Integration role:** Base type definitions reused by many socket-related UAPI headers.
- **Risks:** Alignment/size assumptions (`_K_SS_MAXSIZE`) must remain consistent.

### `sources/base-system/systemd/src/include/uapi/linux/sockios.h`
- **Purpose:** Socket/network ioctl number definitions.
- **Important symbols/config:** `SIOC*` constants for interface config, routing, ARP/RARP, bridge/bond/vlan, timestamp ioctls.
- **Dependencies:** `asm/sockios.h`, `asm/bitsperlong.h`.
- **Integration role:** Legacy ioctl control path complementary to netlink.
- **Risks:** Many ioctls are old/deprecated/device-private; ABI still fixed and widely depended on.

### `sources/base-system/systemd/src/include/uapi/linux/stat.h`
- **Purpose:** File mode macros (guarded) plus `statx` UAPI.
- **Important symbols/config:** `S_IF*` and `S_IS*` guards, `struct statx_timestamp`, `struct statx`, `STATX_*` masks, `STATX_ATTR_*`.
- **Dependencies:** `linux/types.h`.
- **Integration role:** Rich metadata query contract for modern filesystem features.
- **Risks:** Mask-driven partial validity model requires callers to inspect `stx_mask`; many fields are optional/fabricated.

### `sources/base-system/systemd/src/include/uapi/linux/stddef.h`
- **Purpose:** Kernel-side helper macros exposed in UAPI for struct layout patterns.
- **Important symbols/config:** `__struct_group`, `__DECLARE_FLEX_ARRAY`, `__counted_by*` no-op placeholders, `__kernel_nonstring`.
- **Integration role:** Cross-language/layout-safe macro utilities in UAPI structs.
- **Risks:** C vs C++ behavior differs intentionally; misuse can change layout/ABI.

### `sources/base-system/systemd/src/include/uapi/linux/typelimits.h`
- **Purpose:** Minimal integer limit macros for UAPI consumers.
- **Important symbols/config:** `__KERNEL_INT_MAX`, `__KERNEL_INT_MIN`.
- **Integration role:** Shared numeric bounds in headers like netfilter priority enums.
- **Risks:** Tiny header; mostly compile-time constant dependency.

### `sources/base-system/systemd/src/include/uapi/linux/update.sh`
- **Purpose:** Refresh script to sync Linux UAPI headers into this tree.
- **Important symbols/config:** copies from `linux/usr/include/linux`, special-case `bpf_insn.h`, post-copy `sed` patching for `auto_dev-ioctl.h`, `dm-ioctl.h`, `ethtool.h`.
- **Dependencies:** Bash, `cp`, `sed`, prepared kernel headers (`make headers`).
- **Integration role:** Vendor-import workflow maintenance.
- **Risks:** Hard-coded patch assumptions may drift with upstream header changes.

### `sources/base-system/systemd/src/include/uapi/linux/veth.h`
- **Purpose:** Minimal veth netlink attribute enum.
- **Important symbols/config:** `VETH_INFO_PEER`, `VETH_INFO_MAX`.
- **Integration role:** veth-specific link info nesting in rtnetlink.
- **Risks:** Very small ABI surface; correctness depends on rtnetlink encoding context.

### `sources/base-system/systemd/src/include/uapi/linux/vm_sockets.h`
- **Purpose:** AF_VSOCK userspace ABI: options, address format, and constants.
- **Important symbols/config:** `SO_VM_SOCKETS_*`, CID constants (`ANY`, `HOST`, `HYPERVISOR`, `LOCAL`), `VMADDR_FLAG_TO_HOST`, `struct sockaddr_vm`, `SOL_VSOCK`, `VSOCK_RECVERR`.
- **Dependencies:** `sys/socket.h`, `linux/socket.h`, `linux/types.h`.
- **Integration role:** Host/guest vsock communication setup and tuning.
- **Risks:** 32/64-bit compat for timeout option selector; address struct size/alignment must match `sockaddr`.

### `sources/base-system/systemd/src/include/uapi/linux/wireguard.h`
- **Purpose:** Auto-generated Generic Netlink UAPI schema for WireGuard.
- **Important symbols/config:** `WG_GENL_NAME`, key length, `WGDEVICE_*`, `WGPEER_*`, `WGALLOWEDIP_*` attrs/flags, `WG_CMD_*`.
- **Integration role:** Userspace configuration/state dump of WireGuard devices/peers.
- **Risks:** Generated ABI should not be hand-edited; attribute ordering/numbers are protocol contract.

### `sources/base-system/systemd/src/include/uapi/linux/xattr.h`
- **Purpose:** Extended attribute constants and optional core defs gated by libc compatibility.
- **Important symbols/config:** `XATTR_CREATE/REPLACE`, `struct xattr_args` (if `__UAPI_DEF_XATTR`), namespace prefixes (`security.`, `trusted.`, `user.`), common security attribute names.
- **Dependencies:** `linux/libc-compat.h`, `linux/types.h`.
- **Integration role:** Shared names/flags for xattr syscalls and LSM-integrated metadata.
- **Risks:** Inclusion guards with libc coordination affect whether core structs/flags are emitted; namespace strings are ABI-visible.

