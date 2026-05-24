## CHUNK Notes: `sources/virtualization-containers/libvirt/docs/formatdomain.rst` (bytes 0–262144)

### Purpose
This chunk is the core reference for **libvirt domain XML**: it defines how a VM/container domain is declared, validated, and translated into hypervisor behavior (primarily QEMU/KVM, plus Xen/LXC/VMware/bhyve/etc.). It mixes schema-like structure, capability gates (`since`), and operational caveats.

### Important symbols and configuration surface
1. Root and identity: `<domain type=... id=...>`, `<name>`, `<uuid>`, `<hwuuid>`, `<genid>`, `<metadata>`.
2. Boot and firmware: `<os>` subtree with `<type>`, `<loader>`, `<nvram>`, `<varstore>`, `<boot>`, `<smbios>`, `<bootmenu>`, `<bios>`, plus auto firmware selection via `firmware='bios|efi'` and firmware feature filters.
3. System identity injection: `<sysinfo type='smbios|fwcfg'>` with strict field semantics and collision rules (notably UUID alignment).
4. Compute placement/tuning: `<vcpu>`, `<vcpus>`, `<cputune>`, `<iothreads>`, `<iothreadids>`, `<defaultiothread>`, scheduler/quota knobs, resctrl-based `<cachetune>`, `<memorytune>`, `<energytune>`.
5. Memory model: `<memory>`, `<currentMemory>`, `<maxMemory>`, `<memoryBacking>`, `<memtune>`, `<numatune>`, guest NUMA (`<cpu><numa>...`) and HMAT-style interconnect/cache descriptors.
6. CPU ABI definition: `<cpu mode=... match=... check=...>` with `<model>`, `<feature>`, `<topology>`, `<cache>`, `<maxphysaddr>`, including migration-sensitive modes (`host-passthrough`, `maximum`).
7. Lifecycle and clocks: `<on_poweroff>`, `<on_reboot>`, `<on_crash>`, `<on_lockfailure>`, `<pm>`, `<clock><timer...>`.
8. Devices framework: `<devices>` with heavy detail for `<disk>`, `<filesystem>`, `<hostdev>`, `<controller>`, `<redirdev>`, `<smartcard>`, interface start, and addressing (`<address type='pci|drive|ccw|...'>`).
9. Disk stack specifics: disk source types (`file/block/dir/network/volume/nvme/vhostuser/vhostvdpa/ctl`), backing chains (`<backingStore>`), snapshots, I/O throttling (`<iotune>` / throttle groups), driver cache/error/io policies, persistent reservations, auth/secrets, external datastore for qcow2.
10. Version gating: extensive `:since:` tags encode feature availability by libvirt version and often hypervisor/QEMU version.

### Dependencies and integration role
- Depends on libvirt driver capabilities (`formatcaps`, `formatdomaincaps`) to know valid values and support.
- Cross-links to many other docs/APIs (`formatstorage`, `formatsecret`, `formatsnapshot`, `virDomain*`, `virConnect*`, `virDomainFDAssociate`).
- Integrates host subsystems: cgroups, NUMA/numad, resctrl, ACPI/SMBIOS/fwcfg, VFIO/IOMMUFD, storage/network protocols (iSCSI/RBD/NBD/NFS/SSH/HTTP(S)/etc.), virtiofsd.
- Serves as the canonical contract between management tooling and hypervisor runtime behavior.

### Risks and pitfalls called out in the text
1. **Migration safety risks** with `host-passthrough`, Hyper-V passthrough modes, some transient/hostdev/storage combinations.
2. **Security/DoS risk** when using locked memory without proper hard limits.
3. **Firmware/boot ambiguity**: many options are firmware-specific and not introspectable; settings may silently not apply as expected.
4. **Mutual exclusivity constraints**: global `<boot>` vs per-device boot, `throttlefilters` vs `iotune`, `iothread` vs `iothreads`, auth placement rules, etc.
5. **Capability drift across versions**: many knobs are conditional by libvirt/QEMU/hypervisor version; older stacks may ignore or reinterpret fields.
6. **Address/topology fragility**: PCI/NUMA/controller layout errors can break hotplug, ABI stability, or boot order.
7. **Data correctness hazards**: backing chain metadata mismatches, unsafe cache/error policy choices, network-backed NVRAM responsibilities, manual reservation management.

### Study notes
1. Treat this file as a **spec + compatibility matrix**, not just examples.
2. For implementation work, pair each XML feature with runtime checks against `domcapabilities` and host capabilities.
3. Prioritize sections by operational impact: boot/firmware, CPU ABI, memory/NUMA, storage chain/throttling, hostdev passthrough.
4. Build validation checklists around exclusivity rules, version gates, and migration constraints.
5. This chunk ends mid-`<interface>` documentation, so networking details are incomplete in this partial view.
