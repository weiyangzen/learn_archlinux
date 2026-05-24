## CHUNK: `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/ztypes_linux.go` (bytes 262144-268684)

### Purpose
This chunk is a generated Linux ABI mapping layer: numeric constants and struct layouts used by `golang.org/x/sys/unix` to talk to kernel interfaces without cgo. It is data-only (no logic), but correctness is critical.

### Important Symbols / Configuration
- `NL80211_*` values: wireless netlink attributes/triggers, especially WoWLAN (`NL80211_WOWLAN_*`) and WPA version flags.
- `FRA_*`, `FR_ACT_*`: routing policy rule attributes/actions (netlink rule configuration).
- `AUDIT_NLGRP_*`: audit netlink multicast groups.
- `TUN_F_*`, `VIRTIO_NET_HDR_*`: TUN/TAP and virtio-net offload/header feature flags.
- `SchedAttr` + `SizeofSchedAttr (0x38)`: scheduler attribute struct ABI (policy, runtime/deadline/period, utilization hints).
- `Cachestat_t`, `CachestatRange`: cache statistics and range payload structs.
- `SK_MEMINFO_*`, `SKNLGRP_*`, `SK_DIAG_BPF_STORAGE_*`: socket diagnostics/memory and BPF storage reporting constants.
- `SockDiagReq`: minimal socket diag request header (`Family`, `Protocol`).
- `RTM_NEWNVLAN`: rtnetlink message type constant.
- `MPOL_*`: NUMA memory policy modes and flags.
- Chunk starts mid-block (`AX = 0x2`), so preceding constant context is incomplete in this view.

### Dependencies
- Linux kernel UAPI values/struct ABI (source-of-truth headers).
- Other `x/sys/unix` syscall/netlink wrappers that consume these constants/structs.
- Vendor consumers in Buildah/container stack that rely on stable syscall/netlink behavior.

### Integration Role
This file is foundational plumbing: higher-level networking, scheduling, socket diagnostics, and NUMA features in container/virtualization code depend on these exact numbers/layouts to serialize netlink messages and syscall payloads correctly.

### Risks
- Kernel/header drift: stale vendored constants can mismatch newer kernels/features.
- ABI sensitivity: wrong struct size/alignment breaks syscalls silently.
- Generated file risk: manual edits are likely overwritten/regressed during regen.
- Partial-chunk ambiguity: isolated review can miss related enum bounds/comments in adjacent bytes.

### Study Notes
- Read constants in functional groups, not line-by-line.
- Verify `SchedAttr`/`SockDiagReq` field sizes against kernel docs when debugging syscall failures.
- For netlink issues, map message payload attributes directly to `FRA_*` / `NL80211_*` IDs in packet captures.
- Treat this file as an ABI catalog; behavior lives in caller code that builds/parses messages.
