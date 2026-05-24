### `sources/base-system/systemd/NEWS` (chunk `a33df969c826-00004-of-00005`)

**Purpose**
This file segment is a historical release ledger (roughly systemd `v238` back to `v214` era) documenting behavioral changes, new knobs, API additions, and upgrade breakages across core systemd components (`PID1`, `logind`, `journald`, `networkd`, `resolved`, `nspawn`, `tmpfiles`, `sd-bus`, packaging/build system).

**Important symbols / configuration surfaced in this chunk**
- Service hardening and sandboxing:
  `DynamicUser=`, `ProtectSystem=strict`, `ProtectHome=`, `ProtectKernelTunables=`, `ProtectControlGroups=`, `ProtectKernelModules=`, `RestrictNamespaces=`, `MemoryDenyWriteExecute=`, `RestrictRealtime=`, `PrivateUsers=`, `IPAddressAllow=`, `IPAddressDeny=`, `IPAccounting=`, `KeyringMode=`.
- Resource/cgroup evolution:
  `TasksMax=`, `DefaultTasksMax=`, `UserTasksMax=`, unified/hybrid cgroup controls (`systemd.unified_cgroup_hierarchy=`, `systemd.legacy_systemd_cgroup_controller=`), controller-aware conditions (`ConditionControlGroupController=`), `Delegate=` list semantics.
- Unit/runtime behavior:
  transient unit expansion (`.socket`, `.path`, mount/automount/timer/slice), `CollectMode=`, `SuccessAction=`, `JobRunningTimeoutUSec=`, `RuntimeMaxSec=`, `NotifyAccess=exec`, invocation IDs (`$INVOCATION_ID`, `GetUnitByInvocationID()`).
- Filesystem/mount integration:
  `x-systemd.makefs`, `x-systemd.growfs`, `x-systemd.device-bound`, `x-systemd.before/after`, `RootImage=`, `MountAPIVFS=`, `TemporaryFileSystem=`, per-service directory APIs (`StateDirectory=`, `CacheDirectory=`, `LogsDirectory=`, `ConfigurationDirectory=`).
- DNS/network stack:
  `systemd-resolved` stub listener on `127.0.0.53`, `stub-resolv.conf`, DNSSEC rollout notes, per-link DNS controls, networkd additions (WireGuard, DHCPv6 PD, VLAN/VRF/tunnel/RA features).
- Build/packaging transitions:
  Automake removal, Meson-only move, Python 3 requirement for shipped scripts/tests, DBus policy install path shift to `/usr`, split-usr/bin switches.

**Dependencies and external coupling highlighted**
- Kernel feature coupling: cgroup v2/unified hierarchy, namespaces, seccomp, keyring behavior, LUKS/verity, AF_VSOCK, BPF mount, crypto kernel configs (`CONFIG_CRYPTO_*`).
- Userland/toolchain requirements: `util-linux` minimum version bumps, `dbus >= 1.9.18` for policy path change, optional `libcryptsetup2` for LUKS2, optional `libidn2`.
- NSS/PAM integration sensitivity: `nss-systemd`, `nss-resolve`, `nss-myhostname`, effects on `logind` and `DynamicUser=` behavior.

**Integration role in the repository**
For Arch-learning/system base research, this NEWS chunk is a migration risk map: it explains why defaults and unit semantics differ by systemd era, and which kernel/userspace prerequisites must align in base images and initramfs for reliable boot/service behavior.

**Risks / upgrade hazards explicitly called out**
- Multiple `INCOMPATIBILITY` and `UPGRADE ISSUE` entries:
  tmpfiles behavior changes (`f` lines, read-only root-owned cleanup), `%` specifier strictness, cgroup mode transitions, `logind` network sandbox conflicts (notably `nss-nis`), async shutdown command semantics, deprecated/removed directives and libraries.
- Operational risk:
  relying on legacy defaults (old resolv.conf layouts, removed unit types/dependencies, old mount semantics) can silently regress behavior after upgrade.

**Study notes**
- Treat NEWS as normative migration documentation, not just changelog noise.
- For each major distro/systemd jump, audit:
  1. unit hardening directives,  
  2. cgroup mode and kernel cmdline,  
  3. NSS/resolved wiring,  
  4. tmpfiles semantics,  
  5. packaging/build assumptions (Meson, util-linux/dbus minimums).
