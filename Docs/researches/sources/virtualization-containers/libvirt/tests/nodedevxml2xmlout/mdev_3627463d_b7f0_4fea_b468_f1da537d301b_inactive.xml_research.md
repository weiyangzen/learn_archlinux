# Research: sources/virtualization-containers/libvirt/tests/nodedevxml2xmlout/mdev_3627463d_b7f0_4fea_b468_f1da537d301b_inactive.xml

Source group: `group-029736-e4dbd9aa6099`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/nodedevxml2xmlout/DVD_GCC_4247N.xml`
- **Purpose:** Golden output for a removable optical storage node with no media inserted.
- **Key symbols/config:** `capability type='storage'` + nested `capability type='removable'`; `media_available=0`, `media_size=0`.
- **Dependencies/integration:** Child of `pci_8086_27df_scsi_host_scsi_device_lun0`; validates SCSI storage-device rendering in `nodedevxml2xml` tests.
- **Risks/study notes:** Optional removable-media fields (`media_label`, block geometry) are absent here; parser/serializer must preserve that omission.

### FILE: `sources/virtualization-containers/libvirt/tests/nodedevxml2xmlout/DVD_with_media.xml`
- **Purpose:** Variant of the same optical device with media present.
- **Key symbols/config:** Adds `media_available=1`, `media_size`, `media_label`, `logical_block_size`, `num_blocks`.
- **Dependencies/integration:** Same device lineage as previous file; exercises removable-media metadata emission.
- **Risks/study notes:** Presence-sensitive fields must appear only when media exists; regression risk in conditional XML emission.

### FILE: `sources/virtualization-containers/libvirt/tests/nodedevxml2xmlout/ap_07_0038.xml`
- **Purpose:** s390 AP queue device fixture.
- **Key symbols/config:** `capability type='ap_queue'` with `ap-adapter=0x07`, `ap-domain=0x0038`.
- **Dependencies/integration:** Parent `ap_card07`; validates AP queue naming/address encoding.
- **Risks/study notes:** Hex formatting and zero-padding are semantically important for stable identity.

### FILE: `sources/virtualization-containers/libvirt/tests/nodedevxml2xmlout/ap_card07.xml`
- **Purpose:** s390 AP card fixture.
- **Key symbols/config:** `capability type='ap_card'`, adapter id `0x07`.
- **Dependencies/integration:** Parent `computer`; anchor for AP queue children.
- **Risks/study notes:** Card/queue parent-child consistency is critical in topology reconstruction.

### FILE: `sources/virtualization-containers/libvirt/tests/nodedevxml2xmlout/ap_matrix.xml`
- **Purpose:** Base AP matrix node fixture.
- **Key symbols/config:** Empty `capability type='ap_matrix'`.
- **Dependencies/integration:** Parent `computer`; used as AP mediated-device root.
- **Risks/study notes:** Empty capability blocks still carry meaning; serializer must not drop them.

### FILE: `sources/virtualization-containers/libvirt/tests/nodedevxml2xmlout/ap_matrix_mdev_types.xml`
- **Purpose:** AP matrix with mediated-device type definitions.
- **Key symbols/config:** Nested `mdev_types` includes `vfio_ap-passthrough`, `deviceAPI=vfio-ap`, `availableInstances=65536`.
- **Dependencies/integration:** Extends `ap_matrix` for mdev discovery paths.
- **Risks/study notes:** Large `availableInstances` value tests integer handling; nested capability ordering matters.

### FILE: `sources/virtualization-containers/libvirt/tests/nodedevxml2xmlout/ccw_0_0_ff02_ccwgroup.xml`
- **Purpose:** CCW device that is a member of a CCW group.
- **Key symbols/config:** `capability type='ccw'` plus nested `ccwgroup_member` referencing `ccwgroup_0_0_ff00`.
- **Dependencies/integration:** Parent `css_0_0_0070`; validates cross-link from member to group.
- **Risks/study notes:** Reference integrity (`group_device` name) is fragile and easy to break in refactors.

### FILE: `sources/virtualization-containers/libvirt/tests/nodedevxml2xmlout/ccw_0_0_ffff.xml`
- **Purpose:** Minimal CCW device fixture without group membership.
- **Key symbols/config:** `cssid`, `ssid`, `devno` only.
- **Dependencies/integration:** Parent `css_0_0_0070`; baseline for CCW parsing.
- **Risks/study notes:** Distinguishes optional nested capabilities from required CCW address fields.

### FILE: `sources/virtualization-containers/libvirt/tests/nodedevxml2xmlout/ccwgroup_0_0_bd00.xml`
- **Purpose:** CCW group device with qeth-specific subtype.
- **Key symbols/config:** `capability type='ccwgroup'`, `state=online`, `members` (`cdev0..2`), nested `qeth_generic` (`card_type`, `chpid`).
- **Dependencies/integration:** Parent `computer`; ties group device to individual CCW members.
- **Risks/study notes:** Member order and `ref` labels are potential normalization pitfalls.

### FILE: `sources/virtualization-containers/libvirt/tests/nodedevxml2xmlout/computer.xml`
- **Purpose:** Root system device fixture.
- **Key symbols/config:** `capability type='system'` with `hardware` and `firmware` subtrees (`vendor`, `version`, `serial`, `uuid`, `release_date`).
- **Dependencies/integration:** Parent root for many devices; validates system-level metadata output.
- **Risks/study notes:** Date/UUID/string formatting must remain lossless.

### FILE: `sources/virtualization-containers/libvirt/tests/nodedevxml2xmlout/css_0_0_fffe_mdev_types.xml`
- **Purpose:** CSS device exposing mediated-device types.
- **Key symbols/config:** `capability type='css'` + nested `mdev_types` containing `vfio_ccw-io`.
- **Dependencies/integration:** Parent `computer`; bridges s390 CSS to VFIO mdev infrastructure.
- **Risks/study notes:** Multi-layer capability nesting is a common serializer edge case.

### FILE: `sources/virtualization-containers/libvirt/tests/nodedevxml2xmlout/css_0_0_fffe_mdev_types_channel_dev_addr.xml`
- **Purpose:** CSS mdev-type fixture including channel device address mapping.
- **Key symbols/config:** Adds `channel_dev_addr` (`cssid/ssid/devno=0x0815`) plus same `mdev_types`.
- **Dependencies/integration:** Same base as previous, with extra address translation detail.
- **Risks/study notes:** Duplicate field names at different levels (`devno`) require strict context-aware parsing.

### FILE: `sources/virtualization-containers/libvirt/tests/nodedevxml2xmlout/css_0_0_ffff.xml`
- **Purpose:** Minimal CSS device fixture.
- **Key symbols/config:** `capability type='css'` with only `cssid`, `ssid`, `devno`.
- **Dependencies/integration:** Parent `computer`; baseline for CSS capability.
- **Risks/study notes:** Ensures parser tolerates absence of optional channel/mdev blocks.

### FILE: `sources/virtualization-containers/libvirt/tests/nodedevxml2xmlout/css_0_0_ffff_channel_dev_addr.xml`
- **Purpose:** CSS fixture with optional channel device address.
- **Key symbols/config:** Adds `channel_dev_addr` under CSS capability.
- **Dependencies/integration:** Extends minimal CSS case to test optional subtree emission.
- **Risks/study notes:** Same tag names in parent and child address blocks can cause mapping bugs.

### FILE: `sources/virtualization-containers/libvirt/tests/nodedevxml2xmlout/drm_renderD129.xml`
- **Purpose:** DRM render node fixture.
- **Key symbols/config:** `devnode` entries for device and symlink; `capability type='drm'` with `type=render`.
- **Dependencies/integration:** Parent `pci_0000_00_02_0`; validates GPU render-node exposure for host devices.
- **Risks/study notes:** Multiple `devnode` elements with `type` attributes need stable ordering/retention.

### FILE: `sources/virtualization-containers/libvirt/tests/nodedevxml2xmlout/hba_vport_ops.xml`
- **Purpose:** Fibre Channel HBA fixture with virtual port ops.
- **Key symbols/config:** `scsi_host` + nested `fc_host` (`wwnn`, `wwpn`, `fabric_wwn`) and `vport_ops` (`max_vports`, `vports`).
- **Dependencies/integration:** Parent PCI function `pci_0000_06_00_1`; tests FC host and NPIV-like capability reporting.
- **Risks/study notes:** WWN fields are identifier-critical; zero counts in vport ops must not be treated as missing.

### FILE: `sources/virtualization-containers/libvirt/tests/nodedevxml2xmlout/mdev_3627463d_b7f0_4fea_b468_f1da537d301b.xml`
- **Purpose:** Generic mediated-device fixture (active filename).
- **Key symbols/config:** `capability type='mdev'`, `type id='mtty-1'`, `iommuGroup=12`; no `uuid`/`path`.
- **Dependencies/integration:** Parent `computer`; baseline mdev rendering case.
- **Risks/study notes:** Optional `uuid` absence must be supported.

### FILE: `sources/virtualization-containers/libvirt/tests/nodedevxml2xmlout/mdev_3627463d_b7f0_4fea_b468_f1da537d301b_inactive.xml`
- **Purpose:** Inactive variant of previous mdev fixture.
- **Key symbols/config:** Same fields as active variant.
- **Dependencies/integration:** Confirms active/inactive output parity for this device shape.
- **Risks/study notes:** Tests that lifecycle state does not implicitly inject/remove fields.

### FILE: `sources/virtualization-containers/libvirt/tests/nodedevxml2xmlout/mdev_c60cc60c_c60c_c60c_c60c_c60cc60cc60c.xml`
- **Purpose:** CSS-backed mdev fixture with explicit UUID/path.
- **Key symbols/config:** `type id='vfio_ccw-io'`, `uuid`, `iommuGroup=4`, sysfs `path`.
- **Dependencies/integration:** Parent `css_0_0_0052`; ties CSS subchannel to VFIO mdev instance.
- **Risks/study notes:** Name/UUID/path normalization (underscores vs hyphens) is easy to mishandle.

### FILE: `sources/virtualization-containers/libvirt/tests/nodedevxml2xmlout/mdev_c60cc60c_c60c_c60c_c60c_c60cc60cc60c_inactive.xml`
- **Purpose:** Inactive variant for CSS-backed mdev.
- **Key symbols/config:** Keeps `uuid` and `iommuGroup`, omits `path`.
- **Dependencies/integration:** Validates inactive output differences vs active form.
- **Risks/study notes:** Path omission in inactive state is an important conditional behavior.

### FILE: `sources/virtualization-containers/libvirt/tests/nodedevxml2xmlout/mdev_d069d019_36ea_4111_8f0a_8c9a70e21366.xml`
- **Purpose:** GPU-backed mdev fixture with UUID.
- **Key symbols/config:** Parent `pci_0000_00_02_0`, `type id='i915-GVTg_V5_8'`, `uuid`, `iommuGroup=0`.
- **Dependencies/integration:** Covers Intel GVT-g style mediated GPU device description.
- **Risks/study notes:** Type IDs include punctuation/underscores; token parsing must be exact.

### FILE: `sources/virtualization-containers/libvirt/tests/nodedevxml2xmlout/mdev_d069d019_36ea_4111_8f0a_8c9a70e21366_inactive.xml`
- **Purpose:** Inactive companion for GPU mdev with UUID.
- **Key symbols/config:** Same schema and values as active case.
- **Dependencies/integration:** Confirms no state-driven structural differences for this shape.
- **Risks/study notes:** Prevent accidental divergence between active/inactive fixtures.

### FILE: `sources/virtualization-containers/libvirt/tests/nodedevxml2xmlout/mdev_d2441d39_495e_4243_ad9f_beb3f14c23d9.xml`
- **Purpose:** mdev fixture using custom attribute list.
- **Key symbols/config:** `attr` elements (`example-attribute-1/2`) under `capability type='mdev'`; no UUID.
- **Dependencies/integration:** Parent `pci_0000_00_02_0`; tests vendor-defined mdev attributes.
- **Risks/study notes:** Repeated keyed elements must preserve both order and name/value pairs.

### FILE: `sources/virtualization-containers/libvirt/tests/nodedevxml2xmlout/mdev_d2441d39_495e_4243_ad9f_beb3f14c23d9_inactive.xml`
- **Purpose:** Inactive variant of attribute-heavy mdev.
- **Key symbols/config:** Same `attr` set and core fields.
- **Dependencies/integration:** Lifecycle parity test for arbitrary mdev attributes.
- **Risks/study notes:** Attribute omission or reorder can break strict expected-output tests.

### FILE: `sources/virtualization-containers/libvirt/tests/nodedevxml2xmlout/mdev_ee0b88c4_f554_4dc1_809d_b2a01e8e48ad.xml`
- **Purpose:** AP-matrix mediated-device instance fixture.
- **Key symbols/config:** Parent `ap_matrix`, `type id='vfio_ap-passthrough'`, `iommuGroup=0`, explicit sysfs path.
- **Dependencies/integration:** Connects AP matrix capability to concrete mdev instance.
- **Risks/study notes:** Device name uses hyphens in embedded UUID unlike many underscore-normalized names.

### FILE: `sources/virtualization-containers/libvirt/tests/nodedevxml2xmlout/mdev_ee0b88c4_f554_4dc1_809d_b2a01e8e48ad_inactive.xml`
- **Purpose:** Inactive AP-matrix mdev variant.
- **Key symbols/config:** Same core fields, no `path`.
- **Dependencies/integration:** Verifies inactive-state omission rules for AP mdev.
- **Risks/study notes:** Ensures parser doesn’t require `path` for inactive mdev definitions.

### FILE: `sources/virtualization-containers/libvirt/tests/nodedevxml2xmlout/mdev_fedc4916_1ca8_49ac_b176_871d16c13076.xml`
- **Purpose:** mdev fixture with single custom attribute.
- **Key symbols/config:** `type id='i915-GVTg_V5_8'`, `iommuGroup=0`, one `attr` pair.
- **Dependencies/integration:** Parent `pci_0000_00_02_0`; coverage for one-attribute case.
- **Risks/study notes:** Single-item lists can expose edge bugs in list serialization paths.

### FILE: `sources/virtualization-containers/libvirt/tests/nodedevxml2xmlout/mdev_fedc4916_1ca8_49ac_b176_871d16c13076_inactive.xml`
- **Purpose:** Inactive variant of single-attribute mdev.
- **Key symbols/config:** Identical content to active variant.
- **Dependencies/integration:** Confirms state invariance for this mdev representation.
- **Risks/study notes:** Duplicated fixtures should be kept synchronized during schema evolution.

### FILE: `sources/virtualization-containers/libvirt/tests/nodedevxml2xmlout/net_00_13_02_b9_f9_d3.xml`
- **Purpose:** Wireless NIC node fixture with rich feature flags.
- **Key symbols/config:** `capability type='net'`, interface/MAC, many `feature` tags, nested `capability type='80211'`.
- **Dependencies/integration:** Parent `pci_8086_4227`; validates net feature enumeration and wireless subtype.
- **Risks/study notes:** Feature list growth/order can make tests brittle; `rdma`/`switchdev` represent modern optional capabilities.

### FILE: `sources/virtualization-containers/libvirt/tests/nodedevxml2xmlout/net_00_15_58_2f_e9_55.xml`
- **Purpose:** Ethernet NIC fixture parallel to wireless case.
- **Key symbols/config:** Same feature pattern, nested `capability type='80203'` (Ethernet).
- **Dependencies/integration:** Parent `pci_8086_109a`; tests link-layer subtype switching.
- **Risks/study notes:** Distinguishing `80211` vs `80203` is key for consumer behavior.

### FILE: `sources/virtualization-containers/libvirt/tests/nodedevxml2xmlout/pci_0000_00_02_0_header_type.xml`
- **Purpose:** PCI device fixture stressing numeric extremes/header handling.
- **Key symbols/config:** `class=0xffffff`, `bus=4294967295`, product/vendor IDs, `iommuGroup`.
- **Dependencies/integration:** Parent `computer`; validates PCI field parsing limits.
- **Risks/study notes:** Unsigned boundary values can reveal overflow/sign bugs.

### FILE: `sources/virtualization-containers/libvirt/tests/nodedevxml2xmlout/pci_0000_00_1c_0_header_type.xml`
- **Purpose:** PCI root port fixture with bridge and PCIe link info.
- **Key symbols/config:** Nested `capability type='pci-bridge'`, `pci-express` links with `validity='cap'/'sta'`.
- **Dependencies/integration:** Parent `computer`; covers bridge classification plus runtime/capability link states.
- **Risks/study notes:** Link speed/width partial fields (missing speed in `sta` elsewhere) must serialize predictably.

### FILE: `sources/virtualization-containers/libvirt/tests/nodedevxml2xmlout/pci_0000_02_10_7_mdev_types.xml`
- **Purpose:** PCI VF fixture exposing mediated-device types.
- **Key symbols/config:** `mdev_types` with two types (`foo1`, `foo2`) and `availableInstances`; includes IOMMU, NUMA, PCIe.
- **Dependencies/integration:** Parent `pci_0000_00_04_0`; tests coexistence of PCI core fields and mdev-type catalog.
- **Risks/study notes:** Multiple sibling `type` elements require deterministic ordering.

### FILE: `sources/virtualization-containers/libvirt/tests/nodedevxml2xmlout/pci_0000_02_10_7_sriov.xml`
- **Purpose:** SR-IOV VF fixture showing backlink to physical function.
- **Key symbols/config:** Nested `phys_function` with PCI address.
- **Dependencies/integration:** Same PCI function context; validates VF-to-PF association export.
- **Risks/study notes:** Address formatting (`0x` hex strings) must remain canonical.

### FILE: `sources/virtualization-containers/libvirt/tests/nodedevxml2xmlout/pci_0000_02_10_7_sriov_pf_vfs_all.xml`
- **Purpose:** SR-IOV fixture including PF backlink and VF list with max count.
- **Key symbols/config:** `virt_functions maxCount='7'` plus four child VF addresses.
- **Dependencies/integration:** Tests simultaneous `phys_function` + `virt_functions` presence.
- **Risks/study notes:** Handling fewer listed VFs than `maxCount` is a semantic edge case.

### FILE: `sources/virtualization-containers/libvirt/tests/nodedevxml2xmlout/pci_0000_02_10_7_sriov_pf_vfs_all_header_type.xml`
- **Purpose:** Prior SR-IOV case plus bridge capability/header-type variant.
- **Key symbols/config:** Adds nested `capability type='pci-bridge'` alongside SR-IOV blocks.
- **Dependencies/integration:** Exercises mixed capability stacks within one PCI node.
- **Risks/study notes:** Capability merge logic must avoid dropping or reordering siblings.

### FILE: `sources/virtualization-containers/libvirt/tests/nodedevxml2xmlout/pci_0000_02_10_7_sriov_vfs.xml`
- **Purpose:** SR-IOV fixture with VF list only (no PF backlink).
- **Key symbols/config:** `virt_functions` containing four VF addresses, no `maxCount`.
- **Dependencies/integration:** Validates optionality of PF relationship.
- **Risks/study notes:** Consumers must not assume `phys_function` exists when VFs are present.

### FILE: `sources/virtualization-containers/libvirt/tests/nodedevxml2xmlout/pci_0000_02_10_7_sriov_zero_vfs_max_count.xml`
- **Purpose:** SR-IOV fixture with empty VF list but declared capacity.
- **Key symbols/config:** Self-closing `virt_functions maxCount='3'`.
- **Dependencies/integration:** Tests “capacity known, instances none” condition.
- **Risks/study notes:** Empty container vs missing container must be distinguished.

### FILE: `sources/virtualization-containers/libvirt/tests/nodedevxml2xmlout/pci_0000_42_00_0_vpd.xml`
- **Purpose:** PCI fixture with rich VPD (Vital Product Data) read-only/read-write fields.
- **Key symbols/config:** Nested `capability type='vpd'`, two `fields access=...` blocks, many vendor/system fields, escaped characters (`&gt;&lt;`), plus SR-IOV max VF count.
- **Dependencies/integration:** High-complexity PCI metadata case for VPD serialization.
- **Risks/study notes:** XML escaping, alphanumeric `index` values, and duplicate field names across access modes are major regression points.

### FILE: `sources/virtualization-containers/libvirt/tests/nodedevxml2xmlout/pci_1002_71c4.xml`
- **Purpose:** Simple PCI GPU fixture.
- **Key symbols/config:** Product/vendor IDs and NUMA node only; no IOMMU or PCIe subtree.
- **Dependencies/integration:** Parent `pci_8086_27a1`; baseline minimal PCI capability coverage.
- **Risks/study notes:** Confirms optional omission of complex PCI sub-capabilities.

### FILE: `sources/virtualization-containers/libvirt/tests/nodedevxml2xmlout/pci_8086_0c0c_snd_hda_intel.xml`
- **Purpose:** PCI audio controller fixture with empty PCIe element.
- **Key symbols/config:** `iommuGroup` plus self-closing `<pci-express/>`.
- **Dependencies/integration:** Parent `computer`; tests explicit empty PCIe capability representation.
- **Risks/study notes:** Empty-element normalization (`<x/>` vs `<x></x>`) can break strict-output tests.

### FILE: `sources/virtualization-containers/libvirt/tests/nodedevxml2xmlout/pci_8086_10c9_sriov_pf.xml`
- **Purpose:** SR-IOV physical-function-like PCI fixture with multi-address IOMMU group.
- **Key symbols/config:** IOMMU group includes function `0` and `1` addresses; no explicit SR-IOV subcapability block.
- **Dependencies/integration:** Parent `pci_0000_00_04_0`; validates grouped-function representation.
- **Risks/study notes:** Multiple addresses under one IOMMU group must preserve all members.

### FILE: `sources/virtualization-containers/libvirt/tests/nodedevxml2xmlout/pci_8086_27c5_scsi_host.xml`
- **Purpose:** SCSI host capability attached to a PCI device.
- **Key symbols/config:** `capability type='scsi_host'` with `host=0`.
- **Dependencies/integration:** Parent `pci_8086_27c5`; seed for downstream SCSI hierarchy tests.
- **Risks/study notes:** Distinguish host-number semantics from device naming suffixes.

### FILE: `sources/virtualization-containers/libvirt/tests/nodedevxml2xmlout/pci_8086_27c5_scsi_host_0.xml`
- **Purpose:** Alternate SCSI host fixture variant.
- **Key symbols/config:** Same capability, `host=1`.
- **Dependencies/integration:** Parent `pci_8086_27c5`; tests multiple host numbers.
- **Risks/study notes:** File/device name ending `_0` while `host=1` can expose assumption bugs.

### FILE: `sources/virtualization-containers/libvirt/tests/nodedevxml2xmlout/pci_8086_27c5_scsi_host_0_unique_id.xml`
- **Purpose:** SCSI host variant with unique identifier.
- **Key symbols/config:** Adds `unique_id=2` under `scsi_host`.
- **Dependencies/integration:** Extends previous host fixture to cover optional unique IDs.
- **Risks/study notes:** Host number and unique ID are distinct; serializers must not conflate them.

### FILE: `sources/virtualization-containers/libvirt/tests/nodedevxml2xmlout/pci_8086_27c5_scsi_host_scsi_device_lun0.xml`
- **Purpose:** SCSI device (LUN) fixture under a host.
- **Key symbols/config:** `capability type='scsi'` with `host/bus/target/lun` and `type=disk`.
- **Dependencies/integration:** Parent `pci_8086_27c5_scsi_host`; key link for storage device fixtures (e.g., DVD/HDD).
- **Risks/study notes:** Address tuple consistency is critical for topology joins.

### FILE: `sources/virtualization-containers/libvirt/tests/nodedevxml2xmlout/pci_8086_27c5_scsi_host_scsi_host.xml`
- **Purpose:** Nested SCSI-host-like fixture under another SCSI host.
- **Key symbols/config:** `capability type='scsi_host'`, `host=0`.
- **Dependencies/integration:** Parent `pci_8086_27c5_scsi_host`; tests uncommon host-under-host hierarchy.
- **Risks/study notes:** Potential ambiguity in capability naming vs node role.

### FILE: `sources/virtualization-containers/libvirt/tests/nodedevxml2xmlout/pci_8086_4238_pcie_wireless.xml`
- **Purpose:** PCIe wireless NIC fixture with large IOMMU group.
- **Key symbols/config:** Multiple addresses in one `iommuGroup`, plus PCIe `cap` and `sta` link data.
- **Dependencies/integration:** Parent `pci_0000_00_1c_1`; demonstrates bridge-domain grouping and downstream endpoint mapping.
- **Risks/study notes:** Long address lists are order-sensitive and prone to truncation bugs.

### FILE: `sources/virtualization-containers/libvirt/tests/nodedevxml2xmlout/scsi_target0_0_0.xml`
- **Purpose:** Minimal SCSI target fixture.
- **Key symbols/config:** `capability type='scsi_target'` with target name string.
- **Dependencies/integration:** Parent `scsi_host0`; baseline target-node representation.
- **Risks/study notes:** Target naming format (`targetH:B:T`) should remain opaque string, not recomputed.

### FILE: `sources/virtualization-containers/libvirt/tests/nodedevxml2xmlout/scsi_target1_0_0.xml`
- **Purpose:** SCSI target fixture with Fibre Channel remote-port metadata.
- **Key symbols/config:** Adds nested `fc_remote_port` with `rport` and `wwpn`.
- **Dependencies/integration:** Tests FC-enriched SCSI target reporting.
- **Risks/study notes:** Hex WWPN formatting and path depth can stress parser path handling.

### FILE: `sources/virtualization-containers/libvirt/tests/nodedevxml2xmlout/storage_serial_3600c0ff000d7a2a5d463ff4902000000.xml`
- **Purpose:** Storage disk fixture with serial-centric naming and multiple devnode aliases.
- **Key symbols/config:** `devnode` entries (`dev` + `link`), storage metadata including `serial`, `size`, block geometry.
- **Dependencies/integration:** Parent `pci_10df_fe00_scsi_host_scsi_device_lun8`; validates persistent-id and by-path link emission.
- **Risks/study notes:** Multiple symlink forms and large numeric sizes need stable formatting.

### FILE: `sources/virtualization-containers/libvirt/tests/nodedevxml2xmlout/storage_serial_SATA_HTS721010G9SA00_MPCZ12Y0GNGWSE.xml`
- **Purpose:** SATA disk storage fixture without explicit `serial` element.
- **Key symbols/config:** `block=/dev/sda`, `bus=scsi`, model/vendor, size and block geometry.
- **Dependencies/integration:** Parent `pci_8086_27c5_scsi_host_scsi_device_lun0`; complements serial-rich storage case.
- **Risks/study notes:** Name includes serial-like token while XML omits `<serial>`; tests independence of node name and payload.

### FILE: `sources/virtualization-containers/libvirt/tests/nodedevxml2xmlout/usb_device_1d6b_1_0000_00_1d_0.xml`
- **Purpose:** USB root-hub device fixture.
- **Key symbols/config:** `capability type='usb_device'` with bus/device/port and vendor/product IDs.
- **Dependencies/integration:** Parent `pci_8086_27c8`; top USB node for interface children.
- **Risks/study notes:** USB numbering fields are small ints but semantically distinct; avoid accidental swaps.

### FILE: `sources/virtualization-containers/libvirt/tests/nodedevxml2xmlout/usb_device_1d6b_1_0000_00_1d_0_if0.xml`
- **Purpose:** USB interface fixture under the root-hub device.
- **Key symbols/config:** `capability type='usb'`, interface `number`, class/subclass/protocol tuple.
- **Dependencies/integration:** Parent USB device above; validates per-interface node generation.
- **Risks/study notes:** Interface capability type (`usb`) differs from parent (`usb_device`); type confusion is a common bug pattern.

