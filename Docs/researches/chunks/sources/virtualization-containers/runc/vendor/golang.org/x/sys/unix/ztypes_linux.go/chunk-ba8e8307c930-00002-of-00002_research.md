## `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/ztypes_linux.go` (chunk `00002/00002`)

### Purpose
This chunk is a Linux ABI surface map for Go: numeric constants and struct layouts used by `golang.org/x/sys/unix` to make raw syscalls/netlink interactions type-safe in user space. It is data-definition heavy (no logic), and correctness depends on exact value/layout matching kernel headers.

### Important symbols and configuration
- **`NL80211_*`, `NL80211_WOWLAN_*`, `NL80211_WPA_VERSION_*`**
  - Wireless/netlink attribute and trigger IDs (WoWLAN packet patterns, TCP wake triggers, WPA version bits).
- **Policy routing (`FRA_*`, `FR_ACT_*`)**
  - Netlink rule attributes and routing rule actions (to table, goto, blackhole, unreachable, prohibit).
- **Audit netlink groups**
  - `AUDIT_NLGRP_NONE`, `AUDIT_NLGRP_READLOG`.
- **TUN/TAP and virtio-net offload flags**
  - `TUN_F_*` and `VIRTIO_NET_HDR_*` (checksum/GSO/TSO/USO semantics for virtual NIC paths).
- **Scheduling ABI**
  - `SchedAttr` + `SizeofSchedAttr` define `sched_setattr`/`sched_getattr` payload layout.
- **Cache stat ABI**
  - `Cachestat_t`, `CachestatRange` for kernel cache-stat style interfaces.
- **Socket diagnostics**
  - `SK_MEMINFO_*`, `SKNLGRP_*`, `SK_DIAG_BPF_STORAGE_*`, and `SockDiagReq`.
- **Misc kernel ABI constants**
  - `RTM_NEWNVLAN` netlink message type.
  - NUMA memory policy flags/modes (`MPOL_*`).

### Dependencies
- Directly coupled to **Linux kernel UAPI header values**.
- Consumed by higher-level Go wrappers in `x/sys/unix`, then by `runc`/container runtime networking, scheduling, and diagnostics code paths.
- No runtime dependency logic in this file; dependency is primarily ABI compatibility.

### Integration role in this repository
- As vendored `x/sys/unix`, this chunk enables `runc` to use kernel features without cgo:
  - virtual network device setup/offloads,
  - netlink rule/diag interactions,
  - scheduler tuning,
  - NUMA policy calls.
- Serves as a low-level contract layer between container runtime code and host kernel.

### Risks
- **ABI drift risk**: wrong constant value or struct size breaks syscall/netlink behavior silently.
- **Kernel version skew**: newer constants may exist without host support; callers must handle `EINVAL`/`ENOTSUP`.
- **Architecture/layout sensitivity**: struct field widths/order are critical (`SchedAttr` especially).
- **Generated file fragility**: manual edits can desync from upstream generator/kernel headers.

### Study notes
- Treat this file as **authoritative numeric mappings**, not business logic.
- When debugging syscall/netlink issues, verify:
  1. constant IDs against running kernel headers,
  2. struct sizes (`SizeofSchedAttr`) and alignment,
  3. feature availability by kernel version and driver support.
- For runtime behavior, follow usages of these symbols in higher-level `unix` call wrappers and `runc` networking/scheduler code paths.
