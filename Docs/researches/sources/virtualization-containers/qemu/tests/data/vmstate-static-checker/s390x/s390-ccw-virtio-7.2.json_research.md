# Research: sources/virtualization-containers/qemu/tests/data/vmstate-static-checker/s390x/s390-ccw-virtio-7.2.json

Source group: `group-036818-51b46bb5c727`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/tests/data/vmstate-static-checker/s390x/s390-ccw-virtio-7.2.json`

**Purpose**
- Static vmstate reference for QEMU machine type `s390-ccw-virtio-7.2`, used by vmstate compatibility checks in tests.
- Encodes expected migration/state schema per device: `version_id`, `minimum_version_id`, field layout, and optional subsections.

**Important Symbols / Configuration**
- Root machine marker: `vmschkmachine.Name = "s390-ccw-virtio-7.2"`.
- Major state blocks include S390 platform devices and common firmware/PCI/virtio pieces:
  - `s390-sclp-event-facility`, `sclpconsole`, `sclplmconsole`, `sclpquiesce`
  - `s390-ipl` (large `iplb` payload with nested `ipl/iplb` + `ipl/iplb_extended`)
  - `s390-flic-qemu`, `zpci`, `s390-pcihost`, `pci-host-bridge`
  - `virtio-serial-device` (`virtio-console`, v3 only)
  - `fw_cfg_io` and `fw_cfg_mem` (both v2/min v1, with `dma` and `acpi_mr` subsections)
- Notable compatibility pattern in fw_cfg blocks:
  - `cur_offset` appears twice with different version annotations (`version_id: 0` and `version_id: 2`), signaling version-sensitive handling.

**Dependencies**
- Consumed by QEMU’s vmstate static-check test machinery under `tests/data/vmstate-static-checker`.
- Semantically depends on vmstate definitions in S390, fw_cfg, PCI host, and virtio device implementations matching these descriptors.

**Integration Role**
- Acts as a golden schema snapshot for migration ABI stability checks for this machine version.
- Helps detect unintended vmstate layout/version changes across code updates.

**Risks**
- Drift risk: any code-side vmstate field/version/subsection change can break compatibility tests.
- Alias/duplication sensitivity: both `s390-pcihost` and `pci-host-bridge` map to `PCIHost`-style state; accidental divergence may be subtle.
- Large opaque blobs (`iplb` size 4096) reduce readability; errors inside nested layout are harder to spot manually.

**Study Notes**
- Treat this file as ABI contract data, not runtime logic.
- Compare with adjacent machine-version JSONs to identify intentional migration evolution.
- Focus review effort on entries with version transitions/subsections (`fw_cfg_*`, `s390-ipl`, event facility masks), since they are most regression-prone.

