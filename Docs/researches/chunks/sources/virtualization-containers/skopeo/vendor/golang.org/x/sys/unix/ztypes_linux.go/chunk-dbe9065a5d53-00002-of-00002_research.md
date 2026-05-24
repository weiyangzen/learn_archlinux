## CHUNK Notes: [`ztypes_linux.go`](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/ztypes_linux.go) (`chunk-dbe9065a5d53-00002-of-00002`)

**Purpose**
This chunk is a Linux ABI surface in Go: numeric constants and struct layouts mirrored from kernel UAPI for networking, scheduling, socket diagnostics, and NUMA memory policy. It is data-definition heavy (no logic), enabling syscall/netlink callers to use stable symbolic names instead of raw integers.

**Important Symbols / Configuration**
- `NL80211_*` and `NL80211_WOWLAN_*`: Wi-Fi/netlink attributes and Wake-on-WLAN trigger fields.
- `FRA_*`, `FR_ACT_*`: routing rule attributes/actions (policy routing netlink API).
- `AUDIT_NLGRP_*`: audit netlink multicast groups.
- `TUN_F_*`: TUN/TAP offload feature flags.
- `VIRTIO_NET_HDR_F_*`, `VIRTIO_NET_HDR_GSO_*`: virtio-net header and GSO mode flags.
- `SchedAttr` + `SizeofSchedAttr`: binary layout for Linux scheduling attributes (`sched_setattr`-style interfaces).
- `Cachestat_t`, `CachestatRange`: cache-stat syscall data shapes.
- `SK_MEMINFO_*`, `SKNLGRP_*`, `SK_DIAG_*`, `SockDiagReq`: socket diagnostics enums and request header.
- `RTM_NEWNVLAN`: netlink route message type constant.
- `MPOL_*`: NUMA memory policy modes/flags and migration controls.

**Dependencies**
- Depends on Linux kernel UAPI numeric definitions and struct ABI.
- Consumed by higher-level Go code in `golang.org/x/sys/unix` callers using syscalls, netlink, socket diag, and virtualization interfaces.
- Implicit dependency on correct type widths/alignment (`uint32/uint64/int32`) matching kernel expectations.

**Integration Role**
This file acts as a low-level compatibility layer for vendored `x/sys/unix` in Skopeo’s dependency tree. Other packages build protocol messages, ioctl payloads, and syscall args on top of these constants/types.

**Risks**
- Kernel-version drift: newer kernels may add/change constants not represented here.
- ABI misuse risk: confusing enum-like values with bitmask flags can produce invalid netlink/syscall payloads.
- Struct layout risk: any mismatch in size/alignment (especially `SchedAttr`) breaks syscall interoperability.
- Duplicate/overlapping numeric values across domains can cause subtle bugs if wrong family/context is used.

**Study Notes**
- Treat this as generated ABI metadata rather than handwritten behavior.
- Verify semantics at usage sites: whether fields are attributes, flags, or opcodes.
- For deep understanding, map each constant family to corresponding Linux headers and the syscall/netlink path where it is serialized/deserialized.
