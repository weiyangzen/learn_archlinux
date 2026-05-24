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
