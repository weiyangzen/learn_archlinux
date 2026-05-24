## `ztypes_linux.go` (CHUNK `chunk-a972edc87099-00002-of-00002`)

### Purpose
This chunk is a generated Linux ABI binding segment from `golang.org/x/sys/unix`, exposing kernel constants and struct layouts to Go code without cgo. It mainly covers networking/wireless netlink attrs, tunnel/virtio flags, scheduler attrs, NUMA memory policy flags, and socket diagnostics metadata.

### Important symbols / configuration
- Wireless/nl80211 constants:
  - `NL80211_WOWLAN_*` (Wake-on-WLAN triggers/payload fields)
  - `NL80211_WMMR_*` (WMM AC params)
  - `NL80211_WPA_VERSION_{1,2,3}`
- Routing rule attrs/actions:
  - `FRA_*` and `FR_ACT_*` (policy routing netlink attributes and actions)
- Tunnel/virtio networking flags:
  - `TUN_F_*` (checksum/segmentation offload capabilities)
  - `VIRTIO_NET_HDR_F_*`, `VIRTIO_NET_HDR_GSO_*` (virtio header semantics/GSO types)
- Scheduling / memory structs:
  - `type SchedAttr` + `SizeofSchedAttr = 0x38` (ABI-critical layout for scheduler syscalls)
  - `type Cachestat_t`, `type CachestatRange` (cache stats syscall data carriers)
- Socket diagnostics:
  - `SK_MEMINFO_*`, `SKNLGRP_*`, `SK_DIAG_BPF_STORAGE_*`, `type SockDiagReq`
- NUMA memory policy:
  - `MPOL_*` mode and flag constants (`MPOL_BIND`, `MPOL_PREFERRED_MANY`, `MPOL_F_*`, etc.)
- Misc:
  - `AUDIT_NLGRP_*`
  - `RTM_NEWNVLAN`

### Dependencies
- Depends on Linux UAPI/kernel definitions as captured by `x/sys/unix` code generation.
- Consumed by higher-level Go code in Moby/vendor call paths that issue syscalls, netlink messages, and ioctl-like operations.
- ABI coupling is numeric/layout-level; consumers rely on exact values and field sizes.

### Integration role
Acts as the low-level compatibility layer between Go runtime code and Linux kernel interfaces. It enables container/runtime networking, diagnostics, scheduling, and NUMA-policy operations through stable numeric constants and packed struct definitions.

### Risks
- Vendor drift: stale `x/sys` snapshot may miss newer kernel constants or semantics.
- ABI fragility: any wrong struct size/alignment (`SchedAttr`) breaks syscall behavior.
- Constant misuse: many flags are bitmasks vs enums; invalid combinations can fail silently or with kernel `EINVAL`.
- Kernel-version variance: symbols may exist in code but not be supported at runtime on older hosts.

### Study notes
- Treat this file as generated source-of-truth for numeric bindings, not hand-edited logic.
- When debugging syscall/netlink issues, verify:
  1. struct size passed (`SchedAttr.Size`) matches kernel expectation,
  2. flags are combined correctly (bitmask vs single-choice mode),
  3. host kernel actually supports referenced attrs/commands.
- Cross-check with current upstream `x/sys/unix` and Linux UAPI headers when behavior differs across environments.
