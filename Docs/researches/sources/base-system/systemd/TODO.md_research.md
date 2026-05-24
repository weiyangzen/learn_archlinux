# Research: sources/base-system/systemd/TODO.md

Source group: `group-008403-4e06a616e322`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/TODO.md`

### Purpose
- Central long-form backlog for systemd maintainers, spanning bugfixes, cleanup, deprecations/removals, and large feature ideas.
- Not a roadmap with guarantees; it is an idea/issue inventory mixing near-term fixes and speculative design work.
- Front matter (`title`, `category: Contributing`, SPDX LGPL-2.1+) indicates contributor-facing documentation, not executable config.

### Important symbols / configuration cues
- Structure is thematic via top-level buckets: `Bugfixes`, `External`, `Regularly`, `Janitorial Cleanups`, `Deprecations and Removals`, `Features`, then many subsystem-specific lists.
- Frequent “contract” keywords indicate intended APIs/settings to add or change, e.g.:
  - Unit settings: `ConnectSocket=`, `Load=`, `ExecMonitor=`, `Protect*=` families, `Condition*=` additions.
  - Tool verbs/options: `systemctl wait`, `systemd-analyze debug`, `--vacuum-*`, `--ghost`.
  - IPC/API directions: D-Bus/Varlink expansion, JSON descriptions, provider interfaces.
- Repeated TODO clusters for major components: `pid1`, `journald/journalctl`, `networkd`, `homed`, `nspawn/vmspawn`, `repart`, `sysupdate`, `sd-*` libraries.

### Dependencies surfaced in this file
- Kernel/runtime features: cgroups v2, seccomp, pidfd, openat2/chase semantics, TPM2/PCR, EFI/UKI, Landlock, BPF/LSM, dm-crypt/verity/integrity.
- External services/interfaces: D-Bus, Varlink, PAM/polkit, udev/hwdb, cryptsetup, libmount, OpenSSL/libbpf discussions, distro packaging policies.
- Hardware/firmware domains: NVMe-oF, virtiofs, TPM, ACPI/EFI variables, bootloader specs.

### Integration role in repository
- Acts as cross-cutting coordination artifact linking many source trees and daemons.
- Useful for understanding intended direction and technical debt hotspots before touching subsystem code.
- Provides hints about future interface changes that may affect compatibility and testing strategy.

### Risks / caveats
- Highly stale/volatile by design: many items are old, superseded, or blocked by upstream kernel/userspace changes.
- Mixed granularity (tiny buglets to major architecture shifts) makes prioritization ambiguous.
- Security-sensitive proposals (TPM, creds, sandboxing, boot trust) require careful threat modeling; this file alone is insufficient for implementation decisions.
- Some tasks imply behavior-breaking changes (e.g., deprecations, removal of cgroups v1 support).

### Study notes
- Treat as a signal map, not implementation spec.
- For research, cluster items by subsystem and extract only items tied to currently existing code paths.
- Validate any item against current source, open issues/PRs, and release notes before acting.
- High-value first passes: `Deprecations and Removals`, `pid1`, `journal*`, `sysupdate/repart`, `security/sandbox` items.

