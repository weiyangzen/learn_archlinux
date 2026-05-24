# Research: sources/virtualization-containers/libvirt/tests/nodedevschemadata/storage_serial_SATA_HTS721010G9SA00_MPCZ12Y0GNGWSE.xml

Source group: `group-029735-8282dae7dc25`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/nodedevschemadata/DVD_GCC_4247N.xml`
- **Purpose:** Fixture for a removable SCSI CD-ROM storage node with no media inserted.
- **Key symbols/config:** `capability type='storage'` + nested `capability type='removable'`; `media_available=0`, `media_size=0`.
- **Dependencies:** Parent `pci_8086_27df_scsi_host_scsi_device_lun0`; device path `/dev/sr0`.
- **Integration role:** Baseline parser/formatter/schema coverage for optical drives in “empty tray” state.
- **Risks/study notes:** Confirms optional media fields are absent when unavailable; good contrast with `DVD_with_media.xml`.

### `sources/virtualization-containers/libvirt/tests/nodedevschemadata/DVD_with_media.xml`
- **Purpose:** Fixture for removable CD-ROM with media present.
- **Key symbols/config:** Adds `media_label`, `logical_block_size`, `num_blocks`, non-zero `media_size`, `media_available=1`.
- **Dependencies:** Same parent lineage and base identity as `DVD_GCC_4247N.xml`.
- **Integration role:** Exercises conditional removable-media metadata serialization when media exists.
- **Risks/study notes:** Useful for validating transitions between empty/inserted media states.

### `sources/virtualization-containers/libvirt/tests/nodedevschemadata/ap_07_0038.xml`
- **Purpose:** AP queue device fixture (s390 crypto AP bus).
- **Key symbols/config:** `capability type='ap_queue'`; `ap-adapter=0x07`, `ap-domain=0x0038`.
- **Dependencies:** Parent `ap_card07`; sysfs path `/sys/devices/ap/card07/07.0038`.
- **Integration role:** Covers AP queue address parsing and parent-child topology.
- **Risks/study notes:** Hex formatting/range handling is critical for s390 identifiers.

### `sources/virtualization-containers/libvirt/tests/nodedevschemadata/ap_card07.xml`
- **Purpose:** AP card fixture on s390.
- **Key symbols/config:** `capability type='ap_card'` with `ap-adapter=0x07`.
- **Dependencies:** Parent `computer`; AP queue fixtures depend on this node.
- **Integration role:** Root AP-card representation for AP hierarchy tests.
- **Risks/study notes:** Ensures adapter identity is represented independently from queue domains.

### `sources/virtualization-containers/libvirt/tests/nodedevschemadata/ap_matrix.xml`
- **Purpose:** Minimal AP matrix device fixture.
- **Key symbols/config:** Empty `capability type='ap_matrix'`.
- **Dependencies:** Parent `computer`; path `/sys/devices/vfio_ap/matrix`.
- **Integration role:** Baseline support for vfio-ap matrix existence without mdev type details.
- **Risks/study notes:** Verifies empty capability blocks are accepted.

### `sources/virtualization-containers/libvirt/tests/nodedevschemadata/ap_matrix_mdev_types.xml`
- **Purpose:** AP matrix fixture with mediated device type advertisement.
- **Key symbols/config:** Nested `mdev_types` type id `vfio_ap-passthrough`, `deviceAPI=vfio-ap`, `availableInstances=65536`.
- **Dependencies:** Same AP matrix node context as above.
- **Integration role:** Tests AP matrix integration with libvirt mdev type discovery.
- **Risks/study notes:** Large instance count checks numeric parsing/limits.

### `sources/virtualization-containers/libvirt/tests/nodedevschemadata/ccw_0_0_10000-invalid.xml`
- **Purpose:** Negative fixture for invalid CCW device number.
- **Key symbols/config:** `devno=0x10000` (beyond 16-bit max).
- **Dependencies:** Parent `css_0_0_0070`.
- **Integration role:** Schema/validation rejection path for out-of-range CCW addresses.
- **Risks/study notes:** Boundary test: valid max should be `0xffff`.

### `sources/virtualization-containers/libvirt/tests/nodedevschemadata/ccw_0_0_ff02_ccwgroup.xml`
- **Purpose:** CCW device fixture linked as member of a CCW group.
- **Key symbols/config:** Nested `capability type='ccwgroup_member'` with `group_device=ccwgroup_0_0_ff00`.
- **Dependencies:** Parent `css_0_0_0070`; references external group device.
- **Integration role:** Tests cross-device reference wiring for grouped CCW devices.
- **Risks/study notes:** String reference integrity is important; no inline structural validation of target existence in this file alone.

### `sources/virtualization-containers/libvirt/tests/nodedevschemadata/ccw_0_0_ffff.xml`
- **Purpose:** Valid upper-bound CCW address fixture.
- **Key symbols/config:** `devno=0xffff`.
- **Dependencies:** Parent `css_0_0_0070`.
- **Integration role:** Positive boundary counterpart to invalid `0x10000`.
- **Risks/study notes:** Confirms inclusive max boundary handling.

### `sources/virtualization-containers/libvirt/tests/nodedevschemadata/ccwgroup_0_0_bd00.xml`
- **Purpose:** CCW group fixture for qeth networking.
- **Key symbols/config:** `capability type='ccwgroup'`, `state=online`, ordered `members`, nested `qeth_generic` (`card_type`, `chpid`).
- **Dependencies:** Parent `computer`; member refs to `ccw_0_0_bd00/01/02`.
- **Integration role:** Exercises grouped-device topology plus qeth-specific extension.
- **Risks/study notes:** Member ordering/ref labels (`cdev0..2`) may matter in round-trip tests.

### `sources/virtualization-containers/libvirt/tests/nodedevschemadata/computer.xml`
- **Purpose:** Root system node fixture.
- **Key symbols/config:** `capability type='system'` with `hardware` and `firmware` blocks, UUID and release date.
- **Dependencies:** Serves as parent anchor for many node devices.
- **Integration role:** Base host identity object in node device trees.
- **Risks/study notes:** Date format (`MM/DD/YYYY`) and UUID parsing are canonicalization points.

### `sources/virtualization-containers/libvirt/tests/nodedevschemadata/css_0_0_10000-invalid.xml`
- **Purpose:** Negative CSS subchannel fixture with invalid device number.
- **Key symbols/config:** `capability type='css'`, `devno=0x10000`.
- **Dependencies:** Parent `computer`.
- **Integration role:** Validation failure case for CSS addressing limits.
- **Risks/study notes:** Mirrors CCW invalid-range coverage for CSS capability.

### `sources/virtualization-containers/libvirt/tests/nodedevschemadata/css_0_0_fffe_mdev_types.xml`
- **Purpose:** CSS device fixture advertising mdev type.
- **Key symbols/config:** Nested `mdev_types` with `type id='vfio_ccw-io'`, `deviceAPI=vfio-ccw`.
- **Dependencies:** Parent `computer`; path `/sys/devices/css0/0.0.fffe`.
- **Integration role:** Covers mdev capability discovery on CSS devices.
- **Risks/study notes:** Tight coupling between type id and `deviceAPI` naming.

### `sources/virtualization-containers/libvirt/tests/nodedevschemadata/css_0_0_fffe_mdev_types_channel_dev_addr.xml`
- **Purpose:** CSS fixture combining mdev types with `channel_dev_addr`.
- **Key symbols/config:** Adds secondary address block (`devno=0x0815`) plus `vfio_ccw-io` type.
- **Dependencies:** Same CSS base as previous file.
- **Integration role:** Tests coexistence of channel-device addressing metadata with mdev type metadata.
- **Risks/study notes:** Distinguish primary `devno` vs nested `channel_dev_addr.devno`.

### `sources/virtualization-containers/libvirt/tests/nodedevschemadata/css_0_0_ffff.xml`
- **Purpose:** Valid CSS address upper-bound fixture.
- **Key symbols/config:** `devno=0xffff`.
- **Dependencies:** Parent `computer`.
- **Integration role:** Positive boundary for CSS device number.
- **Risks/study notes:** Pairs with invalid `0x10000` cases.

### `sources/virtualization-containers/libvirt/tests/nodedevschemadata/css_0_0_ffff_channel_dev_addr-invalid.xml`
- **Purpose:** Negative fixture for invalid nested channel device address.
- **Key symbols/config:** `channel_dev_addr.devno=0x10000` invalid while top-level devno is valid.
- **Dependencies:** Parent `computer`.
- **Integration role:** Ensures validation is applied to nested address fields, not only top-level.
- **Risks/study notes:** Easy place for parser bugs if nested range checks are skipped.

### `sources/virtualization-containers/libvirt/tests/nodedevschemadata/css_0_0_ffff_channel_dev_addr.xml`
- **Purpose:** Valid CSS fixture with nested channel device address.
- **Key symbols/config:** `channel_dev_addr.devno=0x0815`.
- **Dependencies:** Parent `computer`.
- **Integration role:** Positive counterpart for nested channel address support.
- **Risks/study notes:** Confirms expected XML shape before adding mdev_types extensions.

### `sources/virtualization-containers/libvirt/tests/nodedevschemadata/drm_renderD129.xml`
- **Purpose:** DRM render node fixture.
- **Key symbols/config:** `capability type='drm'` + `type=render`; includes main devnode and symlink devnode entries.
- **Dependencies:** Parent PCI GPU `pci_0000_00_02_0`.
- **Integration role:** Covers render-node enumeration and devnode/link serialization.
- **Risks/study notes:** Multiple `devnode` entries require stable ordering in outputs.

### `sources/virtualization-containers/libvirt/tests/nodedevschemadata/hba_vport_ops.xml`
- **Purpose:** SCSI host with FC host and virtual-port operation capabilities.
- **Key symbols/config:** `fc_host` (`wwnn`, `wwpn`, `fabric_wwn`) and `vport_ops` (`max_vports`, `vports`).
- **Dependencies:** Parent PCI HBA `pci_0000_06_00_1`.
- **Integration role:** Exercises layered capabilities on `scsi_host` for FC NPIV-like support.
- **Risks/study notes:** WWN formatting and vport counters are key validation points.

### `sources/virtualization-containers/libvirt/tests/nodedevschemadata/mdev_3627463d_b7f0_4fea_b468_f1da537d301b.xml`
- **Purpose:** Minimal mediated device fixture with IOMMU group.
- **Key symbols/config:** `capability type='mdev'`, `type id='mtty-1'`, `iommuGroup number='12'`.
- **Dependencies:** Parent `computer`.
- **Integration role:** Baseline mdev representation without explicit UUID field.
- **Risks/study notes:** Name embeds UUID-like token; parser should not require `<uuid>` element in all cases.

### `sources/virtualization-containers/libvirt/tests/nodedevschemadata/mdev_c60cc60c_c60c_c60c_c60c_c60cc60cc60c.xml`
- **Purpose:** Detailed mdev fixture for vfio-ccw.
- **Key symbols/config:** Includes `path`, `driver name='vfio_ccw_mdev'`, explicit `<uuid>`, `<parent_addr>`, `iommuGroup`.
- **Dependencies:** Parent `css_0_0_0052`.
- **Integration role:** Full-feature mdev parsing for s390 channel-backed mediated devices.
- **Risks/study notes:** Correlation among device name, path UUID segment, and `<uuid>` should round-trip correctly.

### `sources/virtualization-containers/libvirt/tests/nodedevschemadata/mdev_cc000052_9b13_9b13_9b13_cc23009b1326.xml`
- **Purpose:** Compact mdev fixture with explicit UUID and type only.
- **Key symbols/config:** `type id='vfio_ccw-io'`, `<uuid>...`.
- **Dependencies:** Parent `css_0_0_0052`.
- **Integration role:** Mid-level mdev case between minimal and full-detail variants.
- **Risks/study notes:** Verifies optionality of `path`, `driver`, and `iommuGroup`.

### `sources/virtualization-containers/libvirt/tests/nodedevschemadata/mdev_d069d019_36ea_4111_8f0a_8c9a70e21366.xml`
- **Purpose:** GPU-associated mdev fixture.
- **Key symbols/config:** Parent `pci_0000_00_02_0`, type `i915-GVTg_V5_8`, explicit UUID.
- **Dependencies:** Intel GPU PCI function parent.
- **Integration role:** Tests mediated GPU type parsing.
- **Risks/study notes:** Type ID string stability matters for device creation workflows.

### `sources/virtualization-containers/libvirt/tests/nodedevschemadata/mdev_d2441d39_495e_4243_ad9f_beb3f14c23d9.xml`
- **Purpose:** mdev fixture carrying custom attributes.
- **Key symbols/config:** `<attr name='example-attribute-*' value='...'>` entries; no `<uuid>`.
- **Dependencies:** Parent `pci_0000_00_02_0`.
- **Integration role:** Validates generic mdev attribute list handling.
- **Risks/study notes:** Attribute ordering and duplicate-name behavior are potential edge cases.

### `sources/virtualization-containers/libvirt/tests/nodedevschemadata/mdev_ee0b88c4_f554_4dc1_809d_b2a01e8e48ad.xml`
- **Purpose:** AP matrix-backed mdev fixture.
- **Key symbols/config:** Parent `ap_matrix`, type `vfio_ap-passthrough`, `iommuGroup number='0'`, explicit sysfs `path`.
- **Dependencies:** Depends on AP matrix capability model.
- **Integration role:** Bridges AP matrix and generic mdev parsing.
- **Risks/study notes:** Name/path include hyphens while file name uses underscores; normalization assumptions should be avoided.

### `sources/virtualization-containers/libvirt/tests/nodedevschemadata/mdev_fedc4916_1ca8_49ac_b176_871d16c13076.xml`
- **Purpose:** GPU mdev fixture with single custom attribute.
- **Key symbols/config:** `type id='i915-GVTg_V5_8'`, one `<attr ...>`.
- **Dependencies:** Parent `pci_0000_00_02_0`.
- **Integration role:** Lightweight coverage for attribute presence in mdev configs.
- **Risks/study notes:** Confirms optional attrs can appear without UUID element.

### `sources/virtualization-containers/libvirt/tests/nodedevschemadata/net_00_13_02_b9_f9_d3.xml`
- **Purpose:** Network capability fixture for wireless NIC.
- **Key symbols/config:** `interface=eth0`, MAC, many `<feature>` flags, nested `capability type='80211'`.
- **Dependencies:** Parent PCI device `pci_8086_4227`.
- **Integration role:** Tests feature-list parsing and wireless-vs-ethernet subtype encoding.
- **Risks/study notes:** Feature names include less common flags (`rdma`, `switchdev`) despite 802.11 context.

### `sources/virtualization-containers/libvirt/tests/nodedevschemadata/net_00_15_58_2f_e9_55.xml`
- **Purpose:** Network capability fixture for Ethernet NIC.
- **Key symbols/config:** Similar feature set; nested `capability type='80203'`.
- **Dependencies:** Parent `pci_8086_109a`.
- **Integration role:** Parallel case to 802.11 file for subtype differentiation.
- **Risks/study notes:** Same feature matrix across media types checks that subtype is not inferred solely from features.

### `sources/virtualization-containers/libvirt/tests/nodedevschemadata/pci_0000_00_02_0_header_type.xml`
- **Purpose:** PCI fixture stressing boundary/odd numeric values and header-type behavior.
- **Key symbols/config:** `class=0xffffff`, `bus=4294967295`, iommuGroup address.
- **Dependencies:** Parent `computer`.
- **Integration role:** Parser robustness for large unsigned numeric fields.
- **Risks/study notes:** Bus value is atypical for real hardware; likely synthetic stress data.

### `sources/virtualization-containers/libvirt/tests/nodedevschemadata/pci_0000_00_1c_0_header_type.xml`
- **Purpose:** PCI root port fixture with bridge and PCIe link metadata.
- **Key symbols/config:** Nested `pci-bridge`, iommuGroup, `pci-express/link` (`cap` + `sta` validity).
- **Dependencies:** Parent `computer`.
- **Integration role:** Validates nested PCI sub-capabilities and link status representation.
- **Risks/study notes:** Different link speeds between capability/status should be preserved.

### `sources/virtualization-containers/libvirt/tests/nodedevschemadata/pci_0000_02_10_7_mdev_types.xml`
- **Purpose:** PCI VF-like device with advertised mdev types.
- **Key symbols/config:** Two `mdev_types` entries (`foo1`,`foo2`) using `deviceAPI=vfio-pci`, plus IOMMU/NUMA/PCIe data.
- **Dependencies:** Parent `pci_0000_00_04_0`.
- **Integration role:** Tests that PCI devices can expose mdev type catalogs.
- **Risks/study notes:** Synthetic type ids/names emphasize schema mechanics over realism.

### `sources/virtualization-containers/libvirt/tests/nodedevschemadata/pci_0000_02_10_7_sriov.xml`
- **Purpose:** SR-IOV VF fixture pointing to physical function.
- **Key symbols/config:** Nested `capability type='phys_function'` with PF address.
- **Dependencies:** Parent `pci_0000_00_04_0`; ties VF to PF at `02:00.1`.
- **Integration role:** Core SR-IOV relationship parsing (VF -> PF).
- **Risks/study notes:** Must not confuse parent XML node with SR-IOV phys_function target.

### `sources/virtualization-containers/libvirt/tests/nodedevschemadata/pci_0000_02_10_7_sriov_pf_vfs_all.xml`
- **Purpose:** SR-IOV fixture including both PF pointer and VF list with max count.
- **Key symbols/config:** `phys_function` + `virt_functions maxCount='7'` with 4 VF addresses.
- **Dependencies:** Same PCI lineage as related `pci_0000_02_10_7*` fixtures.
- **Integration role:** Tests partial VF population against advertised maximum.
- **Risks/study notes:** Distinguish configured/present VF entries vs capacity (`maxCount`).

### `sources/virtualization-containers/libvirt/tests/nodedevschemadata/pci_0000_02_10_7_sriov_pf_vfs_all_header_type.xml`
- **Purpose:** SR-IOV PF/VF fixture plus bridge capability.
- **Key symbols/config:** Same as previous plus nested `pci-bridge`.
- **Dependencies:** Parent `pci_0000_00_04_0`.
- **Integration role:** Validates coexistence of SR-IOV and header-type-derived bridge capability.
- **Risks/study notes:** Multi-capability ordering/serialization can be fragile in tests.

### `sources/virtualization-containers/libvirt/tests/nodedevschemadata/pci_0000_02_10_7_sriov_vfs.xml`
- **Purpose:** SR-IOV fixture with VF list only (no PF pointer).
- **Key symbols/config:** `virt_functions` addresses, no `maxCount`.
- **Dependencies:** Parent `pci_0000_00_04_0`.
- **Integration role:** Optional-field coverage for SR-IOV capability variants.
- **Risks/study notes:** Consumers must tolerate missing `phys_function`/`maxCount`.

### `sources/virtualization-containers/libvirt/tests/nodedevschemadata/pci_0000_02_10_7_sriov_zero_vfs_max_count.xml`
- **Purpose:** SR-IOV fixture with capacity but zero instantiated VF entries.
- **Key symbols/config:** Empty `virt_functions maxCount='3'`.
- **Dependencies:** Parent `pci_0000_00_04_0`.
- **Integration role:** Covers empty-list semantics for SR-IOV VF capability.
- **Risks/study notes:** Ensures empty element is preserved, not dropped as null.

### `sources/virtualization-containers/libvirt/tests/nodedevschemadata/pci_0000_42_00_0_vpd.xml`
- **Purpose:** PCI fixture with detailed VPD (Vital Product Data), including readonly/readwrite fields.
- **Key symbols/config:** `capability type='vpd'`, escaped special chars in values, indexed `vendor_field/system_field`.
- **Dependencies:** PCI core fields, SR-IOV maxCount, IOMMU, NUMA, PCIe links.
- **Integration role:** Rich test for nested structured metadata and XML escaping behavior.
- **Risks/study notes:** Escaped entities (`&gt;&lt;`) and field index keys (`A`, `B`, `0`) are key parsing edge cases.

### `sources/virtualization-containers/libvirt/tests/nodedevschemadata/pci_1002_71c4.xml`
- **Purpose:** Basic PCI GPU fixture with NUMA node.
- **Key symbols/config:** ATI product/vendor IDs, `numa node='1'`.
- **Dependencies:** Parent `pci_8086_27a1`.
- **Integration role:** Simple positive PCI parse with NUMA affinity.
- **Risks/study notes:** Minimal fixture useful as control against more complex PCI samples.

### `sources/virtualization-containers/libvirt/tests/nodedevschemadata/pci_8086_0c0c_snd_hda_intel.xml`
- **Purpose:** PCI audio controller fixture.
- **Key symbols/config:** IOMMU group plus empty `<pci-express/>`.
- **Dependencies:** Parent `computer`.
- **Integration role:** Tests acceptance of empty self-closing PCIe block.
- **Risks/study notes:** Empty element serialization round-trip can differ across XML writers.

### `sources/virtualization-containers/libvirt/tests/nodedevschemadata/pci_8086_10c9_sriov_pf.xml`
- **Purpose:** PCI physical function fixture (SR-IOV-capable NIC context).
- **Key symbols/config:** IOMMU group contains two functions (`0` and `1`), includes NUMA.
- **Dependencies:** Parent `pci_0000_00_04_0`.
- **Integration role:** PF-side topology data for SR-IOV related tests.
- **Risks/study notes:** No explicit `virt_functions` block here; tests may infer PF from surrounding fixtures.

### `sources/virtualization-containers/libvirt/tests/nodedevschemadata/pci_8086_27c5_scsi_host.xml`
- **Purpose:** PCI-attached SCSI host fixture.
- **Key symbols/config:** `capability type='scsi_host'` with `host=0`.
- **Dependencies:** Parent `pci_8086_27c5`.
- **Integration role:** Seed node for downstream SCSI/scsi_device/storage hierarchy fixtures.
- **Risks/study notes:** Host index consistency matters across related files.

### `sources/virtualization-containers/libvirt/tests/nodedevschemadata/pci_8086_27c5_scsi_host_0.xml`
- **Purpose:** Alternate SCSI host fixture variant.
- **Key symbols/config:** `host=1`.
- **Dependencies:** Parent `pci_8086_27c5`.
- **Integration role:** Multi-host index coverage.
- **Risks/study notes:** Similar naming with different host values checks non-name-derived semantics.

### `sources/virtualization-containers/libvirt/tests/nodedevschemadata/pci_8086_27c5_scsi_host_0_unique_id.xml`
- **Purpose:** SCSI host fixture including `unique_id`.
- **Key symbols/config:** `host=1`, `unique_id=2`.
- **Dependencies:** Parent `pci_8086_27c5`.
- **Integration role:** Tests optional unique host identifier handling.
- **Risks/study notes:** Host vs unique_id must remain distinct fields.

### `sources/virtualization-containers/libvirt/tests/nodedevschemadata/pci_8086_27c5_scsi_host_scsi_device_lun0.xml`
- **Purpose:** SCSI device fixture beneath host.
- **Key symbols/config:** `capability type='scsi'` with `(host,bus,target,lun)=(0,0,0,0)`, `type=disk`.
- **Dependencies:** Parent `pci_8086_27c5_scsi_host`.
- **Integration role:** Intermediate node used by storage/DVD fixtures.
- **Risks/study notes:** Address tuple integrity is central for storage path resolution.

### `sources/virtualization-containers/libvirt/tests/nodedevschemadata/pci_8086_27c5_scsi_host_scsi_host.xml`
- **Purpose:** Nested/recursive scsi_host fixture under another scsi_host.
- **Key symbols/config:** Child `capability type='scsi_host'` with `host=0`.
- **Dependencies:** Parent `pci_8086_27c5_scsi_host`.
- **Integration role:** Covers unusual but schema-legal host nesting.
- **Risks/study notes:** Prevent assumptions that scsi_host only appears directly under PCI nodes.

### `sources/virtualization-containers/libvirt/tests/nodedevschemadata/pci_8086_4238_pcie_wireless.xml`
- **Purpose:** PCIe wireless adapter fixture with large IOMMU group.
- **Key symbols/config:** Extensive `iommuGroup` address list and detailed PCIe link status.
- **Dependencies:** Parent `pci_0000_00_1c_1`.
- **Integration role:** Validates multi-member IOMMU group parsing and PCIe metadata.
- **Risks/study notes:** Group entries span multiple buses/functions; ordering stability is important.

### `sources/virtualization-containers/libvirt/tests/nodedevschemadata/pci_82579LM_network_adapter.xml`
- **Purpose:** PCI NIC fixture with driver and empty virtual-functions capability.
- **Key symbols/config:** `<driver><name>e1000e</name></driver>`, empty `<capability type='virt_functions'>`.
- **Dependencies:** Parent `computer`.
- **Integration role:** Tests driver subelement plus explicit empty SR-IOV capability block.
- **Risks/study notes:** Empty `virt_functions` should not be misread as missing capability.

### `sources/virtualization-containers/libvirt/tests/nodedevschemadata/scsi_target0_0_0.xml`
- **Purpose:** Minimal SCSI target fixture.
- **Key symbols/config:** `capability type='scsi_target'`, `target=target0:0:0`.
- **Dependencies:** Parent `scsi_host0`.
- **Integration role:** Baseline target parsing without FC extensions.
- **Risks/study notes:** Simple control case for comparison with FC remote-port variant.

### `sources/virtualization-containers/libvirt/tests/nodedevschemadata/scsi_target1_0_0.xml`
- **Purpose:** SCSI target fixture with Fibre Channel remote-port metadata.
- **Key symbols/config:** Nested `fc_remote_port` with `rport` and `wwpn`.
- **Dependencies:** Parent `scsi_host0`; sysfs path includes `rport-1:0-0`.
- **Integration role:** Extends scsi_target coverage to FC transport-specific data.
- **Risks/study notes:** Hex WWPN string format and path tokenization are notable parsing points.

### `sources/virtualization-containers/libvirt/tests/nodedevschemadata/storage_serial_3600c0ff000d7a2a5d463ff4902000000.xml`
- **Purpose:** Rich storage-disk fixture with serial and multiple devnode aliases.
- **Key symbols/config:** `devnode type='dev'` plus several `type='link'`; storage block includes `serial`, `size`, block geometry.
- **Dependencies:** Parent `pci_10df_fe00_scsi_host_scsi_device_lun8`.
- **Integration role:** Tests storage metadata breadth and by-id/by-path/by-uuid link handling.
- **Risks/study notes:** Device node mismatch (`/dev/sdb` devnode vs `/dev/sdj` block) is intentional edge-case material.

### `sources/virtualization-containers/libvirt/tests/nodedevschemadata/storage_serial_SATA_HTS721010G9SA00_MPCZ12Y0GNGWSE.xml`
- **Purpose:** SATA/SCSI disk storage fixture without explicit serial element in capability.
- **Key symbols/config:** `drive_type=disk`, model/vendor, size and block geometry.
- **Dependencies:** Parent `pci_8086_27c5_scsi_host_scsi_device_lun0`.
- **Integration role:** Standard disk case for capacity/geometry parsing.
- **Risks/study notes:** Filename encodes serial-like identity while XML body omits `<serial>`; tests name/body decoupling.

### `sources/virtualization-containers/libvirt/tests/nodedevschemadata/usb_device_1d6b_1_0000_00_1d_0.xml`
- **Purpose:** USB root-hub device fixture.
- **Key symbols/config:** `capability type='usb_device'` with bus/device/port and Linux Foundation vendor/product IDs.
- **Dependencies:** Parent PCI controller `pci_8086_27c8`.
- **Integration role:** Base USB device-level capability coverage.
- **Risks/study notes:** Root hub representation differs from end-device semantics.

### `sources/virtualization-containers/libvirt/tests/nodedevschemadata/usb_device_1d6b_1_0000_00_1d_0_if0.xml`
- **Purpose:** USB interface fixture attached to the root-hub device.
- **Key symbols/config:** `capability type='usb'` with interface number/class/subclass/protocol.
- **Dependencies:** Parent `usb_device_1d6b_1_0000_00_1d_0`.
- **Integration role:** Tests interface-level child devices under USB device nodes.
- **Risks/study notes:** Class `9` (hub class) should align with parent root-hub identity.

