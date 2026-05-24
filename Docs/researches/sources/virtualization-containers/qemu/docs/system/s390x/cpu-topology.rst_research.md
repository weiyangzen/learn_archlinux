# Research: sources/virtualization-containers/qemu/docs/system/s390x/cpu-topology.rst

Source group: `group-036186-af1bb8b76b51`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/docs/system/s390x/3270.rst`
- **Purpose:** Documents how QEMU exposes a basic s390x 3270 terminal device via TN3270, with rendering/session behavior delegated to an external emulator (`x3270`).
- **Important symbols/config:** `-chardev ... tn3270=on`, `-device x-terminal3270,...,devno=fe.0.000a`; guest kernel options `CONFIG_TN3270`, `CONFIG_TN3270_TTY`/`CONFIG_TN3270_CONSOLE`; optional kernel cmdline `conmode=3270 condev=000a`.
- **Dependencies:** QEMU TN3270 chardev + `x-terminal3270`, host-side `x3270`, Linux guest support and `chccwdev`.
- **Integration role:** Adds a classic mainframe-style interactive console path (extra tty or kernel console) over network socket.
- **Risks/limits:** Single device only; tested mainly with Linux + `x3270`; no TLS/SSL; no resize-on-reattach; weak handling of buffered multi-command input.
- **Study notes:** This is transport plumbing, not full 3270 protocol emulation in QEMU; emulator compatibility/behavior is operationally critical.

### FILE: `sources/virtualization-containers/qemu/docs/system/s390x/bootdevices.rst`
- **Purpose:** Defines correct boot device selection on s390x, emphasizing `bootindex` and `loadparm` behavior.
- **Important symbols/config:** `bootindex` on block/net devices; recommended CD path `virtio-scsi` + `scsi-cd`; machine/device `loadparm`; network boot via `virtio-net-ccw,bootindex=...`.
- **Dependencies:** s390-ccw BIOS firmware behavior, device model choice (`virtio-blk` vs `scsi-cd`), optional PXELINUX-style TFTP config.
- **Integration role:** Core boot orchestration doc for install/boot flows, fallback ordering, and multi-kernel IPL entry selection.
- **Risks/limits:** `-boot order`/`-boot once` unsupported; no `bootindex` can cause failed or rough firmware scanning; `-cdrom` may yield `virtio-blk` (not desired for ISO install workflows).
- **Study notes:** Prefer explicit modern device graph (`-blockdev`/`-device`) and always set `bootindex` on intended IPL candidates.

### FILE: `sources/virtualization-containers/qemu/docs/system/s390x/cpu-topology.rst`
- **Purpose:** Explains s390x CPU topology model (drawers/books/sockets), enablement, placement rules, and entitlement/dedication semantics.
- **Important symbols/config:** `-cpu ...,ctop=on`; `-smp cpus=...,sockets=...,cores=...,maxcpus=...` with `threads=1`; per-CPU `-device ...-s390x-cpu,drawer-id=...,book-id=...,socket-id=...,core-id=...,dedicated=...,entitlement=...`; hotplug via `device_add`.
- **Dependencies:** KVM accelerator; host Linux kernel >= 6.0 with `KVM_CAP_S390_CPU_TOPOLOGY`; guest polarization control via PTF.
- **Integration role:** Bridges host topology/capabilities to guest scheduling/perf behavior, including vertical polarization optimizations.
- **Risks/limits:** Topology collisions between implicit (`-smp`) and explicit (`-device`) CPU definitions are fatal; threads unsupported; entitlement effects only meaningful after vertical polarization enabled.
- **Study notes:** Core-id drives deterministic placement when topology container IDs are omitted; migration compatibility is why non-host models keep topology disabled by default.

### FILE: `sources/virtualization-containers/qemu/docs/system/s390x/css.rst`
- **Purpose:** Describes QEMU’s virtual channel subsystem addressing (`cssid.ssid.devno`) and device/subchannel assignment behavior.
- **Important symbols/config:** `devno=<cssid>.<ssid>.<device>`; default `cssid=fe`; `ssid` range `0-3`; auto-assignment rules for devno/subchannels.
- **Dependencies:** Guest support for MSS and MCSS-E determines visibility of non-default `ssid`/`cssid`; applies to `virtio-ccw`, `3270`, `vfio-ccw`.
- **Integration role:** Fundamental addressing model for s390x I/O discovery and stable guest-visible device identifiers.
- **Risks/limits:** Non-default `cssid` invisible to typical guests; hot-unplug/replug may change subchannel location; auto-assigned devno can complicate reproducibility.
- **Study notes:** Distinguish `dev_id` (device number identity) from `subch_id` (placement), since guest tooling may show both contexts differently.

### FILE: `sources/virtualization-containers/qemu/docs/system/s390x/pcidevices.rst`
- **Purpose:** Documents s390x-specific PCI presentation using paired `zpci` objects rather than conventional PCI bus/slot/function topology.
- **Important symbols/config:** `-device zpci,uid=...,fid=...,target=<pci-id>` paired with `-device vfio-pci,...,id=<pci-id>`.
- **Dependencies:** QEMU zPCI abstraction and guest OS interpretation (Linux maps `uid` to PCI domain and `fid` to physical slot metadata).
- **Integration role:** Required pattern for PCI passthrough identity/presentation in s390x guests.
- **Risks/limits:** Command-line bus/slot/function values are not guest-visible; incorrect `uid`/`fid` choices can break expected in-guest inventory conventions.
- **Study notes:** Explicit `zpci` creation is recommended even though auto-generated, because it’s the only place for s390 PCI identity tuning.

### FILE: `sources/virtualization-containers/qemu/docs/system/s390x/protvirt.rst`
- **Purpose:** Introduces Protected Virtualization (PVM) execution model and boot requirements on IBM Z.
- **Important symbols/config:** Host boot `prot_virt=1`; QEMU `-object s390-pv-guest,id=...` + `-machine confidential-guest-support=...`; CPU must include `unpack` facility.
- **Dependencies:** Hardware UV capability (STFLE bit 158), KVM support `KVM_CAP_S390_PROTECTED`, suitable CPU model (`unpack`/bit 161), `genprotimg` for image preparation.
- **Integration role:** Confidential-computing mode for s390x with reduced hypervisor visibility and firmware-mediated decryption/transition.
- **Risks/limits:** VFIO passthrough unsupported; host hugepage backing unsupported; `-initrd`/`-cmdline` ineffective for prebuilt protected images booted via `-kernel`.
- **Study notes:** Two boot paths differ operationally: disk boot uses secure stage chain; direct image boot requires exact disk-equivalent memory layout.

### FILE: `sources/virtualization-containers/qemu/docs/system/s390x/vfio-ap.rst`
- **Purpose:** Full lifecycle guide for assigning IBM Z AP cryptographic resources to guests via `vfio_ap` mediated devices.
- **Important symbols/config:** AP concepts (APID/APQI/APQN), CRYCB masks (APM/AQM/ADM), host masks `/sys/bus/ap/apmask` + `/sys/bus/ap/aqmask`, mdev matrix sysfs (`assign_*`, `unassign_*`, `matrix`), QEMU `-device vfio-ap,sysfsdev=...`, CPU flags `ap`, `apqci`, `apft`.
- **Dependencies:** Host kernel features/modules (`vfio_ap`, `vfio_mdev`, IOMMU, zcrypt, KVM), AP hardware generations (CEX4+ for guest use), mediated device framework.
- **Integration role:** Security-sensitive crypto passthrough model controlling exactly which APQNs and control domains guest can access.
- **Risks/limits:** APQN overlap across guests/host is invalid and can expose key material; no live migration with attached AP devices; no dynamic matrix edits while guest runs; admin must avoid restoring APQNs to default pool while guest still uses them.
- **Study notes:** Most critical invariant is APQN exclusivity (cross-product reasoning of adapters × domains). Operational safety depends on correct mask and mdev hygiene, not just QEMU CLI.

### FILE: `sources/virtualization-containers/qemu/docs/system/s390x/vfio-ccw.rst`
- **Purpose:** Describes passthrough of s390 subchannel devices into guests using `vfio-ccw` mediated devices.
- **Important symbols/config:** Host bind/unbind at `/sys/bus/css/...`; mdev creation under `vfio_ccw-io/create`; QEMU `-device vfio-ccw,devno=...,sysfsdev=/sys/bus/mdev/devices/<uuid>`.
- **Dependencies:** VFIO mediated infrastructure, CSS bus tooling (`lscss`, `driverctl`, `mdevctl`), guest driver support (tested primarily with ECKD DASD).
- **Integration role:** Enables near-direct guest ownership of selected channel I/O devices while removing host interaction.
- **Risks/limits:** Test coverage mainly ECKD DASD; manual host binding mistakes can disconnect host access unexpectedly; device identity in guest depends on chosen `devno`.
- **Study notes:** Prefer persistent management (`driverctl` + `mdevctl`) over ad-hoc sysfs writes for reproducibility and boot-time recovery.

