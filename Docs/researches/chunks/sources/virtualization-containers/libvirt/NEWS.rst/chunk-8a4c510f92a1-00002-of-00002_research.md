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
