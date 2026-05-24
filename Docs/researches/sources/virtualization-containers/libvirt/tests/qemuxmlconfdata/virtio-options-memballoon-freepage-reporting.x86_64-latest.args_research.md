# Research: sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/virtio-options-memballoon-freepage-reporting.x86_64-latest.args

Source group: `group-029820-33450a569079`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `virtio-iommu-aarch64.aarch64-latest.xml`
- **Role:** Expected normalized output for virtio-IOMMU on ARM `virt-6.0` with EFI.
- **Key config:** `<iommu model='virtio'>`, `aw_bits='48'`, `granule size='64KiB'`, explicit PCI addr `00:01.0`, ACPI+GICv2, firmware loader/NVRAM expanded.
- **Deps/Risks/Study:** Depends on ARM virt + ACPI-capable setup in libvirt/QEMU; study how defaults (controllers, boot, firmware flags) are auto-materialized.

### `virtio-iommu-aarch64.xml`
- **Role:** Input fixture for ARM virtio-IOMMU parsing.
- **Key config:** Minimal `<iommu model='virtio'>` with `aw_bits=48` and 64KiB granule, sparse OS/features.
- **Deps/Risks/Study:** Validity relies on later normalization; compare against `*-latest.xml` to learn auto-added devices/features.

### `virtio-iommu-dma-translation.x86_64-latest.err`
- **Role:** Negative test oracle.
- **Key config:** Rejects `dma_translation` on virtio-IOMMU.
- **Deps/Risks/Study:** Confirms schema/driver capability gate; good guard against silently passing unsupported attrs.

### `virtio-iommu-dma-translation.xml`
- **Role:** Invalid input fixture triggering above error.
- **Key config:** `<driver dma_translation='on'/>` under `<iommu model='virtio'>`.
- **Deps/Risks/Study:** Documents unsupported attribute surface for this model.

### `virtio-iommu-invalid-address-type.x86_64-latest.err`
- **Role:** Validation error oracle for bad address type.
- **Key config:** Requires PCI address for virtio-IOMMU.
- **Deps/Risks/Study:** Ensures non-PCI transports are blocked.

### `virtio-iommu-invalid-address-type.xml`
- **Role:** Invalid fixture for address-type checking.
- **Key config:** Uses `<address type='virtio-mmio'/>`.
- **Deps/Risks/Study:** Shows transport/address constraints are strict.

### `virtio-iommu-invalid-address.x86_64-latest.err`
- **Role:** Error oracle for illegal PCI placement.
- **Key config:** Device must be integrated (`bus=0`) not external `01:00.0`.
- **Deps/Risks/Study:** Captures topology rule for IOMMU placement.

### `virtio-iommu-invalid-address.xml`
- **Role:** Invalid fixture for PCI topology rule.
- **Key config:** `<address ... bus='0x01' slot='0x00'/>`.
- **Deps/Risks/Study:** Useful to test regression in PCI-placement validator.

### `virtio-iommu-no-acpi.x86_64-latest.err`
- **Role:** Error oracle for missing ACPI requirement.
- **Key config:** virtio-IOMMU requires ACPI.
- **Deps/Risks/Study:** Prevents launching configs guest firmware cannot describe.

### `virtio-iommu-no-acpi.xml`
- **Role:** Input missing `<features><acpi/>`.
- **Key config:** virtio-IOMMU defined without ACPI.
- **Deps/Risks/Study:** Explicitly tests feature dependency.

### `virtio-iommu-wrong-machine.x86_64-latest.err`
- **Role:** Error oracle for unsupported machine type.
- **Key config:** Allowed only on Q35 / ARM Virt.
- **Deps/Risks/Study:** Protects machine-specific device assumptions.

### `virtio-iommu-wrong-machine.xml`
- **Role:** Wrong-machine fixture (`pc`).
- **Key config:** virtio-IOMMU on legacy i440fx-style machine.
- **Deps/Risks/Study:** Verifies machine gating logic.

### `virtio-iommu-x86_64.x86_64-latest.args`
- **Role:** Canonical QEMU argv emission for valid x86_64 virtio-IOMMU.
- **Key config:** `-machine q35 ... acpi=on`; `-device virtio-iommu ... granule=host,addr=0x1`.
- **Deps/Risks/Study:** Maps XML driver fields to QEMU CLI; key for parser/formatter roundtrip tests.

### `virtio-iommu-x86_64.x86_64-latest.xml`
- **Role:** Normalized expected XML for x86_64 virtio-IOMMU.
- **Key config:** `<driver><granule mode='host'/></driver>`, fixed PCI slot, full default peripherals.
- **Deps/Risks/Study:** Baseline for successful virtio-IOMMU configuration on Q35.

### `virtio-iommu-x86_64.xml`
- **Role:** Minimal input fixture for above success case.
- **Key config:** q35 + ACPI + `<granule mode='host'/>`.
- **Deps/Risks/Study:** Good seed to study normalization deltas.

---

### `virtio-lun.x86_64-9.0.0.args`
- **Role:** QEMU 9.0-specific argv for virtio-blk with `device='lun'`.
- **Key config:** `virtio-blk-pci` with `scsi=true` for both LUNs.
- **Deps/Risks/Study:** Version-sensitive behavior; confirms capability exists in 9.0 build.

### `virtio-lun.x86_64-9.0.0.xml`
- **Role:** Normalized XML for successful virtio LUN setup.
- **Key config:** two block LUN disks on virtio, first with `rawio='yes'`.
- **Deps/Risks/Study:** Demonstrates SCSI emulation-through-virtio-blk mapping.

### `virtio-lun.x86_64-latest.err`
- **Role:** Negative oracle on newer baseline.
- **Key config:** Reports missing QEMU support for virtio-blk SCSI emulation.
- **Deps/Risks/Study:** Captures cross-version regression/feature drop handling.

### `virtio-lun.xml`
- **Role:** Input fixture for LUN behavior portability.
- **Key config:** `device='lun'` disks on virtio bus.
- **Deps/Risks/Study:** Compare with versioned fixtures to understand capability probing.

---

### `virtio-non-transitional.x86_64-latest.args`
- **Role:** argv mapping for non-transitional virtio model across many devices.
- **Key config:** drivers suffixed `-non-transitional` (blk/net/scsi/serial/fs/rng/balloon/vsock/vhost-scsi), q35 root-port fanout.
- **Deps/Risks/Study:** Strong integration test for model propagation and PCI topology assignment.

### `virtio-non-transitional.x86_64-latest.xml`
- **Role:** Expanded expected XML for non-transitional fleet.
- **Key config:** model attr set to `virtio-non-transitional` across disks, controllers, net, rng, hostdev, vsock, fs.
- **Deps/Risks/Study:** Ensures consistent model propagation; high regression risk if one device class misses override.

### `virtio-non-transitional.xml`
- **Role:** Input fixture for non-transitional model coverage.
- **Key config:** Minimal per-device `model='virtio-non-transitional'`.
- **Deps/Risks/Study:** Good reference for supported device classes vs unsupported ones.

---

### `virtio-options-controller-ats.x86_64-latest.args`
- **Role:** CLI emission test for controller-level ATS toggles.
- **Key config:** `virtio-scsi-pci`/`virtio-serial-pci` with `ats=true/false`.
- **Deps/Risks/Study:** Verifies boolean translation to QEMU properties.

### `virtio-options-controller-ats.x86_64-latest.xml`
- **Role:** Normalized XML with controller driver ATS flags.
- **Key config:** `<driver ats='on|off'/>` per controller.
- **Deps/Risks/Study:** Confirms per-device-option isolation (on one controller, off another).

### `virtio-options-controller-ats.xml`
- **Role:** Input fixture for ATS controller options.
- **Key config:** Same semantic toggles, reduced defaults.
- **Deps/Risks/Study:** Roundtrip consistency check with `*-latest.xml`.

### `virtio-options-controller-iommu.x86_64-latest.args`
- **Role:** CLI mapping for controller `iommu_platform`.
- **Key config:** `virtio-*-pci` with `iommu_platform=true/false`.
- **Deps/Risks/Study:** Tests IOMMU option plumbing on non-disk virtio endpoints.

### `virtio-options-controller-iommu.x86_64-latest.xml`
- **Role:** Normalized XML for controller IOMMU toggles.
- **Key config:** `<driver iommu='on|off'/>`.
- **Deps/Risks/Study:** Confirms XML-to-QEMU boolean mapping.

### `virtio-options-controller-iommu.xml`
- **Role:** Input fixture for above mapping.
- **Key config:** dual controllers with opposite `iommu` values.
- **Deps/Risks/Study:** Regression guard for option inversion bugs.

### `virtio-options-controller-packed.x86_64-latest.args`
- **Role:** CLI mapping for packed virtqueue feature on controllers.
- **Key config:** `packed=true/false`.
- **Deps/Risks/Study:** Important for virtio 1.1 path enablement coverage.

### `virtio-options-controller-packed.x86_64-latest.xml`
- **Role:** Normalized XML with packed driver flags on controllers.
- **Key config:** `<driver packed='on|off'/>`.
- **Deps/Risks/Study:** Ensures packed option support per controller class.

### `virtio-options-controller-packed.xml`
- **Role:** Input for packed-controller option path.
- **Key config:** scsi+virtio-serial dual toggles.
- **Deps/Risks/Study:** Compare with ATS/IOMMU variants for symmetry.

---

### `virtio-options-disk-ats.x86_64-latest.args`
- **Role:** Disk-level ATS option mapping.
- **Key config:** `virtio-blk-pci` with `ats=true/false`.
- **Deps/Risks/Study:** Exercises per-disk feature flags in block layer.

### `virtio-options-disk-ats.x86_64-latest.xml`
- **Role:** Normalized disk XML with `driver ats='on|off'`.
- **Key config:** two file-backed disks, distinct ATS states.
- **Deps/Risks/Study:** Detects cross-device option bleed.

### `virtio-options-disk-ats.xml`
- **Role:** ATS disk input fixture.
- **Key config:** dual virtio disks with explicit PCI addresses.
- **Deps/Risks/Study:** Baseline for roundtrip comparisons.

### `virtio-options-disk-iommu.x86_64-latest.args`
- **Role:** Disk-level IOMMU platform mapping.
- **Key config:** `iommu_platform=true/false` on `virtio-blk-pci`.
- **Deps/Risks/Study:** Validates storage device IOMMU option flow.

### `virtio-options-disk-iommu.x86_64-latest.xml`
- **Role:** Normalized disk XML with `driver iommu='on|off'`.
- **Key config:** two disk endpoints with opposite states.
- **Deps/Risks/Study:** Checks boolean translation and device-locality.

### `virtio-options-disk-iommu.xml`
- **Role:** Input fixture for disk IOMMU toggles.
- **Key config:** per-disk driver flags in source XML.
- **Deps/Risks/Study:** Symmetry with ATS/packed disk tests.

### `virtio-options-disk-packed.x86_64-latest.args`
- **Role:** Disk packed-virtqueue CLI mapping.
- **Key config:** `packed=true/false` on virtio-blk.
- **Deps/Risks/Study:** Ensures modern virtio queue mode exposed in block path.

### `virtio-options-disk-packed.x86_64-latest.xml`
- **Role:** Normalized disk XML packed toggle.
- **Key config:** `<driver packed='on|off'/>`.
- **Deps/Risks/Study:** Prevents packed flag loss during formatting.

### `virtio-options-disk-packed.xml`
- **Role:** Input fixture for packed disk options.
- **Key config:** dual-disk on/off pattern.
- **Deps/Risks/Study:** Works as consistency oracle across option families.

---

### `virtio-options-fs-ats.x86_64-latest.args`
- **Role:** ATS mapping for virtio-9p filesystems.
- **Key config:** `virtio-9p-pci` with `ats=true/false`, separate `fsdev`.
- **Deps/Risks/Study:** Couples filesystem backend config with virtio option toggles.

### `virtio-options-fs-ats.x86_64-latest.xml`
- **Role:** Normalized filesystem XML with ATS driver flags.
- **Key config:** `<filesystem ...><driver ats='on|off'/>`.
- **Deps/Risks/Study:** Verifies option sits under filesystem driver, not global.

### `virtio-options-fs-ats.xml`
- **Role:** Input fixture for filesystem ATS.
- **Key config:** two mount filesystems with opposite ATS values.
- **Deps/Risks/Study:** Good for option scoping checks.

### `virtio-options-fs-iommu.x86_64-latest.args`
- **Role:** IOMMU platform mapping for virtio-9p.
- **Key config:** `iommu_platform=true/false`.
- **Deps/Risks/Study:** Validates path from XML `<driver iommu>` to QEMU property.

### `virtio-options-fs-iommu.x86_64-latest.xml`
- **Role:** Normalized filesystem IOMMU XML.
- **Key config:** `<driver iommu='on|off'/>`.
- **Deps/Risks/Study:** Symmetry with ATS/packed filesystem tests.

### `virtio-options-fs-iommu.xml`
- **Role:** Input fixture for filesystem IOMMU flags.
- **Key config:** dual mounts + explicit PCI addr.
- **Deps/Risks/Study:** Detects parser regressions for fs driver subelements.

### `virtio-options-fs-packed.x86_64-latest.args`
- **Role:** Packed queue mapping for virtio-9p.
- **Key config:** `packed=true/false` on `virtio-9p-pci`.
- **Deps/Risks/Study:** Ensures packed support extends beyond net/block.

### `virtio-options-fs-packed.x86_64-latest.xml`
- **Role:** Normalized filesystem packed XML.
- **Key config:** `<driver packed='on|off'/>`.
- **Deps/Risks/Study:** Guards against partial device-class implementation.

### `virtio-options-fs-packed.xml`
- **Role:** Input fixture for filesystem packed flags.
- **Key config:** mirrored on/off mount entries.
- **Deps/Risks/Study:** Cross-check with generated args.

---

### `virtio-options-input-ats.x86_64-latest.args`
- **Role:** ATS mapping for virtio input devices.
- **Key config:** `virtio-mouse-pci`/`virtio-keyboard-pci` `ats=true/false`.
- **Deps/Risks/Study:** Confirms virtio-input supports same option framework.

### `virtio-options-input-ats.x86_64-latest.xml`
- **Role:** Normalized input XML with ATS flags.
- **Key config:** `<input bus='virtio'><driver ats='on|off'/>`.
- **Deps/Risks/Study:** Includes default PS/2 inputs; useful for understanding added defaults.

### `virtio-options-input-ats.xml`
- **Role:** Input fixture for ATS on virtio input.
- **Key config:** explicit PCI addresses for mouse/keyboard virtio.
- **Deps/Risks/Study:** Tests parser around `<input>` driver subelements.

### `virtio-options-input-iommu.x86_64-latest.args`
- **Role:** IOMMU mapping for virtio input.
- **Key config:** `iommu_platform=true/false`.
- **Deps/Risks/Study:** Option coverage for human-interface virtio endpoints.

### `virtio-options-input-iommu.x86_64-latest.xml`
- **Role:** Normalized input XML IOMMU on/off.
- **Key config:** `<driver iommu='on|off'/>` under virtio input.
- **Deps/Risks/Study:** Confirms same DSL across device classes.

### `virtio-options-input-iommu.xml`
- **Role:** Input fixture for IOMMU on input devices.
- **Key config:** dual virtio input nodes.
- **Deps/Risks/Study:** Pair with ATS/packed variants for full matrix.

### `virtio-options-input-packed.x86_64-latest.args`
- **Role:** Packed queue mapping for virtio input.
- **Key config:** `packed=true/false` on mouse/keyboard virtio-pci.
- **Deps/Risks/Study:** Regression guard for less-common packed consumers.

### `virtio-options-input-packed.x86_64-latest.xml`
- **Role:** Normalized input XML packed toggles.
- **Key config:** `<driver packed='on|off'/>`.
- **Deps/Risks/Study:** Verifies consistent serializer behavior.

### `virtio-options-input-packed.xml`
- **Role:** Input fixture for packed option.
- **Key config:** virtio mouse+keyboard, PCI-addressed.
- **Deps/Risks/Study:** Helps isolate option mapping independent of other devices.

---

### `virtio-options-memballoon-ats.x86_64-latest.args`
- **Role:** ATS option mapping for virtio balloon.
- **Key config:** `virtio-balloon-pci` with `ats=true`.
- **Deps/Risks/Study:** Ensures singleton device class still honors option DSL.

### `virtio-options-memballoon-ats.x86_64-latest.xml`
- **Role:** Normalized balloon XML with ATS.
- **Key config:** `<memballoon><driver ats='on'/></memballoon>`.
- **Deps/Risks/Study:** Slight structural difference (driver nested after address) worth noting.

### `virtio-options-memballoon-ats.xml`
- **Role:** Input fixture for balloon ATS.
- **Key config:** minimal config with explicit PCI address.
- **Deps/Risks/Study:** Good for serializer ordering tests.

### `virtio-options-memballoon-freepage-reporting.x86_64-latest.args`
- **Role:** CLI mapping for balloon free-page reporting.
- **Key config:** QEMU property `free-page-reporting=true`.
- **Deps/Risks/Study:** Feature-gated by QEMU version/capability.

### `virtio-options-memballoon-freepage-reporting.x86_64-latest.xml`
- **Role:** Normalized XML for free page reporting.
- **Key config:** `<memballoon ... freePageReporting='on'>`.
- **Deps/Risks/Study:** Distinct from driver subelement flags; attribute-level mapping.

### `virtio-options-memballoon-freepage-reporting.xml`
- **Role:** Input fixture for freePageReporting attribute.
- **Key config:** direct device attribute, not `<driver>`.
- **Deps/Risks/Study:** Ensures parser accepts both attribute and driver-style options correctly.

### `virtio-options-memballoon-iommu.x86_64-latest.args`
- **Role:** Balloon IOMMU mapping.
- **Key config:** `iommu_platform=true`.
- **Deps/Risks/Study:** Checks single-flag path from XML.

### `virtio-options-memballoon-iommu.x86_64-latest.xml`
- **Role:** Normalized balloon XML with `<driver iommu='on'/>`.
- **Key config:** driver nested in memballoon.
- **Deps/Risks/Study:** Serializer consistency with ATS/packed variants.

### `virtio-options-memballoon-iommu.xml`
- **Role:** Input fixture for balloon IOMMU.
- **Key config:** explicit PCI addr + driver flag.
- **Deps/Risks/Study:** Straightforward feature-plumbing test.

### `virtio-options-memballoon-packed.x86_64-latest.args`
- **Role:** Balloon packed queue CLI mapping.
- **Key config:** `packed=true`.
- **Deps/Risks/Study:** Ensures packed coverage includes balloon driver.

### `virtio-options-memballoon-packed.x86_64-latest.xml`
- **Role:** Normalized balloon packed XML.
- **Key config:** `<driver packed='on'/>`.
- **Deps/Risks/Study:** Another parser/serializer consistency point.

### `virtio-options-memballoon-packed.xml`
- **Role:** Input fixture for balloon packed flag.
- **Key config:** concise memballoon option case.
- **Deps/Risks/Study:** Useful minimal reproducer for packed handling bugs.

---

### `virtio-options-net-ats.x86_64-latest.args`
- **Role:** ATS mapping for virtio-net.
- **Key config:** two NICs with `ats=true/false`.
- **Deps/Risks/Study:** Confirms per-interface option independence.

### `virtio-options-net-ats.x86_64-latest.xml`
- **Role:** Normalized interface XML ATS on/off.
- **Key config:** `<interface><driver ats='on|off'/></interface>`.
- **Deps/Risks/Study:** Includes default PS/2/audio/balloon additions in full XML.

### `virtio-options-net-ats.xml`
- **Role:** Input fixture for NIC ATS options.
- **Key config:** user-mode network, two MACs.
- **Deps/Risks/Study:** Good for multi-interface mapping tests.

### `virtio-options-net-iommu.x86_64-latest.args`
- **Role:** IOMMU mapping for virtio-net.
- **Key config:** `iommu_platform=true/false`.
- **Deps/Risks/Study:** Ensures NIC IOMMU option translated per device.

### `virtio-options-net-iommu.x86_64-latest.xml`
- **Role:** Normalized NIC XML with `driver iommu='on|off'`.
- **Key config:** dual interface case.
- **Deps/Risks/Study:** Prevents wrong default propagation to all NICs.

### `virtio-options-net-iommu.xml`
- **Role:** Input fixture for NIC IOMMU toggles.
- **Key config:** mirrored dual-NIC setup.
- **Deps/Risks/Study:** Matrix coverage with ATS/packed variants.

### `virtio-options-net-packed.x86_64-latest.args`
- **Role:** Packed queue mapping for virtio-net.
- **Key config:** `packed=true/false` per NIC.
- **Deps/Risks/Study:** Critical for performance-oriented virtio-net mode validation.

### `virtio-options-net-packed.x86_64-latest.xml`
- **Role:** Normalized NIC packed XML.
- **Key config:** driver `packed='on|off'`.
- **Deps/Risks/Study:** Ensures serializer preserves per-interface packed state.

### `virtio-options-net-packed.xml`
- **Role:** Input fixture for packed NIC options.
- **Key config:** two interfaces, explicit PCI addresses.
- **Deps/Risks/Study:** Compare with generated CLI for property fidelity.

---

### `virtio-options-rng-ats.x86_64-latest.args`
- **Role:** ATS mapping for virtio-rng.
- **Key config:** two rng devices with `ats=true/false`, separate rng objects.
- **Deps/Risks/Study:** Validates multi-RNG object/device binding plus option flags.

### `virtio-options-rng-ats.x86_64-latest.xml`
- **Role:** Normalized RNG XML ATS matrix.
- **Key config:** `<rng><driver ats='on|off'/></rng>`.
- **Deps/Risks/Study:** Ensures backend path retained per RNG.

### `virtio-options-rng-ats.xml`
- **Role:** Input fixture for RNG ATS options.
- **Key config:** two virtio RNG devices on same guest.
- **Deps/Risks/Study:** Good multi-instance option-scoping case.

### `virtio-options-rng-iommu.x86_64-latest.args`
- **Role:** RNG IOMMU platform mapping.
- **Key config:** `iommu_platform=true/false` per RNG device.
- **Deps/Risks/Study:** Tests capability across multiple instances.

### `virtio-options-rng-iommu.x86_64-latest.xml`
- **Role:** Normalized RNG XML with `iommu='on|off'`.
- **Key config:** dual RNG backend random.
- **Deps/Risks/Study:** Helps catch parser confusion between backend attrs and driver attrs.

### `virtio-options-rng-iommu.xml`
- **Role:** Input fixture for RNG IOMMU flags.
- **Key config:** dual RNG nodes, explicit PCI placement.
- **Deps/Risks/Study:** Option matrix companion to ATS/packed.

### `virtio-options-rng-packed.x86_64-latest.args`
- **Role:** RNG packed queue mapping.
- **Key config:** `packed=true/false`.
- **Deps/Risks/Study:** Ensures packed option supported in entropy device path.

### `virtio-options-rng-packed.x86_64-latest.xml`
- **Role:** Normalized RNG packed XML.
- **Key config:** `<driver packed='on|off'/>`.
- **Deps/Risks/Study:** Prevents packed attr drop in serializer.

### `virtio-options-rng-packed.xml`
- **Role:** Input fixture for RNG packed options.
- **Key config:** two RNG devices, opposite settings.
- **Deps/Risks/Study:** Multi-instance packed behavior check.

---

### `virtio-options-video-ats.x86_64-latest.args`
- **Role:** ATS mapping for vhost-user virtio video.
- **Key config:** first video via `vhost-user-vga` (primary), second `vhost-user-gpu-pci` with `ats=false`.
- **Deps/Risks/Study:** Validates video-specific virtio option propagation with chardev plumbing.

### `virtio-options-video-ats.x86_64-latest.xml`
- **Role:** Normalized video XML with ATS flags.
- **Key config:** `<video><driver name='vhostuser' ats='on|off'/>`.
- **Deps/Risks/Study:** Primary flag normalization (`primary` omitted on non-primary) is notable.

### `virtio-options-video-ats.xml`
- **Role:** Input fixture for video ATS.
- **Key config:** two virtio/vhostuser video models, explicit rendernode.
- **Deps/Risks/Study:** Compare with latest for normalization of `primary='no'`.

### `virtio-options-video-iommu.x86_64-latest.args`
- **Role:** Video IOMMU option mapping.
- **Key config:** second vhost-user GPU emitted with `iommu_platform=false`; first implicitly on via XML.
- **Deps/Risks/Study:** Device-specific property behavior differs by driver variant.

### `virtio-options-video-iommu.x86_64-latest.xml`
- **Role:** Normalized video IOMMU XML.
- **Key config:** `driver iommu='on|off' name='vhostuser'`.
- **Deps/Risks/Study:** Important for vhost-user security/isolation behavior.

### `virtio-options-video-iommu.xml`
- **Role:** Input fixture for video IOMMU toggles.
- **Key config:** dual video definitions with explicit primary yes/no.
- **Deps/Risks/Study:** Check normalization of non-primary marker.

### `virtio-options-video-packed.x86_64-latest.args`
- **Role:** Video packed queue mapping.
- **Key config:** second video uses `packed=false`; first represented as `vhost-user-vga`.
- **Deps/Risks/Study:** Mixed driver families can serialize differently; regression-prone.

### `virtio-options-video-packed.x86_64-latest.xml`
- **Role:** Normalized video packed XML.
- **Key config:** `driver packed='on|off'`.
- **Deps/Risks/Study:** Ensures packed option survives in vhostuser video path.

### `virtio-options-video-packed.xml`
- **Role:** Input fixture for video packed flags.
- **Key config:** two video devices, one primary.
- **Deps/Risks/Study:** Cross-check with ATS/IOMMU semantics.

---

### `virtio-options.x86_64-latest.args`
- **Role:** Comprehensive integration argv for virtio options matrix.
- **Key config:** widespread `iommu_platform+ats+packed+page-per-vq` across scsi/serial/mem/disk/fs/net/input/video/balloon/rng; includes `virtio-mem`, NUMA, RSS/hash.
- **Deps/Risks/Study:** High-value end-to-end test; most likely to catch cross-subsystem regressions.

### `virtio-options.x86_64-latest.xml`
- **Role:** Expanded canonical XML for full virtio option stack.
- **Key config:** driver attrs (`iommu/ats/packed/page_per_vq`) repeated across many device classes; virtio-mem target/source details.
- **Deps/Risks/Study:** Study this as schema reference for advanced virtio tuning in libvirt.

### `virtio-options.xml`
- **Role:** Input fixture for the comprehensive matrix test.
- **Key config:** same advanced options with less normalized defaults.
- **Deps/Risks/Study:** Ideal for roundtrip parser+formatter+CLI coverage.

---

### `virtio-rng-builtin.x86_64-latest.args`
- **Role:** CLI mapping for RNG backend `builtin`.
- **Key config:** `-object rng-builtin` + `virtio-rng-pci`.
- **Deps/Risks/Study:** KVM domain type; backend capability may depend on QEMU version.

### `virtio-rng-builtin.x86_64-latest.xml`
- **Role:** Normalized XML for builtin entropy source.
- **Key config:** `<backend model='builtin'/>`.
- **Deps/Risks/Study:** Distinct from `random`/`egd`; good capability-detection reference.

### `virtio-rng-builtin.xml`
- **Role:** Input fixture for builtin RNG backend.
- **Key config:** minimal RNG definition under kvm.
- **Deps/Risks/Study:** Compare defaults added in latest output.

### `virtio-rng-ccw.s390x-latest.args`
- **Role:** s390x CCW transport RNG mapping.
- **Key config:** `virtio-rng-ccw`, explicit `devno`, machine `s390-ccw-virtio`.
- **Deps/Risks/Study:** Architecture-specific transport test; checks ccw address serialization.

### `virtio-rng-ccw.s390x-latest.xml`
- **Role:** Normalized s390x XML with RNG and other ccw devices.
- **Key config:** `<address type='ccw' cssid/ssid/devno>`, `<panic model='s390'/>`.
- **Deps/Risks/Study:** Important reference for non-PCI virtio addressing.

### `virtio-rng-ccw.xml`
- **Role:** Input fixture for s390x RNG.
- **Key config:** partial ccw addressing and virtio console.
- **Deps/Risks/Study:** Normalization tightens formatting (`ssid` canonical hex).

### `virtio-rng-default.x86_64-latest.args`
- **Role:** Default RNG backend command emission.
- **Key config:** `rng-random` object with `/dev/random`, fixed PCI slot.
- **Deps/Risks/Study:** Demonstrates default backend path inference when source unspecified in input.

### `virtio-rng-default.x86_64-latest.xml`
- **Role:** Normalized XML for default random backend.
- **Key config:** `<backend model='random'>/dev/random</backend>`.
- **Deps/Risks/Study:** Shows defaulting behavior and cpuset preservation.

### `virtio-rng-default.xml`
- **Role:** Input fixture omitting random path.
- **Key config:** backend model only.
- **Deps/Risks/Study:** Confirms default path insertion.

### `virtio-rng-egd-crash.x86_64-latest.err`
- **Role:** Regression/negative oracle.
- **Key config:** Missing source path for char device triggers internal error.
- **Deps/Risks/Study:** Guards against malformed EGD backend accepting invalid source shape.

### `virtio-rng-egd-crash.xml`
- **Role:** Invalid EGD fixture.
- **Key config:** backend `type='unix'` but `source` uses host/service fields (TCP-like).
- **Deps/Risks/Study:** Documents mismatch that should be rejected.

### `virtio-rng-egd-unix.x86_64-latest.args`
- **Role:** Valid unix-socket EGD CLI mapping.
- **Key config:** `-chardev socket ... server=on` + `-object rng-egd`.
- **Deps/Risks/Study:** Tests bind-mode unix socket backend translation.

### `virtio-rng-egd-unix.x86_64-latest.xml`
- **Role:** Normalized XML for unix EGD backend.
- **Key config:** `<backend model='egd' type='unix'><source mode='bind' path='...'/></backend>`.
- **Deps/Risks/Study:** Protocol details are implicit in args mapping.

### `virtio-rng-egd-unix.xml`
- **Role:** Input fixture for unix EGD.
- **Key config:** includes `<protocol type='raw'/>`.
- **Deps/Risks/Study:** Good reference for explicit protocol element handling.

### `virtio-rng-egd.x86_64-latest.args`
- **Role:** TCP EGD backend CLI mapping.
- **Key config:** `-chardev socket host=1.2.3.4,port=1234`.
- **Deps/Risks/Study:** Network entropy source has connectivity/security implications.

### `virtio-rng-egd.x86_64-latest.xml`
- **Role:** Normalized XML for EGD TCP backend.
- **Key config:** source `mode='connect' host/service`, protocol raw.
- **Deps/Risks/Study:** Confirms correct backend type conversion to QEMU chardev socket.

### `virtio-rng-egd.xml`
- **Role:** Input fixture for EGD TCP.
- **Key config:** minimal but explicit source/protocol.
- **Deps/Risks/Study:** Baseline for EGD parser behavior.

### `virtio-rng-multiple.x86_64-latest.args`
- **Role:** Multi-RNG device CLI integration test.
- **Key config:** one random backend + one EGD backend attached to separate virtio-rng devices.
- **Deps/Risks/Study:** Tests multiple RNG objects and address allocation interactions.

### `virtio-rng-multiple.x86_64-latest.xml`
- **Role:** Normalized XML showing two RNG devices.
- **Key config:** first random at slot 0x07, second EGD at 0x03.
- **Deps/Risks/Study:** Ordering/address stability can be regression-prone.

### `virtio-rng-multiple.xml`
- **Role:** Input fixture for multi-backend RNG.
- **Key config:** second RNG lacks explicit address.
- **Deps/Risks/Study:** Normalization auto-assign behavior is key learning point.

### `virtio-rng-random.x86_64-latest.args`
- **Role:** Random backend with rate-limiting mapping.
- **Key config:** `max-bytes=123,period=1234`.
- **Deps/Risks/Study:** Verifies `<rate>` conversion to QEMU device properties.

### `virtio-rng-random.x86_64-latest.xml`
- **Role:** Normalized random RNG XML.
- **Key config:** `<rate bytes='123' period='1234'/>`, backend `/dev/urandom`.
- **Deps/Risks/Study:** Useful template for entropy throttling config.

### `virtio-rng-random.xml`
- **Role:** Input fixture for random backend + rate limit.
- **Key config:** explicit `/dev/urandom`.
- **Deps/Risks/Study:** Straightforward positive baseline.

---

### `virtio-transitional-not-supported.x86_64-latest.err`
- **Role:** Negative oracle for unsupported transitional model usage.
- **Key config:** input keyboard virtio does not support transitional/non-transitional model switch.
- **Deps/Risks/Study:** Captures device-class-specific model support exceptions.

### `virtio-transitional-not-supported.xml`
- **Role:** Invalid fixture triggering above.
- **Key config:** `<input ... model='virtio-non-transitional'/>`.
- **Deps/Risks/Study:** Documents unsupported scope for model attribute.

### `virtio-transitional.x86_64-latest.args`
- **Role:** CLI mapping for transitional virtio model across device classes.
- **Key config:** `*-transitional` drivers on blk/net/scsi/serial/fs/hostdev/balloon/rng/vsock; q35 with pcie-to-pci bridge.
- **Deps/Risks/Study:** Complements non-transitional matrix; topology constraints are central.

### `virtio-transitional.x86_64-latest.xml`
- **Role:** Normalized XML for transitional model fleet.
- **Key config:** model `virtio-transitional` on supported devices, bridge/root-port expansion.
- **Deps/Risks/Study:** Ensures model propagation + PCI bridge placement logic.

### `virtio-transitional.xml`
- **Role:** Input fixture for transitional model.
- **Key config:** minimal multi-device model assignments.
- **Deps/Risks/Study:** Compare against latest output to learn auto-added topology.

---

### `vmcoreinfo.x86_64-latest.args`
- **Role:** CLI mapping for crash-kernel metadata exposure.
- **Key config:** `-device vmcoreinfo`.
- **Deps/Risks/Study:** Feature depends on QEMU support; useful for kdump tooling integration.

### `vmcoreinfo.x86_64-latest.xml`
- **Role:** Normalized XML with vmcoreinfo enabled.
- **Key config:** `<features><vmcoreinfo state='on'/></features>`.
- **Deps/Risks/Study:** Shows feature represented in `<features>` while emitted as device.

### `vmcoreinfo.xml`
- **Role:** Input fixture with shorthand vmcoreinfo tag.
- **Key config:** `<vmcoreinfo/>` without state attr.
- **Deps/Risks/Study:** Normalization to explicit state demonstrates default enable semantics.

---

### `watchdog-device.x86_64-latest.args`
- **Role:** CLI mapping for explicit PCI watchdog device.
- **Key config:** `i6300esb` + `-watchdog-action poweroff`.
- **Deps/Risks/Study:** Distinguishes hardware model choice from global watchdog action.

### `watchdog-device.x86_64-latest.xml`
- **Role:** Normalized watchdog XML with PCI address.
- **Key config:** `<watchdog model='i6300esb' action='poweroff'>`.
- **Deps/Risks/Study:** Placement on PCI bus matters for machine topology.

### `watchdog-device.xml`
- **Role:** Minimal input watchdog fixture.
- **Key config:** i6300esb poweroff.
- **Deps/Risks/Study:** Baseline for auto-added controller/input defaults.

### `watchdog-diag288.s390x-latest.args`
- **Role:** s390-specific watchdog CLI test.
- **Key config:** `-device diag288` with `-watchdog-action inject-nmi`.
- **Deps/Risks/Study:** Architecture-specific semantics; ensure action mapping is valid on s390.

### `watchdog-diag288.s390x-latest.xml`
- **Role:** Normalized s390 watchdog XML.
- **Key config:** `<watchdog model='diag288' action='inject-nmi'/>`.
- **Deps/Risks/Study:** Includes `panic model='s390'` default integration.

### `watchdog-diag288.xml`
- **Role:** Input fixture for s390 watchdog.
- **Key config:** minimal diag288 config.
- **Deps/Risks/Study:** Useful for architecture gating checks.

### `watchdog-dump.x86_64-latest.args`
- **Role:** CLI action-mapping test for watchdog dump.
- **Key config:** emitted as `-watchdog-action pause` for XML `action='dump'`.
- **Deps/Risks/Study:** Non-obvious semantic translation; high-risk regression area.

### `watchdog-dump.x86_64-latest.xml`
- **Role:** Normalized XML preserving `action='dump'`.
- **Key config:** model `ib700`.
- **Deps/Risks/Study:** Confirms libvirt-level action abstraction differs from QEMU CLI token.

### `watchdog-dump.xml`
- **Role:** Input fixture for dump action semantics.
- **Key config:** ib700 + dump.
- **Deps/Risks/Study:** Good regression test for action conversion tables.

### `watchdog-injectnmi.x86_64-latest.args`
- **Role:** CLI watchdog inject-NMI action test.
- **Key config:** `-watchdog-action inject-nmi`.
- **Deps/Risks/Study:** Straight mapping unlike dump/pause special case.

### `watchdog-injectnmi.x86_64-latest.xml`
- **Role:** Normalized watchdog XML with inject-nmi.
- **Key config:** `ib700` model.
- **Deps/Risks/Study:** Helps validate action enum handling.

### `watchdog-injectnmi.xml`
- **Role:** Input fixture for inject-nmi action.
- **Key config:** minimal watchdog + ide disk.
- **Deps/Risks/Study:** Compare with poweroff/dump variants.

### `watchdog-q35-multiple.x86_64-latest.args`
- **Role:** Multi-watchdog + q35 topology test.
- **Key config:** two `i6300esb` devices on PCI bridge; global action poweroff.
- **Deps/Risks/Study:** Complex topology and multiple devices stress action/device selection logic.

### `watchdog-q35-multiple.x86_64-latest.xml`
- **Role:** Normalized XML with two explicit i6300esb plus implicit itco watchdog.
- **Key config:** q35 root ports + pcie-to-pci bridge; watchdog triplet.
- **Deps/Risks/Study:** Important to study implicit `itco` insertion on q35 LPC path.

### `watchdog-q35-multiple.xml`
- **Role:** Input fixture with two i6300esb watchdogs.
- **Key config:** no explicit bridge/root-port in source.
- **Deps/Risks/Study:** Normalization side effects (extra itco) are key behavior.

### `watchdog.x86_64-latest.args`
- **Role:** Baseline watchdog CLI mapping.
- **Key config:** `ib700` + `-watchdog-action poweroff`.
- **Deps/Risks/Study:** Reference for default/simple watchdog path.

### `watchdog.x86_64-latest.xml`
- **Role:** Normalized baseline watchdog XML.
- **Key config:** `<watchdog model='ib700' action='poweroff'/>`, `memballoon model='none'`.
- **Deps/Risks/Study:** Confirms expected defaults on basic pc machine.

### `watchdog.xml`
- **Role:** Input fixture for baseline watchdog.
- **Key config:** ib700 action poweroff.
- **Deps/Risks/Study:** Useful control case for watchdog suite.

---

### `x86-kvm-32-on-64.x86_64-latest.args`
- **Role:** ABI/compat test: i686 guest on x86_64 emulator with KVM.
- **Key config:** `qemu-system-x86_64`, `-accel kvm`, minimal devices.
- **Deps/Risks/Study:** Checks arch mismatch handling remains valid for 32-bit guest ABI.

### `x86-kvm-32-on-64.x86_64-latest.xml`
- **Role:** Normalized XML for above compat case.
- **Key config:** `<type arch='i686' machine='pc'>` with x86_64 emulator path.
- **Deps/Risks/Study:** Distinguishes guest arch from emulator binary arch.

### `x86-kvm-32-on-64.xml`
- **Role:** Minimal input fixture for 32-on-64 case.
- **Key config:** i686 os type under kvm.
- **Deps/Risks/Study:** Good canary for host capability checks.

---

### `x86_64-default-cpu-kvm-pc.x86_64-latest.args`
- **Role:** Default CPU/model emission baseline (KVM + pc).
- **Key config:** `-cpu qemu64`, ACPI on, virtio disk/balloon default placement.
- **Deps/Risks/Study:** Core golden file for many unrelated regressions.

### `x86_64-default-cpu-kvm-pc.x86_64-latest.xml`
- **Role:** Normalized expected XML for KVM pc default CPU case.
- **Key config:** explicit `<cpu model='qemu64'>`, ACPI+APIC, default controllers/inputs.
- **Deps/Risks/Study:** Reference baseline for pc machine defaults.

### `x86_64-default-cpu-kvm-pc.xml`
- **Role:** Input fixture omitting explicit CPU stanza.
- **Key config:** simple kvm guest with qcow2 virtio disk.
- **Deps/Risks/Study:** Shows libvirt CPU default insertion behavior.

### `x86_64-default-cpu-kvm-q35.x86_64-latest.args`
- **Role:** Same default-CPU baseline but q35 machine.
- **Key config:** root-port fanout, xHCI, watchdog itco reset.
- **Deps/Risks/Study:** q35 default topology differences are critical.

### `x86_64-default-cpu-kvm-q35.x86_64-latest.xml`
- **Role:** Normalized q35 default CPU output.
- **Key config:** pcie-root + root ports + sata + virtio disk on downstream bus.
- **Deps/Risks/Study:** Primary reference for q35 auto-topology.

### `x86_64-default-cpu-kvm-q35.xml`
- **Role:** Input fixture for q35 KVM defaults.
- **Key config:** minimal disk definition.
- **Deps/Risks/Study:** Contrast with pc variant to understand default device model shifts.

### `x86_64-default-cpu-tcg-features.x86_64-latest.args`
- **Role:** TCG feature-mapping test.
- **Key config:** `-accel tcg,tb-size=100` derived from XML tb-cache.
- **Deps/Risks/Study:** Ensures TCG-specific feature block maps to accelerator options.

### `x86_64-default-cpu-tcg-features.x86_64-latest.xml`
- **Role:** Normalized XML including `<features><tcg><tb-cache .../>`.
- **Key config:** q35-like topology with tcg settings.
- **Deps/Risks/Study:** Important for non-KVM tuning path.

### `x86_64-default-cpu-tcg-features.xml`
- **Role:** Input fixture equivalent for TCG features.
- **Key config:** explicit tb-cache.
- **Deps/Risks/Study:** Roundtrip expected to preserve TCG feature semantics.

### `x86_64-default-cpu-tcg-pc.x86_64-latest.args`
- **Role:** TCG default CPU baseline on pc machine.
- **Key config:** `-accel tcg`, virtio disk/balloon standard mapping.
- **Deps/Risks/Study:** Complements KVM baseline for accelerator diff testing.

### `x86_64-default-cpu-tcg-pc.x86_64-latest.xml`
- **Role:** Normalized XML for TCG pc baseline.
- **Key config:** explicit cpu model and default peripherals.
- **Deps/Risks/Study:** Good reference for tcg vs kvm invariant pieces.

### `x86_64-default-cpu-tcg-pc.xml`
- **Role:** Minimal input for tcg pc default CPU.
- **Key config:** qcow2 virtio disk, no explicit cpu block.
- **Deps/Risks/Study:** Demonstrates cpu defaulting under qemu domain type.

### `x86_64-default-cpu-tcg-q35.x86_64-latest.args`
- **Role:** TCG default CPU baseline on q35.
- **Key config:** q35 root-port topology + xhci + itco watchdog.
- **Deps/Risks/Study:** Ensures parity with KVM q35 defaults except accel layer.

### `x86_64-default-cpu-tcg-q35.x86_64-latest.xml`
- **Role:** Normalized XML for TCG q35 case.
- **Key config:** same structural defaults as KVM q35 fixture.
- **Deps/Risks/Study:** Useful for ABI consistency across accelerators.

### `x86_64-default-cpu-tcg-q35.xml`
- **Role:** Minimal input for tcg q35 default CPU.
- **Key config:** qcow2 virtio disk only.
- **Deps/Risks/Study:** Baseline for auto-populated q35 buses/controllers.

---

### `x86_64-pc-default-models.x86_64-latest.abi-update.args`
- **Role:** ABI-update golden CLI for default model selection on `pc`.
- **Key config:** implicit model picks: `lsi`, `rtl8139`, `isa-serial`, `tpm-tis`, `cirrus-vga`, `pvpanic`.
- **Deps/Risks/Study:** Tracks stable default device model contracts across updates.

### `x86_64-pc-default-models.x86_64-latest.abi-update.xml`
- **Role:** Corresponding normalized XML snapshot for ABI update.
- **Key config:** controller/interface/tpm/video/panic defaults materialized.
- **Deps/Risks/Study:** Compare with non-abi-update version to detect default drift.

### `x86_64-pc-default-models.x86_64-latest.args`
- **Role:** Current latest CLI for pc default models.
- **Key config:** same default device set as ABI update snapshot.
- **Deps/Risks/Study:** If diverges, indicates intentional/accidental ABI change.

### `x86_64-pc-default-models.x86_64-latest.xml`
- **Role:** Current normalized XML for default-model test.
- **Key config:** explicit models: `piix3-uhci`, `lsilogic`, `rtl8139`, `tpm-tis`, `cirrus`, `panic isa`.
- **Deps/Risks/Study:** Core regression oracle for machine-default heuristics.

### `x86_64-pc-default-models.xml`
- **Role:** Sparse input relying on defaults.
- **Key config:** generic controller/video/tpm/serial/panic tags.
- **Deps/Risks/Study:** Best place to study how libvirt resolves unspecified models.

---

### `x86_64-pc-graphics.x86_64-latest.args`
- **Role:** Full desktop-like pc guest CLI with graphics stack.
- **Key config:** qxl-vga + VNC, xhci tablet, virtio-net/disk/serial/channel, RNG, PM/timer tuning.
- **Deps/Risks/Study:** Integration-heavy fixture touching many subsystems and timer/PM semantics.

### `x86_64-pc-graphics.x86_64-latest.xml`
- **Role:** Normalized XML for graphics-enabled pc profile.
- **Key config:** qxl video params, VNC autoport, guest-agent virtio channel, libosinfo metadata.
- **Deps/Risks/Study:** Reference for GUI guest defaults and osinfo-influenced layout.

### `x86_64-pc-graphics.xml`
- **Role:** Input fixture for graphics profile.
- **Key config:** high-level graphics/channel/controller declarations.
- **Deps/Risks/Study:** Compare with latest to learn defaulted addresses and added PS/2 devices.

---

### `x86_64-pc-headless.x86_64-latest.args`
- **Role:** Headless pc profile CLI.
- **Key config:** no graphics/video device, keeps serial+virtio channel, virtio disk/net/balloon/rng.
- **Deps/Risks/Study:** Contrasts with graphics profile to validate headless defaults.

### `x86_64-pc-headless.x86_64-latest.xml`
- **Role:** Normalized XML for headless configuration.
- **Key config:** PM/timer tuning present, no `<graphics>`/`<video>`.
- **Deps/Risks/Study:** Useful template for server-like VM definitions.

### `x86_64-pc-headless.xml`
- **Role:** Input fixture for headless profile.
- **Key config:** osinfo metadata, console/channel only.
- **Deps/Risks/Study:** Ensures serializer does not add accidental display devices.

---

### `x86_64-pc-minimal.x86_64-latest.abi-update.args`
- **Role:** ABI-update baseline for minimal pc guest.
- **Key config:** only usb controller and virtio balloon beyond core machine.
- **Deps/Risks/Study:** Tracks minimal-default contract stability.

### `x86_64-pc-minimal.x86_64-latest.abi-update.xml`
- **Role:** Normalized minimal XML snapshot.
- **Key config:** explicit pci-root, ps2 input, audio none, virtio balloon.
- **Deps/Risks/Study:** Canonical “smallest practical domain after normalization” reference.

---

**Cross-file study takeaways**
1. `*.xml` = source fixture intent; `*.latest.xml` = normalized expected domain; `*.args` = final QEMU CLI oracle; `*.err` = negative validation oracle.
2. Virtio option matrix (`iommu`, `ats`, `packed`, `page_per_vq`) is tested per device class and with mixed on/off pairs to catch option bleed.
3. Machine type (`pc` vs `q35` vs `s390-ccw-virtio` vs `virt-*`) drives major topology and validity rules (IOMMU support, address format, implicit watchdogs/controllers).
4. Many tests assert subtle semantic translations (e.g., watchdog `dump` → QEMU `pause`, backend default path insertion, implicit q35 `itco` watchdog).


