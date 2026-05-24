# Research: sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-cdrom-scsi-raw-auto-detect.vmx

Source group: `group-032285-11897b881128`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-annotation.vmx`
- **Purpose/Integration**: VMX fixture validating annotation string escaping in VMX output for the XML→VMX conversion path.
- **Key config/Dependencies**: `annotation` uses VMX escape sequences (`|7c`, `|22`); depends on libvirt VMware formatter and paired XML fixture.
- **Risks/Study notes**: Easy to regress on escaping/unescaping symmetry; verify literal pipes/quotes round-trip.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-annotation.xml`
- **Purpose/Integration**: Domain XML fixture asserting description text maps to VMX `annotation`.
- **Key config/Dependencies**: `<description>` includes entity-escaped quotes and literal `|`; consumed by xml2vmx tests with paired VMX.
- **Risks/Study notes**: Mixed XML entity + VMX escaping boundary is fragile; confirm no double-escaping.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-cdrom-ide-device.vmx`
- **Purpose/Integration**: Expected VMX for IDE host CD-ROM passthrough.
- **Key config/Dependencies**: `ide0:0.deviceType="atapi-cdrom"`, `fileName="/dev/scd0"`; paired with IDE block CD-ROM XML case.
- **Risks/Study notes**: Different `deviceType` semantics vs `cdrom-raw` can be confused.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-cdrom-ide-device.xml`
- **Purpose/Integration**: XML input for IDE CD-ROM mapped from host block device.
- **Key config/Dependencies**: `<disk type='block' device='cdrom'>` + `target hda/ide`; converts to atapi CD-ROM VMX.
- **Risks/Study notes**: Device kind (`cdrom` vs `lun`) selection impacts VMX `deviceType`.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-cdrom-ide-empty.vmx`
- **Purpose/Integration**: VMX fixture for IDE CD-ROM with empty media.
- **Key config/Dependencies**: `deviceType="cdrom-image"` and `fileName="emptyBackingString"` encode “tray empty”.
- **Risks/Study notes**: Sentinel string handling must remain stable and not treated as real path.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-cdrom-ide-empty.xml`
- **Purpose/Integration**: XML case for file-backed IDE CD-ROM without `<source>`.
- **Key config/Dependencies**: `<disk type='file' device='cdrom'>` target only; paired VMX expects empty backing sentinel.
- **Risks/Study notes**: Missing source must not be mis-normalized into invalid file path.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-cdrom-ide-file.vmx`
- **Purpose/Integration**: VMX expected for IDE ISO image.
- **Key config/Dependencies**: `deviceType="cdrom-image"`, absolute `/vmfs/volumes/...` path.
- **Risks/Study notes**: Datastore path formatting must align with XML bracket notation conversions.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-cdrom-ide-file.xml`
- **Purpose/Integration**: XML with datastore-style ISO source for IDE CD-ROM.
- **Key config/Dependencies**: `<source file='[testing] isos/cdrom.iso'/>`; converted to vmfs absolute VMX path.
- **Risks/Study notes**: Bracket datastore parsing is a core path-translation edge case.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-cdrom-ide-raw-auto-detect.vmx`
- **Purpose/Integration**: VMX fixture for IDE raw CD-ROM autodetect mode.
- **Key config/Dependencies**: `deviceType="cdrom-raw"`, `autodetect="true"`, `fileName="auto detect"`.
- **Risks/Study notes**: Autodetect state must map to optional source semantics, not concrete device node.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-cdrom-ide-raw-auto-detect.xml`
- **Purpose/Integration**: XML output/input representation for IDE raw CD-ROM autodetect.
- **Key config/Dependencies**: `<disk type='block' device='lun'><source startupPolicy='optional'/>`; no `dev`.
- **Risks/Study notes**: Optional source with empty dev is subtle and easy to serialize incorrectly.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-cdrom-ide-raw-device.vmx`
- **Purpose/Integration**: VMX expected for IDE raw CD-ROM bound to host device.
- **Key config/Dependencies**: `cdrom-raw` + `fileName="/dev/scd0"`.
- **Risks/Study notes**: Must not degrade into atapi or image mode during conversion.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-cdrom-ide-raw-device.xml`
- **Purpose/Integration**: XML for host-device raw IDE medium.
- **Key config/Dependencies**: `<disk type='block' device='lun'><source dev='/dev/scd0'/>`.
- **Risks/Study notes**: `device='lun'` choice is important for raw passthrough semantics.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-cdrom-scsi-device.vmx`
- **Purpose/Integration**: VMX fixture for SCSI controller CD-ROM host device.
- **Key config/Dependencies**: `scsi0.present`, `scsi0:0.deviceType="atapi-cdrom"`.
- **Risks/Study notes**: SCSI bus presence must be synthesized correctly when disk is attached.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-cdrom-scsi-device.xml`
- **Purpose/Integration**: XML for SCSI-bus CD-ROM from `/dev/scd0`.
- **Key config/Dependencies**: `<target dev='sda' bus='scsi'/>`, block/cdrom disk type.
- **Risks/Study notes**: Same source on IDE/SCSI maps to distinct VMX key namespaces.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-cdrom-scsi-empty.vmx`
- **Purpose/Integration**: VMX fixture for SCSI CD-ROM with no inserted media.
- **Key config/Dependencies**: `cdrom-image` with `emptyBackingString` sentinel.
- **Risks/Study notes**: Empty backing behavior should mirror IDE case consistently.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-cdrom-scsi-empty.xml`
- **Purpose/Integration**: XML file-backed SCSI CD-ROM without source.
- **Key config/Dependencies**: `<disk type='file' device='cdrom'>` target `sda/scsi`.
- **Risks/Study notes**: Missing source + SCSI target indexes can regress in address mapping.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-cdrom-scsi-file.vmx`
- **Purpose/Integration**: VMX expectation for SCSI ISO image CD-ROM.
- **Key config/Dependencies**: `scsi0:0.deviceType="cdrom-image"` with vmfs path.
- **Risks/Study notes**: Path translation + SCSI slot naming must remain deterministic.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-cdrom-scsi-file.xml`
- **Purpose/Integration**: XML source for SCSI CD-ROM ISO on datastore.
- **Key config/Dependencies**: `<source file='[testing] isos/cdrom.iso'/>`, bus `scsi`.
- **Risks/Study notes**: Same datastore translation logic as IDE fixture; cross-bus parity check.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-cdrom-scsi-passthru.vmx`
- **Purpose/Integration**: VMX for SCSI passthrough medium device.
- **Key config/Dependencies**: `deviceType="scsi-passthru"` and vmfs device path.
- **Risks/Study notes**: Distinguish passthru from raw cdrom type; impacts XML `device='lun'`.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-cdrom-scsi-passthru.xml`
- **Purpose/Integration**: XML representation of SCSI passthrough block lun.
- **Key config/Dependencies**: `<disk type='block' device='lun'>` source vmfs device path.
- **Risks/Study notes**: Host device path normalization should not force datastore bracket form.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-cdrom-scsi-raw-auto-detect.vmx`
- **Purpose/Integration**: VMX fixture for SCSI raw CD-ROM autodetect.
- **Key config/Dependencies**: `cdrom-raw`, `autodetect=true`, `"auto detect"` placeholder.
- **Risks/Study notes**: Same semantic pitfall as IDE raw autodetect.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-cdrom-scsi-raw-auto-detect.xml`
- **Purpose/Integration**: XML for optional SCSI raw media source.
- **Key config/Dependencies**: `<source startupPolicy='optional'/>` with lun/scsi target.
- **Risks/Study notes**: Optional startup policy serialization can be dropped accidentally.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-cdrom-scsi-raw-device.vmx`
- **Purpose/Integration**: VMX expected for fixed host-device SCSI raw CD-ROM.
- **Key config/Dependencies**: `scsi0:0.deviceType="cdrom-raw"` + `/dev/scd0`.
- **Risks/Study notes**: Must keep raw semantics and not down-convert to atapi.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-cdrom-scsi-raw-device.xml`
- **Purpose/Integration**: XML for block/lun SCSI source `/dev/scd0`.
- **Key config/Dependencies**: `<disk type='block' device='lun'>` + scsi target.
- **Risks/Study notes**: Device class mismatches can break hotplug expectations.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-datacenterpath.vmx`
- **Purpose/Integration**: VMX baseline showing `vmware:datacenterpath` extension has no direct VMX key output.
- **Key config/Dependencies**: Minimal VMX only; paired XML contains extension namespace element.
- **Risks/Study notes**: Silent drop behavior should be intentional and documented in driver.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-datacenterpath.xml`
- **Purpose/Integration**: XML extension test for VMware datacenter path metadata.
- **Key config/Dependencies**: `xmlns:vmware` + `<vmware:datacenterpath>...`.
- **Risks/Study notes**: Namespaced extension parsing often regresses if schema handling changes.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-esx-in-the-wild-1.vmx`
- **Purpose/Integration**: Real-world ESX sample covering CPU shares, SCSI disk, bridged NIC (`vpx` MAC type).
- **Key config/Dependencies**: `sched.cpu.shares=low`, `scsi0.virtualDev=lsilogic`, ethernet generated vCenter MAC.
- **Risks/Study notes**: “Wild” fixtures defend compatibility against non-minimal, legacy VMX dialects.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-esx-in-the-wild-1.xml`
- **Purpose/Integration**: Expected normalized XML from ESX sample #1.
- **Key config/Dependencies**: `<cputune><shares>500</shares>`, SCSI driver `lsilogic`, bridge interface.
- **Risks/Study notes**: Share scaling mapping must stay stable across backends.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-esx-in-the-wild-2.vmx`
- **Purpose/Integration**: Broad ESX fixture covering cpuset affinity, mem cap, multi-controller disks, floppy, NIC model.
- **Key config/Dependencies**: `sched.cpu.affinity`, `sched.mem.max`, multiple `scsi` + `ide` devices, `floppy0.fileType=device`.
- **Risks/Study notes**: High combinatorial case; address ordering and controller-driver association are regression hotspots.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-esx-in-the-wild-2.xml`
- **Purpose/Integration**: Canonical XML normalization for complex ESX sample #2.
- **Key config/Dependencies**: `vcpu cpuset`, mixed disk types/buses, `<model type='vlance'/>`.
- **Risks/Study notes**: Validate target naming (`sdp`, `hdd`, etc.) deterministic across parser changes.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-esx-in-the-wild-3.vmx`
- **Purpose/Integration**: ESX sample with cpuset compression, single SCSI disk, IDE ISO, second floppy slot.
- **Key config/Dependencies**: `floppy1.present=true` file-backed, generated MAC.
- **Risks/Study notes**: FDC unit mapping (`fdb`) and cpuset canonicalization are key checks.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-esx-in-the-wild-3.xml`
- **Purpose/Integration**: XML equivalent for ESX sample #3.
- **Key config/Dependencies**: `<vcpu cpuset='0,3-5'>2`, floppy file target `fdb`.
- **Risks/Study notes**: Ensure sparse CPU list conversion maintains semantics.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-esx-in-the-wild-4.vmx`
- **Purpose/Integration**: ESX sample adding multi-NIC plus serial and parallel file devices.
- **Key config/Dependencies**: `serial0.fileType=file`, `parallel0.fileType=file`, two bridged interfaces.
- **Risks/Study notes**: Serial/console aliasing behavior should remain consistent (XML has both serial + console).

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-esx-in-the-wild-4.xml`
- **Purpose/Integration**: XML normalization for sample #4 with peripheral devices.
- **Key config/Dependencies**: serial + parallel + auto console from serial source path.
- **Risks/Study notes**: Duplicate endpoint representation may surprise callers if not expected.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-esx-in-the-wild-5.vmx`
- **Purpose/Integration**: ESX sample with annotation, mem guarantee, static e1000 NIC, snapshot-style VMDK path.
- **Key config/Dependencies**: `sched.mem.minsize`, `sched.cpu.shares=normal`, `virtualDev=e1000`.
- **Risks/Study notes**: Memory unit conversions (MB→KiB) and mem guarantee mapping are sensitive.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-esx-in-the-wild-5.xml`
- **Purpose/Integration**: XML output for sample #5 with memtune and explicit controller/address tags.
- **Key config/Dependencies**: `<memtune><min_guarantee>`, `<model type='e1000'/>`, drive addresses.
- **Risks/Study notes**: Address node emission consistency matters for round-trip fidelity.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-esx-in-the-wild-6.vmx`
- **Purpose/Integration**: ESX sample for `pvscsi`, vmxnet3, IDE1 CD-ROM, and SVGA VRAM.
- **Key config/Dependencies**: `scsi0.virtualDev=pvscsi`, `ide1:0`, `svga.vramSize=8388608`.
- **Risks/Study notes**: Controller index (`ide1`) maps to `hdc`; easy to misaddress.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-esx-in-the-wild-6.xml`
- **Purpose/Integration**: XML normalization for sample #6 with explicit controller models/video.
- **Key config/Dependencies**: `<controller model='vmpvscsi'>`, `<video><model type='vmvga' vram='8192'/>`.
- **Risks/Study notes**: `pvscsi`↔`vmpvscsi` naming bridge should be preserved.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-esx-in-the-wild-7.vmx`
- **Purpose/Integration**: ESX sample with SCSI disk + SCSI passthru LUN on same controller.
- **Key config/Dependencies**: `scsi0:1.deviceType=scsi-passthru`, vmxnet3 NIC, pvscsi.
- **Risks/Study notes**: Unit allocation and target mapping under one controller is a key edge case.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-esx-in-the-wild-7.xml`
- **Purpose/Integration**: XML for sample #7 showing mixed SCSI disk/lun addresses.
- **Key config/Dependencies**: two `<disk ... bus='scsi'>` with explicit `unit='0'` and `unit='1'`.
- **Risks/Study notes**: Address conflict bugs are likely in refactors touching drive numbering.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-esx-in-the-wild-9.vmx`
- **Purpose/Integration**: Newer ESX sample with HW version 10, large CPU/mem topology, PCIe bridges, VMCI.
- **Key config/Dependencies**: `cpuid.coresPerSocket=4`, `scsi0.virtualDev=lsisas1068`, multiple `pciBridge*`.
- **Risks/Study notes**: Not all VMX knobs are represented in XML; ensures tolerated/ignored extras.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-esx-in-the-wild-9.xml`
- **Purpose/Integration**: XML normalization for sample #9 with topology and primary video flags.
- **Key config/Dependencies**: `<cpu><topology sockets='4' cores='4'/>`, shares `16000`, `vmvga primary='yes'`.
- **Risks/Study notes**: Core/socket derivation from VMX is critical for vCPU correctness.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-ethernet-bridged.vmx`
- **Purpose/Integration**: Baseline bridged NIC with static MAC.
- **Key config/Dependencies**: `connectionType=bridged`, `networkName="VM Network"`, `addressType=static`.
- **Risks/Study notes**: Baseline case used as reference for many NIC variants.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-ethernet-bridged.xml`
- **Purpose/Integration**: XML bridge interface equivalent of static bridged VMX NIC.
- **Key config/Dependencies**: `<interface type='bridge'><source bridge='VM Network'/>`.
- **Risks/Study notes**: Missing model means default adapter inference path is exercised.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-ethernet-custom.vmx`
- **Purpose/Integration**: Custom virtual network NIC fixture.
- **Key config/Dependencies**: `connectionType=custom`, `vnet=vmnet7`.
- **Risks/Study notes**: Custom mode should populate XML `<target dev>` without changing interface type.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-ethernet-custom.xml`
- **Purpose/Integration**: XML for custom-network VMware NIC.
- **Key config/Dependencies**: bridge interface + `<target dev='vmnet7'/>`.
- **Risks/Study notes**: Target device retention is important for host network binding.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-ethernet-e1000.vmx`
- **Purpose/Integration**: NIC model mapping test for e1000.
- **Key config/Dependencies**: `ethernet0.virtualDev=e1000` with bridged connection.
- **Risks/Study notes**: Adapter model aliases are historically brittle across hypervisor versions.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-ethernet-e1000.xml`
- **Purpose/Integration**: XML expected with explicit `<model type='e1000'/>`.
- **Key config/Dependencies**: Bridge source + static MAC.
- **Risks/Study notes**: Keep model emission deterministic when `virtualDev` is set.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-ethernet-generated.vmx`
- **Purpose/Integration**: Generated MAC path for bridged interface.
- **Key config/Dependencies**: `addressType=generated`, `generatedAddress`, `generatedAddressOffset=0`.
- **Risks/Study notes**: Offset key often ignored; ensure MAC chosen from generated value.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-ethernet-generated.xml`
- **Purpose/Integration**: XML for generated-MAC bridge interface.
- **Key config/Dependencies**: plain `<mac address='00:0c:29:...'>` without extra type attrs.
- **Risks/Study notes**: Normalization drops generation metadata in this fixture; round-trip may be lossy.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-ethernet-mac-type.vmx`
- **Purpose/Integration**: Multi-NIC fixture validating MAC type/check policy handling.
- **Key config/Dependencies**: combinations of static/generated MACs + `checkMACAddress` true/false.
- **Risks/Study notes**: Security-relevant check flags must map to XML `check` attributes correctly.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-ethernet-mac-type.xml`
- **Purpose/Integration**: XML normalization for MAC type/check behavior across three interfaces.
- **Key config/Dependencies**: `<mac ... type='static|generated' check='yes|no'>`.
- **Risks/Study notes**: Inconsistent emission (first NIC lacks explicit type/check) indicates defaulting behavior to track.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-ethernet-nat.vmx`
- **Purpose/Integration**: NAT connection type mapping fixture.
- **Key config/Dependencies**: `connectionType=nat`, static MAC.
- **Risks/Study notes**: NAT should map to libvirt `interface type='user'`, not bridge.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-ethernet-nat.xml`
- **Purpose/Integration**: XML expected for NAT-mode VMware NIC.
- **Key config/Dependencies**: `<interface type='user'>`.
- **Risks/Study notes**: Memory element here omits `unit='KiB'` unlike many fixtures; serializer tolerance check.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-ethernet-null.vmx`
- **Purpose/Integration**: Fixture for NIC present with vCenter MAC but no connectionType/network.
- **Key config/Dependencies**: `addressType=vpx`, generatedAddress only.
- **Risks/Study notes**: Must convert to disconnected/null interface, not default bridge.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-ethernet-null.xml`
- **Purpose/Integration**: XML representation of disconnected NIC.
- **Key config/Dependencies**: `<interface type='null'>`.
- **Risks/Study notes**: Rare interface type; easy to regress when normalizing network defaults.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-ethernet-other.vmx`
- **Purpose/Integration**: Non-VMware-OUI static MAC with `checkMACAddress=false`.
- **Key config/Dependencies**: static MAC `00:12:34...`, bridged network.
- **Risks/Study notes**: Validation code must not reject non-VMware OUIs if check disabled.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-ethernet-other.xml`
- **Purpose/Integration**: XML bridge output for “other OUI” static MAC.
- **Key config/Dependencies**: Basic bridge interface, no explicit check/type attributes.
- **Risks/Study notes**: Loss of check flag may imply one-way normalization.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-ethernet-static.vmx`
- **Purpose/Integration**: Canonical static-MAC bridged NIC fixture.
- **Key config/Dependencies**: static address + bridge network name.
- **Risks/Study notes**: Baseline used to compare with generated/vpx/custom variants.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-ethernet-static.xml`
- **Purpose/Integration**: XML counterpart for static bridged NIC.
- **Key config/Dependencies**: `<interface type='bridge'><mac .../><source .../>`.
- **Risks/Study notes**: Confirms simplest bridge conversion remains stable.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-ethernet-vds.vmx`
- **Purpose/Integration**: Distributed virtual switch (vDS) NIC fixture.
- **Key config/Dependencies**: `ethernet0.dvs.*` (`switchId`, `portId`, `portgroupId`, `connectionId`) + `virtualDev=e1000e`.
- **Risks/Study notes**: UUID-like switch ID format conversion (spaced hex → canonical) is error-prone.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-ethernet-vds.xml`
- **Purpose/Integration**: XML `interface type='vds'` mapping of VMware DVS metadata.
- **Key config/Dependencies**: `<source switchid='...' portid='...' .../>`, MAC type generated, model e1000e.
- **Risks/Study notes**: Non-bridge interface subtype and custom attributes are schema-sensitive.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-ethernet-vmxnet2.vmx`
- **Purpose/Integration**: Adapter model mapping for legacy `vmxnet` + features.
- **Key config/Dependencies**: `virtualDev=vmxnet`, `features=15` with static bridged NIC.
- **Risks/Study notes**: vmxnet vs vmxnet2 naming translation is a compatibility edge.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-ethernet-vmxnet2.xml`
- **Purpose/Integration**: XML expects normalized model `vmxnet2`.
- **Key config/Dependencies**: bridge interface + model conversion from VMX settings.
- **Risks/Study notes**: Feature bitmask handling likely implicit; verify it is intentionally not exposed.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-ethernet-vpx.vmx`
- **Purpose/Integration**: Bridged NIC with vCenter-generated MAC type (`vpx`).
- **Key config/Dependencies**: `connectionType=bridged`, `addressType=vpx`.
- **Risks/Study notes**: Should still map to standard bridge interface despite MAC origin.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-ethernet-vpx.xml`
- **Purpose/Integration**: XML bridge interface for vpx MAC.
- **Key config/Dependencies**: MAC retained, no explicit MAC type metadata.
- **Risks/Study notes**: Type metadata elision may reduce round-trip fidelity.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-firmware-efi.vmx`
- **Purpose/Integration**: VMX fixture for EFI firmware selection.
- **Key config/Dependencies**: `firmware="efi"` in otherwise minimal VM.
- **Risks/Study notes**: Firmware mapping is high-impact for guest boot behavior.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-firmware-efi.xml`
- **Purpose/Integration**: XML OS firmware attribute mapping for EFI.
- **Key config/Dependencies**: `<os firmware='efi'>`.
- **Risks/Study notes**: Ensure firmware attribute survives minimal-domain normalization.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-floppy-device.vmx`
- **Purpose/Integration**: Floppy host device passthrough fixture.
- **Key config/Dependencies**: `floppy0.fileType=device`, `/dev/fd0`.
- **Risks/Study notes**: Floppy bus/target naming must remain consistent (`fda`).

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-floppy-device.xml`
- **Purpose/Integration**: XML for block floppy backed by host device.
- **Key config/Dependencies**: `<disk type='block' device='floppy'>` target `fda/fdc`.
- **Risks/Study notes**: Legacy device path handling could break on strict validators.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-floppy-file.vmx`
- **Purpose/Integration**: Two file-backed floppy drives fixture.
- **Key config/Dependencies**: both `floppy0` and `floppy1` present with vmfs paths.
- **Risks/Study notes**: Multi-floppy ordering is relevant (`fda`/`fdb` mapping).

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-floppy-file.xml`
- **Purpose/Integration**: XML for dual floppy image disks.
- **Key config/Dependencies**: two `<disk type='file' device='floppy'>` with datastore bracket sources.
- **Risks/Study notes**: Second floppy target (`fdb`) should be deterministic.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-fusion-in-the-wild-1.vmx`
- **Purpose/Integration**: VMware Fusion real-world sample with dual NICs, autodetect ATAPI, PCIe bridges, VMCI.
- **Key config/Dependencies**: `virtualHW.version=9`, `scsi buslogic`, `ide0:0.autodetect`, `svga.vramSize`.
- **Risks/Study notes**: Fusion-specific defaults (e.g., balloon none) are compatibility-sensitive.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-fusion-in-the-wild-1.xml`
- **Purpose/Integration**: XML normalization of Fusion sample #1.
- **Key config/Dependencies**: optional ATAPI source (`startupPolicy='optional'`), two bridge NICs, `memballoon model='none'`.
- **Risks/Study notes**: Optional CD source and balloon behavior are easy to lose in minimal serializers.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-graphics-vnc.vmx`
- **Purpose/Integration**: VMX fixture for VNC graphics settings.
- **Key config/Dependencies**: `RemoteDisplay.vnc.enabled/port/keymap/password`, plus SVGA VRAM.
- **Risks/Study notes**: Password/keymap handling can have security and encoding implications.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-graphics-vnc.xml`
- **Purpose/Integration**: XML graphics device mapping for VNC.
- **Key config/Dependencies**: `<graphics type='vnc' port='5903' autoport='no' keymap='de' passwd='password'/>`.
- **Risks/Study notes**: Explicit port disables autoport; ensure both flags stay coherent.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-gsx-in-the-wild-1.vmx`
- **Purpose/Integration**: GSX-era sample with IDE disk and custom vmnet path.
- **Key config/Dependencies**: `ethernet0.connectionType=custom`, `vnet=/dev/vmnet1`.
- **Risks/Study notes**: Old GSX networking keys are legacy but still supported in parser.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-gsx-in-the-wild-1.xml`
- **Purpose/Integration**: XML normalization for GSX sample #1.
- **Key config/Dependencies**: bridge source `net1` + target `/dev/vmnet1`; IDE disk from datastore.
- **Risks/Study notes**: Confirms GSX custom networking becomes bridge+target model in XML.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-gsx-in-the-wild-2.vmx`
- **Purpose/Integration**: Second GSX sample, same topology with different identifiers.
- **Key config/Dependencies**: IDE disk and custom vmnet1 binding.
- **Risks/Study notes**: Regression guard for repeated pattern with distinct UUID/MAC/path.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-gsx-in-the-wild-2.xml`
- **Purpose/Integration**: XML expected for GSX sample #2.
- **Key config/Dependencies**: mirrors sample #1 conversion semantics.
- **Risks/Study notes**: Useful for validating no hidden state leakage between parses.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-gsx-in-the-wild-3.vmx`
- **Purpose/Integration**: GSX router-like sample with two custom networks.
- **Key config/Dependencies**: two NICs (`net1`/`net2`) each with `/dev/vmnet*`.
- **Risks/Study notes**: Multi-interface custom targets stress ordering and index mapping.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-gsx-in-the-wild-3.xml`
- **Purpose/Integration**: XML normalization for dual-interface GSX sample.
- **Key config/Dependencies**: two bridge interfaces with `target dev` values.
- **Risks/Study notes**: Interface order should remain stable for management tooling diffs.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-gsx-in-the-wild-4.vmx`
- **Purpose/Integration**: GSX client sample with non-round memory MB value.
- **Key config/Dependencies**: `memsize=264`, custom `net2` and `/dev/vmnet2`.
- **Risks/Study notes**: MB→KiB conversion accuracy check (270336 KiB expected).

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-gsx-in-the-wild-4.xml`
- **Purpose/Integration**: XML expected output for GSX sample #4.
- **Key config/Dependencies**: converted memory/currentMemory and custom bridge target.
- **Risks/Study notes**: Non-power-of-two memory values catch conversion bugs.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-harddisk-ide-file.vmx`
- **Purpose/Integration**: Baseline IDE hard disk file mapping.
- **Key config/Dependencies**: `ide0:0.deviceType=ata-hardDisk`, vmfs disk path.
- **Risks/Study notes**: Distinguishes IDE disk from CD-ROM/ATAPI on same key namespace.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-harddisk-ide-file.xml`
- **Purpose/Integration**: XML counterpart for IDE file-backed disk.
- **Key config/Dependencies**: `<disk type='file' device='disk'>` target `hda/ide`.
- **Risks/Study notes**: Path translation and IDE target naming baseline case.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-harddisk-scsi-file.vmx`
- **Purpose/Integration**: Baseline SCSI hard disk mapping.
- **Key config/Dependencies**: `scsi0:0.deviceType=scsi-hardDisk`, vmfs path.
- **Risks/Study notes**: Requires implicit/explicit SCSI controller presence handling.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-harddisk-scsi-file.xml`
- **Purpose/Integration**: XML for SCSI file-backed disk baseline.
- **Key config/Dependencies**: disk target `sda/scsi`.
- **Risks/Study notes**: Compare with IDE baseline to validate bus-sensitive mapping only.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-minimal-64bit.vmx`
- **Purpose/Integration**: Minimal VMX with 64-bit guest OS marker.
- **Key config/Dependencies**: `guestOS=other-64` only significant variant from minimal.
- **Risks/Study notes**: Architecture inference must map correctly to XML OS arch.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-minimal-64bit.xml`
- **Purpose/Integration**: Minimal XML expecting `arch='x86_64'`.
- **Key config/Dependencies**: no devices beyond base OS/memory/name/uuid.
- **Risks/Study notes**: Good sanity fixture for parser defaults.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-minimal.vmx`
- **Purpose/Integration**: Absolute baseline VMX fixture.
- **Key config/Dependencies**: only core identity/cpu/memory/floppy disabled.
- **Risks/Study notes**: Any failure here indicates broad parser regression.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-minimal.xml`
- **Purpose/Integration**: Minimal XML canonical output for baseline VMX.
- **Key config/Dependencies**: `<type>hvm</type>` with KiB memory.
- **Risks/Study notes**: Anchor for expected defaults in VMware driver tests.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-parallel-device.vmx`
- **Purpose/Integration**: Parallel port mapped to host device.
- **Key config/Dependencies**: `parallel0.fileType=device`, `/dev/parallel0`.
- **Risks/Study notes**: Device/file mode distinction should be preserved.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-parallel-device.xml`
- **Purpose/Integration**: XML for parallel device passthrough.
- **Key config/Dependencies**: `<parallel type='dev'><source path='...'>`.
- **Risks/Study notes**: Port index (`target port='0'`) mapping is explicit.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-parallel-file.vmx`
- **Purpose/Integration**: Parallel port backed by datastore file.
- **Key config/Dependencies**: `parallel0.fileType=file` with vmfs path.
- **Risks/Study notes**: Path conversion to datastore bracket form should mirror disk logic.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-parallel-file.xml`
- **Purpose/Integration**: XML file-backed parallel endpoint.
- **Key config/Dependencies**: `<parallel type='file'><source path='[datastore] ...'/>`.
- **Risks/Study notes**: Non-disk use of datastore path converter is validated here.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-scsi-driver.vmx`
- **Purpose/Integration**: Multi-controller fixture verifying SCSI driver model mapping across buslogic/lsilogic/lsisas1068/pvscsi.
- **Key config/Dependencies**: four `scsiN.virtualDev` + one disk each.
- **Risks/Study notes**: Target device naming across multiple controllers (`sda`, `sdp`, `sdae`, `sdat`) is easy to break.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-scsi-driver.xml`
- **Purpose/Integration**: XML expects driver name per disk rather than separate controller-only expression.
- **Key config/Dependencies**: `<driver name='...'>` values include `vmpvscsi` normalization.
- **Risks/Study notes**: Driver-name normalization rules are central to VMware interop.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-scsi-writethrough.vmx`
- **Purpose/Integration**: Cache mode mapping fixture for SCSI disk.
- **Key config/Dependencies**: `scsi0:0.writeThrough=true`.
- **Risks/Study notes**: Write cache semantics are correctness-sensitive for storage consistency.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-scsi-writethrough.xml`
- **Purpose/Integration**: XML with writethrough cache attribute.
- **Key config/Dependencies**: `<driver name='buslogic' cache='writethrough'/>`.
- **Risks/Study notes**: Cache-policy mapping should remain one-to-one and explicit.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-serial-device.vmx`
- **Purpose/Integration**: Serial device passthrough fixture.
- **Key config/Dependencies**: `serial0.fileType=device`, `/dev/ttyS0`, `yieldOnMsrRead=true`.
- **Risks/Study notes**: `yieldOnMsrRead` currently not represented in XML; potential lossy conversion.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-serial-device.xml`
- **Purpose/Integration**: XML for host serial device endpoint.
- **Key config/Dependencies**: `<serial type='dev'><source path='/dev/ttyS0'/>`.
- **Risks/Study notes**: Confirms base serial mapping independent of extra VMX tuning flags.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-serial-file.vmx`
- **Purpose/Integration**: File-backed serial port fixture.
- **Key config/Dependencies**: `serial0.fileType=file` with vmfs path.
- **Risks/Study notes**: Datastore path conversion reused for serial sources.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-serial-file.xml`
- **Purpose/Integration**: XML serial file endpoint.
- **Key config/Dependencies**: `<serial type='file'><source path='[datastore] ...'/>`.
- **Risks/Study notes**: Serial path round-trip consistency with parallel/file fixtures.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-serial-network-client.vmx`
- **Purpose/Integration**: Serial-over-network client endpoint fixture.
- **Key config/Dependencies**: `fileType=network`, `fileName=tcp://host:port`, `network.endPoint=client`.
- **Risks/Study notes**: URL scheme and endpoint mode jointly determine XML source/protocol.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-serial-network-client.xml`
- **Purpose/Integration**: XML serial TCP client mapping.
- **Key config/Dependencies**: `<source mode='connect' .../>`, `<protocol type='raw'/>`.
- **Risks/Study notes**: Raw vs TLS protocol derivation must match URI scheme.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-serial-network-server.vmx`
- **Purpose/Integration**: Serial-over-network server endpoint using SSL URI.
- **Key config/Dependencies**: `fileName=ssl://0.0.0.0:42001`, `network.endPoint=server`.
- **Risks/Study notes**: Scheme `ssl` must map to TLS protocol, not raw.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-serial-network-server.xml`
- **Purpose/Integration**: XML serial TCP server+TLS mapping.
- **Key config/Dependencies**: `<source mode='bind' host='0.0.0.0' service='42001'/>`, `<protocol type='tls'/>`.
- **Risks/Study notes**: Binding behavior and protocol security mapping are critical integration points.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-serial-pipe.vmx`
- **Purpose/Integration**: Named-pipe serial fixture.
- **Key config/Dependencies**: `fileType=pipe`, endpoint `client`, `fileName=serial0.pipe`.
- **Risks/Study notes**: Pipe endpoint mode and no-rx-loss flags may not fully round-trip.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-serial-pipe.xml`
- **Purpose/Integration**: XML named pipe serial endpoint.
- **Key config/Dependencies**: `<serial type='pipe'><source path='serial0.pipe'/>`.
- **Risks/Study notes**: Minimal XML omits several VMX pipe tuning flags; expected lossy transform.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-sharedfolder.vmx`
- **Purpose/Integration**: Shared-folder (HGFS) feature fixture.
- **Key config/Dependencies**: `isolation.tools.hgfs.disable=false`, `sharedFolder0.*` host/guest mapping.
- **Risks/Study notes**: Depends on VMware-specific filesystem support; optional feature path may be under-tested.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-sharedfolder.xml`
- **Purpose/Integration**: XML filesystem mount representation for shared folder.
- **Key config/Dependencies**: `<filesystem type='mount'><source dir='...'/><target dir='...'/></filesystem>`.
- **Risks/Study notes**: Access flags (read/write) from VMX are not explicit in XML fixture.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-smbios.vmx`
- **Purpose/Integration**: Fixture for host SMBIOS reflection.
- **Key config/Dependencies**: `smbios.reflecthost=true`.
- **Risks/Study notes**: SMBIOS mode affects guest identity/licensing behavior.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-smbios.xml`
- **Purpose/Integration**: XML OS SMBIOS mode mapping.
- **Key config/Dependencies**: `<smbios mode='host'/>` inside `<os>`.
- **Risks/Study notes**: Ensure mode survives during schema migrations.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-svga.vmx`
- **Purpose/Integration**: VMX video memory fixture.
- **Key config/Dependencies**: `svga.vramSize=8388608` bytes.
- **Risks/Study notes**: Byte→KiB conversion must produce `vram='8192'` in XML model.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-svga.xml`
- **Purpose/Integration**: XML expected VMware video model with converted VRAM.
- **Key config/Dependencies**: `<video><model type='vmvga' vram='8192'/></video>`.
- **Risks/Study notes**: Unit conversion consistency with other video fixtures (e.g., 4096 KiB cases).

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-ws-in-the-wild-1.vmx`
- **Purpose/Integration**: VMware Workstation sample using NAT networking and e1000.
- **Key config/Dependencies**: `virtualHW.version=8`, `connectionType=nat`, `checkMACAddress=false`, PCIe bridge noise keys.
- **Risks/Study notes**: Workstation emits extra PCI/VMCI keys that parser should tolerate.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-ws-in-the-wild-1.xml`
- **Purpose/Integration**: XML normalization for WS sample #1.
- **Key config/Dependencies**: NAT becomes `<interface type='user'>`, explicit `e1000` model, vmvga 4096 KiB.
- **Risks/Study notes**: Confirms NAT vs bridge distinction for identical other NIC fields.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-ws-in-the-wild-2.vmx`
- **Purpose/Integration**: Workstation sample variant with bridged VMnet0 instead of NAT.
- **Key config/Dependencies**: same disk/model as #1 but `connectionType=bridged`, `networkName=VMnet0`.
- **Risks/Study notes**: A/B pair with WS #1 isolates network mode conversion logic.

### `sources/virtualization-containers/libvirt/tests/xml2vmxdata/xml2vmx-ws-in-the-wild-2.xml`
- **Purpose/Integration**: XML normalization for WS sample #2 bridged networking.
- **Key config/Dependencies**: `<interface type='bridge'><source bridge='VMnet0'/>` + `e1000`.
- **Risks/Study notes**: Useful differential fixture to catch unintended NAT/bridge regressions.

