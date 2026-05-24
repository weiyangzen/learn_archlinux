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
