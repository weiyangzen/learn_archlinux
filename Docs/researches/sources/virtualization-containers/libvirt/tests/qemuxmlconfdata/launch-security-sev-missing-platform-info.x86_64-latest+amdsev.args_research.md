# Research: sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/launch-security-sev-missing-platform-info.x86_64-latest+amdsev.args

Source group: `group-029810-cff760e90bbc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/iommu-smmuv3-pci-bus-single.xml`
- Purpose/role: input XML for aarch64 `virt` validating SMMUv3 bound to a single PCI expander bus.
- Symbols/deps/integration/risks/study: `iommu model='smmuv3'` + `driver pciBus='1'`, `pxb-pcie` buses 252/248, root ports/chassis wiring; depends on QEMU `arm-smmuv3`; risk is bus-mapping drift when topology changes.

### `.../iommu-smmuv3-pci-bus.aarch64-latest.args`
- Purpose/role: expected QEMU CLI translation for multi-bus SMMUv3 case.
- Symbols/deps/integration/risks/study: shows two `-device arm-smmuv3` (`primary-bus` `pci.1` and `pci.2`) created from XML; validates libvirt expansion behavior; risk is mismatch between `pciBus` semantics and generated `primary-bus`.

### `.../iommu-smmuv3-pci-bus.aarch64-latest.xml`
- Purpose/role: normalized post-parse XML for multi-bus SMMUv3 scenario.
- Symbols/deps/integration/risks/study: includes defaults (`boot`, `audio`, GIC, controllers) and two `<iommu>` entries; confirms canonicalization inserts split IOMMUs per bus; risk: tests may fail if defaults/canonical ordering change.

### `.../iommu-smmuv3-pci-bus.xml`
- Purpose/role: source XML explicitly declaring two SMMUv3 PCI bus bindings.
- Symbols/deps/integration/risks/study: `<iommu ... pciBus='1'/>` + `pciBus='2'`; integrates with pxb/root-port topology and two virtio-rng devices; risk: fragile if bus indexes are renumbered.

### `.../iommu-smmuv3.aarch64-latest.args`
- Purpose/role: expected CLI for global SMMUv3 (machine-level) case.
- Symbols/deps/integration/risks/study: uses `-machine ... iommu=smmuv3` (not per-device `arm-smmuv3`); validates mapping of simple `<iommu model='smmuv3'/>`; dependency is QEMU virt machine iommu knob.

### `.../iommu-smmuv3.aarch64-latest.xml`
- Purpose/role: normalized XML for global SMMUv3.
- Symbols/deps/integration/risks/study: minimal device set + `<iommu model='smmuv3'/>`; asserts canonical defaults and no extra PCI-bus-specific IOMMU nodes.

### `.../iommu-smmuv3.xml`
- Purpose/role: minimal input defining SMMUv3 on aarch64 virt.
- Symbols/deps/integration/risks/study: key symbol is plain `<iommu model='smmuv3'/>`; used as base regression for machine-level translation.

### `.../iommufd-q35-fd.x86_64-latest.args`
- Purpose/role: validates iommufd object creation using explicit fdgroup FD on q35 with VFIO passthrough.
- Symbols/deps/integration/risks/study: `-object iommufd,id=iommufd0,fd=20` + `vfio-pci ... iommufd=iommufd0`; dependency on host VFIO/iommufd support; risk is FD plumbing regressions.

### `.../iommufd-q35-fd.x86_64-latest.xml`
- Purpose/role: canonical XML reflecting fdgroup-based iommufd enablement.
- Symbols/deps/integration/risks/study: `<iommufd enabled='yes' fdgroup='iommu'/>` and hostdev without per-hostdev driver flag; integration proves global iommufd config route.

### `.../iommufd-q35-fd.xml`
- Purpose/role: source XML for fdgroup iommufd on q35.
- Symbols/deps/integration/risks/study: combines `<iommufd ... fdgroup>` with PCI hostdev; risk is ambiguity vs per-device iommufd driver mode.

### `.../iommufd-q35.x86_64-latest.args`
- Purpose/role: expected CLI for per-hostdev iommufd enablement (no top-level `<iommufd>`).
- Symbols/deps/integration/risks/study: generates `-object iommufd ... fd=0` and `vfio-pci ... iommufd=iommufd0`; validates implicit object creation from hostdev driver flag.

### `.../iommufd-q35.x86_64-latest.xml`
- Purpose/role: normalized XML for per-hostdev iommufd.
- Symbols/deps/integration/risks/study: `<hostdev><driver iommufd='yes'/></hostdev>` retained; integration checks conversion to VFIO CLI attributes.

### `.../iommufd-q35.xml`
- Purpose/role: source XML for q35 iommufd via hostdev driver.
- Symbols/deps/integration/risks/study: no global `<iommufd>` element; test distinguishes hostdev-local flag semantics.

### `.../iommufd-virt-pci-bus-single.aarch64-latest.args`
- Purpose/role: aarch64 virt single hostdev iommufd translation.
- Symbols/deps/integration/risks/study: `vfio-pci` on `pcie.0 addr 0x1` + iommufd object; validates non-q35 path.

### `.../iommufd-virt-pci-bus-single.aarch64-latest.xml`
- Purpose/role: canonical XML for single hostdev on aarch64 virt root bus.
- Symbols/deps/integration/risks/study: one `<hostdev><driver iommufd='yes'/>`; confirms minimal topology handling.

### `.../iommufd-virt-pci-bus-single.xml`
- Purpose/role: source definition for previous case.
- Symbols/deps/integration/risks/study: regression anchor for address placement on `bus 0 slot 1`.

### `.../iommufd-virt.aarch64-latest.args`
- Purpose/role: multi-hostdev aarch64 iommufd expected CLI.
- Symbols/deps/integration/risks/study: shared `iommufd0` reused by two `vfio-pci` devices on separate root ports; risk is incorrect per-device iommufd duplication.

### `.../iommufd-virt.aarch64-latest.xml`
- Purpose/role: normalized XML showing three root ports and two iommufd hostdevs.
- Symbols/deps/integration/risks/study: explicit hostdev PCI addresses on buses 1/2; validates auto-root-port creation and deterministic mapping.

### `.../iommufd-virt.xml`
- Purpose/role: source XML for multi-hostdev virt/iommufd.
- Symbols/deps/integration/risks/study: checks libvirt’s topology synthesis around hostdev placement.

### `.../iommufd.x86_64-latest.args`
- Purpose/role: i440fx/pc machine iommufd expected CLI.
- Symbols/deps/integration/risks/study: `vfio-pci` on `pci.0` with `iommufd0`, plus PIIX USB and balloon; ensures legacy machine compatibility.

### `.../iommufd.x86_64-latest.xml`
- Purpose/role: canonical XML for legacy pc+iommufd hostdev.
- Symbols/deps/integration/risks/study: hostdev driver flag preserved; integration checks mixed legacy controllers and VFIO.

### `.../iommufd.xml`
- Purpose/role: source XML for legacy pc iommufd coverage.
- Symbols/deps/integration/risks/study: baseline for non-q35 passthrough mapping.

### `.../iothreads-disk.x86_64-latest.args`
- Purpose/role: tests iothread assignment and vq-mapping translation for multiple virtio-blk disks.
- Symbols/deps/integration/risks/study: `-object iothread{1..4}`; `iothread-vq-mapping` JSON per disk; risk is queue→thread mapping order bugs.

### `.../iothreads-disk.x86_64-latest.xml`
- Purpose/role: canonical XML for mixed iothread models.
- Symbols/deps/integration/risks/study: disk1 `iothread='1'`; disk2 queues with explicit queue IDs; disk3 unordered iothread list; integration with virtio-blk driver subelements.

### `.../iothreads-disk.xml`
- Purpose/role: source XML defining comprehensive iothread/disk mapping scenarios.
- Symbols/deps/integration/risks/study: verifies parser accepts both simple and nested mapping forms.

### `.../iothreads-ids-partial.x86_64-latest.args`
- Purpose/role: confirms libvirt auto-fills missing iothread IDs up to `<iothreads>` count.
- Symbols/deps/integration/risks/study: generates objects for ids `5,6,1,2` from partial declaration; risk: implicit ID completion regressions.

### `.../iothreads-ids-partial.x86_64-latest.xml`
- Purpose/role: normalized XML after completion.
- Symbols/deps/integration/risks/study: `<iothreadids>` expanded from two to four IDs; documents canonical completion behavior.

### `.../iothreads-ids-partial.xml`
- Purpose/role: partial input list for completion test.
- Symbols/deps/integration/risks/study: intentionally under-specified IDs; used to test deterministic fill policy.

### `.../iothreads-ids-pool-sizes.x86_64-latest.args`
- Purpose/role: validates advanced iothread thread-pool and poll parameters to QEMU objects.
- Symbols/deps/integration/risks/study: per-iothread `thread-pool-min/max`, `poll-max/grow/shrink`; plus `main-loop` default pool object; risk from version-specific QEMU properties.

### `.../iothreads-ids-pool-sizes.x86_64-latest.xml`
- Purpose/role: canonical XML for per-ID pool tuning + default iothread pool.
- Symbols/deps/integration/risks/study: `<defaultiothread .../>` and nested `<poll>` entries; integration checks mapping to object properties and units.

### `.../iothreads-ids-pool-sizes.xml`
- Purpose/role: source XML for same advanced iothread tuning.
- Symbols/deps/integration/risks/study: regression for parsing/preserving tunables.

### `.../iothreads-ids.x86_64-latest.args`
- Purpose/role: basic explicit iothread ID ordering test.
- Symbols/deps/integration/risks/study: emits only `iothread2` and `iothread4`; verifies no implicit renumbering.

### `.../iothreads-ids.x86_64-latest.xml`
- Purpose/role: canonical XML retaining explicit IDs.
- Symbols/deps/integration/risks/study: `<iothreads>2</iothreads>` + IDs 2 and 4; tests separation between count and numeric values.

### `.../iothreads-ids.xml`
- Purpose/role: source XML for explicit non-contiguous IDs.
- Symbols/deps/integration/risks/study: useful for backward-compat with existing domain configs.

### `.../iothreads-virtio-scsi-ccw.s390x-latest.args`
- Purpose/role: tests iothread mapping on s390x ccw for virtio-blk and virtio-scsi controller.
- Symbols/deps/integration/risks/study: `virtio-scsi-ccw iothread2`, `virtio-blk-ccw iothread1`; dependency on ccw buses/devno assignment.

### `.../iothreads-virtio-scsi-ccw.s390x-latest.xml`
- Purpose/role: canonical s390x XML with iothreaded disk and scsi controller.
- Symbols/deps/integration/risks/study: controller driver iothread and ccw addresses preserved; includes auto panic model `s390`.

### `.../iothreads-virtio-scsi-ccw.xml`
- Purpose/role: source XML for s390x iothread + scsi coverage.
- Symbols/deps/integration/risks/study: validates cross-architecture behavior parity for iothreads.

### `.../iothreads-virtio-scsi-mapping.x86_64-latest.args`
- Purpose/role: validates per-queue iothread mapping for `virtio-scsi-pci` controllers.
- Symbols/deps/integration/risks/study: controller 0 implicit queue mapping, controller 1 explicit `vqs`; risk from queue index interpretation differences.

### `.../iothreads-virtio-scsi-mapping.x86_64-latest.xml`
- Purpose/role: canonical XML with two virtio-scsi controllers and nested iothread mappings.
- Symbols/deps/integration/risks/study: checks conversion of mapping to JSON `iothread-vq-mapping` and back.

### `.../iothreads-virtio-scsi-mapping.xml`
- Purpose/role: source mapping test for virtio-scsi queues.
- Symbols/deps/integration/risks/study: regression for parser consistency of nested queue IDs.

### `.../iothreads-virtio-scsi-pci.x86_64-latest.args`
- Purpose/role: mixed iothread assignment: virtio-blk disk iothread1, virtio-scsi controller iothread2.
- Symbols/deps/integration/risks/study: covers controller-level iothread property without queue mapping.

### `.../iothreads-virtio-scsi-pci.x86_64-latest.xml`
- Purpose/role: canonical XML for previous mixed scenario.
- Symbols/deps/integration/risks/study: preserves both per-disk and controller iothread semantics in one domain.

### `.../iothreads-virtio-scsi-pci.xml`
- Purpose/role: source XML for mixed-block/scsi iothreads.
- Symbols/deps/integration/risks/study: used to catch regressions in device-type-specific iothread handling.

### `.../isapc-pci.x86_64-latest.err`
- Purpose/role: negative test expected error output.
- Symbols/deps/integration/risks/study: asserts machine `isapc` rejects PCI controller; protects capability validation path.

### `.../isapc-pci.xml`
- Purpose/role: invalid input triggering above error.
- Symbols/deps/integration/risks/study: explicit `<controller type='pci'>` on `machine='isapc'`; checks early config rejection.

### `.../kvm-features-off.x86_64-latest.args`
- Purpose/role: validates disabled KVM feature bits on host CPU path.
- Symbols/deps/integration/risks/study: `-accel kvm`, CPU flags include `kvm-pv-ipi=off`; no dirty-ring accel option; risk: feature-to-flag mapping drift.

### `.../kvm-features-off.x86_64-latest.xml`
- Purpose/role: canonical XML for all major KVM subfeatures off.
- Symbols/deps/integration/risks/study: `<kvm><hidden/hint-dedicated/poll-control/pv-ipi/dirty-ring state='off'/>`; integration ensures omitted CLI flags where appropriate.

### `.../kvm-features-off.xml`
- Purpose/role: source config for disabled KVM features.
- Symbols/deps/integration/risks/study: baseline against feature-default behavior.

### `.../kvm-features.x86_64-latest.args`
- Purpose/role: positive KVM feature mapping test.
- Symbols/deps/integration/risks/study: `-accel kvm,dirty-ring-size=4096`, CPU `kvm=off` (hidden on), `kvm-hint-dedicated=on`, `kvm-poll-control=on`; risk: semantic inversion for hidden feature.

### `.../kvm-features.x86_64-latest.xml`
- Purpose/role: canonical XML with KVM features enabled.
- Symbols/deps/integration/risks/study: `<dirty-ring state='on' size='4096'/>` etc.; validates combined accel and CPU option emission.

### `.../kvm-features.xml`
- Purpose/role: source for enabled KVM features.
- Symbols/deps/integration/risks/study: regression target for future KVM feature additions.

### `.../kvm-pit-delay.x86_64-latest.args`
- Purpose/role: timer policy mapping test for PIT delay.
- Symbols/deps/integration/risks/study: emits `-global kvm-pit.lost_tick_policy=delay`; ensures clock/timer XML translates to machine global.

### `.../kvm-pit-delay.x86_64-latest.xml`
- Purpose/role: canonical XML with `<timer name='pit' tickpolicy='delay'/>`.
- Symbols/deps/integration/risks/study: integrates with legacy IDE/PIIX machine defaults.

### `.../kvm-pit-delay.xml`
- Purpose/role: source timer policy test (delay).
- Symbols/deps/integration/risks/study: protects PIT policy parser path.

### `.../kvm-pit-discard.x86_64-latest.args`
- Purpose/role: timer policy mapping test for PIT discard.
- Symbols/deps/integration/risks/study: expected `kvm-pit.lost_tick_policy=discard`; same dependency surface as delay case.

### `.../kvm-pit-discard.x86_64-latest.xml`
- Purpose/role: canonical discard policy XML.
- Symbols/deps/integration/risks/study: ensures policy value round-trips exactly.

### `.../kvm-pit-discard.xml`
- Purpose/role: source discard variant.
- Symbols/deps/integration/risks/study: regression pair with delay test to catch enum mapping bugs.

### `.../kvmclock+eoi-disabled.x86_64-latest.args`
- Purpose/role: tests disabling both kvmclock and PV EOI.
- Symbols/deps/integration/risks/study: CPU flags `kvmclock=off,kvm-pv-eoi=off`; dependency on KVM CPU feature naming.

### `.../kvmclock+eoi-disabled.x86_64-latest.xml`
- Purpose/role: canonical XML for disabled kvmclock + APIC EOI.
- Symbols/deps/integration/risks/study: `<apic eoi='off'/>` and `<timer name='kvmclock' present='no'/>`; cross-checks split between features and clock sections.

### `.../kvmclock+eoi-disabled.xml`
- Purpose/role: source for combined disable case.
- Symbols/deps/integration/risks/study: includes minor formatting oddity in clock close tag; useful parser-robustness check.

### `.../kvmclock.x86_64-latest.args`
- Purpose/role: tests only kvmclock disable on KVM accel.
- Symbols/deps/integration/risks/study: CPU flag `kvmclock=off` with `-accel kvm`; risk: host capability differences affecting behavior.

### `.../kvmclock.x86_64-latest.xml`
- Purpose/role: canonical XML with `kvmclock` timer absent and PAE feature.
- Symbols/deps/integration/risks/study: validates isolated timer control.

### `.../kvmclock.xml`
- Purpose/role: source for kvmclock disable regression.
- Symbols/deps/integration/risks/study: baseline for timer-to-cpu flag translation.

### `.../launch-security-s390-pv.s390x-latest.args`
- Purpose/role: expected CLI for IBM s390 Protected Virtualization launch security.
- Symbols/deps/integration/risks/study: `-machine ... confidential-guest-support=lsec0` + `-object s390-pv-guest`; dependency on KVM+s390 PV support.

### `.../launch-security-s390-pv.s390x-latest.xml`
- Purpose/role: canonical XML with `<launchSecurity type='s390-pv'/>`.
- Symbols/deps/integration/risks/study: host-model CPU, ccw devices, panic model; validates minimal explicit launchSecurity XML.

### `.../launch-security-s390-pv.xml`
- Purpose/role: source XML for s390-pv.
- Symbols/deps/integration/risks/study: ensures parser accepts simple type-only declaration.

### `.../launch-security-sev-direct.x86_64-latest+amdsev.args`
- Purpose/role: SEV direct-kernel-boot CLI with platform-specific capability profile.
- Symbols/deps/integration/risks/study: `sev-guest` object with `cbitpos`, `reduced-phys-bits`, `policy`, `dh-cert-file`, `session-file`, `kernel-hashes=true`; dependency on AMD SEV firmware/QEMU.

### `.../launch-security-sev-direct.x86_64-latest+amdsev.xml`
- Purpose/role: canonical SEV direct XML with kernel/initrd/cmdline/shim.
- Symbols/deps/integration/risks/study: `<launchSecurity type='sev' kernelHashes='yes'>`; tests boot-loader-less flow.

### `.../launch-security-sev-direct.x86_64-latest.args`
- Purpose/role: generic latest args counterpart (same effective scenario).
- Symbols/deps/integration/risks/study: confirms consistent output independent of feature-suffixed fixture naming.

### `.../launch-security-sev-direct.x86_64-latest.xml`
- Purpose/role: canonical generic XML counterpart.
- Symbols/deps/integration/risks/study: mirrors +amdsev XML; redundancy guards test harness matrix handling.

### `.../launch-security-sev-direct.xml`
- Purpose/role: source minimal SEV direct definition.
- Symbols/deps/integration/risks/study: omits many defaults that later appear in canonical XML; good for normalization checks.

### `.../launch-security-sev-missing-platform-info.x86_64-latest+amdsev.args`
- Purpose/role: validates fallback to probed platform info when `cbitpos/reducedPhysBits` omitted in XML.
- Symbols/deps/integration/risks/study: generated `sev-guest` still includes `cbitpos=51 reduced-phys-bits=1`; dependency on capability data source.

### `.../launch-security-sev-missing-platform-info.x86_64-latest+amdsev.xml`
- Purpose/role: canonical XML preserving missing fields (policy/certs/session only).
- Symbols/deps/integration/risks/study: EFI loader defaults inserted; risk: capability-dependent values may vary across test data updates.

### `.../launch-security-sev-missing-platform-info.xml`
- Purpose/role: source XML intentionally lacking platform info.
- Symbols/deps/integration/risks/study: regression for auto-fill behavior and not requiring explicit values.

### `.../launch-security-sev-snp.x86_64-latest+amdsev.args`
- Purpose/role: comprehensive SEV-SNP CLI generation with large attestation payloads.
- Symbols/deps/integration/risks/study: `sev-snp-guest` object with policy, workarounds, `id-block/id-auth/host-data`, `author-key-enabled`, `vcek-disabled`; risk: huge base64 handling/truncation errors.

### `.../launch-security-sev-snp.x86_64-latest+amdsev.xml`
- Purpose/role: canonical SEV-SNP XML with authorKey/vcek toggles.
- Symbols/deps/integration/risks/study: `<launchSecurity type='sev-snp' authorKey='yes' vcek='no'>`; validates mapping to QEMU booleans and payload fields.

### `.../launch-security-sev-snp.x86_64-latest.args`
- Purpose/role: generic counterpart of SNP args case.
- Symbols/deps/integration/risks/study: ensures fixture duplication still yields identical syntax expectations.

### `.../launch-security-sev-snp.x86_64-latest.xml`
- Purpose/role: generic canonical SNP XML counterpart.
- Symbols/deps/integration/risks/study: preserves massive `idAuth`; stress-tests parser/serializer size handling.

### `.../launch-security-sev-snp.xml`
- Purpose/role: source SNP XML with minimal surrounding devices.
- Symbols/deps/integration/risks/study: primary input for SNP launchSecurity parsing and field validation.

### `.../launch-security-sev.x86_64-latest+amdsev.args`
- Purpose/role: baseline SEV (non-SNP) CLI generation with EFI pflash.
- Symbols/deps/integration/risks/study: `sev-guest` object with cbit/reduced bits/policy/certs/session; dependency on OVMF SEV image path.

### `.../launch-security-sev.x86_64-latest+amdsev.xml`
- Purpose/role: canonical baseline SEV XML.
- Symbols/deps/integration/risks/study: confirms launchSecurity serialization separate from SNP extensions.

### `.../launch-security-sev.xml`
- Purpose/role: source baseline SEV definition.
- Symbols/deps/integration/risks/study: minimal config; useful to compare against direct and missing-platform variants.

### `.../launch-security-tdx.x86_64-latest+inteltdx.args`
- Purpose/role: Intel TDX launch-security CLI generation.
- Symbols/deps/integration/risks/study: `-object tdx-guest ... mrconfigid/mrowner/mrownerconfig/quote-generation-socket/attributes`; includes `pvpanic`; risk: strict field encoding and quote socket path handling.

### `.../launch-security-tdx.x86_64-latest+inteltdx.xml`
- Purpose/role: canonical TDX XML with policy and measurement registers.
- Symbols/deps/integration/risks/study: `<launchSecurity type='tdx'>` plus `quoteGenerationService`; checks translation of long base64-like values.

### `.../launch-security-tdx.xml`
- Purpose/role: source minimal TDX declaration.
- Symbols/deps/integration/risks/study: intentionally sparse peripherals to test default model injection under TDX.

### `.../lease.x86_64-latest.args`
- Purpose/role: expected CLI for lease-capable domain (though lease not represented in QEMU CLI).
- Symbols/deps/integration/risks/study: standard disks/controllers only; indicates `<lease>` is libvirt-side coordination metadata.

### `.../lease.x86_64-latest.xml`
- Purpose/role: canonical XML retaining `<lease>` block.
- Symbols/deps/integration/risks/study: `lockspace/key/target path+offset`; integration likely with sanlock/locking subsystems outside direct QEMU args.

### `.../lease.xml`
- Purpose/role: source XML for lease metadata.
- Symbols/deps/integration/risks/study: regression ensures lease config survives parse/format passes.

### `.../loongarch64-virt-default-models.loongarch64-latest.abi-update.args`
- Purpose/role: ABI-update expected CLI for loongarch64 default devices/models.
- Symbols/deps/integration/risks/study: default `la464`, virtio-net/scsi, xhci, virtio-vga, auto root ports; risk is architecture-default model drift.

### `.../loongarch64-virt-default-models.loongarch64-latest.abi-update.xml`
- Purpose/role: canonical XML snapshot for ABI update checks.
- Symbols/deps/integration/risks/study: fixes model choices and addresses to detect ABI-impacting changes.

### `.../loongarch64-virt-default-models.loongarch64-latest.args`
- Purpose/role: regular latest args for same default-model scenario.
- Symbols/deps/integration/risks/study: should match ABI-update variant; redundant matrix guard.

### `.../loongarch64-virt-default-models.loongarch64-latest.xml`
- Purpose/role: regular canonical XML counterpart.
- Symbols/deps/integration/risks/study: confirms stable defaults for root ports, serial model, video/interface models.

### `.../loongarch64-virt-default-models.xml`
- Purpose/role: minimal source relying on default model expansion.
- Symbols/deps/integration/risks/study: comments document missing default panic/TPM on loongarch64; high-value for architecture policy decisions.

### `.../loongarch64-virt-graphics.loongarch64-latest.args`
- Purpose/role: rich loongarch64 desktop-ish config expected CLI.
- Symbols/deps/integration/risks/study: VNC, virtio-vga, virtio-serial channel, qcow2 disk, rng, balloon, many root ports; risk from address assignment churn.

### `.../loongarch64-virt-graphics.loongarch64-latest.xml`
- Purpose/role: canonical XML for full graphics profile.
- Symbols/deps/integration/risks/study: includes libosinfo metadata and explicit device addresses; integration baseline for installer-like guest profiles.

### `.../loongarch64-virt-graphics.xml`
- Purpose/role: source graphics config with fewer explicit addresses.
- Symbols/deps/integration/risks/study: tests default expansion for controllers/ports and virtio channel wiring.

### `.../loongarch64-virt-headless.loongarch64-latest.args`
- Purpose/role: expected CLI for headless loongarch64 profile.
- Symbols/deps/integration/risks/study: similar to graphics but no display/video devices; still has serial/channel/rng/balloon.

### `.../loongarch64-virt-headless.loongarch64-latest.xml`
- Purpose/role: canonical headless XML.
- Symbols/deps/integration/risks/study: ensures no graphics block while preserving management channel and network/storage stack.

### `.../loongarch64-virt-headless.xml`
- Purpose/role: source headless config.
- Symbols/deps/integration/risks/study: used to enforce proper omission of graphical defaults.

### `.../loongarch64-virt-minimal.loongarch64-latest.abi-update.args`
- Purpose/role: ABI-update CLI for minimal loongarch64 guest.
- Symbols/deps/integration/risks/study: only core machine/cpu/memory/pci-root/audio none; checks minimal defaults stability.

### `.../loongarch64-virt-minimal.loongarch64-latest.abi-update.xml`
- Purpose/role: canonical minimal ABI snapshot.
- Symbols/deps/integration/risks/study: strong signal for unintended default device additions.

### `.../loongarch64-virt-minimal.loongarch64-latest.args`
- Purpose/role: regular latest args for minimal scenario.
- Symbols/deps/integration/risks/study: duplicates ABI-update expectation for matrix consistency.

### `.../loongarch64-virt-minimal.loongarch64-latest.xml`
- Purpose/role: regular canonical minimal XML.
- Symbols/deps/integration/risks/study: same core defaults as ABI-update; guards serializer stability.

### `.../loongarch64-virt-minimal.xml`
- Purpose/role: sparse source with almost no devices.
- Symbols/deps/integration/risks/study: baseline for default insertion policy on loongarch64 virt.

### `.../luks-disk-invalid.x86_64-latest.err`
- Purpose/role: negative test expected error for illegal `<cipher>` in domain disk encryption.
- Symbols/deps/integration/risks/study: protects validation rule that LUKS cipher comes from image metadata, not domain XML.

### `.../luks-disk-invalid.xml`
- Purpose/role: invalid input containing `<encryption><cipher .../></encryption>`.
- Symbols/deps/integration/risks/study: confirms parser rejects unnecessary/unsupported cipher override.

### `.../luks-disks-source-both.x86_64-latest.err`
- Purpose/role: expected error when encryption is defined both in `<source>` and disk-level `<encryption>`.
- Symbols/deps/integration/risks/study: enforces single source of truth for disk encryption definition.

### `.../luks-disks-source-both.xml`
- Purpose/role: intentionally invalid double-encryption input.
- Symbols/deps/integration/risks/study: important for avoiding ambiguous secret usage.

### `.../luks-disks-source-qcow2.x86_64-latest.args`
- Purpose/role: complex qcow2+LUKS source-level encryption translation across file/network/volume/backing chains.
- Symbols/deps/integration/risks/study: many `secret` objects + `blockdev qcow2 encrypt{format:luks,key-secret}` + auth secrets (iSCSI); risk: secret ID collisions/backing-chain key propagation bugs.

### `.../luks-disks-source-qcow2.x86_64-latest.xml`
- Purpose/role: canonical XML for qcow2 encrypted sources and encrypted backingStore.
- Symbols/deps/integration/risks/study: `engine='qemu'` normalization, per-source encryption blocks, explicit addresses; high-complexity regression anchor.

### `.../luks-disks-source-qcow2.xml`
- Purpose/role: source XML equivalent before canonical normalization.
- Symbols/deps/integration/risks/study: includes minor formatting quirks; useful serializer robustness check.

### `.../luks-disks-source.x86_64-latest.args`
- Purpose/role: raw/LUKS source-level encryption CLI across multiple protocols.
- Symbols/deps/integration/risks/study: `blockdev driver:luks key-secret` wrapping file/iscsi/rbd sources; validates auth+encryption layering order.

### `.../luks-disks-source.x86_64-latest.xml`
- Purpose/role: canonical XML for source-level encryption with `engine='qemu'`.
- Symbols/deps/integration/risks/study: covers file, network, and volume disk types; integration with secret lookup by uuid/usage.

### `.../luks-disks-source.xml`
- Purpose/role: source XML for same scenario pre-normalization.
- Symbols/deps/integration/risks/study: baseline for auto-adding `engine='qemu'` and device address completion.

### `.../luks-disks.x86_64-latest.args`
- Purpose/role: disk-level encryption (not nested in `<source>`) expected CLI.
- Symbols/deps/integration/risks/study: `blockdev luks` wrappers for two raw file disks; verifies legacy disk-level syntax still works.

### `.../luks-disks.x86_64-latest.xml`
- Purpose/role: canonical XML for disk-level LUKS blocks.
- Symbols/deps/integration/risks/study: `<encryption ... engine='qemu'>` under `<disk>`; risk: confusion with source-level schema.

### `.../luks-disks.xml`
- Purpose/role: source XML for disk-level LUKS.
- Symbols/deps/integration/risks/study: reference pair against source-level variants.

### `.../mach-virt-console-native.aarch64-latest.args`
- Purpose/role: expected CLI when only native console is requested on aarch64 virt.
- Symbols/deps/integration/risks/study: emits `-serial chardev:charserial0`; demonstrates implicit native serial creation from console.

### `.../mach-virt-console-native.aarch64-latest.xml`
- Purpose/role: canonical XML showing matched `serial(pl011)` + `console(serial)`.
- Symbols/deps/integration/risks/study: key symbol `target model pl011`; architecture-specific serial model enforcement.

### `.../mach-virt-console-native.xml`
- Purpose/role: source XML with only `<console type='pty'/>`.
- Symbols/deps/integration/risks/study: comment documents expected auto-serial insertion behavior.

### `.../mach-virt-console-virtio.aarch64-latest.args`
- Purpose/role: expected CLI for virtio console on aarch64.
- Symbols/deps/integration/risks/study: adds root ports + `virtio-serial-pci` + `virtconsole`; no native `-serial`; risk is accidental dual-console creation.

### `.../mach-virt-console-virtio.aarch64-latest.xml`
- Purpose/role: canonical XML for virtio-console topology.
- Symbols/deps/integration/risks/study: `<console target type='virtio'>` and `virtio-serial` controller; validates non-native path.

### `.../mach-virt-console-virtio.xml`
- Purpose/role: source XML for virtio console behavior.
- Symbols/deps/integration/risks/study: comment explicitly asserts serial should NOT be auto-created.

### `.../mach-virt-serial+console-native.aarch64-latest.args`
- Purpose/role: expected CLI when both serial and console explicitly provided, mapped to one native endpoint.
- Symbols/deps/integration/risks/study: single `-serial` chardev output confirms pairing logic.

### `.../mach-virt-serial+console-native.aarch64-latest.xml`
- Purpose/role: canonical matched serial/console XML.
- Symbols/deps/integration/risks/study: preserves pl011 model and console serial target binding.

### `.../mach-virt-serial+console-native.xml`
- Purpose/role: source XML for explicit pair-matching test.
- Symbols/deps/integration/risks/study: validates deduplication/association behavior.

### `.../mach-virt-serial-compat.aarch64-latest.args`
- Purpose/role: expected CLI for backward-compatible `isa-serial` input remapped to native.
- Symbols/deps/integration/risks/study: still outputs native `-serial` path; tests compatibility aliasing.

### `.../mach-virt-serial-compat.aarch64-latest.xml`
- Purpose/role: canonical XML with corrected `pl011` model.
- Symbols/deps/integration/risks/study: confirms compatibility conversion occurs at parse time.

### `.../mach-virt-serial-compat.xml`
- Purpose/role: source XML using legacy `target type='isa-serial'`.
- Symbols/deps/integration/risks/study: regression for backward compatibility.

### `.../mach-virt-serial-invalid-machine.x86_64-latest.err`
- Purpose/role: negative expected error for pl011 on wrong architecture/machine.
- Symbols/deps/integration/risks/study: guards validation of serial target model compatibility matrix.

### `.../mach-virt-serial-invalid-machine.xml`
- Purpose/role: invalid x86_64 input attempting aarch64 pl011 serial.
- Symbols/deps/integration/risks/study: ensures architecture gating is strict.

### `.../mach-virt-serial-native.aarch64-latest.args`
- Purpose/role: expected CLI for plain native serial request on aarch64 virt.
- Symbols/deps/integration/risks/study: one `-serial` chardev; baseline for native serial default.

### `.../mach-virt-serial-native.aarch64-latest.xml`
- Purpose/role: canonical XML adds console paired to serial.
- Symbols/deps/integration/risks/study: verifies auto console generation when serial exists.

### `.../mach-virt-serial-native.xml`
- Purpose/role: source XML with bare `<serial type='pty'/>`.
- Symbols/deps/integration/risks/study: comment states pl011 target expectation.

### `.../mach-virt-serial-pci.aarch64-latest.args`
- Purpose/role: expected CLI for PCI serial device on aarch64 virt.
- Symbols/deps/integration/risks/study: root-port + pcie-pci-bridge + `pci-serial`; dependency on mixed PCIe/PCI bridge topology.

### `.../mach-virt-serial-pci.aarch64-latest.xml`
- Purpose/role: canonical XML for PCI-serial target model/addressing.
- Symbols/deps/integration/risks/study: `<target type='pci-serial'>` with explicit PCI address; checks address allocator behavior.

### `.../mach-virt-serial-pci.xml`
- Purpose/role: source XML for PCI serial test.
- Symbols/deps/integration/risks/study: verifies non-native serial goes onto PCI fabric.

### `.../mach-virt-serial-usb.aarch64-latest.args`
- Purpose/role: expected CLI for USB serial device.
- Symbols/deps/integration/risks/study: xHCI controller + `usb-serial` on `usb.0 port 1`; integration depends on USB addressing pipeline.

### `.../mach-virt-serial-usb.aarch64-latest.xml`
- Purpose/role: canonical XML for USB serial target.
- Symbols/deps/integration/risks/study: `<target type='usb-serial'>`; root ports inserted for xHCI placement.

### `.../mach-virt-serial-usb.xml`
- Purpose/role: source USB-serial input.
- Symbols/deps/integration/risks/study: comment notes test-suite limitation showing USB address only in args; useful for understanding assertion coverage gaps.

### `.../machine-aeskeywrap-off-cap.s390x-latest.args`
- Purpose/role: expected CLI when s390 machine AES key-wrap is disabled (capability-driven test).
- Symbols/deps/integration/risks/study: `-machine ... aes-key-wrap=off`; dependency on QEMU machine property support.

### `.../machine-aeskeywrap-off-cap.s390x-latest.xml`
- Purpose/role: canonical XML with keywrap stanza.
- Symbols/deps/integration/risks/study: `<keywrap><cipher name='aes' state='off'/></keywrap>`; ensures machine-level security knob round-trip.

### `.../machine-aeskeywrap-off-cap.xml`
- Purpose/role: source XML for above capability case.
- Symbols/deps/integration/risks/study: minimal domain + keywrap policy; regression for parser and formatter.

### `.../machine-aeskeywrap-off-caps.s390x-latest.args`
- Purpose/role: variant fixture for multi-capabilities environment, same expected behavior.
- Symbols/deps/integration/risks/study: again `aes-key-wrap=off`; guards capabilities-matrix consistency.

### `.../machine-aeskeywrap-off-caps.s390x-latest.xml`
- Purpose/role: canonical XML counterpart of off-caps variant.
- Symbols/deps/integration/risks/study: same keywrap-off semantics with normalized defaults.

### `.../machine-aeskeywrap-off-caps.xml`
- Purpose/role: source XML for off-caps variant.
- Symbols/deps/integration/risks/study: ensures equivalent behavior across cap fixtures.

### `.../machine-aeskeywrap-on-cap.s390x-latest.args`
- Purpose/role: expected CLI with AES key-wrap enabled.
- Symbols/deps/integration/risks/study: `-machine ... aes-key-wrap=on`; positive counterpart to off tests.

### `.../machine-aeskeywrap-on-cap.s390x-latest.xml`
- Purpose/role: canonical XML for keywrap enabled state.
- Symbols/deps/integration/risks/study: `<cipher name='aes' state='on'/>`; final guard that on/off boolean mapping remains stable.



