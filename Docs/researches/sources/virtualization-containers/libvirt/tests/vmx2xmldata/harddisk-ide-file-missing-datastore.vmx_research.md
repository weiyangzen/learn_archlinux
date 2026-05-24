# Research: sources/virtualization-containers/libvirt/tests/vmx2xmldata/harddisk-ide-file-missing-datastore.vmx

Source group: `group-032281-9b137815b8eb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/annotation.vmx`
- **Purpose/role:** VMX input fixture for annotation escape decoding.
- **Key config/deps/integration/risk/study:** `annotation` uses VMware hex escapes (`|7C|`, `|22|`, etc.); exercises parser unescape path feeding description mapping; risk is wrong decode or double-unescape.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/annotation.xml`
- **Purpose/role:** Expected libvirt domain XML for `annotation.vmx`.
- **Key config/deps/integration/risk/study:** Verifies decoded annotation lands in `<description>` with XML escaping (`&quot;`); baseline i686 defaults confirm only annotation path changes.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/case-insensitive-1.vmx`
- **Purpose/role:** Uppercase VMX-key fixture for case-insensitive parsing.
- **Key config/deps/integration/risk/study:** Tests key/value normalization, UUID parsing, SCSI disk, bridge NIC, and numeric CPU shares (`4223`); risk is case-sensitive lookup regressions.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/case-insensitive-1.xml`
- **Purpose/role:** Golden XML for uppercase-input case.
- **Key config/deps/integration/risk/study:** Confirms normalized output (`hwuuid`, datastore path conversion, lowercased MAC) and `<cputune><shares>4223</shares>` mapping.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/case-insensitive-2.vmx`
- **Purpose/role:** Lowercase VMX-key/value fixture for case-insensitivity and symbolic shares.
- **Key config/deps/integration/risk/study:** Uses `sched.cpu.shares = "normal"` plus lowercased everything; validates symbolic-share translation and robust normalization.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/case-insensitive-2.xml`
- **Purpose/role:** Expected XML for lowercase fixture.
- **Key config/deps/integration/risk/study:** Confirms `"normal"` maps to `1000` shares and names/paths preserve lowercase content.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/cdrom-ide-device.vmx`
- **Purpose/role:** IDE ATAPI device-backed CDROM input.
- **Key config/deps/integration/risk/study:** `deviceType=atapi-cdrom` + `/dev/scd0` should map to block cdrom; risk is misclassification as file/lun.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/cdrom-ide-device.xml`
- **Purpose/role:** Golden XML for IDE device-backed CDROM.
- **Key config/deps/integration/risk/study:** Expects `<disk type='block' device='cdrom'>` on `hda` with `<readonly/>` and IDE controller creation.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/cdrom-ide-empty-2.vmx`
- **Purpose/role:** Empty ATAPI CDROM (no filename) fixture.
- **Key config/deps/integration/risk/study:** Exercises optional source handling while preserving disk slot/address metadata.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/cdrom-ide-empty-2.xml`
- **Purpose/role:** Expected XML for empty ATAPI CDROM.
- **Key config/deps/integration/risk/study:** `<source>` omitted, still block/cdrom + readonly; validates “present but media-less” behavior.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/cdrom-ide-empty.vmx`
- **Purpose/role:** IDE `cdrom-image` with `emptyBackingString`.
- **Key config/deps/integration/risk/study:** Checks special sentinel meaning “no media” for file-backed CDROM type.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/cdrom-ide-empty.xml`
- **Purpose/role:** Golden XML for empty image-backed IDE CDROM.
- **Key config/deps/integration/risk/study:** Expects `<disk type='file' device='cdrom'>` without source; prevents bogus path emission.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/cdrom-ide-file-missing-datastore.vmx`
- **Purpose/role:** CDROM path references missing datastore.
- **Key config/deps/integration/risk/study:** Validates path-resolution failure degrades to empty source rather than incorrect datastore rewrite.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/cdrom-ide-file-missing-datastore.xml`
- **Purpose/role:** Golden XML for missing-datastore case.
- **Key config/deps/integration/risk/study:** No `<source>` emitted; risk area is silently generating wrong `[datastore]` path.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/cdrom-ide-file-missing-file.vmx`
- **Purpose/role:** Datastore exists but file missing case.
- **Key config/deps/integration/risk/study:** Ensures converter omits unresolved source instead of claiming nonexistent backing file.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/cdrom-ide-file-missing-file.xml`
- **Purpose/role:** Expected XML for missing-file scenario.
- **Key config/deps/integration/risk/study:** Keeps CDROM device/address but no source, preserving topology.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/cdrom-ide-file.vmx`
- **Purpose/role:** Standard IDE ISO-backed CDROM.
- **Key config/deps/integration/risk/study:** Relative ISO name should resolve under active datastore directory.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/cdrom-ide-file.xml`
- **Purpose/role:** Golden XML for normal IDE ISO CDROM.
- **Key config/deps/integration/risk/study:** Confirms `[datastore] directory/cdrom.iso` mapping and readonly IDE disk.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/cdrom-ide-raw-auto-detect.vmx`
- **Purpose/role:** IDE raw CDROM with “auto detect”.
- **Key config/deps/integration/risk/study:** Tests special auto-detect token mapping to optional block LUN (no explicit dev path).

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/cdrom-ide-raw-auto-detect.xml`
- **Purpose/role:** Expected XML for auto-detect raw IDE CDROM.
- **Key config/deps/integration/risk/study:** Uses `<source startupPolicy='optional'/>` and `device='lun'`; this pattern recurs in raw auto-detect fixtures.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/cdrom-ide-raw-device.vmx`
- **Purpose/role:** IDE raw CDROM with explicit host device.
- **Key config/deps/integration/risk/study:** `/dev/scd0` should map to block LUN with readonly.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/cdrom-ide-raw-device.xml`
- **Purpose/role:** Golden XML for explicit raw IDE device.
- **Key config/deps/integration/risk/study:** Verifies `<source dev='/dev/scd0'/>` plus `device='lun'`.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/cdrom-scsi-device.vmx`
- **Purpose/role:** SCSI ATAPI device-backed CDROM fixture.
- **Key config/deps/integration/risk/study:** Exercises SCSI bus CDROM naming/addressing with host block device.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/cdrom-scsi-device.xml`
- **Purpose/role:** Expected XML for SCSI device CDROM.
- **Key config/deps/integration/risk/study:** Maps to `<target dev='sda' bus='scsi'>` and controller index 0.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/cdrom-scsi-empty.vmx`
- **Purpose/role:** SCSI image CDROM with `emptyBackingString`.
- **Key config/deps/integration/risk/study:** Verifies empty-media treatment on SCSI path.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/cdrom-scsi-empty.xml`
- **Purpose/role:** Golden XML for empty SCSI image CDROM.
- **Key config/deps/integration/risk/study:** File-type CDROM with omitted source; confirms consistent behavior across buses.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/cdrom-scsi-file.vmx`
- **Purpose/role:** SCSI ISO-backed CDROM.
- **Key config/deps/integration/risk/study:** Relative filename datastore resolution on SCSI branch.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/cdrom-scsi-file.xml`
- **Purpose/role:** Expected XML for SCSI ISO CDROM.
- **Key config/deps/integration/risk/study:** Confirms resolved datastore file path and readonly scsi-cdrom disk.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/cdrom-scsi-passthru.vmx`
- **Purpose/role:** SCSI passthrough CDROM device.
- **Key config/deps/integration/risk/study:** `deviceType=scsi-passthru` must become LUN block with readonly; integration with host `/vmfs/devices/...`.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/cdrom-scsi-passthru.xml`
- **Purpose/role:** Golden XML for SCSI passthrough.
- **Key config/deps/integration/risk/study:** Validates `device='lun'` and direct `source dev` mapping.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/cdrom-scsi-raw-auto-detect.vmx`
- **Purpose/role:** SCSI raw CDROM auto-detect sentinel case.
- **Key config/deps/integration/risk/study:** Same optional-source semantics as IDE auto-detect, but SCSI bus/address.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/cdrom-scsi-raw-auto-detect.xml`
- **Purpose/role:** Expected XML for SCSI raw auto-detect.
- **Key config/deps/integration/risk/study:** `<source startupPolicy='optional'/>` with SCSI target; guards parser branching logic.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/cdrom-scsi-raw-device.vmx`
- **Purpose/role:** SCSI raw CDROM explicit host device.
- **Key config/deps/integration/risk/study:** Straight device path conversion test for raw SCSI CD media.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/cdrom-scsi-raw-device.xml`
- **Purpose/role:** Golden XML for explicit SCSI raw CD device.
- **Key config/deps/integration/risk/study:** Ensures block LUN mapping and readonly behavior remain correct.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/datacenterpath.vmx`
- **Purpose/role:** Minimal VMX plus out-of-band datacenter-path test harness input.
- **Key config/deps/integration/risk/study:** No explicit key here; coupled with test environment metadata to emit VMware extension element.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/datacenterpath.xml`
- **Purpose/role:** Expected XML with VMware namespace extension.
- **Key config/deps/integration/risk/study:** Validates `<vmware:datacenterpath>` emission and namespace wiring; risk is extension drop/namespace mismatch.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/esx-in-the-wild-1.vmx`
- **Purpose/role:** Real-world ESX sample (mixed case, classic hardware).
- **Key config/deps/integration/risk/study:** Exercises normalization, shares symbolic value `low`, UUID conversion, scsi+nic mapping; high regression value.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/esx-in-the-wild-1.xml`
- **Purpose/role:** Golden conversion for wild sample 1.
- **Key config/deps/integration/risk/study:** Confirms `low -> 500` shares and expected core device set; good baseline for legacy ESX imports.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/esx-in-the-wild-10.vmx`
- **Purpose/role:** Modern ESXi Windows VM with SATA disk and many platform keys.
- **Key config/deps/integration/risk/study:** Tests `vc.uuid` vs `uuid.bios`, `vm.genid`, core topology, SATA and e1000e, ignored noise keys; risk in selecting authoritative UUID.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/esx-in-the-wild-10.xml`
- **Purpose/role:** Expected XML for wild sample 10.
- **Key config/deps/integration/risk/study:** Confirms `<genid>`, vCPU topology (2 cores), SATA controller/disk, vram scaling to 8192 KiB.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/esx-in-the-wild-11.vmx`
- **Purpose/role:** Multi-controller/multi-disk pvscsi sample.
- **Key config/deps/integration/risk/study:** Exercises sparse SCSI unit numbers (`0`, `16`) and second controller, vmxnet3 NIC; risk in target name generation for high unit numbers.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/esx-in-the-wild-11.xml`
- **Purpose/role:** Golden XML for multi-controller SCSI case.
- **Key config/deps/integration/risk/study:** Confirms target dev progression (`sda`,`sdp`,`sdbl`) and controller model `vmpvscsi` on two indexes.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/esx-in-the-wild-12.vmx`
- **Purpose/role:** ESXi 8 EFI+secure-boot VM with empty SATA CDROM.
- **Key config/deps/integration/risk/study:** `firmware=efi` + `uefi.secureBoot.enabled=TRUE` and empty SATA image verify firmware-feature mapping and empty media semantics.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/esx-in-the-wild-12.xml`
- **Purpose/role:** Expected XML for EFI secure-boot case.
- **Key config/deps/integration/risk/study:** Requires `<os firmware='efi'>` and `<firmware><feature ... secure-boot/>`; includes empty SATA CDROM without source.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/esx-in-the-wild-13.vmx`
- **Purpose/role:** Complex migrated VM with opaque network and serial network metadata.
- **Key config/deps/integration/risk/study:** Tests annotation newline decoding (`|0A`), static MAC, unsupported serial-network forms falling back; high noise from cloud metadata keys.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/esx-in-the-wild-13.xml`
- **Purpose/role:** Golden XML for sample 13 conversion.
- **Key config/deps/integration/risk/study:** Annotation becomes multiline `<description>`; opaque network collapses to named bridge; serials become `type='null'` (important unsupported-path behavior).

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/esx-in-the-wild-14.vmx`
- **Purpose/role:** Large ESXi sample with opaque network, multiple disks, many isolation/time-sync flags.
- **Key config/deps/integration/risk/study:** Tests omission/normalization of unsupported hardening keys and null-network fallback from opaque fields + zero MAC.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/esx-in-the-wild-14.xml`
- **Purpose/role:** Expected XML for wild sample 14.
- **Key config/deps/integration/risk/study:** Produces two SCSI disks, `vmpvscsi` controller, and `<interface type='null'>`; key study point is intentionally lossy network mapping.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/esx-in-the-wild-15.vmx`
- **Purpose/role:** NVMe + IDE passthrough CDROM modern VM sample.
- **Key config/deps/integration/risk/study:** Exercises NVMe controller/disk indexing, vmtools metadata noise, and host cdrom path passthrough.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/esx-in-the-wild-15.xml`
- **Purpose/role:** Golden XML for NVMe-heavy sample.
- **Key config/deps/integration/risk/study:** Confirms `<controller type='nvme'>`, targets `nvme0n1/nvme0n2`, and IDE block CDROM passthrough.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/esx-in-the-wild-16.vmx`
- **Purpose/role:** ESXi 8 EFI secure-boot VM with NVMe boot disk and empty SATA ATAPI.
- **Key config/deps/integration/risk/study:** Verifies NVMe primary disk preference, secure-boot feature mapping, and ignored non-essential platform keys.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/esx-in-the-wild-16.xml`
- **Purpose/role:** Expected XML for sample 16.
- **Key config/deps/integration/risk/study:** Contains only NVMe disk/controller in output (empty SATA ATAPI omitted), showing pruning behavior.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/esx-in-the-wild-17.vmx`
- **Purpose/role:** Windows VM with subfolder disk path and absolute datastore ISO.
- **Key config/deps/integration/risk/study:** Tests relative subdirectory VMDK resolution and `/vmfs/volumes/<uuid>/...` datastore-id conversion in CDROM source.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/esx-in-the-wild-17.xml`
- **Purpose/role:** Golden XML for sample 17.
- **Key config/deps/integration/risk/study:** Confirms second disk maps to `[datastore] directory/subfolder/...` and ISO to `[uuid] path`; includes `<genid>` extraction.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/esx-in-the-wild-2.vmx`
- **Purpose/role:** Legacy rich fixture with mixed SCSI/IDE/floppy/cpuset/cpu/mem limits.
- **Key config/deps/integration/risk/study:** Covers writeThrough, cpuset range parsing, currentMemory from `sched.mem.max`, and many legacy devices.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/esx-in-the-wild-2.xml`
- **Purpose/role:** Golden XML for legacy comprehensive mapping.
- **Key config/deps/integration/risk/study:** Key validations: `cpuset='0-2,5-7'`, currentMemory 120832 KiB, writethrough driver, multi-controller mappings.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/esx-in-the-wild-3.vmx`
- **Purpose/role:** Legacy sample with floppy file image on second floppy slot.
- **Key config/deps/integration/risk/study:** Exercises datastore UUID path conversion for ISO/FLP and cpuset list compaction.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/esx-in-the-wild-3.xml`
- **Purpose/role:** Expected XML for sample 3.
- **Key config/deps/integration/risk/study:** Confirms floppy1 becomes `fdb`, cpuset `'0,3-5'`, and generated MAC normalization.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/esx-in-the-wild-4.vmx`
- **Purpose/role:** Legacy server with dual NIC plus serial/parallel file endpoints.
- **Key config/deps/integration/risk/study:** Tests multiple interfaces and datastore-path rewrite for serial/parallel file backends.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/esx-in-the-wild-4.xml`
- **Purpose/role:** Golden XML for sample 4.
- **Key config/deps/integration/risk/study:** Verifies dual `<interface>`, serial+parallel+console file mappings, and preserved bridge names.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/esx-in-the-wild-5.vmx`
- **Purpose/role:** ESX sample with mem guarantee, annotation, and external ISO datastore path.
- **Key config/deps/integration/risk/study:** `sched.mem.minsize=256`, powerType variants, cpuid noise; validates selective extraction.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/esx-in-the-wild-5.xml`
- **Purpose/role:** Expected XML for sample 5.
- **Key config/deps/integration/risk/study:** Includes `<memtune><min_guarantee>`, description from annotation, e1000 model, and external datastore ISO rewrite.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/esx-in-the-wild-6.vmx`
- **Purpose/role:** pvscsi + vmxnet3 sample with tools ISO path.
- **Key config/deps/integration/risk/study:** Tests pvscsi controller model mapping and handling of empty floppy settings.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/esx-in-the-wild-6.xml`
- **Purpose/role:** Golden XML for sample 6.
- **Key config/deps/integration/risk/study:** Confirms `vmpvscsi` controller, `hdc` IDE cdrom placement, vmxnet3 interface model.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/esx-in-the-wild-7.vmx`
- **Purpose/role:** pvscsi disk plus SCSI passthrough CD device.
- **Key config/deps/integration/risk/study:** Exercises mixed SCSI disk/lun types on same controller and explicit `lsisas1068`/`pvscsi` distinctions in set.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/esx-in-the-wild-7.xml`
- **Purpose/role:** Expected XML for sample 7.
- **Key config/deps/integration/risk/study:** Validates second device as `device='lun'` readonly at unit 1 and vmxnet3 NIC model.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/esx-in-the-wild-8.vmx`
- **Purpose/role:** High-NIC-count VM with mixed NIC models and transient disk mode.
- **Key config/deps/integration/risk/study:** Covers 10 NICs, `independent-nonpersistent` disk, cpuid cores-per-socket topology, and multiple datastore path formats.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/esx-in-the-wild-8.xml`
- **Purpose/role:** Golden XML for sample 8.
- **Key config/deps/integration/risk/study:** Confirms 8 vCPU topology, `<transient/>` on second disk, mixed NIC model output order, and SATA ISO mapping.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/esx-in-the-wild-9.vmx`
- **Purpose/role:** Large Windows VM with lsisas1068 and annotation.
- **Key config/deps/integration/risk/study:** Tests shares scaling for 16 vCPUs, topology from `cpuid.coresPerSocket=4`, description propagation.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/esx-in-the-wild-9.xml`
- **Purpose/role:** Expected XML for sample 9.
- **Key config/deps/integration/risk/study:** Verifies shares `16000`, sockets=4 cores=4 topology, and annotation->description mapping.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/ethernet-bridged.vmx`
- **Purpose/role:** Basic bridged NIC mapping.
- **Key config/deps/integration/risk/study:** `connectionType=bridged` + static MAC path.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/ethernet-bridged.xml`
- **Purpose/role:** Golden bridged NIC output.
- **Key config/deps/integration/risk/study:** `<interface type='bridge'>` with source bridge and static MAC.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/ethernet-custom.vmx`
- **Purpose/role:** Custom vmnet NIC mapping fixture.
- **Key config/deps/integration/risk/study:** Uses `connectionType=custom` and `vnet=vmnet7`, requiring target-dev output.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/ethernet-custom.xml`
- **Purpose/role:** Expected custom NIC XML.
- **Key config/deps/integration/risk/study:** Bridge source plus `<target dev='vmnet7'/>` capture custom backend identity.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/ethernet-e1000.vmx`
- **Purpose/role:** NIC model override test (`e1000`).
- **Key config/deps/integration/risk/study:** Ensures `virtualDev` influences `<model>` for bridged NICs.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/ethernet-e1000.xml`
- **Purpose/role:** Golden e1000 NIC output.
- **Key config/deps/integration/risk/study:** Contains `<model type='e1000'/>` with static MAC/bridge.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/ethernet-generated.vmx`
- **Purpose/role:** Generated-MAC path fixture.
- **Key config/deps/integration/risk/study:** `addressType=generated` + uppercase MAC tests lowercasing and generated/static classification.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/ethernet-generated.xml`
- **Purpose/role:** Expected XML for generated MAC.
- **Key config/deps/integration/risk/study:** MAC lowercased and marked `type='generated'`.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/ethernet-nat.vmx`
- **Purpose/role:** NAT NIC mapping test.
- **Key config/deps/integration/risk/study:** `connectionType=nat` should map to libvirt `interface type='user'`.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/ethernet-nat.xml`
- **Purpose/role:** Golden NAT output.
- **Key config/deps/integration/risk/study:** Confirms no bridge source, only user-mode interface and static MAC.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/ethernet-null.vmx`
- **Purpose/role:** NIC present but disconnected from named network.
- **Key config/deps/integration/risk/study:** `addressType=vpx` + generatedAddress without networkName should become null interface.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/ethernet-null.xml`
- **Purpose/role:** Expected null-interface XML.
- **Key config/deps/integration/risk/study:** `<interface type='null'>` with generated MAC and model `e1000e`.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/ethernet-other.vmx`
- **Purpose/role:** MAC check policy mapping fixture.
- **Key config/deps/integration/risk/study:** `checkMACAddress=false` should map to `check='no'` attribute.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/ethernet-other.xml`
- **Purpose/role:** Golden XML for MAC check disable.
- **Key config/deps/integration/risk/study:** Verifies `check='no'` on `<mac>` plus bridge mapping.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/ethernet-static.vmx`
- **Purpose/role:** Basic static-MAC bridged NIC control case.
- **Key config/deps/integration/risk/study:** Serves as baseline against generated/vpx/custom variants.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/ethernet-static.xml`
- **Purpose/role:** Expected baseline bridged NIC XML.
- **Key config/deps/integration/risk/study:** Straight static MAC + source bridge mapping.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/ethernet-vds-no-params.vmx`
- **Purpose/role:** VMware distributed switch minimal metadata case.
- **Key config/deps/integration/risk/study:** Only `dvs.switchId` present; tests UUID normalization from spaced hex.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/ethernet-vds-no-params.xml`
- **Purpose/role:** Golden VDS minimal output.
- **Key config/deps/integration/risk/study:** `<interface type='vds'>` with only `switchid`; no port/portgroup/connection IDs.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/ethernet-vds.vmx`
- **Purpose/role:** Full distributed-switch metadata fixture.
- **Key config/deps/integration/risk/study:** Adds `portId`, `portgroupId`, `connectionId` to validate all VDS source attrs.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/ethernet-vds.xml`
- **Purpose/role:** Expected full VDS output.
- **Key config/deps/integration/risk/study:** Confirms complete `<source ...>` attribute set and e1000e model preservation.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/ethernet-vmxnet2.vmx`
- **Purpose/role:** Legacy vmxnet (features=15) model mapping test.
- **Key config/deps/integration/risk/study:** Ensures vmxnet device is translated to libvirt `vmxnet2`.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/ethernet-vmxnet2.xml`
- **Purpose/role:** Golden vmxnet2 NIC XML.
- **Key config/deps/integration/risk/study:** `<model type='vmxnet2'/>` is the key assertion.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/ethernet-vpx.vmx`
- **Purpose/role:** vCenter-generated MAC bridged NIC fixture.
- **Key config/deps/integration/risk/study:** `addressType=vpx` should still be treated as generated MAC on bridged interface.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/ethernet-vpx.xml`
- **Purpose/role:** Expected vpx NIC XML.
- **Key config/deps/integration/risk/study:** Confirms generated MAC typing without explicit model override.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/firmware-efi.vmx`
- **Purpose/role:** Minimal EFI firmware mapping case.
- **Key config/deps/integration/risk/study:** `firmware=efi` should set OS firmware attribute even in sparse config.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/firmware-efi.xml`
- **Purpose/role:** Golden EFI output.
- **Key config/deps/integration/risk/study:** Verifies `<os firmware='efi'>` with otherwise default domain skeleton.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/floppy-device.vmx`
- **Purpose/role:** Host device-backed floppy fixture.
- **Key config/deps/integration/risk/study:** `fileType=device` + `/dev/fd0` should map to block floppy.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/floppy-device.xml`
- **Purpose/role:** Expected XML for device floppy.
- **Key config/deps/integration/risk/study:** Confirms `<disk type='block' device='floppy'>` and FDC controller emission.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/floppy-file.vmx`
- **Purpose/role:** Two file-backed floppies fixture.
- **Key config/deps/integration/risk/study:** Tests unit mapping to `fda`/`fdb` and datastore resolution for relative names.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/floppy-file.xml`
- **Purpose/role:** Golden XML for file floppies.
- **Key config/deps/integration/risk/study:** Confirms two floppy disks on bus `fdc` with correct unit ordering.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/fusion-in-the-wild-1.vmx`
- **Purpose/role:** VMware Fusion real-world config with dual NIC and auto-detect cdrom.
- **Key config/deps/integration/risk/study:** High noise (USB/sound/3D), buslogic SCSI, auto-detect ATAPI, generated MAC offsets; parser should ignore unsupported extras cleanly.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/fusion-in-the-wild-1.xml`
- **Purpose/role:** Golden conversion for Fusion sample.
- **Key config/deps/integration/risk/study:** Key assertions: buslogic controller, optional block cdrom source, dual bridge interfaces.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/graphics-vnc.vmx`
- **Purpose/role:** VMX remote VNC graphics mapping fixture.
- **Key config/deps/integration/risk/study:** Tests enabled flag, explicit port, keymap, password translation.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/graphics-vnc.xml`
- **Purpose/role:** Expected VNC graphics XML.
- **Key config/deps/integration/risk/study:** Confirms `<graphics type='vnc' ... autoport='no'>` and keymap/passwd propagation.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/gsx-in-the-wild-1.vmx`
- **Purpose/role:** Legacy GSX sample with custom vmnet and IDE disk.
- **Key config/deps/integration/risk/study:** Exercises GSX-era keys (`pvnID`, `/dev/vmnet1`, independent mode) and sparse defaults.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/gsx-in-the-wild-1.xml`
- **Purpose/role:** Golden XML for GSX sample 1.
- **Key config/deps/integration/risk/study:** Validates custom bridge target dev path and IDE disk mapping.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/gsx-in-the-wild-2.vmx`
- **Purpose/role:** GSX variant of server profile with similar custom network.
- **Key config/deps/integration/risk/study:** Confirms parser stability under reordered keys and legacy noise fields.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/gsx-in-the-wild-2.xml`
- **Purpose/role:** Expected XML for GSX sample 2.
- **Key config/deps/integration/risk/study:** Same core mappings as sample 1, different identity/file names.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/gsx-in-the-wild-3.vmx`
- **Purpose/role:** GSX router sample with two custom vmnet interfaces.
- **Key config/deps/integration/risk/study:** Dual `ethernet{0,1}` + distinct vnet paths validates multi-NIC custom bridging.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/gsx-in-the-wild-3.xml`
- **Purpose/role:** Golden XML for GSX dual-NIC router.
- **Key config/deps/integration/risk/study:** Confirms two bridge interfaces each with `<target dev='/dev/vmnetX'/>`.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/gsx-in-the-wild-4.vmx`
- **Purpose/role:** GSX client sample with custom network and non-default memory.
- **Key config/deps/integration/risk/study:** `memsize=264` tests KiB conversion and handling of team-related/noise flags.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/gsx-in-the-wild-4.xml`
- **Purpose/role:** Expected XML for GSX client.
- **Key config/deps/integration/risk/study:** Validates memory 270336 KiB and single custom bridge mapping.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/harddisk-ide-file-missing-datastore.vmx`
- **Purpose/role:** Negative fixture for IDE VMDK path with unknown datastore.
- **Key config/deps/integration/risk/study:** Companion expected output not listed here; indicates test set may include failure/skip behavior outside this manifest.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/harddisk-ide-file.vmx`
- **Purpose/role:** Standard IDE hard disk mapping input.
- **Key config/deps/integration/risk/study:** `ata-hardDisk` + relative VMDK should become datastore-backed file disk.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/harddisk-ide-file.xml`
- **Purpose/role:** Golden XML for IDE hard disk.
- **Key config/deps/integration/risk/study:** Confirms `<target dev='hda' bus='ide'>` and IDE controller emission.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/harddisk-scsi-file-missing-file.vmx`
- **Purpose/role:** Negative fixture for missing SCSI VMDK.
- **Key config/deps/integration/risk/study:** No paired XML in this manifest; likely used by tests expecting omission/error path.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/harddisk-scsi-file.vmx`
- **Purpose/role:** Standard SCSI hard disk input fixture.
- **Key config/deps/integration/risk/study:** Baseline for scsi disk path resolution and controller auto-add.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/harddisk-scsi-file.xml`
- **Purpose/role:** Expected XML for SCSI hard disk.
- **Key config/deps/integration/risk/study:** Confirms disk target `sda` and scsi controller index 0.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/harddisk-transient.vmx`
- **Purpose/role:** Nonpersistent IDE disk mode fixture.
- **Key config/deps/integration/risk/study:** `mode=independent-nonpersistent` should convert to libvirt `<transient/>`.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/harddisk-transient.xml`
- **Purpose/role:** Golden XML for transient disk.
- **Key config/deps/integration/risk/study:** Includes `<transient/>`; key risk is losing nonpersistent semantics.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/minimal-64bit.vmx`
- **Purpose/role:** Minimal fixture choosing 64-bit guest arch.
- **Key config/deps/integration/risk/study:** `guestOS=other-64` drives arch inference only.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/minimal-64bit.xml`
- **Purpose/role:** Expected 64-bit minimal XML.
- **Key config/deps/integration/risk/study:** Verifies `<type arch='x86_64'>` while keeping all other defaults.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/minimal.vmx`
- **Purpose/role:** Absolute baseline VMX fixture.
- **Key config/deps/integration/risk/study:** Checks parser defaults when only required keys are present.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/minimal.xml`
- **Purpose/role:** Baseline expected XML.
- **Key config/deps/integration/risk/study:** Confirms default i686 arch, memory/vcpu defaults, and video model.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/parallel-device.vmx`
- **Purpose/role:** Parallel port host-device mapping fixture.
- **Key config/deps/integration/risk/study:** `fileType=device` should map to `parallel type='dev'`.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/parallel-device.xml`
- **Purpose/role:** Expected XML for device parallel port.
- **Key config/deps/integration/risk/study:** Confirms source path passthrough and target port numbering.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/parallel-file.vmx`
- **Purpose/role:** Parallel file backend fixture.
- **Key config/deps/integration/risk/study:** Relative file path should resolve under datastore directory.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/parallel-file.xml`
- **Purpose/role:** Golden XML for file-backed parallel.
- **Key config/deps/integration/risk/study:** Validates datastore-prefixed `<source path>` for parallel output.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/scsi-driver.vmx`
- **Purpose/role:** Multi-controller driver mapping matrix.
- **Key config/deps/integration/risk/study:** Covers buslogic, lsilogic, lsisas1068, pvscsi plus disk placement per controller index.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/scsi-driver.xml`
- **Purpose/role:** Expected XML for SCSI-driver matrix.
- **Key config/deps/integration/risk/study:** Confirms controller-model mapping and deterministic target dev naming across high indexes.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/scsi-writethrough.vmx`
- **Purpose/role:** SCSI writeThrough cache-policy fixture.
- **Key config/deps/integration/risk/study:** `writeThrough=true` must become libvirt driver cache attribute.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/scsi-writethrough.xml`
- **Purpose/role:** Golden XML for SCSI writethrough.
- **Key config/deps/integration/risk/study:** Includes `<driver cache='writethrough'/>`; regression risk is silent cache-mode loss.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/serial-device.vmx`
- **Purpose/role:** Two host-device serial ports fixture.
- **Key config/deps/integration/risk/study:** Tests multiple serial devices and implicit console attachment to serial0.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/serial-device.xml`
- **Purpose/role:** Expected XML for serial devices.
- **Key config/deps/integration/risk/study:** Two `<serial type='dev'>` plus `<console>` bound to port 0 confirm integration convention.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/serial-file.vmx`
- **Purpose/role:** File-backed serial port fixture.
- **Key config/deps/integration/risk/study:** Validates path resolution and mirrored serial+console file endpoints.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/serial-file.xml`
- **Purpose/role:** Golden XML for serial file backend.
- **Key config/deps/integration/risk/study:** Both serial and console use same datastore file path.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/serial-network-client.vmx`
- **Purpose/role:** TCP client serial endpoint fixture.
- **Key config/deps/integration/risk/study:** `fileName=tcp://...` + `endPoint=client` maps to connect mode/raw protocol.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/serial-network-client.xml`
- **Purpose/role:** Expected XML for serial TCP client.
- **Key config/deps/integration/risk/study:** `<source mode='connect'>` with host/service and duplicated console endpoint.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/serial-network-server.vmx`
- **Purpose/role:** TCP server serial endpoint fixture (`telnets`).
- **Key config/deps/integration/risk/study:** `endPoint=server` + scheme should map to bind mode and `protocol type='telnets'`.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/serial-network-server.xml`
- **Purpose/role:** Golden XML for serial TCP server.
- **Key config/deps/integration/risk/study:** Confirms bind host/service and telnets protocol mapping for serial/console.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/serial-pipe-client-app.vmx`
- **Purpose/role:** Named pipe serial fixture (client endpoint, app mode hint).
- **Key config/deps/integration/risk/study:** `tryNoRxLoss=true` appears ignored in output; tests lossy/ignored-key policy.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/serial-pipe-client-app.xml`
- **Purpose/role:** Expected pipe serial XML for client-app case.
- **Key config/deps/integration/risk/study:** Same as generic pipe mapping (`serial` + `console` type `pipe`).

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/serial-pipe-client-vm.vmx`
- **Purpose/role:** Named pipe client fixture (VM variant).
- **Key config/deps/integration/risk/study:** Ensures endpoint subtype differences do not alter libvirt output shape.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/serial-pipe-client-vm.xml`
- **Purpose/role:** Golden XML for client-vm pipe.
- **Key config/deps/integration/risk/study:** Identical to other pipe outputs, indicating normalized treatment.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/serial-pipe-server-app.vmx`
- **Purpose/role:** Named pipe server fixture with `tryNoRxLoss`.
- **Key config/deps/integration/risk/study:** Confirms server/client app distinctions are not surfaced in resulting domain XML.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/serial-pipe-server-app.xml`
- **Purpose/role:** Expected server-app pipe XML.
- **Key config/deps/integration/risk/study:** Same serial/console pipe structure; good for idempotence checks.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/serial-pipe-server-vm.vmx`
- **Purpose/role:** Named pipe server VM fixture.
- **Key config/deps/integration/risk/study:** Minimal endpoint variant to validate normalization.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/serial-pipe-server-vm.xml`
- **Purpose/role:** Golden XML for server-vm pipe.
- **Key config/deps/integration/risk/study:** Matches other pipe expectations; useful to catch unintended branch-specific output.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/serial-pipe.xml`
- **Purpose/role:** Canonical expected XML template for pipe serial.
- **Key config/deps/integration/risk/study:** Serves as shared expected form across multiple pipe VMX variants.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/sharedfolder.vmx`
- **Purpose/role:** VMware shared-folder (HGFS) mapping fixture.
- **Key config/deps/integration/risk/study:** Tests enable flags, host path, guest alias, and writeAccess semantics.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/sharedfolder.xml`
- **Purpose/role:** Expected libvirt filesystem device output.
- **Key config/deps/integration/risk/study:** Maps to `<filesystem type='mount' accessmode='passthrough'>`; risk is permission-mode misinterpretation.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/smbios.vmx`
- **Purpose/role:** Host SMBIOS reflection fixture.
- **Key config/deps/integration/risk/study:** `smbios.reflecthost=true` should map to OS SMBIOS host mode.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/smbios.xml`
- **Purpose/role:** Golden SMBIOS mapping output.
- **Key config/deps/integration/risk/study:** Verifies `<smbios mode='host'/>` placement under `<os>`.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/svga.vmx`
- **Purpose/role:** SVGA VRAM size scaling fixture.
- **Key config/deps/integration/risk/study:** `svga.vramSize` in bytes expected to convert to KiB in video model.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/svga.xml`
- **Purpose/role:** Expected SVGА output.
- **Key config/deps/integration/risk/study:** Confirms `8388608` bytes -> `vram='8192'` KiB.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/vtpm.vmx`
- **Purpose/role:** vTPM presence mapping fixture.
- **Key config/deps/integration/risk/study:** `vtpm.present=TRUE` plus modern Windows guest and scsi disk; validates TPM device creation.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/vtpm.xml`
- **Purpose/role:** Golden XML for vTPM conversion.
- **Key config/deps/integration/risk/study:** Expects `<tpm model='tpm-crb'><backend type='emulator' version='2.0'/>`; also checks NAT NIC and e1000e model.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/ws-in-the-wild-1.vmx`
- **Purpose/role:** VMware Workstation sample using NAT networking.
- **Key config/deps/integration/risk/study:** Tests absolute host paths (`/data/vmware/...`), NAT interface mapping, and ignoring many desktop-only flags.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/ws-in-the-wild-1.xml`
- **Purpose/role:** Expected XML for Workstation NAT sample.
- **Key config/deps/integration/risk/study:** Contains user-mode interface + e1000 model and host-absolute disk/iso sources (no datastore rewrite).

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/ws-in-the-wild-2.vmx`
- **Purpose/role:** Workstation sample variant with bridged networking (`VMnet0`).
- **Key config/deps/integration/risk/study:** Same hardware as ws-1 but connection type switch validates network mapping branch.

## `sources/virtualization-containers/libvirt/tests/vmx2xmldata/ws-in-the-wild-2.xml`
- **Purpose/role:** Golden XML for Workstation bridged sample.
- **Key config/deps/integration/risk/study:** Confirms bridge interface with source `VMnet0` and e1000 model while preserving absolute file paths.

