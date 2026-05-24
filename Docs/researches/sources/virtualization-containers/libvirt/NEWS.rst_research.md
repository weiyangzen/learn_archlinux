# Research: sources/virtualization-containers/libvirt/NEWS.rst

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/libvirt/NEWS.rst`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/NEWS.rst/chunk-8a4c510f92a1-00001-of-00002_research.md` |
| 2 | 262144-320033 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/NEWS.rst/chunk-8a4c510f92a1-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-8a4c510f92a1-00001-of-00002`

### `sources/virtualization-containers/libvirt/NEWS.rst` (chunk `8a4c510f92a1-00001-of-00002`)

- **Purpose**
  - Release-history changelog for libvirt, spanning roughly `v4.1.0` through unreleased `v12.4.0`.
  - Captures user-visible changes: security fixes (CVE entries), feature additions, removals, behavior changes, and regressions/fixes.
  - Acts as a compatibility and migration record, not implementation detail.

- **Important symbols / configuration surfaced**
  - **Public APIs**: many `vir*` calls (examples: `virDomainGetGuestInfo`, `virDomainSaveParams`, `virDomainGraphicsReload`, `virConnectGetDomainCapabilities` flags).
  - **CLI contracts**: `virsh` command/flag additions and semantics (`await`, `hypervisor-cpu-models`, `domstats` groups, `--extend`, `--validate`, migration flags).
  - **Domain/network XML schema knobs**: frequent additions in `<cpu>`, `<memory>`, `<interface>`, `<disk>`, `<iommu>`, `<firmwareFeatures>`, `<shim>`, `<varstore>`, `<teaming>`, `<acpi nodeset>`, `<launchSecurity>`, etc.
  - **Daemon/runtime config knobs**: `qemu.conf`, `network.conf`, TLS/cert settings, migration/security policy options, helper binary discovery through `$PATH`.
  - **Security tracking**: explicit CVEs and behavior hardening (ACL ordering, permissions, TLS defaults, daemon crash fixes).

- **Dependencies and version gates repeatedly referenced**
  - Heavy coupling to **QEMU version capabilities** (minimum supported versions periodically raised; feature gates tied to specific QEMU releases).
  - Kernel/platform dependencies: Linux kernel features (`resctrl`, IOMMUFD, cgroups v2, NUMA/CPU features), architecture-specific behavior (`aarch64`, `s390x`, `ppc64`, `RISC-V`).
  - Host stack dependencies: AppArmor/SELinux, systemd/firewalld/nftables, udev, json-c, GLib, TLS libs, helper tools (`passt`, `swtpm`, `nbdkit`, `mdevctl`, etc.).

- **Integration role**
  - Primary source for building a **feature/support timeline** across drivers (`qemu`, `bhyve`, `hyperv`, `xen`, `esx`, `ch`, etc.).
  - Useful for:
    - determining when an API/flag/schema element became available,
    - identifying required host/hypervisor versions,
    - spotting removed/deprecated behavior before upgrades,
    - tracing regressions introduced/fixed in specific releases.

- **Risks / caveats**
  - Latest section includes unreleased `v12.4.0`; details may change before final release.
  - Changelog-level summaries omit low-level constraints; implementation behavior should be verified in code/docs for exact semantics.
  - Multiple behavior changes are backward-impacting (UUID handling change for VMware domains, dropped legacy hypervisor/version support, stricter validation/security defaults).

- **Study notes**
  - Parse by release sections and category headers (`Security`, `Removed features`, `New features`, `Improvements`, `Bug fixes`) to build a structured matrix.
  - Extract and normalize:
    - API names and flags,
    - XML elements/attributes,
    - config keys,
    - minimum version requirements,
    - CVE IDs and affected versions.
  - Treat this file as canonical “what changed when”; pair with source commits/docs for “how it works.”

### Chunk 2: `chunk-8a4c510f92a1-00002-of-00002`

### CHUNK Notes — `sources/virtualization-containers/libvirt/NEWS.rst` (bytes 262144–320033)

**Purpose**
- This chunk is a historical release ledger (mostly `v4.0.0` back through early releases) documenting user-visible libvirt changes: features, improvements, bug fixes, and security fixes.
- It is not executable logic; it is compatibility/security context for behavior seen in drivers (`qemu`, `libxl`, `bhyve`, `vbox`, `hyperv`, `net`, `storage`, `nodedev`, `apparmor`, `nss`).

**Important symbols / configuration surfaced**
- CLI/API surface: `virsh` commands (`set-lifecycle-action`, `managedsave-*`, `migrate-getmaxdowntime`, `pool-info --bytes`, etc.), APIs like `virDomainSetLifecycleAction`, `virStorageVolInfoFlags`.
- Domain XML/schema knobs: `<distances>`, `<memoryBacking>`, `<controller>`, `<driver ...>`, `<on_reboot/>`, `<gl rendernode=...>`, `<iotune><group_name>`, `<ioapic>`, device aliasing, MTU, vNUMA/HPT/vmcoreinfo settings.
- Migration/compat flags: `VIR_MIGRATE_TLS`, `VIR_DOMAIN_BLOCK_COPY_TRANSIENT_JOB`, snapshot reuse flags, CPU ABI compatibility checks.
- Config files/options: `qemu.conf` (`memory_backing_dir`, gluster debug), OVS timeout, log rotation behavior.
- Security markers: CVEs explicitly referenced (e.g., `CVE-2018-6764`, `CVE-2017-1000256`) and hardening changes (TLS verification, namespace/app-armor behavior).

**Dependencies and external coupling**
- Strong coupling to hypervisor/kernel capabilities: QEMU version gates, Xen/libxl behavior, VirtualBox API changes, bhyve features, kernel IOMMU/mdev, NSS/AppArmor/systemd interactions.
- Documentation implies runtime behavior often depends on exact host stack versions (kernel, QEMU, libc/compiler, distro packaging flow).

**Integration role**
- Acts as a primary chronology for why legacy XML/options exist and when behavior changed.
- Useful for triaging regressions, migration failures, security posture checks, and deciding minimum supported versions in tooling/docs.
- “No release notes” entries for many older versions indicate sparse historical detail before the newer NEWS format.

**Risks / pitfalls**
- Operators may assume old behavior persists; this file shows many semantic shifts (CPU model detection, migration safety checks, address allocation, hotplug constraints).
- Security-sensitive defaults changed over time; old deployments may be vulnerable/misconfigured if they mirror pre-fix assumptions.
- Large volume of version-specific caveats increases risk of incorrect backport/compat assumptions without cross-checking exact release.

**Study notes**
- For deeper source mapping, prioritize sections touching: migration ABI/TLS, CPU model/reporting, storage encryption/LUKS, device addressing/hotplug, and namespace/AppArmor hardening.
- Use this NEWS chunk as an index, then trace each item to implementation commits/tests when behavior matters operationally.
