# Research: sources/base-system/systemd/NEWS

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/systemd/NEWS`
Chunk count: 5

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/systemd/NEWS/chunk-a33df969c826-00001-of-00005_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/systemd/NEWS/chunk-a33df969c826-00002-of-00005_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/systemd/NEWS/chunk-a33df969c826-00003-of-00005_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/base-system/systemd/NEWS/chunk-a33df969c826-00004-of-00005_research.md` |
| 5 | 1048576-1212025 | `Docs/researches/chunks/sources/base-system/systemd/NEWS/chunk-a33df969c826-00005-of-00005_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-a33df969c826-00001-of-00005`

### `sources/base-system/systemd/NEWS` (chunk `a33df969c826-00001-of-00005`)
**Purpose**
- Upstream release changelog for systemd (this chunk covers major parts of v261, v260, v259, v258, v257, v256).
- Primary migration reference for distro maintainers/admins: feature removals, default changes, new unit options, API additions, and dependency baseline shifts.

**Important symbols/configuration surfaced**
- Unit/service knobs: `CPUSetPartition=`, `RestrictFileSystemAccess=`, `FileDescriptorStorePreserve=on-success`, `MinimumUptimeSec=`, `MemoryTHP=`, `BindNetworkInterface=`, `PrivateUsers=managed/full/identity`, `ProtectHostname=private`, `DelegateNamespaces=`, `RandomizedOffsetSec=`, `PassPIDFD=`, `AcceptFileDescriptors=`, `PrivateBPF=`, `ConditionMachineTag=`.
- Boot/TPM stack: `systemd-stub`, `systemd-boot`, `bootctl`, `ukify`, boot secret handling, CC/TPM measurement behavior, NvPCR support, new PCR-related services and conditions.
- Networking: major `systemd-networkd` and `systemd-resolved` config growth (`DHCPRelay=` model, `UseDomains=`, delegate zones, cache sizing, new varlink methods).
- API direction: broad expansion of Varlink (`io.systemd.*`) across manager/network/boot/machine/reporting; multiple D-Bus parity additions.
- Build/config ecosystem: many meson options deprecated/removed; migration to `dlopen()`-based optional linkage.

**Dependencies and baseline changes**
- Kernel baseline increases (notably to 5.10 in v260; cgroup v2-only by v258).
- Userspace deps raised in v260 (e.g., glibc 2.34, OpenSSL 3.0, Python 3.9, newer cryptsetup/util-linux/elfutils/libseccomp).
- musl support exists but constrained; required musl version raised in v261 path.

**Integration role in repository**
- Serves as authoritative upstream compatibility ledger for packaging and upgrade policy.
- Should be cross-referenced when updating:
  - PKGBUILD dependency floors,
  - default config files and presets,
  - initrd/boot integration,
  - downstream patches relying on removed interfaces.

**Key risks called out by this chunk**
- Hard removals: SysV script compatibility removal (v260), cgroup v1 removal (v258), TPM 1.2 removal in boot path, deprecated EFI/SystemdOptions behavior.
- Behavioral incompatibilities: changed parsing precedence (`RootImageOptions=` etc.), journal default persistence, udev ownership policy oscillations across versions, varlink enum wire-format normalization.
- Security/attestation impact: TPM/CC measurement set changes alter expected PCR/RTMR values and can break existing attestation policies.
- Network/runtime regressions possible if old iptables/libiptc assumptions persist (nftables-only path).

**Study notes**
- Treat this file as migration checklist input, not narrative docs.
- For each version jump, extract:
  1. removals/incompatibilities,
  2. dependency floor changes,
  3. config default changes,
  4. API contract changes (especially Varlink and D-Bus returns).
- Highest-priority review zones from this chunk: boot/TPM chain, service manager semantics, networkd/resolved config transitions, and packaging-time meson option cleanup.

### Chunk 2: `chunk-a33df969c826-00002-of-00005`

## Chunk Notes: `sources/base-system/systemd/NEWS` (chunk-a33df969c826-00002-of-00005)

### Purpose
This chunk is a release-history slice covering late v256 context and major changes in v255→v249. It documents migration-impacting behavior changes, new unit/tool options, API additions, security/TPM evolution, and deprecation/removal timelines.

### Important symbols and configuration surfaced
- Service-manager/runtime changes: `systemd-executor`, PIDFD-based tracking, `SurviveFinalKillSignal=`, `CoredumpReceive=`, `SetLoginEnvironment=`, `PollLimitBurst=`/`PollLimitInterval=`, `DelegateSubgroup=`, `ImportCredentials=`, `RestartSteps=`, `RestartMode=`, `RootEphemeral=`, `MemoryKSM=`, `MemoryPressureWatch=`.
- Boot/UKI/TPM path: `ukify`, `systemd-stub`, `systemd-pcrextend` (rename from `systemd-pcrphase`), `systemd-pcrlock`, `systemd-measure`, kernel-install verbs (`inspect`, `list`, `add-all`) and options (`--entry-token=`, `--image-policy=`, `--json=`).
- Credential plumbing: `LoadCredentialEncrypted=`, `SetCredentialEncrypted=`, `systemd.set_credential_binary=`, `/run/credentials/@initrd/`, `systemd-creds --allow-null`.
- Network/udev controls: `ID_NET_MANAGED_BY`, `ID_NET_AUTO_LINK_LOCAL_ONLY`, new naming schemes (`v253`, `v254`, `v255`), many `.network` additions (e.g. `NFTSet=`, `IPv4ReversePathFilter=`, `HopLimit=`, `MulticastIGMPVersion=`).
- New/expanded tools/interfaces: `varlinkctl`, `systemd-vmspawn`, `systemd-storagetm` (experimental), `systemd-bsod` (experimental), JSON outputs across tools (`-j/--json=`), `systemctl soft-reboot`, `systemctl sleep`, `systemctl whoami`, `systemctl list-paths`.

### Dependencies and external coupling
- Libraries moved to optional `dlopen()` loading in places (`liblz4`, `libzstd`, `liblzma`, `libkmod`, `libgcrypt`, `libiptc`, `libp11kit`), plus ELF metadata note for optional deps (`ELF_DLOPEN_METADATA.md`).
- Build/runtime requirements changed over time, including `Meson >= 0.60` in this range.
- Explicit packaging/runtime caveat: missing `libkmod` can break boot paths; note mentions dracut compatibility risk (`<=101`).

### Integration role in the systemd stack
- This chunk is a compatibility contract between systemd releases and distro/system integrations.
- It ties together manager semantics, boot-chain trust (Secure Boot + PCR policy), disk-image workflows (DDI/repart/dissect), and user/session/network behavior.
- For Arch-style rolling upgrades, these notes directly inform required rebuild/reexec/reconfiguration steps and policy migrations.

### Risks and migration hazards
- Hard compatibility/removal trajectory: split-/usr and unmerged-/usr removed; SysV scripts deprecated for removal; cgroup v1 removal announced repeatedly.
- Security/boot policy pitfalls: `systemd-pcrlock` policy format changes invalidate old NV indices; must remove/recreate policies.
- Runtime update hazard: with `systemd-executor` architecture, managers should be reexec’d after relevant binary/library updates.
- Network behavior shifts can cause surprises: naming scheme changes, `prefixstable` behavior changes (SSID impact), mDNS/defaults and generator precedence changes.
- Experimental components (`vmspawn`, `pcrlock` in this period, `storagetm`, `bsod`, some varlink surfaces) may change interface stability.

### Study notes
- Treat this file as upgrade playbook input, not just changelog prose.
- Build a per-release checklist from this chunk for: boot/TPM policy, network naming/config defaults, credential transport, and service-unit semantic shifts.
- Cross-reference referenced docs in-text (`systemd.io/*`, advisory links) before applying older guidance verbatim.

### Chunk 3: `chunk-a33df969c826-00003-of-00005`

## `sources/base-system/systemd/NEWS` (chunk `a33df969c826-00003-of-00005`, bytes 524288–786432)

### Purpose
This chunk is upstream **systemd release notes** (roughly `CHANGES WITH 249` back through `238`, partial). It documents feature additions, behavior changes, deprecations, and compatibility warnings that affect packaging, boot behavior, service policy, networking, storage, and API consumers.

### Important symbols / configuration surfaced in this chunk
- **Unit/service policy**: `OnSuccess=`, `Upholds=`, `PropagatesStopTo=`, `ConditionFirmware=`, `ConditionOSRelease=`, `ConditionCPUFeature=`, `ConditionSecurity=tpm2`, `ProtectProc=`, `ProcSubset=`, `PrivateIPC=`, `ExecPaths=`, `NoExecPaths=`, `SystemCallLog=`, `SystemCallErrorNumber=kill|log`.
- **Credential flow**: `SetCredential=`, `LoadCredential=`, `$CREDENTIALS_DIRECTORY`, plus nspawn credential forwarding.
- **Storage/boot/image stack**: `systemd-sysext`, `ExtensionImages=`, `root=tmpfs`, `/etc/veritytab`, `systemd-repart` growth/encrypt/copy features, discoverable partition flags (including grow-fs behavior), root hash/signature options.
- **Crypto/auth**: `/etc/crypttab` additions (`headless`, `password-echo=`, socket-backed key files, TPM2/FIDO2/PKCS#11 support), `systemd-cryptenroll`.
- **Network stack**: heavy `systemd-networkd` expansion (`ActivationPolicy=`, DHCPv4/v6 options, RA allow/deny lists, B.A.T.M.A.N., queueing disciplines, bridge MDB, route policy controls), `systemd-resolved` knobs (`CacheFromLocalhost=`, `DNSStubListenerExtra=`, DNSSEC/NSID behavior), `resolvectl` feature growth.
- **Tooling/UX/API**: broad `--json=` additions, `Describe()` D-Bus methods, sd-bus/sd-event API extensions, pager/legend/color behavior changes.
- **Build/runtime switches**: weak runtime deps via `dlopen()`, `-Dmode=developer|release`, split-usr deprecation notice, branch rename to `main`.

### Dependencies / version gates called out
- Kernel-sensitive features: uid-mapped mounts (5.12), procfs hidepid per-mount (5.8+), memory_recursiveprot (5.7+), multiple cgroup v2 behaviors.
- Runtime/library coupling: TPM2/FIDO2/PKCS#11 paths, `libfido2` optional loading, seccomp/syscall tables, newer `less` requirement for hyperlink-safe paging.
- Packaging assumptions: distro triggers for udev/sysusers/tmpfiles, PAM path migration (`/usr/lib/pam.d`), NSS module interactions.

### Integration role
In this repo’s source-research context, this file is a **compatibility and migration map**: it explains why Arch/systemd behavior changes across versions (unit semantics, defaults, naming, cgroup/security posture), and which config keys or kernel/library prerequisites must align.

### Risks highlighted in this chunk
- Explicit upstream incompatibility notices:
  - udev `bind/unbind` event model fallout and required rules/app updates.
  - journal format/hardening incompatibility with older readers.
  - net naming scheme shifts (`net.naming_scheme=` migrations).
- Operational breakage vectors:
  - Dynamic users + NSS/network recursion deadlocks (notably resolved/networkd era changes).
  - Deprecated/removed knobs (`ConditionNull=`, `.include`, split-usr path).
  - Security-default tightening can break legacy expectations (seccomp, namespace/proc restrictions, noexec/suid behavior).

### Study notes
- Treat `NEWS` here as a **change index**, not normative spec; follow referenced manpages/spec URLs for final semantics.
- For upgrade analysis, prioritize sections marked incompatibility/deprecation and defaults flips.
- Build a per-version checklist from this chunk for:
  1. unit file directive compatibility,
  2. networkd/resolved config drift,
  3. crypttab/verity workflow changes,
  4. kernel/lib minimums for enabled features.

### Chunk 4: `chunk-a33df969c826-00004-of-00005`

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

### Chunk 5: `chunk-a33df969c826-00005-of-00005`

## CHUNK Notes: `sources/base-system/systemd/NEWS` (chunk-a33df969c826-00005-of-00005)

### Purpose
This chunk is a historical changelog segment (roughly systemd v214 back to v38-era entries). It documents feature introductions, defaults, deprecations, removals, packaging requirements, and migration guidance across core systemd components (`PID 1`, `journald`, `logind`, `udev`, `networkd`, `nspawn`, `systemctl`, and `sd-*` APIs).

### Important Symbols / Configuration Surface
- Unit and service hardening/control: `RestrictAddressFamilies=`, `PrivateDevices=`, `RuntimeDirectory=`, `CPUQuota=`, `FailureAction=`, `RebootArgument=`, `SystemCallFilter=`/`SystemCallArchitectures=`, `KillMode=mixed`.
- Timer behavior: `AccuracySec=`, `Persistent=`, `WakeSystem=`, `DefaultTimerAccuracySec=`, `OnCalendar=` updates.
- Network stack evolution: introduction of `systemd-networkd`, `systemd-resolved` (early form), `systemd-networkd-wait-online`, `network-pre.target`.
- Container/machine management: `systemd-machined`, `machinectl` verbs, many `systemd-nspawn` flags (`--image`, `--network-*`, `--register`, `--keep-unit`, `--drop-capability`, `--bind`, etc.).
- Journal/logging: `systemd-journal-remote`, `journalctl --list-boots`, `--cursor`, `--since/--until`, `--disk-usage`, message catalog, FSS verification, gateway daemon.
- Unit composition and overrides: `.d` drop-ins, reset-by-empty assignment semantics, `.include` deprecation/removal guidance.
- Library/API transitions: consolidation into `libsystemd.so`; growth of `sd-bus`, `sd-event`, `sd-rtnl`, `sd-resolve`; compatibility-libs warnings.
- Boot/discovery behavior: Discoverable Partitions support, GPT auto-discovery additions, initrd integration, kernel cmdline knobs (`systemd.setenv=`, `fsck.repair=`, `kdbus`, `net.ifnames=0`, etc.).

### Dependencies and External Interfaces
- Strong kernel feature coupling: cgroups, seccomp, namespaces, watchdogs, EFI vars, `name_to_handle_at()`, virtualization/container primitives.
- Security frameworks: SELinux, AppArmor, SMACK, IMA hooks appear repeatedly.
- Packaging/distribution integration: explicit mentions of RPM macros, required system users/groups (`systemd-timesync`, `systemd-journal*`), path/name migrations, config file renames.
- Legacy interop boundaries: SysV script handling changes, deprecated tcpwrap integration, removed legacy facilities/options.

### Integration Role
For repository-wide source research, this file is the authoritative migration history and semantic change log. It explains why certain unit options, defaults, command behaviors, and filesystem locations differ by release. It is critical for:
- backport/forward-port decisions,
- interpreting old docs/scripts,
- identifying when an option appeared/changed/was removed,
- avoiding assumptions that “current behavior” has always existed.

### Risks
- High risk of applying obsolete guidance directly: many entries explicitly deprecate/remove prior behavior (`.include`, old lib split, legacy SysV facilities, tcpwrap, older paths/config names).
- Kernel-dependent features may silently fail on mismatched environments.
- Packaging assumptions (users/groups/macros/path migrations) can break installs/upgrades if ignored.
- Experimental tracks noted in-file (notably historical `kdbus`) were unstable and unsafe for production per the text itself.

### Study Notes
- Treat this chunk as versioned context, not current-state documentation.
- Cross-check any option/command against the target systemd version before using.
- Build a quick “introduced/changed/removed” matrix for frequently used knobs (`Private*`, timers, networking, journalctl filters, nspawn flags).
- Prioritize man pages/specs for current behavior; use NEWS primarily to explain drift and compatibility issues.
