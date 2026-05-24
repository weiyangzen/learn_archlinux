# Research: sources/virtualization-containers/qemu/hw/loongarch/virt-acpi-build.c

Source group: `group-036269-b10fd563e7f7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/hw/loongarch/Kconfig`
- **Purpose:** Defines `LOONGARCH_VIRT` machine feature set and build-time capability wiring for LoongArch virtual platform.
- **Important config symbols:**
  - `depends on LOONGARCH64 && FDT` gates platform to 64-bit LoongArch with DT support.
  - `select` pulls in hard requirements (PCI host bridge, serial MMIO, interrupt controllers, ACPI pieces, fw_cfg DMA, pflash, DIMM).
  - `imply` for optional-but-expected devices (`PCI_DEVICES`, `NVDIMM`, `TPM_TIS_SYSBUS`).
- **Dependencies/integration role:** This is the top-level feature switch that enables most files below (`virt.c`, `fw_cfg.c`, `virt-fdt-build.c`, ACPI build paths).
- **Risks:** Heavy `select` usage can force broad subsystem enablement; config churn here can silently alter machine surface area.
- **Study notes:** Track `select` vs `imply` semantics carefully when debugging missing runtime devices versus optional ones.

### `sources/virtualization-containers/qemu/hw/loongarch/boot.c`
- **Purpose:** Implements LoongArch kernel boot flow for two modes: firmware-assisted (`fw_cfg`) and direct kernel boot (boot ROM + aux CPU startup code).
- **Important symbols/configuration:**
  - `aux_boot_code[]`: hardcoded secondary-core bring-up and BSP handoff code placed in flash.
  - `struct loongarch_linux_hdr`, `LINUX_PE_MAGIC`, `MZ_MAGIC`: Linux EFI/zboot image header parsing.
  - `load_kernel_info()`: ELF-first load path, then LoongArch Linux image fallback.
  - `init_systab()/init_efi_*`: builds EFI-like handoff data (memmap/initrd/FDT pointers).
  - `loongarch_load_kernel()`: branch between BIOS-loaded and direct boot.
- **Dependencies:** `hw/core/loader.h`, ELF loader, fw_cfg interfaces, `virt.h` memory map constants, reset/qtest helpers.
- **Integration role:** Consumes machine boot args from `MachineState`; writes boot blobs to guest memory/flash used by `virt.c` machine init.
- **Risks:**
  - Several low-level pointer/size operations are brittle; e.g., memmap builder logic is easy to mis-size.
  - `init_systab()` has suspicious field assignment (`hdr.revision` assigned twice, second appears size-like), worth verification against EFI struct contract.
  - Boot failure paths call `exit(1)` directly, so misformatted kernel/initrd is fatal.
- **Study notes:** Cross-check against LoongArch Linux boot protocol doc and confirm offsets/alignment (64 KiB rounding, FDT at `FDT_BASE`, initrd placement policy).

### `sources/virtualization-containers/qemu/hw/loongarch/fw_cfg.c`
- **Purpose:** Initializes LoongArch fw_cfg MMIO/DMA interface and publishes core boot metadata.
- **Important symbols:**
  - `virt_fw_cfg_init()`: creates fw_cfg device at `VIRT_FWCFG_BASE` offsets and exports `MAX_CPUS`, `RAM_SIZE`, `NB_CPUS`.
  - `fw_cfg_boot_set()`: boot-device setter callback (`FW_CFG_BOOT_DEVICE`).
- **Dependencies:** `hw/nvram/fw_cfg.h`, LoongArch `virt.h` address constants, global `address_space_memory`.
- **Integration role:** Called from `virt_init()` before ACPI/FDT population and kernel handoff.
- **Risks:** Boot device setter uses only first char of `boot_device`; behavior depends on upstream fw_cfg consumer expectations.
- **Study notes:** Correlate published fw_cfg keys with firmware/guest loader code paths to debug boot-order issues.

### `sources/virtualization-containers/qemu/hw/loongarch/fw_cfg.h`
- **Purpose:** Public declaration for LoongArch fw_cfg init helper.
- **Important symbols:** `FWCfgState *virt_fw_cfg_init(ram_addr_t ram_size, MachineState *ms);`
- **Dependencies/integration role:** Included by `virt.c`; thin interface boundary for platform bring-up.
- **Risks:** Minimal; API stability matters because machine init ordering depends on this call.
- **Study notes:** Keep this header lean; most behavior lives in `fw_cfg.c`.

### `sources/virtualization-containers/qemu/hw/loongarch/meson.build`
- **Purpose:** Build wiring for LoongArch hardware sources.
- **Important configuration:**
  - Always adds `boot.c`.
  - Adds `fw_cfg.c`, `virt-fdt-build.c`, `virt.c` only when `CONFIG_LOONGARCH_VIRT`.
  - Adds `virt-acpi-build.c` when `CONFIG_ACPI`.
- **Dependencies/integration role:** Controls which platform features compile into binary; ties directly to Kconfig symbol resolution.
- **Risks:** Mis-gating can produce link/runtime mismatches (e.g., calling ACPI setup when ACPI source excluded).
- **Study notes:** Verify `CONFIG_*` consistency when porting to reduced builds or minimal targets.

### `sources/virtualization-containers/qemu/hw/loongarch/virt-acpi-build.c`
- **Purpose:** Generates ACPI tables (FADT/FACS/DSDT/MADT/SRAT/PPTT/MCFG/etc.) and exposes them via fw_cfg/ROM blobs for LoongArch virt guests.
- **Important symbols/configuration:**
  - `virt_acpi_setup()`: top-level entry, builds and publishes tables, registers reset/vmstate hooks.
  - `acpi_build()` orchestration of table order and optional NUMA/HMAT/SPCR/TPM content.
  - AML builders: UART, PCIe, GED hotplug, flash, TPM device nodes in DSDT.
  - `virt_is_acpi_enabled()` checks `lvms->acpi`.
- **Dependencies:** ACPI core builders, BIOS linker loader, GED hotplug, GPEX PCI host, TPM, platform bus, NUMA/memory hotplug subsystems.
- **Integration role:** Invoked from `virt_done()` after machine realization; complements FDT path.
- **Risks:**
  - Table-size warning indicates migration compatibility risk when ACPI blobs grow large.
  - AML property typo risk: `"clock-frenquency"` string appears misspelled in UART `_DSD`.
  - Feature combinations (NUMA + HMAT + hotplug + TPM) expand complexity and validation matrix.
- **Study notes:** Compare generated tables against guest ACPI parser behavior; inspect `acpi_build_update` reset/migration patching path for stateful bugs.

### `sources/virtualization-containers/qemu/hw/loongarch/virt-fdt-build.c`
- **Purpose:** Constructs Flattened Device Tree for LoongArch virt platform and maps it into guest memory.
- **Important symbols/configuration:**
  - `virt_fdt_setup()`: top-level sequence for CPUs, memory, fw_cfg, flash, interrupt controllers, PCIe, UART, RTC, GED reset/poweroff, platform bus.
  - Interrupt topology nodes: `/cpuic`, `/eiointc`, `/platic`, `/msi`.
  - PCIe host node with `ranges`, `msi-map`, and generated `interrupt-map`.
  - Seed randomization: initial `rng-seed` and reset-time `qemu_fdt_randomize_seeds`.
- **Dependencies:** `libfdt`, QEMU FDT helpers, LoongArch constants/types, GPEX, platform bus exporter, loader/reset APIs.
- **Integration role:** Alternative/complement to ACPI discovery; invoked from `virt_done()`.
- **Risks:**
  - Address/IRQ math must stay aligned with `virt.c` device mappings; drift breaks guest enumeration.
  - `highmem_mmio` mode changes `ranges` composition and can break guests if inconsistent with actual MMIO map.
- **Study notes:** Diff generated DT against Linux expected bindings (`loongson,*`, `pci-host-ecam-generic`, `qemu,fw-cfg-mmio`) when debugging boot/device probe failures.

### `sources/virtualization-containers/qemu/hw/loongarch/virt.c`
- **Purpose:** Main LoongArch virt machine implementation: CPU/memory layout, IRQ topology, PCIe, firmware/flash, fw_cfg, ACPI/FDT hooks, hotplug, and machine class registration.
- **Important symbols/configuration:**
  - `virt_init()`: end-to-end machine bring-up pipeline.
  - IRQ stack: `virt_irq_init()` + optional DINTC/DMSI + EXTIOI virtualization extension (`v-eiointc`).
  - Memory map/fw_cfg memmap: `fw_cfg_add_memory()`, `memmap_add_entry()`.
  - Firmware path: `virt_firmware_init()` handling `-bios` vs `-drive if=pflash`.
  - Hotplug handlers for CPU and PC-DIMM, ACPI GED signaling integration.
  - User-visible machine properties: `acpi`, `v-eiointc`, `dmsi`, `highmem-mmio`, `highmem-mmio-size`, `x-oem-id`, `x-oem-table-id`.
- **Dependencies:** Broad: CPU model, memory hotplug, PCI/GPEX, interrupt controllers, fw_cfg, ACPI/FDT builders, flash, TPM, SMBIOS, KVM hooks.
- **Integration role:** Central orchestrator; all other files feed into this machine lifecycle.
- **Risks:**
  - High complexity and many feature toggles increase cross-feature regression risk.
  - Hard exits on invalid config (CPU topology, DMSI/msgint mismatch, MMIO sizing) produce abrupt startup failure.
  - Topology/arch-id constraints capped at 256 due to IRQ routing model; misconfigured SMP can fail early.
- **Study notes:** For troubleshooting, trace in order: `virt_init()` -> `virt_firmware_init()` -> `virt_fw_cfg_init()` -> `virt_irq_init()` -> notifier `virt_done()` -> `loongarch_load_kernel()`. This ordering explains most boot/runtime interactions.

