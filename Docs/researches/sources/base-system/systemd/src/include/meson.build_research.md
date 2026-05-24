# Research: sources/base-system/systemd/src/include/meson.build

Source group: `group-008659-d419c2caa113`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/src/include/meson.build`

### Purpose
Defines Meson-side source groupings for Linux/kernel and libc header constants that `systemd` feature checks or generated code rely on. It centralizes “where a family of macros comes from” rather than hardcoding per-check file paths elsewhere.

### Important symbols / configuration
Each variable maps a symbol family to header files:

- `af_sources`: providers for `AF_*` (`override/sys/socket.h`)
- `arphrd_sources`: providers for `ARPHRD_*` (`uapi/linux/if_arp.h`)
- `capability_sources`: providers for `CAP_*` (`uapi/linux/capability.h`)
- `bpf_delegate_sources`: BPF delegate options (`uapi/linux/bpf.h`)
- `ethtool_link_mode_sources`: `ETHTOOL_LINK_MODE_*` (`uapi/linux/ethtool.h`)
- `ipproto_sources`: `IPPROTO_*` (`override/netinet/in.h`, `uapi/linux/in.h`)
- `audit_sources`: `AUDIT_*` (`override/linux/audit.h`)
- `keyboard_sources`: `KEY_*` (`uapi/linux/input.h`, `uapi/linux/input-event-codes.h`)
- `statx_sources`: `STATX_*` (`uapi/linux/stat.h`)

Also includes `subdir('override/sys')`, indicating override headers are part of the include tree setup.

### Dependencies
- Meson `files(...)` objects and subdir inclusion behavior.
- Local header layout under `override/` and `uapi/linux/`.
- Downstream build logic (not shown here) that consumes these `*_sources` variables for probing/generation.

### Integration role
Acts as a manifest layer between raw kernel/libc headers and systemd’s configure-time symbol detection or compatibility glue. The explicit split between `override/` and `uapi/` suggests controlled precedence for portability and reproducibility across distros/toolchains.

### Risks
- Header drift: if kernel UAPI headers change or move, these groups may silently become incomplete.
- Override mismatch: stale `override/*` definitions can mask newer system headers.
- Partial symbol coverage: group naming implies broad families (`AF_*`, `CAP_*`), but correctness depends on downstream checks using these exact source sets.

### Study notes
- Trace where each `*_sources` variable is consumed in Meson files to confirm generation/check flow.
- Compare `override/*` headers vs upstream libc/kernel headers to understand portability intent.
- Validate whether symbols are compile-tested or parsed textually downstream, since failure modes differ.

