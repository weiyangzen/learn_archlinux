# Research: sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-subsys-mdev-vfio-ccw-duplicate-address.s390x-latest.err

Source group: `group-029809-05d397b9142c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `hostdev-subsys-mdev-vfio-ccw-boot.s390x-latest.args`
Purpose/role: Golden QEMU argv for s390x mediated device passthrough (`vfio-ccw`) with explicit boot priority.  
Key config/deps: `-device vfio-ccw ... bootindex=1 devno=fe.0.0000`, ccw virtio balloon, s390 machine; depends on mdev sysfs path and s390 QEMU backend.  
Risks/study: Boot-order regressions or ccw devno collisions can break guest boot ordering.

### `hostdev-subsys-mdev-vfio-ccw-boot.s390x-latest.xml`
Purpose/role: Canonical normalized domain XML for the boot-indexed `vfio-ccw` mdev case.  
Key config/deps: Adds normalized `managed='no'`, explicit ccw addresses, panic device, balloon address.  
Risks/study: Verify XML normalization preserves boot order and derived ccw addresses.

### `hostdev-subsys-mdev-vfio-ccw-boot.xml`
Purpose/role: Input XML fixture for boot-enabled `vfio-ccw` mdev hostdev.  
Key config/deps: Minimal source UUID + `<boot order='1'/>`; leaves many defaults implicit.  
Risks/study: Parser must infer valid ccw placement without changing semantics.

### `hostdev-subsys-mdev-vfio-ccw-duplicate-address.s390x-latest.err`
Purpose/role: Negative expected error for duplicate CCW devno assignment.  
Key config/deps: Error text asserts uniqueness check in address allocator/validator.  
Risks/study: Weak dedup checks could allow ambiguous device wiring.

### `hostdev-subsys-mdev-vfio-ccw-duplicate-address.xml`
Purpose/role: Input XML that intentionally duplicates ccw address across two mdev hostdevs.  
Key config/deps: Two `<hostdev ... model='vfio-ccw'>` entries share `devno='0x0001'`.  
Risks/study: Confirms conflict detection before argv generation.

### `hostdev-subsys-mdev-vfio-ccw-invalid-address.s390x-latest.err`
Purpose/role: Expected validation failure for wrong address type with `vfio-ccw`.  
Key config/deps: Enforces model/address compatibility (`ccw` required, `pci` forbidden).  
Risks/study: Missing guard would generate invalid QEMU device syntax.

### `hostdev-subsys-mdev-vfio-ccw-invalid-address.xml`
Purpose/role: Invalid input XML mixing `vfio-ccw` with PCI address fields.  
Key config/deps: Hostdev model is `vfio-ccw` but `<address type='pci'.../>` is provided.  
Risks/study: Useful for schema + semantic validation boundary.

### `hostdev-subsys-mdev-vfio-ccw.s390x-latest.args`
Purpose/role: Baseline argv for `vfio-ccw` mdev passthrough on s390x without explicit hostdev bootindex.  
Key config/deps: `-device vfio-ccw ... devno=fe.0.0000`, ccw balloon at `fe.0.0001`.  
Risks/study: Ensure deterministic ccw allocation and stable device IDs.

### `hostdev-subsys-mdev-vfio-ccw.s390x-latest.xml`
Purpose/role: Normalized XML output for baseline `vfio-ccw` mdev scenario.  
Key config/deps: Adds inferred ccw address, implicit PCI root controller, panic/audio defaults.  
Risks/study: Track normalization differences from input (`boot dev='hd'` insertion, controller expansion).

### `hostdev-subsys-mdev-vfio-ccw.xml`
Purpose/role: Minimal input XML for s390x mdev hostdev with `vfio-ccw`.  
Key config/deps: Only source UUID set; no explicit address or CPU model config.  
Risks/study: Validates defaulting path for ccw and managed mode.

### `hostdev-usb-address-device-boot.x86_64-latest.args`
Purpose/role: Golden argv for USB hostdev identified by bus/device and marked bootable.  
Key config/deps: `usb-host hostdevice=/dev/bus/usb/014/006 bootindex=1`; legacy pc/ide setup.  
Risks/study: Boot index arbitration between disk and hostdev can regress.

### `hostdev-usb-address-device-boot.x86_64-latest.xml`
Purpose/role: Normalized XML for USB bus/device passthrough with boot order.  
Key config/deps: `<hostdev type='usb'><address bus='14' device='6'/>` + `<boot order='1'/>`.  
Risks/study: Validate USB controller auto-add and stable PCI addressing.

### `hostdev-usb-address-device-boot.xml`
Purpose/role: Input XML for bootable USB hostdev case.  
Key config/deps: Minimal disk + USB hostdev definition; defaults expand in latest XML.  
Risks/study: Ensures boot order survives parsing/canonicalization.

### `hostdev-usb-address-device.x86_64-latest.args`
Purpose/role: Argv where disk gets `bootindex=1`, USB hostdev has no boot index.  
Key config/deps: `usb-host` device path from bus/device; ide disk prioritized.  
Risks/study: Confirms boot preference remains on disk when hostdev has no `<boot>`.

### `hostdev-usb-address-device.x86_64-latest.xml`
Purpose/role: Canonical XML for USB bus/device passthrough without hostdev boot order.  
Key config/deps: `<boot dev='hd'/>`, hostdev source by bus/device, auto controllers/inputs.  
Risks/study: Check that default boot derivation doesn’t implicitly assign hostdev priority.

### `hostdev-usb-address-device.xml`
Purpose/role: Minimal source fixture for USB passthrough by bus/device.  
Key config/deps: Hostdev uses `<address bus='14' device='6'/>`; balloon left implicit.  
Risks/study: Good baseline for comparing booted vs non-booted variant.

### `hostdev-usb-address-port.x86_64-latest.args`
Purpose/role: Argv for USB hostdev identified by bus+port topology mapping.  
Key config/deps: Emits `/dev/bus/usb/002/004` + USB port placement on emulated controller.  
Risks/study: Port-to-device resolution must be deterministic across host enumeration changes.

### `hostdev-usb-address-port.x86_64-latest.xml`
Purpose/role: Normalized XML for USB source by `bus` and `port`.  
Key config/deps: `<address bus='2' port='3'/>` in hostdev source.  
Risks/study: Tests parser behavior for port-based selector vs device-number selector.

### `hostdev-usb-address-port.xml`
Purpose/role: Input XML for USB bus/port-based hostdev matching.  
Key config/deps: Minimal disk + hostdev with port selector.  
Risks/study: Ensures semantic equivalence with device-path resolution in argv.

### `hostdev-usb-address.x86_64-latest.args`
Purpose/role: Argv for USB hostdev with guest reset policy mapping.  
Key config/deps: `guest-reset=true,guest-resets-all=false` generated from `guestReset='uninitialized'`.  
Risks/study: Reset semantics are subtle; wrong mapping can destabilize device handoff.

### `hostdev-usb-address.x86_64-latest.xml`
Purpose/role: Canonical output for USB address passthrough with explicit guest reset state and no balloon.  
Key config/deps: `<source guestReset='uninitialized'>`; `memballoon model='none'`.  
Risks/study: Watch for version-specific default behavior changes in guest reset handling.

### `hostdev-usb-address.xml`
Purpose/role: Source fixture for USB address passthrough with explicit controllers and `guestReset`.  
Key config/deps: Includes defaulted controller topology and no audio in input.  
Risks/study: Useful for round-trip stability checks of legacy attributes.

### `hostdev-usb-duplicate.x86_64-latest.err`
Purpose/role: Expected validation error for duplicate USB hostdev declarations.  
Key config/deps: Enforces identity uniqueness for same bus/device pair.  
Risks/study: Prevents duplicate assignment of one physical USB device.

### `hostdev-usb-duplicate.xml`
Purpose/role: Negative input fixture with two identical USB hostdev entries.  
Key config/deps: Same `<address bus='14' device='6'/>` repeated twice.  
Risks/study: Confirms hostdev dedup happens early.

### `hostdev-usb-vendor-product.x86_64-latest.args`
Purpose/role: Argv for USB hostdev selected by vendor/product IDs.  
Key config/deps: Resolves to specific `/dev/bus/usb/...` path and sets reset flags.  
Risks/study: Runtime resolution may be host-dependent; test guards translation logic.

### `hostdev-usb-vendor-product.x86_64-latest.xml`
Purpose/role: Canonical XML for vendor/product-based USB passthrough.  
Key config/deps: `<vendor id='0x1234'/>` + `<product id='0x4321'/>`.  
Risks/study: Ensure hex normalization and selection precedence rules.

### `hostdev-usb-vendor-product.xml`
Purpose/role: Source fixture for vendor/product USB hostdev selection.  
Key config/deps: Uses `guestReset='uninitialized'` and explicit baseline controllers.  
Risks/study: Good cross-check against bus/device addressing variant behavior.

### `hostdev-vfio-multidomain.x86_64-latest.args`
Purpose/role: Argv for VFIO PCI passthrough where source domain is non-zero (`0021`).  
Key config/deps: QEMU host string `0021:de:1f.1`; managed PCI hostdev on x86 pc machine.  
Risks/study: Domain parsing (hex/decimal) errors can mis-target hardware.

### `hostdev-vfio-multidomain.x86_64-latest.xml`
Purpose/role: Normalized XML for multidomain PCI hostdev passthrough.  
Key config/deps: Source address converted to canonical hex fields; assigned guest slot `0x02`.  
Risks/study: Confirms preservation of high domain bits and canonical formatting.

### `hostdev-vfio-multidomain.xml`
Purpose/role: Input XML using mixed numeric notations (`bus='222' slot='31'`).  
Key config/deps: Managed PCI hostdev without explicit guest address.  
Risks/study: Parser normalization from decimal to hex must be lossless.

### `hostdev-vfio-zpci-autogenerate-fids.s390x-latest.args`
Purpose/role: Argv validating automatic zPCI FID generation from provided UIDs across multiple hostdevs.  
Key config/deps: Emits separate `zpci` devices (`uid=1,fid=0` and `uid=5,fid=1`) linked to vfio-pci devices.  
Risks/study: FID allocator collisions/order dependence are key regression points.

### `hostdev-vfio-zpci-autogenerate-fids.s390x-latest.xml`
Purpose/role: Canonical XML for zPCI auto-FID behavior.  
Key config/deps: `<zpci uid='0x0001' fid='0x00000000'/>` and second with fid `1`.  
Risks/study: Check deterministic assignment across multiple domain IDs.

### `hostdev-vfio-zpci-autogenerate-fids.xml`
Purpose/role: Input XML specifying zPCI UIDs only, expecting FID auto-fill.  
Key config/deps: Two s390 PCI hostdevs with incomplete `<zpci>` data.  
Risks/study: Validates partial zPCI metadata completion path.

### `hostdev-vfio-zpci-autogenerate-uids.s390x-latest.args`
Purpose/role: Argv validating automatic UID generation when FIDs are supplied.  
Key config/deps: Generated `uid=1` for fid `0`, `uid=2` for fid `31`.  
Risks/study: UID allocator must avoid reserved/zero and duplicates.

### `hostdev-vfio-zpci-autogenerate-uids.s390x-latest.xml`
Purpose/role: Canonical XML with auto-generated zPCI UIDs and preserved FIDs.  
Key config/deps: `<zpci uid='0x0002' fid='0x0000001f'/>` for second device.  
Risks/study: Ensures stable uid generation sequence across orderings.

### `hostdev-vfio-zpci-autogenerate-uids.xml`
Purpose/role: Input XML supplying only FIDs in zPCI blocks.  
Key config/deps: Two hostdevs with `<zpci fid='...'>` and no UID.  
Risks/study: Exercises UID derivation and validation bounds.

### `hostdev-vfio-zpci-autogenerate.s390x-latest.args`
Purpose/role: Single-device zPCI auto-generation argv baseline.  
Key config/deps: Emits `zpci uid=1,fid=0` attached to one vfio-pci hostdev.  
Risks/study: Baseline for comparing multi-device allocator behavior.

### `hostdev-vfio-zpci-autogenerate.s390x-latest.xml`
Purpose/role: Normalized XML showing fully materialized zPCI tuple from empty `<address type='pci'/>`.  
Key config/deps: Added guest PCI slot + `<zpci uid='0x0001' fid='0x00000000'/>`.  
Risks/study: Detects regressions in default zPCI assignment policy.

### `hostdev-vfio-zpci-autogenerate.xml`
Purpose/role: Minimal source XML with empty guest PCI address for s390 hostdev.  
Key config/deps: No explicit uid/fid.  
Risks/study: Validates end-to-end defaulting rules.

### `hostdev-vfio-zpci-boundaries.s390x-latest.args`
Purpose/role: Boundary-value test for max zPCI UID/FID plus bridge zPCI assignment.  
Key config/deps: Uses `uid=65535,fid=4294967295` and bridge with `uid=2,fid=1`.  
Risks/study: Critical overflow/limits test for integer handling.

### `hostdev-vfio-zpci-boundaries.s390x-latest.xml`
Purpose/role: Canonical XML for zPCI lower/upper boundary values and pci-bridge mapping.  
Key config/deps: Bridge controller carries `<zpci>` in its PCI address; hostdev max values retained.  
Risks/study: Ensure max-value serialization stays unsigned and canonical.

### `hostdev-vfio-zpci-boundaries.xml`
Purpose/role: Input XML for boundary test with one fully specified and one partially specified hostdev.  
Key config/deps: Includes `uid='0xffff' fid='0xffffffff'` and second hostdev requiring defaults.  
Risks/study: Useful for mixed explicit/implicit zPCI assignment checks.

### `hostdev-vfio-zpci-ccw-memballoon.s390x-latest.args`
Purpose/role: KVM+s390 case combining zPCI hostdev with CCW virtio balloon.  
Key config/deps: Host-model CPU expansion, `zpci`+`vfio-pci`, balloon as `virtio-balloon-ccw`.  
Risks/study: Cross-bus integration (PCI/zPCI + CCW) can expose address allocator conflicts.

### `hostdev-vfio-zpci-ccw-memballoon.s390x-latest.xml`
Purpose/role: Canonical XML for mixed zPCI hostdev and ccw memballoon case.  
Key config/deps: Domain type `kvm`, host-model CPU, panic `s390`, normalized ccw addresses.  
Risks/study: Confirms feature expansion does not alter user intent.

### `hostdev-vfio-zpci-ccw-memballoon.xml`
Purpose/role: Minimal source for prior mixed-bus scenario.  
Key config/deps: Single PCI hostdev, no explicit zPCI metadata.  
Risks/study: Ensures defaults generate valid mixed topology.

### `hostdev-vfio-zpci-duplicate.s390x-latest.err`
Purpose/role: Expected runtime/validation error for duplicate reserved zPCI UID.  
Key config/deps: Error from internal reservation map (`uid 11064`).  
Risks/study: Duplicate detection must be global across all devices.

### `hostdev-vfio-zpci-duplicate.xml`
Purpose/role: Invalid XML with two hostdevs sharing same zPCI uid/fid tuple.  
Key config/deps: Both set `uid='0x1234' fid='0x00001234'`.  
Risks/study: Guards uniqueness constraints and reservation logic.

### `hostdev-vfio-zpci-invalid-uid-valid-fid.s390x-latest.err`
Purpose/role: Expected error for zero UID with valid FID.  
Key config/deps: Enforces UID range `(0, 0xffff]`.  
Risks/study: Prevents use of reserved zero UID.

### `hostdev-vfio-zpci-invalid-uid-valid-fid.xml`
Purpose/role: Negative input demonstrating zero-ish UID formatting (`0x000`).  
Key config/deps: Explicit fid set; uid invalid.  
Risks/study: Validates strict parsing despite alternate zero representations.

### `hostdev-vfio-zpci-multidomain-many.s390x-latest.args`
Purpose/role: Large-scale multidomain zPCI mapping with many hostdevs.  
Key config/deps: Eight `zpci`+`vfio-pci` pairs, varied domains/uids/fids/guest slots.  
Risks/study: Stress case for ordering determinism and uniqueness under volume.

### `hostdev-vfio-zpci-multidomain-many.s390x-latest.xml`
Purpose/role: Canonical XML for the multi-hostdev stress scenario.  
Key config/deps: Fully materialized zPCI tuples and guest PCI addresses for each source domain.  
Risks/study: Compare device ordering and mapping stability across versions.

### `hostdev-vfio-zpci-multidomain-many.xml`
Purpose/role: Source fixture with mixed completeness (some hostdevs lack uid/fid or guest address).  
Key config/deps: Exercises auto-fill amid explicit entries.  
Risks/study: Helps detect non-deterministic completion algorithms.

### `hostdev-vfio-zpci-set-zero.s390x-latest.err`
Purpose/role: Expected error for explicitly setting UID zero (and fid zero).  
Key config/deps: Same range enforcement as other UID-zero tests.  
Risks/study: Ensures normalization does not “fix up” illegal zero silently.

### `hostdev-vfio-zpci-set-zero.xml`
Purpose/role: Invalid input with `uid='0x000' fid='0x00000000'`.  
Key config/deps: Managed no, explicit guest PCI slot.  
Risks/study: Boundary validation with both tuple parts at zero.

### `hostdev-vfio-zpci-uid-set-zero.s390x-latest.err`
Purpose/role: Expected error for zero UID in simplified zPCI block.  
Key config/deps: Error string checks strict bounds.  
Risks/study: Reinforces parser consistency across XML shapes.

### `hostdev-vfio-zpci-uid-set-zero.xml`
Purpose/role: Invalid source with `<zpci uid='0x0'/>` only.  
Key config/deps: Minimal reproduction for UID-zero path.  
Risks/study: Useful for focused unit-level negative coverage.

### `hostdev-vfio-zpci-wrong-arch.x86_64-latest.err`
Purpose/role: Expected unsupported-config error when zPCI is requested on x86 binary.  
Key config/deps: Architecture capability gate (`qemu-system-x86_64` lacks zPCI).  
Risks/study: Prevents arch leakage from s390-only features.

### `hostdev-vfio-zpci-wrong-arch.xml`
Purpose/role: Invalid x86_64 domain carrying `<zpci>` subelement in hostdev address.  
Key config/deps: Managed PCI hostdev with zPCI uid/fid.  
Risks/study: Confirms feature gating happens before device emission.

### `hostdev-vfio-zpci.s390x-latest.args`
Purpose/role: Standard explicit zPCI uid/fid mapping for one s390 PCI hostdev.  
Key config/deps: `zpci uid=25,fid=31` + vfio-pci at guest slot `0x8`.  
Risks/study: Baseline for explicit mapping correctness.

### `hostdev-vfio-zpci.s390x-latest.xml`
Purpose/role: Canonical XML preserving explicit zPCI tuple and slot.  
Key config/deps: `<zpci uid='0x0019' fid='0x0000001f'/>`.  
Risks/study: Checks hex canonicalization and round-trip fidelity.

### `hostdev-vfio-zpci.xml`
Purpose/role: Source fixture corresponding to explicit zPCI mapping baseline.  
Key config/deps: Managed `no`, explicit source and guest PCI addresses.  
Risks/study: Reference for comparison with auto-generated variants.

### `hostdev-vfio.x86_64-latest.args`
Purpose/role: Golden argv for multiple VFIO PCI passthrough devices with varied driver hints.  
Key config/deps: Four `vfio-pci` devices mapped to guest slots `0x2-0x5`; managed PCI hostdevs.  
Risks/study: Driver sub-options in XML must not break plain vfio-pci emission.

### `hostdev-vfio.x86_64-latest.xml`
Purpose/role: Normalized XML showing four PCI hostdevs with different `<driver>` forms.  
Key config/deps: `driver name='vfio'`, `model='vfio-pci-igb'`, and combined form.  
Risks/study: Verify driver metadata is preserved yet compatible with emitted QEMU args.

### `hostdev-vfio.xml`
Purpose/role: Source XML for multi-hostdev VFIO coverage on x86.  
Key config/deps: Implicit guest addresses, explicit source BDFs and driver hints.  
Risks/study: Key for testing auto-address assignment order.

### `hostdevs-drive-address-conflict.x86_64-latest.err`
Purpose/role: Expected error for duplicate drive address among SCSI hostdevs.  
Key config/deps: Conflict key is drive tuple `(controller,bus,target,unit)`.  
Risks/study: Prevents two devices occupying same guest SCSI slot.

### `hostdevs-drive-address-conflict.xml`
Purpose/role: Negative input with two SCSI hostdevs intentionally sharing same guest drive address.  
Key config/deps: Distinct source units map to same `<address type='drive' ... unit='0'/>`.  
Risks/study: Validates hostdev address conflict detection for non-PCI buses.

### `hotplug-base.x86_64-latest.args`
Purpose/role: Baseline hotplug-capable VM argv used by follow-on hotplug tests.  
Key config/deps: ACPI on, virtio-scsi and virtio-serial present, minimal devices.  
Risks/study: Any baseline drift cascades into many hotplug-related tests.

### `hotplug-base.x86_64-latest.xml`
Purpose/role: Canonical XML snapshot for hotplug baseline domain.  
Key config/deps: KVM features (`acpi/apic/pae`), no balloon, seclabel none.  
Risks/study: Use as reference topology for attach/detach behavior validation.

### `hotplug-base.xml`
Purpose/role: Input definition for hotplug baseline.  
Key config/deps: Similar to latest but with fewer explicit model expansions.  
Risks/study: Round-trip should only add canonical defaults.

### `hugepages-default-1G-nodeset-2M.x86_64-latest.err`
Purpose/role: Expected error when two master hugepage sizes are implied simultaneously.  
Key config/deps: Conflict between default 1G page and nodeset-scoped 2M page.  
Risks/study: Master-page election logic must reject ambiguous configs.

### `hugepages-default-1G-nodeset-2M.xml`
Purpose/role: Negative input causing dual-master hugepage ambiguity.  
Key config/deps: `<page size='1048576'/>` plus `<page size='2048' nodeset='0'/>`.  
Risks/study: Important for NUMA + hugepage policy consistency.

### `hugepages-default-2M.x86_64-latest.args`
Purpose/role: Argv for default hugepage-backed RAM using 2M hugetlbfs mount.  
Key config/deps: `memory-backend-file` with `mem-path=/dev/hugepages2M/...`, `prealloc=true`.  
Risks/study: Host mount availability/path correctness directly affects startup.

### `hugepages-default-2M.x86_64-latest.xml`
Purpose/role: Canonical XML for 2M hugepage default config.  
Key config/deps: `<memoryBacking><hugepages><page size='2048'/>`.  
Risks/study: Validate unit conversions and consistent hugepage size propagation.

### `hugepages-default-2M.xml`
Purpose/role: Source fixture matching canonical 2M hugepage default case.  
Key config/deps: Already mostly normalized.  
Risks/study: Baseline for hugepage-enabled non-NUMA domain behavior.

### `hugepages-default-5M.x86_64-latest.err`
Purpose/role: Expected runtime/config error when requested hugepage size has no hugetlbfs mount.  
Key config/deps: Requested `5120 KiB` page unsupported by environment.  
Risks/study: Guards mount discovery fallback and user-facing diagnostics.

### `hugepages-default-5M.x86_64-latest.xml`
Purpose/role: Canonicalized XML for invalid 5MiB hugepage request.  
Key config/deps: Shows converted size `5120 KiB`, full default devices.  
Risks/study: Demonstrates normalization still occurs before failure.

### `hugepages-default-5M.xml`
Purpose/role: Input fixture expressing hugepage size as `5 MiB`.  
Key config/deps: Unit conversion path from MiB to KiB.  
Risks/study: Useful for parser unit-conversion coverage.

### `hugepages-default-system-size.x86_64-latest.args`
Purpose/role: Argv when hugepage page size equals system base page (effectively regular RAM backend).  
Key config/deps: Uses `memory-backend-ram` instead of hugetlbfs file backend.  
Risks/study: Ensures optimizer selects non-huge backend for non-hugetlb size.

### `hugepages-default-system-size.x86_64-latest.xml`
Purpose/role: Canonical XML with hugepage entry size `4 KiB` (system page size).  
Key config/deps: Explicit page config present but not mapped to hugetlbfs backend.  
Risks/study: Prevents accidental hugepage mount requirement for regular pages.

### `hugepages-default-system-size.xml`
Purpose/role: Input counterpart for system-size hugepage case.  
Key config/deps: Same as latest structure.  
Risks/study: Documents intended interpretation of `4 KiB` hugepage request.

### `hugepages-default.x86_64-latest.args`
Purpose/role: Argv for generic `<hugepages/>` default selection.  
Key config/deps: Chooses `/dev/hugepages2M/...` backend in test environment.  
Risks/study: Environment-dependent mount choice can cause portability differences.

### `hugepages-default.x86_64-latest.xml`
Purpose/role: Canonical XML for hugepages enabled without explicit size list.  
Key config/deps: `<hugepages/>` only; rest is standard pc guest.  
Risks/study: Tracks default page-size resolution policy.

### `hugepages-default.xml`
Purpose/role: Source fixture for generic hugepages enablement.  
Key config/deps: Already includes explicit controllers/balloon details.  
Risks/study: Baseline for hugepage-vs-nonhuge backend diffing.

### `hugepages-memaccess-invalid.x86_64-latest.err`
Purpose/role: Expected schema/semantic error for invalid NUMA `memAccess` value.  
Key config/deps: Rejects non-enum value `invalid`.  
Risks/study: Ensures strict enum validation for per-cell memory access policy.

### `hugepages-memaccess-invalid.xml`
Purpose/role: Negative input with mixed hugepage sizes and bad NUMA memAccess token.  
Key config/deps: Cell 1 has `memAccess='invalid'`; others valid.  
Risks/study: Confirms failure pinpoints malformed cell attribute.

### `hugepages-memaccess.x86_64-latest.args`
Purpose/role: Complex argv with per-NUMA hugepage size and per-cell shared/private access, plus DIMM hotplug memory.  
Key config/deps: Multiple `memory-backend-file` objects, `share=true/false`, thread-context prealloc, `pc-dimm`.  
Risks/study: High-complexity mapping; easy place for regression in NUMA/memory-backend generation.

### `hugepages-memaccess.x86_64-latest.xml`
Purpose/role: Canonical XML for mixed hugepage + NUMA memAccess + DIMM configuration.  
Key config/deps: Cell1 `shared`, cell2 `private`, global `<access mode='private'/>`, memnode constraints.  
Risks/study: Cross-check precedence between global memory access and per-cell overrides.

### `hugepages-memaccess.xml`
Purpose/role: Source fixture corresponding to prior complex memory policy case.  
Key config/deps: Includes memory backing, NUMA topology, and DIMM device.  
Risks/study: Reference fixture for multi-object memory backend emission.

### `hugepages-memaccess2.x86_64-latest.args`
Purpose/role: Variant where only one NUMA cell uses hugepages and others use file-backed RAM.  
Key config/deps: Mixes hugepage and non-huge `memory-backend-file` objects; DIMM hugepage-backed on node1.  
Risks/study: Verifies hybrid backend support and per-cell selection logic.

### `hugepages-memaccess2.x86_64-latest.xml`
Purpose/role: Canonical XML for hybrid hugepage/file source scenario.  
Key config/deps: `<source type='file'/>` with hugepages page only for nodeset 1.  
Risks/study: Important for heterogeneous memory deployment correctness.

### `hugepages-memaccess2.xml`
Purpose/role: Source XML for hybrid hugepage/file memaccess setup.  
Key config/deps: Same logical model as latest, used for round-trip.  
Risks/study: Guards accidental normalization loss of source type metadata.

### `hugepages-memaccess3.x86_64-latest.args`
Purpose/role: Simpler shared hugepages case for whole-VM memory.  
Key config/deps: Single `memory-backend-file` with `share=true`; KVM accel.  
Risks/study: Baseline for global shared-memory semantics.

### `hugepages-memaccess3.x86_64-latest.xml`
Purpose/role: Canonical XML with `<hugepages/>` and `<access mode='shared'/>`.  
Key config/deps: Boot menu enabled; otherwise minimal device set.  
Risks/study: Checks that shared mode maps to QEMU backend `share=true`.

### `hugepages-memaccess3.xml`
Purpose/role: Source fixture for global shared hugepages.  
Key config/deps: Same model as latest.  
Risks/study: Good sanity reference against private/default variants.

### `hugepages-nodeset-nonexist.x86_64-latest.err`
Purpose/role: Expected failure when hugepages nodeset references non-existent NUMA node.  
Key config/deps: Error `node 1 not found` in this test environment.  
Risks/study: Prevents silent misbinding of hugepage allocations.

### `hugepages-nodeset-nonexist.xml`
Purpose/role: Negative input with hugepage nodeset not present in guest NUMA topology.  
Key config/deps: One page entry bound to nodeset `1` while no NUMA cells defined.  
Risks/study: Validates topology-aware nodeset checks.

### `hugepages-nodeset.x86_64-latest.args`
Purpose/role: Argv for explicit hugepage size/nodeset mapping resolved to 2M backend.  
Key config/deps: `memory-backend-file` on `/dev/hugepages2M/...`; no NUMA cells.  
Risks/study: Confirms nodeset entry collapses to default when topology is simple.

### `hugepages-nodeset.x86_64-latest.xml`
Purpose/role: Canonical XML for single-size nodeset hugepage case.  
Key config/deps: `<page size='2048' unit='KiB'/>` normalized (nodeset omitted).  
Risks/study: Observe when nodeset becomes redundant and is stripped.

### `hugepages-nodeset.xml`
Purpose/role: Input for nodeset-based hugepage selection.  
Key config/deps: Same as normalized representation.  
Risks/study: Baseline for nodeset presence/absence behavior.

### `hugepages-numa-default-2M.x86_64-latest.args`
Purpose/role: NUMA split memory using default 2M hugepages per node.  
Key config/deps: Two `ram-node*` hugepage backends sized 256MiB/768MiB and bound via `-numa node`.  
Risks/study: NUMA cell memory partition math must be exact.

### `hugepages-numa-default-2M.x86_64-latest.xml`
Purpose/role: Canonical XML for above NUMA hugepage split.  
Key config/deps: CPU NUMA cells memory `262144` and `786432` KiB.  
Risks/study: Good fixture for validating size conversion + per-cell assignment.

### `hugepages-numa-default-2M.xml`
Purpose/role: Source XML for two-cell NUMA with 2M hugepages.  
Key config/deps: Mirrors latest content.  
Risks/study: Use for regression checks in NUMA serialization.

### `hugepages-numa-default-dimm.x86_64-latest.args`
Purpose/role: Argv combining base hugepage NUMA RAM with hugepage-backed hotpluggable DIMM.  
Key config/deps: Main RAM on 2M hugetlbfs; `pc-dimm` uses 1G hugetlbfs and nodemask `[1,2,3]`.  
Risks/study: Multi-backend + maxMemory/slots logic is fragile.

### `hugepages-numa-default-dimm.x86_64-latest.xml`
Purpose/role: Canonical XML for hugepage default with DIMM source constraints.  
Key config/deps: `<memory model='dimm'><source><nodemask>1-3</nodemask><pagesize ...1048576/>`.  
Risks/study: Check DIMM size rounding and currentMemory vs maxMemory semantics.

### `hugepages-numa-default-dimm.xml`
Purpose/role: Source fixture for hugepage + DIMM mixed memory case.  
Key config/deps: Already explicit with nodemask/pagesize.  
Risks/study: Baseline for DIMM backend path generation.

### `hugepages-numa-default.x86_64-latest.args`
Purpose/role: Argv for NUMA single-cell hugepage default guest without extra DIMMs.  
Key config/deps: One `ram-node0` hugepage backend, cpus `0-1`.  
Risks/study: Ensures memory/currentMemory asymmetry handled correctly.

### `hugepages-numa-default.x86_64-latest.xml`
Purpose/role: Canonical XML showing one NUMA cell and hugepages default.  
Key config/deps: Memory `1572863 KiB` with current `1048576 KiB`.  
Risks/study: Non-equal memory/currentMemory can hide hotplug expectations.

### `hugepages-numa-default.xml`
Purpose/role: Source XML for prior default NUMA hugepage case.  
Key config/deps: CPU block less explicit than latest (`<cpu><numa>...`).  
Risks/study: Verifies canonical CPU model insertion and crash policy preservation.

### `hugepages-numa-nodeset-nonexist.x86_64-latest.err`
Purpose/role: Expected error when hugepage nodeset includes absent node `4`.  
Key config/deps: Validator checks against defined NUMA cells `0-3`.  
Risks/study: Prevents misconfigured host binding in multi-node guests.

### `hugepages-numa-nodeset-nonexist.xml`
Purpose/role: Negative multi-cell NUMA input with invalid hugepage nodeset.  
Key config/deps: Page `2048` bound to `1,4`; 1G pages bound to `0,2-3`.  
Risks/study: Tests strict consistency between hugepage policy and NUMA topology.

### `hugepages-numa-nodeset-part.x86_64-latest.args`
Purpose/role: Hybrid NUMA memory where one cell uses regular RAM and another uses 1G hugepages.  
Key config/deps: `ram-node0` is `memory-backend-ram`; `ram-node1` is hugepage file backend.  
Risks/study: Ensures per-cell backend heterogeneity works without global hugepage assumption.

### `hugepages-numa-nodeset-part.x86_64-latest.xml`
Purpose/role: Canonical XML for partial nodeset hugepage assignment (node1 only).  
Key config/deps: `<page size='1048576' ... nodeset='1'/>`; cell0/1 split memory.  
Risks/study: Useful to test sparse hugepage bindings.

### `hugepages-numa-nodeset-part.xml`
Purpose/role: Source fixture for partial hugepage nodeset mapping.  
Key config/deps: Matches normalized semantics.  
Risks/study: Compare against full-nodeset variant to validate selection logic.

### `hugepages-numa-nodeset.x86_64-latest.args`
Purpose/role: Full 4-cell NUMA guest with mixed 1G and 2M hugepages per nodeset.  
Key config/deps: Four hugepage file backends; node1 uses 2M mount, others 1G mount.  
Risks/study: Cross-size nodeset routing is a common regression hotspot.

### `hugepages-numa-nodeset.x86_64-latest.xml`
Purpose/role: Canonical XML for mixed-size hugepage NUMA policy.  
Key config/deps: `2048KiB nodeset='1'`, `1048576KiB nodeset='0,2-3'`.  
Risks/study: Verify consistency between XML policy and generated backend paths.

### `hugepages-numa-nodeset.xml`
Purpose/role: Source fixture for the same mixed-size NUMA hugepage case.  
Key config/deps: Already fully explicit.  
Risks/study: Reference for regression diffs in memory backend generation.

### `hugepages-nvdimm.x86_64-latest.args`
Purpose/role: Argv combining hugepage-backed guest RAM and file-backed NVDIMM device.  
Key config/deps: Machine `nvdimm=on`, base RAM hugepages shared, `-device nvdimm` from `/tmp/nvdimm`.  
Risks/study: NVDIMM sizing/alignment and total memory accounting are sensitive.

### `hugepages-nvdimm.x86_64-latest.xml`
Purpose/role: Canonical XML for hugepages + NVDIMM memory model.  
Key config/deps: `<memory model='nvdimm'>` with source path and target node/size.  
Risks/study: Check conversion differences (`536870912` bytes vs `523264 KiB`) and rounding policy.

### `hugepages-nvdimm.xml`
Purpose/role: Source fixture for the same hugepage/NVDIMM configuration.  
Key config/deps: Explicit CPU topology and NUMA cell with cpuset.  
Risks/study: Baseline for NVDIMM hotplug/memory math validation.

### `hugepages-shared.x86_64-latest.args`
Purpose/role: Complex NUMA hugepage case emphasizing per-node shared/private backend flags.  
Key config/deps: Node1 `share=true`, node2 `share=false`, nodeset bindings + strict numatune.  
Risks/study: Shared flag propagation per node is easy to misapply globally.

### `hugepages-shared.x86_64-latest.xml`
Purpose/role: Canonical XML reflecting mixed memAccess with hugepages and numatune.  
Key config/deps: Cell1 `memAccess='shared'`, cell2 `private'`, page-size split 2M/1G.  
Risks/study: Validate coherence between memAccess semantics and backend `share` flags.

### `hugepages-shared.xml`
Purpose/role: Source fixture for previous shared/private mixed hugepage case.  
Key config/deps: Essentially canonical form in input.  
Risks/study: Strong reference for advanced memory policy tests.

### `hvf-aarch64-virt-headless.aarch64-latest+hvf.args`
Purpose/role: Golden argv for macOS HVF virt type on aarch64 `virt` machine with EFI and headless devices.  
Key config/deps: `-accel hvf`, pflash loader/nvram, GIC v2, pcie root ports, virtio disk/net/rng/balloon.  
Risks/study: HVF capability and firmware path dependencies are platform-specific.

### `hvf-aarch64-virt-headless.aarch64-latest+hvf.xml`
Purpose/role: Canonical HVF aarch64 XML with firmware feature defaults and explicit PCI topology.  
Key config/deps: `domain type='hvf'`, EFI loader/nvram templates, serial pl011 model, guest-agent channel.  
Risks/study: Check firmware feature inference (`secure-boot`/`enrolled-keys` off) and address determinism.

### `hvf-aarch64-virt-headless.xml`
Purpose/role: Source fixture for HVF aarch64 headless guest, with minimal topology details.  
Key config/deps: USB model none, user-mode virtio net, console/channel/rng.  
Risks/study: Used to verify expansion into explicit root-port graph.

### `hvf-x86_64-q35-headless.x86_64-latest+hvf.args`
Purpose/role: Golden argv for x86_64 Q35 guest on HVF with secure-boot OVMF and headless virtio devices.  
Key config/deps: `-accel hvf`, `smm=on`, pflash secure global, q35 root ports, isa serial, virtio stack.  
Risks/study: Sensitive to firmware file variants and host support for HVF.

### `hvf-x86_64-q35-headless.x86_64-latest+hvf.xml`
Purpose/role: Canonical HVF x86_64 XML with secure boot enabled and full controller topology.  
Key config/deps: EFI loader `secure='yes'`, SMM on, watchdog itco reset, RNG/balloon addresses.  
Risks/study: Tests rich default expansion and security-related firmware flags.

### `hvf-x86_64-q35-headless.x86_64-latest.err`
Purpose/role: Expected unsupported configuration error when binary lacks HVF virt support.  
Key config/deps: Capability check ties emulator binary to requested virt type.  
Risks/study: Prevents false-positive launch configs on non-HVF builds.

### `hvf-x86_64-q35-headless.xml`
Purpose/role: Input fixture requesting HVF x86_64 with minimal devices.  
Key config/deps: Domain type `hvf`, EFI firmware requested, virtio basics only.  
Risks/study: Validates both success path (with hvf-enabled caps) and fail path (without).

### `hwuuid-smbios-uuid-match.x86_64-latest.err`
Purpose/role: Expected error when `<hwuuid>` and SMBIOS sysinfo UUID differ.  
Key config/deps: Cross-field consistency check between identity sources.  
Risks/study: Important for guest licensing/identity stability.

### `hwuuid-smbios-uuid-match.xml`
Purpose/role: Negative input with conflicting domain UUID, hwuuid, and sysinfo UUID entry.  
Key config/deps: `<os><smbios mode='sysinfo'/>` activates sysinfo UUID usage.  
Risks/study: Ensures libvirt enforces single coherent hardware UUID.

### `hwuuid.x86_64-latest.args`
Purpose/role: Argv showing that `-uuid` uses `<hwuuid>` rather than `<uuid>`.  
Key config/deps: Domain UUID and hardware UUID intentionally differ; emitted uuid matches hwuuid.  
Risks/study: Misuse could break expected guest hardware identity persistence.

### `hwuuid.x86_64-latest.xml`
Purpose/role: Canonical XML with separate `<uuid>` and `<hwuuid>`.  
Key config/deps: Standard disk/ide/usb topology; no sysinfo block.  
Risks/study: Check round-trip keeps both IDs distinct and stable.

### `hwuuid.xml`
Purpose/role: Source fixture for hardware UUID override behavior.  
Key config/deps: Minimal form before canonical controller expansion.  
Risks/study: Baseline for UUID mapping semantics.

### `hyperv-host-model.x86_64-latest.args`
Purpose/role: Argv for Hyper-V enlightenments auto-derived from `mode='host-model'`.  
Key config/deps: CPU string includes many `hv-*` features + custom vendor id.  
Risks/study: Host-model expansion changes with capability data; test ensures deterministic expected set.

### `hyperv-host-model.x86_64-latest.xml`
Purpose/role: Canonical XML for Hyper-V host-model mode with minimal explicit subfeatures.  
Key config/deps: Only relaxed/spinlocks/xmm_input explicitly present in XML; expansion happens at argv stage.  
Risks/study: Distinguish declarative XML intent vs expanded effective CPU flags.

### `hyperv-host-model.xml`
Purpose/role: Input fixture for Hyper-V host-model behavior.  
Key config/deps: Same feature block, fewer canonical defaults.  
Risks/study: Useful for verifying host-model normalization.

### `hyperv-off.x86_64-latest.args`
Purpose/role: Argv for explicit disabling of all Hyper-V enlightenments.  
Key config/deps: CPU remains plain `qemu64`; no `hv-*` flags emitted.  
Risks/study: Confirms negative feature directives truly disable emission.

### `hyperv-off.x86_64-latest.xml`
Purpose/role: Canonical XML with `hyperv mode='custom'` and all children `state='off'`.  
Key config/deps: Includes explicit disabled list (`relaxed`, `vapic`, `synic`, etc.).  
Risks/study: Ensures off-state completeness stays in sync with supported feature set.

### `hyperv-off.xml`
Purpose/role: Source fixture for Hyper-V-off scenario (implicit custom mode).  
Key config/deps: Same off entries without explicit `mode='custom'`.  
Risks/study: Canonicalizer should inject explicit mode.

### `hyperv-panic.x86_64-latest.args`
Purpose/role: Argv for Hyper-V panic device mapping to CPU `hv-crash` capability.  
Key config/deps: CPU string contains `hv-crash` when `<panic model='hyperv'/>` exists.  
Risks/study: Missing coupling can break panic reporting in Windows guests.

### `hyperv-panic.x86_64-latest.xml`
Purpose/role: Canonical XML for hyperv panic device with otherwise minimal Hyper-V feature block.  
Key config/deps: `<panic model='hyperv'/>` in devices section.  
Risks/study: Keep device-to-CPU-feature dependency explicit in tests.

### `hyperv-panic.xml`
Purpose/role: Input fixture for hyperv panic behavior.  
Key config/deps: Standard qemu guest + panic device only.  
Risks/study: Baseline for verifying injected `hv-crash`.

### `hyperv-passthrough.x86_64-latest.args`
Purpose/role: Argv for `hyperv mode='passthrough'`.  
Key config/deps: Emits single CPU knob `hv-passthrough=on`.  
Risks/study: Must avoid combining passthrough with conflicting explicit subfeatures.

### `hyperv-passthrough.x86_64-latest.xml`
Purpose/role: Canonical XML declaring Hyper-V passthrough mode.  
Key config/deps: No individual subfeature nodes; mode alone drives behavior.  
Risks/study: Validate mutual exclusivity with custom/host-model modes.

### `hyperv-passthrough.xml`
Purpose/role: Source fixture for passthrough mode.  
Key config/deps: Matches canonical intent with simpler defaults.  
Risks/study: Round-trip should remain mode-only.

### `hyperv-spinlocks-never-notify.x86_64-latest.args`
Purpose/role: Argv for custom Hyper-V set where spinlocks retries is max (`0xffffffff`).  
Key config/deps: CPU includes large feature list + `hv-spinlocks=0xffffffff`.  
Risks/study: Boundary value for 32-bit retry field; overflow parsing risk.

### `hyperv-spinlocks-never-notify.x86_64-latest.xml`
Purpose/role: Canonical XML for full custom Hyper-V feature set including max spinlocks and nested tlbflush flags.  
Key config/deps: `vendor_id='KVM Hv'`, `evmcs/avic/emsr_bitmap/xmm_input` on, hypervclock timer present.  
Risks/study: Good exhaustive reference for feature-to-flag mapping.

### `hyperv-spinlocks-never-notify.xml`
Purpose/role: Source fixture for same max-spinlock custom hyperv case.  
Key config/deps: Spinlock retries explicitly `4294967295`.  
Risks/study: Ensures XML numeric range handles unsigned max.

### `hyperv-stimer-direct.x86_64-latest.args`
Purpose/role: Argv for minimal feature chain needed for Hyper-V synthetic timers direct mode.  
Key config/deps: Emits `hv-time,hv-vpindex,hv-synic,hv-stimer,hv-stimer-direct`.  
Risks/study: Dependency ordering matters; missing prerequisite flags can break guest boot/runtime.

### `hyperv-stimer-direct.x86_64-latest.xml`
Purpose/role: Canonical XML expressing `stimer` with nested `<direct state='on'/>`.  
Key config/deps: Hyper-V custom mode with only required flags enabled.  
Risks/study: Useful minimal dependency test for synthetic timer direct path.

### `hyperv-stimer-direct.xml`
Purpose/role: Source fixture for direct stimer mode.  
Key config/deps: Same logical structure with less canonical expansion.  
Risks/study: Ensure translator preserves minimal feature subset.

### `hyperv.x86_64-latest.args`
Purpose/role: Golden argv for broad custom Hyper-V feature enablement.  
Key config/deps: Large `hv-*` CPU flag set incl. `hv-evmcs`, `hv-avic`, and spinlocks `0x80000000`.  
Risks/study: Regression-sensitive mapping between XML feature matrix and CPU string.

### `hyperv.x86_64-latest.xml`
Purpose/role: Canonical XML for full custom Hyper-V feature configuration.  
Key config/deps: Nested tlbflush direct/extended, vendor id, hypervclock timer.  
Risks/study: Reference fixture for comprehensive Hyper-V support.

### `hyperv.xml`
Purpose/role: Source fixture for default (custom) Hyper-V-on set.  
Key config/deps: Similar to latest but without explicit mode attribute.  
Risks/study: Canonicalization should set `mode='custom'` and preserve all flags.

### `input-linux.x86_64-latest.args`
Purpose/role: Argv for evdev passthrough input (`input-linux` object).  
Key config/deps: QOM object with `evdev=/dev/input/event1234`, `repeat`, `grab_all`, `grab-toggle`.  
Risks/study: Host device permissions/path stability and grab behavior can impact usability/security.

### `input-linux.x86_64-latest.xml`
Purpose/role: Canonical XML for evdev input source config.  
Key config/deps: `<input type='evdev'><source dev=... grab='all' grabToggle='alt-alt' repeat='on'/>`.  
Risks/study: Ensure attribute mapping to QEMU object fields is exact.

### `input-linux.xml`
Purpose/role: Source fixture for evdev input passthrough.  
Key config/deps: Already explicit; includes fallback PS/2 devices.  
Risks/study: Good base for grab/repeat option regressions.

### `input-usbmouse-addr.x86_64-latest.args`
Purpose/role: Argv for USB mouse with explicit USB bus/port placement.  
Key config/deps: `usb-mouse ... port=2` on `usb.0`; normal IDE disk boot config.  
Risks/study: USB address mapping conflicts with other USB devices are possible.

### `input-usbmouse-addr.x86_64-latest.xml`
Purpose/role: Canonical XML with `<input type='mouse' bus='usb'>` and explicit USB address.  
Key config/deps: `<address type='usb' bus='0' port='2'/>`.  
Risks/study: Tests preservation of user-chosen USB topology slot.

### `input-usbmouse-addr.xml`
Purpose/role: Source fixture for addressed USB mouse.  
Key config/deps: Minimal controllers and one addressed USB input device.  
Risks/study: Round-trip should keep explicit USB port unchanged.

### `input-usbmouse.x86_64-latest.args`
Purpose/role: Argv for generic USB mouse input (no explicit USB address in XML).  
Key config/deps: Emits `usb-mouse` on default `usb.0` port `1`.  
Risks/study: Auto-port allocation can shift with device list changes.

### `input-usbmouse.x86_64-latest.xml`
Purpose/role: Canonical XML for USB mouse without explicit USB address.  
Key config/deps: Adds default PS/2 input devices and controller addresses.  
Risks/study: Validate default input stack composition rules.

### `input-usbmouse.xml`
Purpose/role: Source fixture for generic USB mouse.  
Key config/deps: Includes both USB and PS/2 mouse entries.  
Risks/study: Ensures no accidental dedup of intentionally dual pointing devices.

### `input-usbtablet.x86_64-latest.args`
Purpose/role: Argv for USB tablet input device.  
Key config/deps: Emits `usb-tablet` on default USB controller.  
Risks/study: Tablet vs mouse mapping affects absolute vs relative pointer semantics.

### `input-usbtablet.x86_64-latest.xml`
Purpose/role: Canonical XML for USB tablet plus default PS/2 inputs.  
Key config/deps: `<input type='tablet' bus='usb'/>`.  
Risks/study: Confirms stable device model translation.

### `input-usbtablet.xml`
Purpose/role: Source fixture for USB tablet case.  
Key config/deps: Similar to latest with fewer explicit defaults.  
Risks/study: Round-trip should not alter tablet bus/type semantics.

### `input-virtio-ccw.s390x-latest.args`
Purpose/role: Argv for s390 virtio-ccw input devices (keyboard/mouse/tablet) with explicit devnos.  
Key config/deps: `virtio-*-ccw` devices at `fe.0.0002/3/4`, disk and balloon also ccw-addressed.  
Risks/study: CCW devno allocation order is critical to avoid overlaps.

### `input-virtio-ccw.s390x-latest.xml`
Purpose/role: Canonical XML for virtio input on s390 ccw bus.  
Key config/deps: Each input has `<address type='ccw'...>` plus s390 panic device.  
Risks/study: Cross-check ccw numbering continuity across disk/balloon/input devices.

### `input-virtio-ccw.xml`
Purpose/role: Source fixture with minimal virtio input declarations on s390.  
Key config/deps: Disk/balloon ccw addresses given in short hex forms (`0x0`, `0x1`).  
Risks/study: Tests normalization from shorthand to padded ccw forms.

### `intel-iommu-aw-bits.x86_64-latest.args`
Purpose/role: Argv for Intel IOMMU with explicit address-width bits.  
Key config/deps: `-device intel-iommu ... intremap=on aw-bits=48`; Q35 + split irqchip.  
Risks/study: AW bits misconfiguration can affect DMA translation limits.

### `intel-iommu-aw-bits.x86_64-latest.xml`
Purpose/role: Canonical XML for Intel IOMMU `aw_bits='48'` with intremap.  
Key config/deps: `<iommu model='intel'><driver intremap='on' aw_bits='48'/>`.  
Risks/study: Confirms XML attribute naming vs QEMU option mapping.

### `intel-iommu-aw-bits.xml`
Purpose/role: Source fixture for AW bits test.  
Key config/deps: Already canonical-like.  
Risks/study: Baseline for IOMMU driver option serialization.

### `intel-iommu-caching-mode.x86_64-latest.args`
Purpose/role: Argv for Intel IOMMU caching-mode enablement.  
Key config/deps: Emits `caching-mode=true` with intremap.  
Risks/study: Device-side DMA behavior depends on correct caching flag propagation.

### `intel-iommu-caching-mode.x86_64-latest.xml`
Purpose/role: Canonical XML for caching mode on Intel IOMMU.  
Key config/deps: `<driver intremap='on' caching_mode='on'/>`.  
Risks/study: Ensure bool normalization `true`/`on` consistency.

### `intel-iommu-caching-mode.xml`
Purpose/role: Source fixture for caching mode case.  
Key config/deps: Same effective config as latest.  
Risks/study: Serves as stable serialization reference.

### `intel-iommu-device-iotlb.x86_64-latest.args`
Purpose/role: Argv enabling Intel IOMMU device IOTLB support.  
Key config/deps: `device-iotlb=true` in QEMU device args.  
Risks/study: Incorrect mapping may disable ATS/IOTLB optimizations for passthrough.

### `intel-iommu-device-iotlb.x86_64-latest.xml`
Purpose/role: Canonical XML for IOMMU iotlb setting.  
Key config/deps: `<driver intremap='on' iotlb='on'/>`.  
Risks/study: Distinguish from global caching mode; both are independent toggles.

### `intel-iommu-device-iotlb.xml`
Purpose/role: Source fixture for device-iotlb case.  
Key config/deps: Mirrors canonical config.  
Risks/study: Regression coverage for option naming conversion.

### `intel-iommu-dma-translation.x86_64-latest.args`
Purpose/role: Argv disabling DMA translation in Intel IOMMU.  
Key config/deps: `dma-translation=false` with `intremap=on`.  
Risks/study: Critical for assigned-device compatibility and security tradeoffs.

### `intel-iommu-dma-translation.x86_64-latest.xml`
Purpose/role: Canonical XML for `dma_translation='off'`.  
Key config/deps: `<driver intremap='on' dma_translation='off'/>`.  
Risks/study: Verify negative bool is preserved, not dropped as default.

### `intel-iommu-dma-translation.xml`
Purpose/role: Source fixture for DMA translation off case.  
Key config/deps: Same intent as latest.  
Risks/study: Baseline for parsing bool off-state.

### `intel-iommu-eim-autoadd-v2.x86_64-latest.abi-update.args`
Purpose/role: ABI-update golden argv proving auto-added Intel IOMMU EIM when vCPU count is high.  
Key config/deps: 288 vCPUs, q35, emitted `intel-iommu ... eim=on intremap=on`.  
Risks/study: ABI stability across capability versions (`v2`) is key.

### `intel-iommu-eim-autoadd-v2.x86_64-latest.abi-update.xml`
Purpose/role: Canonical ABI-update XML reflecting auto-added IOMMU driver options.  
Key config/deps: `<iommu model='intel'><driver intremap='on' eim='on'/>`.  
Risks/study: Ensures auto-add logic is deterministic and migratable.

### `intel-iommu-eim-autoadd-v2.xml`
Purpose/role: Source fixture with minimal `<iommu model='intel'/>` expecting auto-fill under ABI update rules.  
Key config/deps: High vCPU count triggers eim/intremap requirements.  
Risks/study: Detects changes in heuristic thresholds.

### `intel-iommu-eim-autoadd.x86_64-latest.abi-update.args`
Purpose/role: Similar ABI-update argv for non-v2 path; verifies same auto-added EIM result.  
Key config/deps: 288 vCPUs; emits `eim=on,intremap=on`.  
Risks/study: Backward ABI compatibility test.

### `intel-iommu-eim-autoadd.x86_64-latest.abi-update.xml`
Purpose/role: Canonical ABI-update XML for autoadd scenario.  
Key config/deps: Same driver tuple (`intremap` + `eim`).  
Risks/study: Confirms consistent behavior across ABI snapshots.

### `intel-iommu-eim-autoadd.xml`
Purpose/role: Source fixture without explicit IOMMU driver settings.  
Key config/deps: Designed to rely on auto-add policy from machine/vCPU context.  
Risks/study: Important to catch unintended policy drift.

### `intel-iommu-eim.x86_64-latest.args`
Purpose/role: Explicit EIM enablement argv baseline.  
Key config/deps: `intel-iommu` with `intremap=on,eim=on`.  
Risks/study: Reference for user-specified (non-auto) EIM behavior.

### `intel-iommu-eim.x86_64-latest.xml`
Purpose/role: Canonical XML for explicit EIM configuration.  
Key config/deps: `<driver intremap='on' eim='on'/>`.  
Risks/study: Confirms explicit settings match autoadd output where applicable.

### `intel-iommu-eim.xml`
Purpose/role: Source fixture for explicit EIM on Intel IOMMU.  
Key config/deps: Already canonical representation.  
Risks/study: Stable baseline for migration and qemuxml2argv tests.

### `intel-iommu-wrong-machine.x86_64-latest.err`
Purpose/role: Expected error for Intel IOMMU requested on non-Q35 machine.  
Key config/deps: Machine-type guard (`pc` unsupported for this IOMMU model).  
Risks/study: Prevents invalid topology generation for legacy chipsets.

### `intel-iommu-wrong-machine.xml`
Purpose/role: Negative input using `machine='pc'` with `<iommu model='intel'/>`.  
Key config/deps: Minimal device set; focus is machine compatibility.  
Risks/study: Validates preflight checks before argv build.

### `intel-iommu.x86_64-latest.args`
Purpose/role: Baseline argv for Intel IOMMU default settings on q35.  
Key config/deps: Emits plain `-device intel-iommu,id=iommu0`.  
Risks/study: Base behavior reference for all Intel IOMMU option variants.

### `intel-iommu.x86_64-latest.xml`
Purpose/role: Canonical XML for default Intel IOMMU device.  
Key config/deps: q35 controllers + watchdog + `<iommu model='intel'/>`.  
Risks/study: Ensure defaults do not silently enable advanced flags.

### `intel-iommu.xml`
Purpose/role: Source fixture for baseline Intel IOMMU on q35.  
Key config/deps: Matches canonical semantics.  
Risks/study: Anchor fixture for option-diff tests.

### `iommu-smmuv3-pci-bus-single.aarch64-latest.args`
Purpose/role: Argv for ARM SMMUv3 attached to one PCI expander bus in multi-bus topology.  
Key config/deps: `arm-smmuv3 primary-bus=pci.1`, two `pxb-pcie` buses, root ports, two RNG devices on different branches.  
Risks/study: Bus scoping is critical; wrong primary bus can misapply IOMMU protection.

### `iommu-smmuv3-pci-bus-single.aarch64-latest.xml`
Purpose/role: Canonical XML for SMMUv3 with `pciBus='1'` driver attribute.  
Key config/deps: Explicit expander/root-port graph and two RNG endpoints on distinct buses.  
Risks/study: Strong integration test for ARM IOMMU + complex PCI fabric; verify bus indices remain stable.

### `iommu-smmuv3-pci-bus-single.xml`
Purpose/role: Source fixture for single-PCI-bus SMMUv3 binding scenario (implicit in provided pair).  
Key config/deps: Depends on aarch64 `virt` machine, GIC, and PCI expander support in QEMU/libvirt.  
Risks/study: Study how XML intent maps to `primary-bus` in argv and how non-primary buses bypass/participate in IOMMU domain.

