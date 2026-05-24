## CHUNK Notes: `ztypes_linux.go` (partial, bytes `262144-268684`)

### Purpose
This chunk is a generated Linux ABI surface from `golang.org/x/sys/unix`: numeric constants and C-compatible structs used to talk to kernel subsystems without cgo. It is data-definition heavy (no logic), enabling syscall/netlink/ioctl callers elsewhere to encode messages correctly.

### Important symbols/configuration
- `NL80211_*` (especially `NL80211_WOWLAN_*`, `NL80211_WMMR_*`, `NL80211_WPA_VERSION_*`): wireless cfg80211/nl80211 attributes and Wake-on-WLAN trigger fields.
- `FRA_*`, `FR_ACT_*`: routing policy rule attributes/actions (netlink rule programming).
- `AUDIT_NLGRP_*`: audit netlink multicast groups.
- `TUN_F_*`: tun/tap offload feature flags (`CSUM`, `TSO`, `USO`, etc.).
- `VIRTIO_NET_HDR_F_*`, `VIRTIO_NET_HDR_GSO_*`: virtio-net header flags and GSO modes.
- `SchedAttr` + `SizeofSchedAttr`: scheduler attribute struct/size for advanced scheduling APIs.
- `Cachestat_t`, `CachestatRange`: cache statistics data structures.
- `SK_MEMINFO_*`, `SKNLGRP_*`, `SK_DIAG_*`, `SockDiagReq`: socket diagnostics and BPF storage reporting attributes.
- `RTM_NEWNVLAN`: rtnetlink message type constant.
- `MPOL_*`: NUMA memory policy modes/flags.

### Dependencies
- Linux kernel UAPI definitions (netlink, nl80211, rtnetlink, scheduler, NUMA, tun, virtio, sock_diag).
- Go `unix` package consumers that marshal/unmarshal kernel messages with exact numeric/struct ABI.
- Generated-code pipeline in `x/sys` (not hand-maintained per constant).

### Integration role
In this repository path (`podman/test/tools/vendor/...`), this vendored file provides stable compile-time constants/types for tooling/tests that depend on Linux low-level interfaces. It is foundational for compatibility, not behavior.

### Risks
- Kernel/header drift: vendored constants may lag newer kernels or differ across distro header versions.
- ABI sensitivity: wrong struct size/field expectations can break syscalls silently.
- Misuse risk: many constants are subsystem-specific; mixing namespaces can cause hard-to-debug netlink/ioctl failures.
- Portability: Linux-only surfaces may compile-gate or runtime-fail on non-Linux environments.

### Study notes
- Treat this file as generated source of truth for numeric values, not a place for business logic edits.
- When debugging low-level failures, map failing syscall/netlink attribute IDs back to these constants first.
- For scheduler/cachestat/sock_diag usage, verify caller-side binary packing and kernel-version support before assuming semantic bugs.

