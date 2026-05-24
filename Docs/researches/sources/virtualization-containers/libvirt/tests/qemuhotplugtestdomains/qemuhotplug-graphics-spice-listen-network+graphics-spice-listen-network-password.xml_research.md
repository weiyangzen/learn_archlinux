# Research: sources/virtualization-containers/libvirt/tests/qemuhotplugtestdomains/qemuhotplug-graphics-spice-listen-network+graphics-spice-listen-network-password.xml

Source group: `group-029785-5d63be7d16ec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `qemuhotplug-base+qemu-agent-detach.xml`
- Purpose: Post-detach state fixture for guest-agent channel hot-unplug on x86 `pc`.
- Important symbols/configuration: `channel0` (`target name='org.qemu.guest_agent.0'`) remains defined here with libvirt channel path under `/var/lib/libvirt/qemu/channel/7-hotplug/...`; static PCI layout and `virtio-serial0`.
- Dependencies: QEMU guest agent virtio-serial plumbing; filesystem socket path conventions.
- Integration role: Regression reference for detach behavior and path normalization handling.
- Risks/study notes: Path form (`7-hotplug`) differs from other fixtures (`domain-7-hotplug` / `/var/run/...`), so tests are sensitive to runtime path generator differences.

### `qemuhotplug-base+qemu-agent.xml`
- Purpose: Baseline hotplug fixture with guest-agent channel attached.
- Important symbols/configuration: `channel0` on `virtio-serial` port `1`; socket at `/var/lib/libvirt/qemu/channel/domain-7-hotplug/...`.
- Dependencies: virtio-serial controller and agent socket lifecycle.
- Integration role: Input/expected XML for agent attach/normalize tests.
- Risks/study notes: Small path-string differences across fixtures can trigger false diffs if canonicalization rules change.

### `qemuhotplug-base-ccw-live+ccw-virtio.xml`
- Purpose: s390x live-domain state after adding one CCW virtio disk.
- Important symbols/configuration: `arch='s390x' machine='s390-ccw-virtio'`; disk `virtio-disk4` with `address type='ccw' devno='0x0000'`; zPCI metadata on PCI controllers.
- Dependencies: s390 CCW addressing and QEMU s390x device model.
- Integration role: Validates CCW disk hotplug addressing and controller coexistence.
- Risks/study notes: CCW `devno` uniqueness is critical; mixed CCW/zPCI address spaces must stay consistent.

### `qemuhotplug-base-ccw-live-with-2-ccw-virtio+ccw-virtio-1-explicit.xml`
- Purpose: s390x fixture with two CCW virtio disks where second disk addressing is explicit.
- Important symbols/configuration: Two disks at `devno 0x0000` and `0x0001`; targets `vde` and `hda`; no `<cpu>` block in this variant.
- Dependencies: CCW allocator behavior when explicit addresses are supplied.
- Integration role: Tests explicit-address attach behavior and resulting ordering.
- Risks/study notes: Device target names and CCW devno ordering can diverge; tests should rely on addresses, not lexical order.

### `qemuhotplug-base-ccw-live-with-2-ccw-virtio+ccw-virtio-1-reverse.xml`
- Purpose: s390x two-disk state with reverse insertion/order characteristics.
- Important symbols/configuration: Disks `virtio-disk0` (`devno 0x0001`) and `virtio-disk1` (`devno 0x0000`), with `index='1'/'2'`.
- Dependencies: Hotplug sorting/canonicalization logic for CCW disks.
- Integration role: Detects ordering regressions after attach operations.
- Risks/study notes: Reverse order is intentional; canonical output rules must be deterministic.

### `qemuhotplug-base-ccw-live-with-2-ccw-virtio.xml`
- Purpose: s390x baseline extended to include a second CCW virtio disk.
- Important symbols/configuration: One disk shown (`virtio-disk0`, `devno 0x0001`) plus CCW-capable platform controllers and zPCI IDs.
- Dependencies: s390x machine defaults and CPU `host-model`.
- Integration role: Intermediate expected state for multi-step disk hotplug tests.
- Risks/study notes: Filename implies two disks; fixture content may represent stepwise state, so test harness pairing matters.

### `qemuhotplug-base-ccw-live-with-ccw-virtio+ccw-virtio-2-explicit.xml`
- Purpose: s390x state with existing CCW disk plus explicitly attached second CCW disk.
- Important symbols/configuration: `virtio-disk0` (`devno 0x0001`) and `virtio-disk4` (`devno 0x0000`); second disk lacks `backingStore` in this variant.
- Dependencies: Explicit CCW addressing and parser tolerance for minor disk XML shape differences.
- Integration role: Verifies second-disk hotplug and explicit devno assignment.
- Risks/study notes: Inconsistent subelements (`backingStore` presence) may surface normalization differences.

### `qemuhotplug-base-ccw-live-with-ccw-virtio+ccw-virtio-2.xml`
- Purpose: Same scenario as above without explicit naming in filename semantics.
- Important symbols/configuration: Two CCW disks, same `devno` pair (`0x0001`, `0x0000`), same controller topology.
- Dependencies: CCW address conflict checks.
- Integration role: Expected output for non-explicit attach path.
- Risks/study notes: Very close to `...-2-explicit`; easy to mis-wire expected file in tests.

### `qemuhotplug-base-ccw-live-with-ccw-virtio.xml`
- Purpose: s390x base plus single attached CCW virtio disk.
- Important symbols/configuration: Added `virtio-disk4` at `devno 0x0000`; `panic model='s390'`.
- Dependencies: s390 panic device and CCW bus support.
- Integration role: Baseline-plus-one for attach/detach CCW scenarios.
- Risks/study notes: No disk `index` attribute here unlike other variants; normalization behavior may differ.

### `qemuhotplug-base-ccw-live.xml`
- Purpose: Core s390x live baseline with no extra disks.
- Important symbols/configuration: `model='none'` USB controller, virtio-scsi and virtio-serial with zPCI tags, `panic model='s390'`.
- Dependencies: QEMU s390-ccw-virtio platform.
- Integration role: Starting point for CCW hotplug delta fixtures.
- Risks/study notes: Serves as reference for architectural differences from x86 hotplug flows.

### `qemuhotplug-base-live+cdrom-scsi.xml`
- Purpose: x86 live state after attaching SCSI CD-ROM.
- Important symbols/configuration: `device='cdrom'`, `target bus='scsi' unit='4'`, alias `scsi0-0-0-4`.
- Dependencies: `virtio-scsi` controller presence.
- Integration role: Validates optical-media hotplug on SCSI bus.
- Risks/study notes: Unit/target addressing constraints on SCSI bus are a common collision point.

### `qemuhotplug-base-live+cdrom-usb.xml`
- Purpose: x86 live state with USB CD-ROM hotplug.
- Important symbols/configuration: `model='usb-bot'`, `target bus='usb'`, `address type='usb' port='1'`.
- Dependencies: USB controller (`piix3-uhci`) and USB mass-storage emulation.
- Integration role: Tests USB optical attachment semantics.
- Risks/study notes: USB model selection (`usb-bot`) affects generated QEMU CLI and guest behavior.

### `qemuhotplug-base-live+disk-scsi-multipath.xml`
- Purpose: Fixture for SCSI LUN hotplug with persistent reservations/multipath semantics.
- Important symbols/configuration: `device='lun'`, block source `/dev/mapper/virt`, `<reservations managed='yes'>` with `pr-helper` Unix socket.
- Dependencies: PR-helper socket path and SCSI reservation support in QEMU/libvirt.
- Integration role: Regression coverage for multipath + reservations XML mapping.
- Risks/study notes: External helper socket lifecycle is fragile; path correctness is mandatory.

### `qemuhotplug-base-live+disk-scsi-wwn+disk-scsi-duplicate-wwn.xml`
- Purpose: Two SCSI disks intentionally sharing same WWN.
- Important symbols/configuration: Both disks use `wwn 0x5000c50015ea71aa`; units `5` and `6`.
- Dependencies: WWN uniqueness validation logic.
- Integration role: Negative/edge-case expected state for duplicate WWN handling.
- Risks/study notes: Whether duplicate WWN is rejected or preserved depends on test intent; this file likely asserts conflict behavior.

### `qemuhotplug-base-live+disk-scsi-wwn.xml`
- Purpose: Single SCSI disk hotplug with explicit WWN.
- Important symbols/configuration: Disk alias `scsi0-0-0-5`, `wwn 0x5000c50015ea71aa`.
- Dependencies: SCSI disk metadata support and WWN propagation.
- Integration role: Baseline for WWN validation tests.
- Risks/study notes: Compare against duplicate-WWN fixture to identify validation boundaries.

### `qemuhotplug-base-live+disk-scsi.xml`
- Purpose: Basic SCSI disk hotplug expected state.
- Important symbols/configuration: Readonly/shareable SCSI disk at unit `5`; `virtio-scsi` controller required.
- Dependencies: SCSI controller and drive address allocator.
- Integration role: Common reference for standard disk attach logic.
- Risks/study notes: Alias naming (`scsi0-0-0-5`) is auto-derived and often changes if allocator rules shift.

### `qemuhotplug-base-live+disk-usb.xml`
- Purpose: USB storage disk hotplug state.
- Important symbols/configuration: `model='usb-storage'`, target `sdq` on USB, alias `usb-disk16`.
- Dependencies: USB mass storage backend and USB topology mapping.
- Integration role: Covers non-PCI disk attach path.
- Risks/study notes: USB disk naming inside guest can be unstable; tests should focus on XML addressing.

### `qemuhotplug-base-live+disk-virtio.xml`
- Purpose: Virtio-blk disk hotplug state on x86.
- Important symbols/configuration: `target dev='vde' bus='virtio'`, explicit PCI address slot `0x02`.
- Dependencies: Free PCI slot management and virtio-blk model.
- Integration role: Baseline for PCI-based disk attach flow.
- Risks/study notes: Slot conflicts with other hotplugged PCI devices are a common regression vector.

### `qemuhotplug-base-live+guestfwd.xml`
- Purpose: Adds guestfwd channel forwarding rule.
- Important symbols/configuration: `channel type='unix'` with `target type='guestfwd' address='10.0.2.1' port='4600'`.
- Dependencies: QEMU user-net guestfwd support and Unix socket endpoint.
- Integration role: Validates non-virtio channel device serialization.
- Risks/study notes: guestfwd is niche; parser/formatter regressions are easy to miss without this fixture.

### `qemuhotplug-base-live+hostdev-pci.xml`
- Purpose: PCI passthrough host device hotplug state.
- Important symbols/configuration: `<hostdev type='pci' managed='yes'>`, VFIO driver, source BDF `0000:06:12.2`, guest slot `0x02`.
- Dependencies: VFIO, IOMMU setup assumptions, libvirt hostdev XML handling.
- Integration role: Core hostdev attach regression case.
- Risks/study notes: Real runtime requires host capability; fixture mainly checks XML and address assignment.

### `qemuhotplug-base-live+input-evdev.xml`
- Purpose: Adds evdev input passthrough device.
- Important symbols/configuration: `<input type='evdev'>` with `grab='all'`, `grabToggle='ctrl-ctrl'`, `repeat='on'`.
- Dependencies: Host `/dev/input/event*` access and evdev backend.
- Integration role: Tests hotplug/serialization of host input passthrough.
- Risks/study notes: Host path is environment-specific; tests should avoid runtime dependency unless mocked.

### `qemuhotplug-base-live+interface-hostdev.xml`
- Purpose: Network interface backed by PCI hostdev (VFIO) hotplug.
- Important symbols/configuration: `<interface type='hostdev' managed='yes'>`, MAC set, source PCI address, guest PCI address.
- Dependencies: VFIO NIC passthrough support.
- Integration role: Verifies interface-specific hostdev schema vs raw `<hostdev>`.
- Risks/study notes: Same alias `hostdev0` used in multiple contexts; ensure test disambiguation by element type.

### `qemuhotplug-base-live+interface-network-hostdev.xml`
- Purpose: Similar hostdev network interface fixture with different MAC/value set.
- Important symbols/configuration: Same structural fields as previous; source BDF identical.
- Dependencies: Same VFIO host NIC passthrough path.
- Integration role: Likely variant for network-origin attach workflow coverage.
- Risks/study notes: Near-duplicate fixture increases maintenance overhead; diff is mostly metadata.

### `qemuhotplug-base-live+interface-vdpa.xml`
- Purpose: vDPA network interface hotplug state.
- Important symbols/configuration: `<interface type='vdpa'>`, source `/dev/vhost-vdpa-0`, model `virtio`.
- Dependencies: Kernel vDPA device node and virtio-net front-end support.
- Integration role: Covers newer datapath type beyond bridge/network/hostdev.
- Risks/study notes: Host capability gating is strict; XML-only tests should isolate from runtime availability.

### `qemuhotplug-base-live+ivshmem-doorbell-detach.xml`
- Purpose: Post-detach state for ivshmem-doorbell removal.
- Important symbols/configuration: Retains only `shmem0` (`ivshmem-plain`), no `ivshmem-doorbell` device.
- Dependencies: ivshmem device model serialization.
- Integration role: Expected output after hot-unplug of doorbell shared-memory device.
- Risks/study notes: Device ordering and alias retention around shmem devices can regress quietly.

### `qemuhotplug-base-live+ivshmem-doorbell.xml`
- Purpose: State with both plain and doorbell ivshmem devices attached.
- Important symbols/configuration: `shmem0` (`ivshmem-plain`, size 4M) and `shmem1` (`ivshmem-doorbell`, server socket, `msi ioeventfd='on'`).
- Dependencies: ivshmem server socket path and MSI/eventfd support.
- Integration role: Full attach-case for ivshmem-doorbell feature.
- Risks/study notes: Doorbell mode has extra transport requirements; socket path management is critical.

### `qemuhotplug-base-live+ivshmem-plain-detach.xml`
- Purpose: Post-detach baseline after removing ivshmem-plain.
- Important symbols/configuration: No `<shmem>` elements remain.
- Dependencies: Correct cleanup of shmem device state.
- Integration role: Confirms detach removes all shmem-specific XML.
- Risks/study notes: Compare with `+ivshmem-plain.xml` to ensure no orphan aliases/slots remain.

### `qemuhotplug-base-live+ivshmem-plain.xml`
- Purpose: Attach-case for plain ivshmem shared memory.
- Important symbols/configuration: `<shmem name='shmem0' role='peer'>`, `model='ivshmem-plain'`, `size 4M`, PCI slot `0x02`.
- Dependencies: ivshmem-plain QEMU device support.
- Integration role: Baseline for shmem attach and detach test pair.
- Risks/study notes: PCI slot overlap with other hotplug classes is possible in combined scenarios.

### `qemuhotplug-base-live+qemu-agent-detach.xml`
- Purpose: Guest-agent channel fixture for detach path in live-domain naming conventions.
- Important symbols/configuration: Channel socket path under `/var/run/libvirt/qemu/channel/7-hotplug/...`; minimal baseline (no explicit CPU model block).
- Dependencies: qemu-ga channel path generator for `/var/run`.
- Integration role: Detach expectation variant contrasted with attach fixture.
- Risks/study notes: `/var/run` vs `/var/lib` path differences are intentional test vectors.

### `qemuhotplug-base-live+qemu-agent.xml`
- Purpose: Live-domain attach state for qemu guest agent channel.
- Important symbols/configuration: `channel0` on virtio-serial, CPU model `qemu64`, audio device present.
- Dependencies: virtio-serial and qemu-ga channel endpoint.
- Integration role: Main reference for qemu-agent hotplug on x86 live base.
- Risks/study notes: Close to non-live/base variants; mixing expected files can produce subtle failures.

### `qemuhotplug-base-live+watchdog+watchdog-reset.xml`
- Purpose: Watchdog-related hotplug scenario (with action variant coverage).
- Important symbols/configuration: `watchdog model='i6300esb' action='poweroff'`, PCI slot `0x02`.
- Dependencies: i6300esb emulation and watchdog action policy parsing.
- Integration role: Part of watchdog attach/update regression set.
- Risks/study notes: Filename mentions `watchdog-reset` but XML shows `poweroff`; test likely checks transition/nochange semantics.

### `qemuhotplug-base-live+watchdog-user-alias.xml`
- Purpose: Watchdog with user-provided alias.
- Important symbols/configuration: Alias `ua-UserWatchdog` instead of autogenerated `watchdog0`.
- Dependencies: Alias preservation logic in parse/format and hotplug update paths.
- Integration role: Ensures user alias survives transformations.
- Risks/study notes: Alias rewriting bugs are common in canonicalization code.

### `qemuhotplug-base-live+watchdog.xml`
- Purpose: Standard watchdog attach state.
- Important symbols/configuration: `i6300esb` watchdog, action `poweroff`, alias `watchdog0`.
- Dependencies: Watchdog device support.
- Integration role: Baseline for alias/reset variants.
- Risks/study notes: Must stay consistent with sibling watchdog fixtures to isolate intended deltas.

### `qemuhotplug-base-live.xml`
- Purpose: Canonical x86 live baseline fixture for many hotplug tests.
- Important symbols/configuration: Minimal controllers (`usb/ide/scsi/pci/virtio-serial`), ps2 inputs, `audio type='none'`, no extra devices.
- Dependencies: Standard qemu-system-x86_64 machine layout assumptions.
- Integration role: Root starting point for additive `+...` fixtures.
- Risks/study notes: Any baseline change cascades to many expected XML files.

### `qemuhotplug-base-with-scsi-controller-live+disk-scsi-2.xml`
- Purpose: Attach SCSI disk to a specific non-default SCSI controller index (`3`).
- Important symbols/configuration: Drive address `controller='3' bus='0' target='5' unit='7'`; four SCSI controllers exist.
- Dependencies: Multi-controller SCSI addressing and controller index mapping.
- Integration role: Validates attach logic when explicit controller and target coordinates are used.
- Risks/study notes: High chance of off-by-one/controller-selection bugs.

### `qemuhotplug-base-with-scsi-controller-live.xml`
- Purpose: Baseline with four predefined LSI Logic SCSI controllers.
- Important symbols/configuration: Controllers `scsi0..scsi3` on PCI slots `0x02..0x05`.
- Dependencies: LSI controller model support.
- Integration role: Setup fixture for targeted SCSI disk hotplug tests.
- Risks/study notes: Different controller model (`lsilogic` vs `virtio-scsi`) affects valid addressing behavior.

### `qemuhotplug-base-without-scsi-controller-live+disk-scsi-2.xml`
- Purpose: Result state after adding disk that references controller `3` on a formerly “without scsi controller” baseline variant.
- Important symbols/configuration: Disk alias `scsi3-0-6`, drive address `controller='3' unit='6'`; resulting XML includes four `lsilogic` controllers.
- Dependencies: Auto-controller creation/injection behavior.
- Integration role: Tests that attach can materialize required SCSI controller topology.
- Risks/study notes: Filename can mislead; expected output includes controllers, so pairing with input fixture is essential.

### `qemuhotplug-base-without-scsi-controller-live.xml`
- Purpose: Sparse live baseline without SCSI controllers.
- Important symbols/configuration: Only USB + PCI root + PS2 input + `memballoon none`.
- Dependencies: Hotplug code path that must allocate missing buses/controllers.
- Integration role: Negative/initial state for controller auto-add tests.
- Risks/study notes: Minimal topology stresses defaults and backward-compat heuristics.

### `qemuhotplug-console-compat-2-live+console-virtio.xml`
- Purpose: Compatibility fixture adding virtio console to an older-style rich domain.
- Important symbols/configuration: Existing ISA serials plus new `<console type='pty'><target type='virtio' port='1'/>`; also has qemu-ga channel on same virtio-serial controller.
- Dependencies: Console/serial compatibility rules and virtio-serial port allocation.
- Integration role: Verifies co-existence of legacy serial console and additional virtio console.
- Risks/study notes: Alias overlap (`serial0`) and port conflicts are key regression areas.

### `qemuhotplug-console-compat-2-live.xml`
- Purpose: Pre-attach baseline for console compatibility scenario.
- Important symbols/configuration: Multiple ISA serial devices, one serial console, virtio-serial controller, guest-agent channel.
- Dependencies: Legacy device modeling and console mapping semantics.
- Integration role: Source state for adding virtio console in sibling fixture.
- Risks/study notes: Dense device set makes deterministic ordering important for stable expected XML.

### `qemuhotplug-disk-cdrom+disk-cdrom-nochange.xml`
- Purpose: No-change expected state for CD-ROM disk update operation.
- Important symbols/configuration: IDE disk + IDE CD-ROM (`hdc`) unchanged, classic `qemu` (not `kvm`) domain type.
- Dependencies: IDE disk XML handling.
- Integration role: Asserts operation is idempotent/no-op.
- Risks/study notes: Identical to paired input by design; useful for catching accidental rewrite noise.

### `qemuhotplug-disk-cdrom.xml`
- Purpose: Baseline for CD-ROM hotplug/update nochange test.
- Important symbols/configuration: Same IDE primary disk and readonly ISO CD-ROM.
- Dependencies: IDE controller and CD-ROM media semantics.
- Integration role: Input side of nochange comparison.
- Risks/study notes: Since content mirrors nochange fixture, test harness correctness is the differentiator.

### `qemuhotplug-graphics-spice+graphics-spice-nochange.xml`
- Purpose: No-change/steady-state fixture for SPICE graphics configuration.
- Important symbols/configuration: SPICE graphics with secure/insecure channel mix, qxl dual video, `audio type='spice'`.
- Dependencies: SPICE device schema and qxl video model.
- Integration role: Ensures graphics update operation leaves XML untouched when equivalent.
- Risks/study notes: Many sub-options (`image/jpeg/zlib/clipboard/filetransfer`) can be dropped by buggy normalizers.

### `qemuhotplug-graphics-spice-listen-network+graphics-spice-listen-network-password.xml`
- Purpose: Variant reflecting password/listen-network update for SPICE.
- Important symbols/configuration: `listen type='network' network='vdsm-rhevm'`, `passwd='password2'`, `passwdValidTo` timestamp, secure channels.
- Dependencies: SPICE auth fields and network listen object support.
- Integration role: Tests mutable graphics auth properties on existing SPICE setup.
- Risks/study notes: Timestamp formatting and password redaction behavior can affect round-trip equality.

### `qemuhotplug-graphics-spice-listen-network.xml`
- Purpose: Base SPICE listen-on-network fixture before password change.
- Important symbols/configuration: `type='spice'`, network listen, `passwd='password'`, two qxl video models with differing VRAM.
- Dependencies: Legacy compact XML style handling.
- Integration role: Input for listen-network/password mutation tests.
- Risks/study notes: Sparse metadata (few aliases) can expose auto-generated naming differences in output.

### `qemuhotplug-graphics-spice-timeout+graphics-spice-timeout-nochange.xml`
- Purpose: No-change state for SPICE password-timeout scenario.
- Important symbols/configuration: SPICE graphics with `passwd='sercet'` (intentional typo) and old `passwdValidTo` date.
- Dependencies: Timeout/password field parsing fidelity.
- Integration role: Confirms no-op operations preserve existing (even odd) values.
- Risks/study notes: Misspelled password string is likely deliberate; normalizers must not “correct” user data.

### `qemuhotplug-graphics-spice-timeout+graphics-spice-timeout-password.xml`
- Purpose: Updated state after SPICE password/timeout change.
- Important symbols/configuration: Password becomes `secret`; `passwdValidTo` updated to `2013-05-31T16:11:22`.
- Dependencies: Graphics device update path.
- Integration role: Expected output for successful auth update.
- Risks/study notes: Temporal fields are string-compared; timezone/format canonicalization must be stable.

### `qemuhotplug-graphics-spice-timeout.xml`
- Purpose: Baseline before password-timeout update.
- Important symbols/configuration: Similar to nochange fixture with old `passwdValidTo` and `passwd='sercet'`.
- Dependencies: SPICE graphics serialization on more complex VM config.
- Integration role: Input side for timeout/password mutation tests.
- Risks/study notes: Large CPU feature list means unrelated formatting changes can cause noisy diffs.

### `qemuhotplug-graphics-spice.xml`
- Purpose: Core SPICE graphics baseline for hotplug/update tests.
- Important symbols/configuration: `port=5903`, `tlsPort=5904`, `defaultMode='secure'`, dual qxl video, spice audio.
- Dependencies: SPICE + qxl support.
- Integration role: Base reference for `graphics-spice-nochange` and related diffs.
- Risks/study notes: Channel security-mode mix (`main secure`, `inputs insecure`) is a subtle policy test point.

### `qemuhotplug-pseries-base-live+hostdev-pci.xml`
- Purpose: pSeries (ppc64) baseline plus PCI hostdev passthrough.
- Important symbols/configuration: Two `spapr-pci-host-bridge` roots, POWER9 CPU model, hostdev placed on bus `0x01`.
- Dependencies: pseries/spapr PCI topology and VFIO hostdev support on PPC.
- Integration role: Architecture-specific hostdev hotplug regression case.
- Risks/study notes: Bus placement differs from x86 expectations; tests must respect multi-PHB topology.

### `qemuhotplug-pseries-base-live.xml`
- Purpose: pSeries live baseline without hostdev.
- Important symbols/configuration: `arch='ppc64' machine='pseries'`, POWER9 CPU, dual spapr PCI host bridges, USB OHCI input devices, `panic model='pseries'`.
- Dependencies: QEMU pseries machine model.
- Integration role: Starting point for pSeries hotplug deltas.
- Risks/study notes: Serves as portability guard so x86-centric assumptions do not leak into PPC hotplug logic.

