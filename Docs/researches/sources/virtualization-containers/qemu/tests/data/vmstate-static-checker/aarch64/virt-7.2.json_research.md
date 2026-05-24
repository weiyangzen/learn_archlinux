# Research: sources/virtualization-containers/qemu/tests/data/vmstate-static-checker/aarch64/virt-7.2.json

Source group: `group-036815-e20743c7be38`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/virtualization-containers/qemu/tests/data/vmstate-static-checker/aarch64/virt-7.2.json](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/data/vmstate-static-checker/aarch64/virt-7.2.json)

**Purpose**
- Static vmstate schema snapshot for QEMU machine `virt-7.2` (AArch64 test data).
- Encodes expected migration state layout (device sections, version gates, field sizes/subsections) for checker-based compatibility validation.

**Important symbols / configuration**
- Root machine marker: `vmschkmachine.Name = virt-7.2`.
- Per-device vmstate blocks: `Name`, `version_id`, `minimum_version_id`, nested `Description`.
- Structural primitives:
  - `Fields[]`: `field`, `version_id`, `field_exists`, `size`.
  - `Subsections[]`: optional feature/state extensions with their own versioning.
- Notable versioned compatibility patterns:
  - Same field listed with different `version_id` + `field_exists` (example: `fw_cfg.cur_offset`) to represent migration evolution.
  - Subsection flags for optional capabilities (examples: `arm_gicv3_cpu/virt`, `arm_gicv3_cpu/gicv4`, `acpi-ged/memhp`).
- Large coverage of migratable devices: GIC/GICv3/ITS, SMMUv3, PCI host/root, fw_cfg variants, PL011/PL061/PL031, ARMv7M NVIC/SysTick, virtio-console, ACPI GED, vmcoreinfo, pflash.

**Dependencies**
- Depends on QEMU vmstate naming/version conventions and migration serialization contracts.
- Checker logic must understand nested descriptions and subsection version gating.
- Device aliases appear multiple times (`pl011`/`pl011_luminary`, `pl061`/`pl061_luminary`, `fw_cfg`/`fw_cfg_io`/`fw_cfg_mem`, PCI host naming variants), so consumers must treat keys as distinct entries, not deduplicate by rough name.

**Integration role**
- Acts as a golden reference input for `vmstate-static-checker` tests under AArch64 `virt-7.2`.
- Helps detect unintended migration ABI drift when device state structs or vmstate descriptors change.

**Risks / fragility**
- High churn risk from legitimate QEMU vmstate updates: any field size/order/version/subsection change can fail tests.
- Duplicate/alias device families can mask partial updates if only one alias is regenerated.
- `field_exists` semantics are subtle; misinterpretation in tooling can produce false positives/negatives.
- Very large nested schema increases maintenance burden and review difficulty.

**Study notes**
- Read this as a migration ABI contract, not runtime behavior.
- For analysis, focus first on:
  1. `version_id` / `minimum_version_id` boundaries.
  2. Repeated field entries with different version predicates.
  3. Optional subsection presence for virtualization/security/hotplug features.
- Cross-compare with nearby machine-version snapshots (if present) to isolate intentional ABI deltas.

