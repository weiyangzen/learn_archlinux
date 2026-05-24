# Research: sources/virtualization-containers/qemu/hw/arm/xlnx-versal-virt.c

Source group: `group-036219-da3df340585e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/hw/arm/virt.c`

**Purpose**
- Implements QEMU’s generic ARM `virt` machine: memory map, CPU/GIC topology, DT/ACPI exposure, major peripherals, firmware boot flow, and hotplug behavior.
- Encodes both current machine behavior and long compatibility chain (`virt-11.1` down to older versions shown here).

**Important symbols/configuration**
- Memory maps:
  - `base_memmap[]` for low MMIO/RAM layout.
  - `extended_memmap[]` for highmem regions (extra redist, high ECAM/MMIO, CXL host).
  - `DEFAULT_HIGH_PCIE_MMIO_SIZE` / `highmem-mmio-size` property (power-of-2, min default).
- Interrupt and IRQ routing:
  - `a15irqmap[]`, `NUM_IRQS`, `PLATFORM_BUS_NUM_IRQS`.
  - GIC-dependent SPI encoding via `gic_fdt_irq_type_spi()`.
- GIC/MSI selection:
  - `finalize_gic_version()` and `finalize_gic_version_do()` resolve `gic-version` against accel capabilities.
  - `finalize_msi_controller()` resolves `msi`/`its` into ITS, GICv2m, or none with strict validity checks.
- Main construction path:
  - `machvirt_init()` orchestrates CPU creation, memory, GIC, DT nodes, PCIe, ACPI/GPIO power events, fw_cfg, platform bus, kernel boot info.
- Versioned machine registration:
  - `DEFINE_VIRT_MACHINE*` macros plus per-version option functions and compat props.

**Dependencies**
- Heavy use of QEMU core subsystems: QOM (`qdev_new`, properties), `sysbus`, memory regions, notifier infrastructure, fw_cfg, ACPI, NUMA, hotplug.
- ARM-specific internals: CPU feature probes, timer/PMU wiring, MP affinity, GICv2/v3/v4/v5 implementations.
- Accelerator-specific checks: KVM/HVF/WHPX/TCG capability probing influences legal configs and defaults.

**Integration role**
- Central ARM virtualization board implementation used by many guest setups; bridges CLI machine properties to concrete hardware model and guest-visible DT/ACPI tables.
- Coordinates other components (PCIe host, SMMUv3, virtio-mmio, flash, CXL, memory hotplug/NVDIMM) into one coherent platform contract.

**Risks**
- High configuration combinatorics: many `exit(1)` paths for unsupported combinations (`virt`, `secure`, `gic-version`, accel, MTE, ITS/IOMMU).
- Ordering-sensitive compatibility behavior:
  - UART creation order and virtio transport/node order are intentionally non-obvious for backward compatibility.
- Global mutable map detail:
  - `extended_memmap[VIRT_HIGH_PCIE_MMIO].size` is modified by property setter, so correctness depends on initialization ordering.
- Cache/topology DT logic is complex and can fail fatally on partial/invalid cache topology description.

**Study notes**
- Start reading from `machvirt_init()` for lifecycle, then drill into:
  - `virt_set_memmap()` / `virt_set_high_memmap()`
  - `create_gic*()`, `gic_connect_ppis()`
  - `create_pcie()`, `create_smmu()`, `create_virtio_iommu_dt_bindings()`
  - property getters/setters + per-version `virt_machine_*_options()`.

---

## FILE: `sources/virtualization-containers/qemu/hw/arm/xen-pvh.c`

**Purpose**
- Defines the ARM Xen PVH machine type `xenpvh`, layering ARM-specific defaults onto shared Xen PVH machinery.

**Important symbols/configuration**
- `TYPE_XEN_ARM` (`"xenpvh"`).
- `xen_arm_instance_init()` sets guest RAM regions and virtio-mmio region/IRQ defaults from Xen guest constants.
- `xen_pvh_set_pci_intx_irq()` delivers INTx level changes via `xendevicemodel_set_irq_level`.
- `xen_arm_machine_class_init()`:
  - sets `mc->max_cpus = GUEST_MAX_VCPUS`
  - disables buffered IOREQ (`handle_bufioreq = ...OFF`)
  - enables known-good feature flags (`has_pci`, `has_tpm`, `has_virtio_mmio`).

**Dependencies**
- Depends on Xen PVH common headers/helpers (`xen-pvh-common.h`) and Xen device model APIs.

**Integration role**
- Thin ARM binding of Xen PVH: supplies ARM defaults and feature toggles while reusing generic Xen PVH infrastructure.

**Risks**
- PCI INTx forwarding failure only logs via `error_report`, no recovery path.
- Hard-coded layout constants are tied to Xen-side expectations; drift between Xen and QEMU constants is a compatibility risk.

**Study notes**
- Pair with `hw/xen/xen-pvh-common.*` to understand full boot/device model flow; this file is mostly specialization hooks.

---

## FILE: `sources/virtualization-containers/qemu/hw/arm/xen-stubs.c`

**Purpose**
- Provides ARM stubs for Xen functions that are unimplemented/unused in this path.

**Important symbols/configuration**
- `arch_handle_ioreq()` hard-fails with `hw_error` on unexpected IOREQ.
- `arch_xen_set_memory()`, `xen_hvm_modified_memory()`, `qmp_xen_set_global_dirty_log()` are empty no-ops.

**Dependencies**
- Xen and migration QAPI headers for symbol linkage.

**Integration role**
- Link-time compatibility shim so ARM build has required Xen symbols even when behavior is not implemented.

**Risks**
- Any runtime path unexpectedly invoking these stubs can cause hard failure (`hw_error`) or silent no-op behavior.

**Study notes**
- Treat as guardrails, not functionality. Validate callers to ensure these are unreachable in supported ARM Xen modes.

---

## FILE: `sources/virtualization-containers/qemu/hw/arm/xilinx_zynq.c`

**Purpose**
- Emulates Xilinx Zynq-7000 Cortex-A9 baseboard (`xilinx-zynq-a9`) with fixed SoC peripheral map.

**Important symbols/configuration**
- Machine type/state:
  - `TYPE_ZYNQ_MACHINE`, `ZynqMachineState`, `ZYNQ_MAX_CPUS=2`.
- Boot handling:
  - `boot-mode` property parser (`qspi/sd/nor/jtag`).
  - `zynq_write_board_setup()` emits ARM code blob to SLCR registers at boot.
- Peripheral bring-up in `zynq_init()`:
  - A9 MPCore/GIC, L2X0, QSPI/SPI flashes, USB ChipIdea, Cadence UART/GEM, SDHCI+SD cards, XADC, PL330 DMA, devcfg.
  - Large set of `create_unimplemented_device()` placeholders for missing blocks.
- Storage:
  - Parallel NOR pflash at `0xe2000000`, plus SPI/QSPI flash attachment from `-drive if=mtd`.

**Dependencies**
- Many device models: Cadence UART/GEM, SDHCI, PL330, ChipIdea USB, Xilinx SLCR/XADC, ARM MPCore.
- Uses legacy `drive_get()` interfaces for block device wiring.

**Integration role**
- Legacy/board-accurate SoC machine model, distinct from generic `virt`, aimed at software expecting Zynq-specific addresses/IRQs.

**Risks**
- Strict limits/hardcoding:
  - RAM hard-limit 2 GiB.
  - Fixed MMIO/IRQ topology and specific MIDR value.
- Coverage gaps:
  - Numerous unimplemented blocks may break software probing those peripherals.
- Boot behavior depends on synthetic board-setup blob and selected boot-mode; mismatch can break firmware expectations.

**Study notes**
- Read `zynq_init()` top-down as the canonical hardware map.
- Cross-check placeholder list against TRM/dtsi when debugging missing device behavior.

---

## FILE: `sources/virtualization-containers/qemu/hw/arm/xlnx-versal-virt.c`

**Purpose**
- Implements AMD/Xilinx Versal virtual boards:
  - `amd-versal-virt` (alias `xlnx-versal-virt`)
  - `amd-versal2-virt`
- Wraps a Versal SoC model with machine-level DT, boot, and peripheral attachment policy.

**Important symbols/configuration**
- Core types:
  - `VersalVirt`, `VersalVirtClass`, version selector `VersalVersion`.
- DT flow:
  - `fdt_create()` sets model/compatible.
  - `versal_virt_modify_dtb()` removes existing memory nodes and re-adds memory nodes matching runtime RAM.
- Boot flow in `versal_virt_init()`:
  - PSCI enabled via SMC only when `-kernel` is used; otherwise assumes firmware/bootloader path.
  - Sets `loader_start` to `0x1000` without kernel.
- Virtio-mmio:
  - `create_virtio_regions()` creates 8 transports at reserved SoC MMIO/IRQs and adds DT nodes.
- Storage/peripherals:
  - Optional BBRAM/eFuse backend attachment from pflash indices.
  - SD card plugging via SoC helper.
  - OSPI flash model override via `ospi-flash` property; validated as `TYPE_M25P80` subtype.

**Dependencies**
- Strong reliance on `hw/arm/xlnx-versal.*` helpers for SoC internals (reserved MMIO/IRQs, memory nodes, boot CPU, flash/card attach).

**Integration role**
- Machine-level policy layer over Versal SoC QOM object: connects RAM/canbus, exposes configurable flash model, bridges generated DT and arm boot API.

**Risks**
- User-specified `ospi-flash` model can hard-fail init if class is invalid/abstract/wrong subtype.
- Fixed virtio-mmio count (`NUM_VIRTIO_TRANSPORT=8`) may constrain workloads needing more transports.
- DT memory-node rewrite is invasive; custom DT assumptions may conflict if not aligned with this modification step.

**Study notes**
- Follow sequence: `versal_virt_init()` -> `fdt_create()` -> `sysbus_realize(&soc)` -> boot info setup.
- For SoC-level behavior, inspect `hw/arm/xlnx-versal.*`; this file mainly composes and configures that model.

