### Chunk Notes: `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/ztypes_linux.go` (bytes `262144-268684`)

**Purpose**
- This chunk is Linux ABI surface data for Go’s `unix` package: numeric constants plus struct layouts that must match kernel UAPI.
- It is definition-heavy (no logic), likely generated from kernel headers and used by syscall/netlink/ioctl callers elsewhere.

**Important symbols / configuration**
- `NL80211_*` block: Wi-Fi/netlink attributes and WoWLAN trigger constants, plus WPA version bit flags.
- `FRA_*` and `FR_ACT_*`: routing rule attributes/actions (policy routing via netlink).
- `AUDIT_NLGRP_*`: audit netlink multicast groups.
- `TUN_F_*`: TUN/TAP offload capability flags.
- `VIRTIO_NET_HDR_*`: virtio net header flags and GSO types.
- `SchedAttr` + `SizeofSchedAttr`: scheduler attribute ABI (including util clamp fields).
- `Cachestat_t`, `CachestatRange`: cache stat syscall data structures.
- `SK_MEMINFO_*`, `SKNLGRP_*`, `SK_DIAG_*`, `SockDiagReq`: socket diagnostics netlink constants/types.
- `RTM_NEWNVLAN`: rtnetlink message ID constant.
- `MPOL_*`: NUMA memory policy modes/flags and migration flags.

**Dependencies**
- Depends on Linux kernel UAPI numeric stability and exact C struct layout mapping.
- Consumed by higher-level Go code that performs syscalls/netlink interactions through `golang.org/x/sys/unix`.

**Integration role**
- Acts as the canonical constant/type bridge between Go runtime code (including container/network stack paths) and kernel interfaces.
- Enables consistent marshaling/unmarshaling for scheduler, networking, diagnostics, and NUMA operations.

**Risks**
- Vendored header drift vs host kernel can cause missing/new constant mismatches.
- ABI sensitivity: wrong sizes/alignment/padding breaks syscall payloads.
- Constant families are dense and similarly named; misuse across namespaces is easy.
- Kernel-version-dependent symbols may compile but fail at runtime on older kernels.

**Study notes**
- Treat this file as generated/ABI data; avoid manual edits unless regenerating from trusted headers.
- When debugging netlink/syscall issues, verify constant values and `Sizeof*` against kernel docs/headers first.
- Track kernel minimum version assumptions for newer fields/constants (e.g., util clamp, newer WoWLAN/MPOL flags).
