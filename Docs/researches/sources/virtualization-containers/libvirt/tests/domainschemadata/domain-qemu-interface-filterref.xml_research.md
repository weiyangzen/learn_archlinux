# Research: sources/virtualization-containers/libvirt/tests/domainschemadata/domain-qemu-interface-filterref.xml

Source group: `group-029719-d03ee9879e30`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `domain-bios-nvram-empty.xml`
- **Purpose:** QEMU/KVM domain fixture focused on UEFI pflash config where `<nvram>` is present with only a `template` attribute (no explicit NVRAM file path).
- **Important symbols/config:** `type='qemu'`, `<loader readonly='yes' type='pflash'>...OVMF_CODE.fd</loader>`, `<nvram template='...OVMF_VARS.fd'/>`, legacy IDE disk, boot menu enabled.
- **Dependencies:** Host paths `/usr/share/OVMF/*`, `/usr/bin/qemu-system-x86_64`, block device `/dev/HostVG/QEMUGuest1`.
- **Integration role:** Schema/parse coverage for firmware + NVRAM element shape and basic device topology.
- **Risks:** Path portability is low; legacy `hda/ide` setup is old-style; empty `<description>`-style edge isn’t present, so this specifically stresses `nvram` optional-content handling.
- **Study notes:** Compare with fixtures that set explicit `<nvram>path</nvram>` to understand expected persistence semantics.

### `domain-caps-features.xml`
- **Purpose:** LXC fixture validating capability controls under `<features>`.
- **Important symbols/config:** `<features><capabilities policy="deny"><mknod state="on"/></capabilities></features>`, `type='lxc'`, `os type='exe'`, `init='/sh'`.
- **Dependencies:** Container rootfs mounts from `/root/container` and `/home`; PTY console.
- **Integration role:** Tests acceptance of container capability policy syntax in domain XML.
- **Risks:** Capability semantics are runtime/host-kernel dependent; `/sh` is minimal and may be non-runtime-realistic.
- **Study notes:** Pair with `domain-lxc-simple.xml` to isolate what capability stanza changes in parser behavior.

### `domain-lxc-simple.xml`
- **Purpose:** Baseline minimal LXC domain fixture without capability feature overrides.
- **Important symbols/config:** `type='lxc'`, executable OS/init, resource partition `/virtualmachines`, memory + two bind mounts.
- **Dependencies:** Same filesystem mount assumptions as other LXC fixtures.
- **Integration role:** Control sample for container-domain schema coverage.
- **Risks:** Host path dependency and simplistic init path.
- **Study notes:** Use as “known-good minimal” when bisecting failures in richer LXC XML variants.

### `domain-openvz-simple.xml`
- **Purpose:** OpenVZ container fixture with OpenVZ-style memory tuning and template filesystem limits.
- **Important symbols/config:** `type='openvz'`, `<memory>` and `<currentMemory>` set to `0`, `<memtune>` hard/soft/min, template FS with `space_hard_limit/space_soft_limit`.
- **Dependencies:** OpenVZ driver semantics; template name `debian`.
- **Integration role:** Schema coverage for legacy OpenVZ-specific elements and units.
- **Risks:** Backend is legacy in many environments; zero memory values rely on driver-specific interpretation.
- **Study notes:** Good reference for how libvirt encodes OpenVZ quota/limit fields versus generic cgroup settings.

### `domain-parallels-ct-simple.xml`
- **Purpose:** Virtuozzo/Parallels container-style (`type='vz'`, `os type='exe'`) fixture with template + ploop filesystem.
- **Important symbols/config:** Template root FS, secondary ploop mount (`driver type='ploop' format='ploop'`), high vCPU count, VGA model block.
- **Dependencies:** VZ/Parallels driver support and ploop storage layout.
- **Integration role:** Exercises VZ container schema branches, including storage-driver-specific attributes.
- **Risks:** Ploop and VZ-specific fields are not portable to other hypervisors.
- **Study notes:** Contrasts with `domain-parallels-vm-simple.xml` to show container vs VM mode under same domain type.

### `domain-parallels-vm-simple.xml`
- **Purpose:** Virtuozzo/Parallels VM-style fixture (`type='vz'` but `os type='hvm'`).
- **Important symbols/config:** File-backed disk to `hda`, memory/vCPU static config, VGA model with explicit VRAM.
- **Dependencies:** VZ virtualization backend and storage path `/storage/vol1`.
- **Integration role:** Confirms schema supports HVM guest definitions in VZ driver mode.
- **Risks:** Minimal device model may omit required runtime specifics on strict hosts.
- **Study notes:** Useful for understanding polymorphism of `type='vz'` across CT and VM XML forms.

### `domain-qemu-interface-filterref.xml`
- **Purpose:** High-coverage KVM domain fixture, especially network filter references and multi-interface forms.
- **Important symbols/config:** Hugepages+NUMA, custom Haswell CPU with many required features, encrypted qcow disk with `<secret>`, multiple interface types (`network`, `bridge`, `server`, `client`), and `<filterref filter='myfilter'>` with parameters (IPv4/IPv6/DHCP controls).
- **Dependencies:** QEMU/KVM stack, libvirt NWFilter definitions (`myfilter`), secret store UUID, host bridges/networks, file paths for images/ISO/channel socket.
- **Integration role:** Broad schema regression fixture; likely used to validate parser handling of dense domain XML and nested interface/filter parameter blocks.
- **Risks:** Very environment-specific values (machine type, paths, UUIDs, bridge names); high chance of runtime mismatch if used outside test harness.
- **Study notes:** Treat as a “kitchen sink” sample; isolate sections (CPU, storage encryption, filterref) when debugging parser or formatter regressions.

### `portprofile.xml`
- **Purpose:** LXC fixture focused on virtual port profile syntax (`802.1Qbg` / `802.1Qbh`) on direct interfaces.
- **Important symbols/config:** `interface type='direct'` with `mode='vepa'`; `virtualport` blocks with parameter permutations (with/without `instanceid`, `profileid` path for Qbh, and interfaces with no `virtualport`).
- **Dependencies:** Direct attachment networking concepts (VEPA, SR-IOV/macvtap ecosystems).
- **Integration role:** Validation matrix for port-profile parameter requirements/optionality.
- **Risks:** Hardware/network-feature dependency in real deployments; omission variants can reveal schema-vs-runtime validation gaps.
- **Study notes:** Key file for understanding which `virtualport` parameters are mandatory by profile type and which defaults libvirt may infer.

