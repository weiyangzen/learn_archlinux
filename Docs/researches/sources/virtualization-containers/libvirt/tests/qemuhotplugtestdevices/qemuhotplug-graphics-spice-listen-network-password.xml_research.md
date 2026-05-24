# Research: sources/virtualization-containers/libvirt/tests/qemuhotplugtestdevices/qemuhotplug-graphics-spice-listen-network-password.xml

Source group: `group-029784-fcd04086a61b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/qemuhotplugtestdevices/qemuhotplug-ccw-virtio-1-explicit.xml`
- Purpose: Fixture for hotplugging a virtio disk with an explicit CCW address.
- Important symbols/config: `target dev='vde' bus='virtio'`, `address type='ccw' cssid='0xfe' ssid='0x0' devno='0x0000'`, `readonly`, `shareable`.
- Dependencies: libvirt disk XML parser, QEMU virtio+CCW support (s390x-oriented), `/dev/null` test backing.
- Integration role: Baseline “explicit address” input for compare/assign logic.
- Risks/study notes: Fixed `devno` can collide with other fixtures; useful to compare against auto-assigned CCW variants.

### `sources/virtualization-containers/libvirt/tests/qemuhotplugtestdevices/qemuhotplug-ccw-virtio-1-reverse.xml`
- Purpose: Same device class as above but without `<address>`, likely for ordering/reverse-allocation coverage.
- Important symbols/config: `target dev='hdb' bus='virtio'`, `readonly`, `shareable`.
- Dependencies: Auto-address allocation in libvirt/QEMU.
- Integration role: Tests behavior when explicit CCW address is absent.
- Risks/study notes: `hdb` on virtio is intentionally atypical naming; good for parser normalization checks.

### `sources/virtualization-containers/libvirt/tests/qemuhotplugtestdevices/qemuhotplug-ccw-virtio-2-explicit.xml`
- Purpose: Second explicit CCW virtio disk fixture.
- Important symbols/config: `target dev='hda'`, `devno='0x0001'`.
- Dependencies: Same CCW/virtio stack as other CCW fixtures.
- Integration role: Exercises non-zero CCW `devno` handling.
- Risks/study notes: Pair with `-1-explicit` to verify stable increment/collision handling.

### `sources/virtualization-containers/libvirt/tests/qemuhotplugtestdevices/qemuhotplug-ccw-virtio-2.xml`
- Purpose: CCW virtio disk with `<address type='ccw'/>` but no explicit fields.
- Important symbols/config: Empty CCW address element, `target dev='hda'`.
- Dependencies: Address completion logic in libvirt.
- Integration role: Tests fill-in/defaulting of CCW subfields.
- Risks/study notes: Behavior may vary with machine capabilities if defaults are not fully deterministic.

### `sources/virtualization-containers/libvirt/tests/qemuhotplugtestdevices/qemuhotplug-ccw-virtio.xml`
- Purpose: Another auto-CCW virtio disk case, using `vde`.
- Important symbols/config: `target dev='vde' bus='virtio'`, `<address type='ccw'/>`.
- Dependencies: Auto-assignment path.
- Integration role: Companion fixture to compare target-name effects on assignment.
- Risks/study notes: Good for checking whether target dev naming leaks into address allocation.

### `sources/virtualization-containers/libvirt/tests/qemuhotplugtestdevices/qemuhotplug-cdrom-scsi.xml`
- Purpose: Hotplug CD-ROM on SCSI bus.
- Important symbols/config: `device='cdrom'`, `target dev='sde' bus='scsi'`, `readonly`.
- Dependencies: SCSI controller presence in test domain.
- Integration role: Validates media-type + bus-specific hotplug generation.
- Risks/study notes: Missing explicit address means controller slot resolution is implicit.

### `sources/virtualization-containers/libvirt/tests/qemuhotplugtestdevices/qemuhotplug-cdrom-usb.xml`
- Purpose: CD-ROM hotplug on USB bus.
- Important symbols/config: `device='cdrom'`, `bus='usb'`, `readonly`.
- Dependencies: USB storage emulation support.
- Integration role: Bus-variant coverage for CD-ROM attach.
- Risks/study notes: USB bus path often differs from SCSI in capability checks and naming.

### `sources/virtualization-containers/libvirt/tests/qemuhotplugtestdevices/qemuhotplug-console-virtio.xml`
- Purpose: Virtio console attach fixture.
- Important symbols/config: `<console type='pty'>`, source PTY path, `target type='virtio' port='1'`.
- Dependencies: Virtio-serial controller in domain.
- Integration role: Tests non-disk character device hotplug XML handling.
- Risks/study notes: Hardcoded PTY path is synthetic test data; runtime PTY values are normally dynamic.

### `sources/virtualization-containers/libvirt/tests/qemuhotplugtestdevices/qemuhotplug-disk-cdrom-nochange.xml`
- Purpose: Existing IDE block disk fixture used in a “no-change” path.
- Important symbols/config: `type='block' device='disk'`, source `/dev/HostVG/QEMUGuest1`, explicit drive address.
- Dependencies: IDE addressing logic; block backend representation.
- Integration role: Control fixture ensuring unrelated update paths do not mutate this device.
- Risks/study notes: Name suggests cdrom/nochange while XML is disk; likely intentional regression guard.

### `sources/virtualization-containers/libvirt/tests/qemuhotplugtestdevices/qemuhotplug-disk-scsi-2.xml`
- Purpose: SCSI disk with explicit drive address on controller 3/unit 6.
- Important symbols/config: `target dev='sdf' bus='scsi'`, `<address type='drive' controller='3' ... unit='6'/>`.
- Dependencies: Multi-controller SCSI config support.
- Integration role: Address-specific SCSI hotplug path coverage.
- Risks/study notes: Controller index assumptions can break if base domain topology changes.

### `sources/virtualization-containers/libvirt/tests/qemuhotplugtestdevices/qemuhotplug-disk-scsi-duplicate-wwn.xml`
- Purpose: SCSI disk fixture carrying explicit WWN, likely for duplicate-check tests.
- Important symbols/config: `<wwn>0x5000c50015ea71aa</wwn>`, `readonly`, `shareable`.
- Dependencies: WWN uniqueness validation logic.
- Integration role: Negative/edge-case input for identity collision handling.
- Risks/study notes: Duplicate WWN behavior must be deterministic across attach order.

### `sources/virtualization-containers/libvirt/tests/qemuhotplugtestdevices/qemuhotplug-disk-scsi-multipath.xml`
- Purpose: Multipath-style SCSI LUN hotplug fixture.
- Important symbols/config: `type='block' device='lun'`, source `/dev/mapper/virt`, `<reservations managed='yes'/>`.
- Dependencies: SCSI PR/reservation support and block device handling.
- Integration role: Covers LUN semantics rather than regular file-backed disk.
- Risks/study notes: Reservation management introduces host capability and permission sensitivity.

### `sources/virtualization-containers/libvirt/tests/qemuhotplugtestdevices/qemuhotplug-disk-scsi.xml`
- Purpose: Generic file-backed SCSI disk hotplug fixture.
- Important symbols/config: `target dev='sdf' bus='scsi'`, `readonly`, `shareable`.
- Dependencies: Basic SCSI disk attach path.
- Integration role: Baseline SCSI disk case for comparison with addressed/multipath variants.
- Risks/study notes: No explicit address means allocator behavior is part of expected output.

### `sources/virtualization-containers/libvirt/tests/qemuhotplugtestdevices/qemuhotplug-disk-usb.xml`
- Purpose: USB disk hotplug fixture.
- Important symbols/config: `target dev='sdq' bus='usb'`, `readonly`, `shareable`.
- Dependencies: USB mass-storage device model support.
- Integration role: Bus-specific attach test outside PCI/SCSI defaults.
- Risks/study notes: Device naming (`sdq`) may be arbitrary; key check is bus semantics.

### `sources/virtualization-containers/libvirt/tests/qemuhotplugtestdevices/qemuhotplug-disk-virtio.xml`
- Purpose: Generic virtio disk hotplug fixture.
- Important symbols/config: `target dev='vde' bus='virtio'`, `readonly`, `shareable`.
- Dependencies: Virtio-blk attach support.
- Integration role: Baseline virtio disk case for many compare tests.
- Risks/study notes: No address element means implicit PCI/CCW selection depends on machine type.

### `sources/virtualization-containers/libvirt/tests/qemuhotplugtestdevices/qemuhotplug-graphics-spice-listen-network-password.xml`
- Purpose: SPICE graphics config with network listen and password/time constraints.
- Important symbols/config: `type='spice'`, `listen type='network' network='vdsm-rhevm'`, `passwd`, `passwdValidTo`, many secure channels.
- Dependencies: SPICE support and network resolution for named libvirt network.
- Integration role: Rich graphics hotplug/update fixture covering auth + channel security.
- Risks/study notes: Timestamp is historical/fixed; expiry handling is likely part of regression surface.

### `sources/virtualization-containers/libvirt/tests/qemuhotplugtestdevices/qemuhotplug-graphics-spice-listen.xml`
- Purpose: SPICE fixture with explicit listen address and mixed channel security.
- Important symbols/config: `autoport='no'`, `listen='192.168.0.1'`, `defaultMode='secure'`, channel `main secure`, `inputs insecure`, compression/clipboard knobs.
- Dependencies: SPICE option translation to QEMU arguments.
- Integration role: Tests mapping of detailed graphics sub-options.
- Risks/study notes: Mixed secure/insecure channels are policy-sensitive and easy to regress.

### `sources/virtualization-containers/libvirt/tests/qemuhotplugtestdevices/qemuhotplug-graphics-spice-nochange.xml`
- Purpose: “No-change” SPICE baseline at loopback address.
- Important symbols/config: Similar to previous file but `127.0.0.1`.
- Dependencies: Same SPICE config path.
- Integration role: Control fixture for update logic that should preserve existing config.
- Risks/study notes: Small address-only differences are useful for exact-diff tests.

### `sources/virtualization-containers/libvirt/tests/qemuhotplugtestdevices/qemuhotplug-graphics-spice-timeout-nochange.xml`
- Purpose: Compact SPICE password timeout fixture intended for no-change scenario.
- Important symbols/config: `passwd='sercet'`, `passwdValidTo='2011-05-31T16:11:22'`, `connected='disconnect'`.
- Dependencies: SPICE password validity parsing.
- Integration role: Regression input for preserving existing (possibly malformed) values.
- Risks/study notes: `sercet` typo appears intentional; avoid auto-correction in normalization paths.

### `sources/virtualization-containers/libvirt/tests/qemuhotplugtestdevices/qemuhotplug-graphics-spice-timeout-password.xml`
- Purpose: SPICE timeout/password update variant.
- Important symbols/config: `passwd='secret'`, `passwdValidTo='2013-05-31T16:11:22'`.
- Dependencies: Password/time update handling.
- Integration role: Pair with `-timeout-nochange` to verify mutation behavior.
- Risks/study notes: Date and secret delta likely the asserted change surface.

### `sources/virtualization-containers/libvirt/tests/qemuhotplugtestdevices/qemuhotplug-guestfwd.xml`
- Purpose: Guestfwd channel definition for forwarding guest traffic.
- Important symbols/config: `channel type='unix'`, bind path `/tmp/guestfwd`, `target type='guestfwd' address='10.0.2.1' port='4600'`.
- Dependencies: Chardev channel support and guestfwd backend.
- Integration role: Non-virtio channel hotplug path coverage.
- Risks/study notes: `/tmp` path can be environment-sensitive if tests ever execute side effects.

### `sources/virtualization-containers/libvirt/tests/qemuhotplugtestdevices/qemuhotplug-hostdev-pci.xml`
- Purpose: PCI host device passthrough hotplug fixture.
- Important symbols/config: `<hostdev ... type='pci' managed='yes'>`, BDF `0000:06:12.2`.
- Dependencies: VFIO/hostdev assignment stack and managed detach/reattach flow.
- Integration role: Direct host PCI attach case.
- Risks/study notes: Real hardware not required for XML tests, but capability gating often applies.

### `sources/virtualization-containers/libvirt/tests/qemuhotplugtestdevices/qemuhotplug-input-evdev.xml`
- Purpose: Evdev input passthrough device fixture.
- Important symbols/config: `input type='evdev'`, source `/dev/input/event1234`, `grab='all'`, `repeat='on'`, `grabToggle='ctrl-ctrl'`.
- Dependencies: Evdev input backend support.
- Integration role: Input-device hotplug/update coverage.
- Risks/study notes: Device path is placeholder; check parser validates options not existence.

### `sources/virtualization-containers/libvirt/tests/qemuhotplugtestdevices/qemuhotplug-interface-hostdev.xml`
- Purpose: Network interface defined as hostdev PCI passthrough.
- Important symbols/config: `interface type='hostdev' managed='yes'`, same PCI BDF, explicit MAC.
- Dependencies: Hostdev NIC passthrough support.
- Integration role: Network-specific wrapper around hostdev semantics.
- Risks/study notes: Must keep hostdev and interface schema handling consistent.

### `sources/virtualization-containers/libvirt/tests/qemuhotplugtestdevices/qemuhotplug-interface-network-hostdev.xml`
- Purpose: Interface attached to a libvirt network that brokers hostdev behavior.
- Important symbols/config: `type='network'`, `source network='hostdev;plug-hostdev-pci'`.
- Dependencies: Libvirt virtual network definitions and network driver parsing.
- Integration role: Tests indirect hostdev via network abstraction.
- Risks/study notes: Semicolon-delimited network name is unusual and likely intentional edge input.

### `sources/virtualization-containers/libvirt/tests/qemuhotplugtestdevices/qemuhotplug-interface-vdpa.xml`
- Purpose: vDPA-backed interface hotplug fixture.
- Important symbols/config: `interface type='vdpa'`, source device `/dev/vhost-vdpa-0`, MAC.
- Dependencies: vDPA support in libvirt/QEMU and host device node semantics.
- Integration role: Covers newer datapath class versus tap/macvtap/hostdev.
- Risks/study notes: Capability checks may skip on unsupported hosts; XML parsing remains valuable.

### `sources/virtualization-containers/libvirt/tests/qemuhotplugtestdevices/qemuhotplug-ivshmem-doorbell-detach.xml`
- Purpose: Full ivshmem-doorbell definition used for detach/expected-state checks.
- Important symbols/config: `model type='ivshmem-doorbell'`, server socket path, `<msi ioeventfd='on'/>`, alias, PCI address.
- Dependencies: IVSHMEM device model and PCI addressing support.
- Integration role: Expected post-attach materialized form for doorbell mode.
- Risks/study notes: Explicit alias/address make comparisons strict; socket path is environment-bound.

### `sources/virtualization-containers/libvirt/tests/qemuhotplugtestdevices/qemuhotplug-ivshmem-doorbell.xml`
- Purpose: Minimal ivshmem-doorbell attach request.
- Important symbols/config: `server` present but empty (`<server/>`), no alias/address.
- Dependencies: Default expansion logic for ivshmem server and placement.
- Integration role: Input side of minimal-to-materialized transform tested against detach/full form.
- Risks/study notes: Empty server element semantics are easy to mishandle in serializers.

### `sources/virtualization-containers/libvirt/tests/qemuhotplugtestdevices/qemuhotplug-ivshmem-plain-detach.xml`
- Purpose: Fully materialized ivshmem-plain device for detach/compare.
- Important symbols/config: `role='peer'`, `size unit='M'>4`, alias `shmem0`, explicit PCI address.
- Dependencies: ivshmem-plain defaults and PCI assignment.
- Integration role: Expected resolved config after attach.
- Risks/study notes: Size defaulting vs explicit size is a key behavior boundary.

### `sources/virtualization-containers/libvirt/tests/qemuhotplugtestdevices/qemuhotplug-ivshmem-plain.xml`
- Purpose: Minimal ivshmem-plain attach input.
- Important symbols/config: `name='shmem0' role='peer'`, `model type='ivshmem-plain'`.
- Dependencies: Libvirt defaulting for size/address/alias.
- Integration role: Input fixture paired with `-plain-detach`.
- Risks/study notes: Good target for studying default size policy in this test suite.

### `sources/virtualization-containers/libvirt/tests/qemuhotplugtestdevices/qemuhotplug-qemu-agent-detach.xml`
- Purpose: Materialized guest agent channel config for detach/assert.
- Important symbols/config: unix source path under `/var/run/libvirt/qemu/channel/...`, target `org.qemu.guest_agent.0`, virtio-serial address port 1.
- Dependencies: Virtio-serial channel addressing rules.
- Integration role: Expected concrete form after attach.
- Risks/study notes: Path embeds domain-specific segment (`7-hotplug`), so fixture is intentionally static.

### `sources/virtualization-containers/libvirt/tests/qemuhotplugtestdevices/qemuhotplug-qemu-agent.xml`
- Purpose: Minimal guest agent channel attach input.
- Important symbols/config: `<source mode='bind'/>` without path, same target and address.
- Dependencies: Auto path generation for agent channel socket.
- Integration role: Input counterpart to `-detach` resolved state.
- Risks/study notes: Validates that absence of `path` triggers deterministic generation.

### `sources/virtualization-containers/libvirt/tests/qemuhotplugtestdevices/qemuhotplug-watchdog-full.xml`
- Purpose: Fully specified watchdog device fixture.
- Important symbols/config: `model='i6300esb' action='poweroff'`, alias `watchdog0`, explicit PCI address.
- Dependencies: Watchdog device model support and PCI placement.
- Integration role: Expected enriched form for attach/detach comparisons.
- Risks/study notes: Alias/address stability matters for idempotent updates.

### `sources/virtualization-containers/libvirt/tests/qemuhotplugtestdevices/qemuhotplug-watchdog-reset.xml`
- Purpose: Watchdog with alternate action behavior.
- Important symbols/config: `action='reset'`.
- Dependencies: Watchdog action enum parsing.
- Integration role: Behavior variant coverage vs default/poweroff fixtures.
- Risks/study notes: Useful for validating action-only deltas without alias/address noise.

### `sources/virtualization-containers/libvirt/tests/qemuhotplugtestdevices/qemuhotplug-watchdog-user-alias-full.xml`
- Purpose: Full watchdog config preserving user-provided alias.
- Important symbols/config: alias `ua-UserWatchdog`, PCI address, `action='poweroff'`.
- Dependencies: Alias validation/preservation logic.
- Integration role: Ensures user alias survives canonicalization/materialization.
- Risks/study notes: Prefix `ua-` likely carries semantic meaning in alias handling tests.

### `sources/virtualization-containers/libvirt/tests/qemuhotplugtestdevices/qemuhotplug-watchdog-user-alias.xml`
- Purpose: Minimal watchdog with explicit user alias.
- Important symbols/config: alias only (`ua-UserWatchdog`) plus model/action.
- Dependencies: Auto address assignment with user alias retention.
- Integration role: Input side paired with `-user-alias-full`.
- Risks/study notes: Quoting style differs (`"`), useful for serializer/parser tolerance checks.

### `sources/virtualization-containers/libvirt/tests/qemuhotplugtestdevices/qemuhotplug-watchdog.xml`
- Purpose: Minimal baseline watchdog hotplug fixture.
- Important symbols/config: `model='i6300esb' action='poweroff'` only.
- Dependencies: Default alias/address generation paths.
- Integration role: Simplest watchdog attach case used as control.
- Risks/study notes: Good starting point for tracing how libvirt enriches minimal watchdog XML.

