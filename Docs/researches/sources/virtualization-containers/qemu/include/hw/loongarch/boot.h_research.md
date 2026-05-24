# Research: sources/virtualization-containers/qemu/include/hw/loongarch/boot.h

Source group: `group-036395-e75ad44397b9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/include/hw/loongarch/boot.h`

- **Purpose**
  - Defines LoongArch boot-time data structures and EFI-related constants used by QEMU when loading a kernel/initrd and passing firmware tables/memory map metadata.

- **Important symbols/configuration**
  - EFI version/signature constants: `EFI_SYSTEM_TABLE_SIGNATURE`, `EFI_2_100_SYSTEM_TABLE_REVISION`, `EFI_SPECIFICATION_VERSION`.
  - GUID machinery: `efi_guid_t`, `EFI_GUID(...)`, and specific GUIDs:
    - `LINUX_EFI_BOOT_MEMMAP_GUID`
    - `LINUX_EFI_INITRD_MEDIA_GUID`
    - `DEVICE_TREE_GUID`
  - EFI table/data structs:
    - `efi_table_hdr_t`, `efi_configuration_table`, `efi_system_table`
    - `efi_memory_desc_t`, `efi_boot_memmap` (contains fixed `map[32]`)
    - `efi_initrd`
  - LoongArch boot payload:
    - `loongarch_boot_info` (kernel/initrd filenames, cmdline, arg regs `a0/a1/a2`, initrd placement)
    - `memmap_entry`
  - Entry point declaration: `loongarch_load_kernel(...)`.

- **Dependencies**
  - Uses QEMU types/macros (`QEMU_ALIGNED`, `MachineState`) and fixed-width integer types.
  - Included by board code (`virt.h`) to embed boot metadata in machine state.

- **Integration role**
  - Serves as the contract between machine setup and the kernel loader path.
  - EFI and memmap structs define the in-memory layout expected by guest firmware/kernel during early boot.

- **Risks**
  - `efi_boot_memmap.map[32]` is a hard cap; oversized maps need handling elsewhere or risk truncation.
  - ABI/layout sensitivity: field widths/alignment must match guest expectations exactly.
  - `kernel_cmdline` handling depends on external bounds checks (no limit enforced here).

- **Study notes**
  - Inspect implementations of `loongarch_load_kernel` and call sites that populate `loongarch_boot_info`.
  - Verify where EFI tables are serialized and CRC (`efi_table_hdr_t.crc32`) is computed.

---

## FILE: `sources/virtualization-containers/qemu/include/hw/loongarch/virt.h`

- **Purpose**
  - Declares the LoongArch `virt` machine model interface: MMIO map, IRQ layout, machine state container, and setup hooks for ACPI/FDT.

- **Important symbols/configuration**
  - IOCSR register offsets/feature bits: `VERSION_REG`, `FEATURE_REG`, `IOCSRF_*`, `MISC_FUNC_REG`, `IOCSRM_*`.
  - Address map constants for core devices/regions:
    - BIOS/flash (`VIRT_BIOS_BASE`, `VIRT_FLASH0_BASE`, `VIRT_FLASH1_BASE`)
    - UART/RTC/fwcfg/PCI CFG/PCI MEM/DINTC/platform bus
    - low/high memory split (`VIRT_LOWMEM_SIZE`, `VIRT_HIGHMEM_BASE`)
  - IRQ model constants:
    - `VIRT_GSI_BASE` fixed at 64 (kernel compatibility note in comment)
    - device IRQ assignments (`VIRT_UART_IRQ`, `VIRT_RTC_IRQ`, `VIRT_SCI_IRQ`, etc.)
  - Limits: `LOONGARCH_MAX_CPUS` (256), `COMMAND_LINE_SIZE` (512).
  - Core state struct: `LoongArchVirtMachineState` (RAM regions, fw_cfg, ACPI knobs, flash devices, boot info, memmap, interrupt devices, GPEX config).
  - Helper inlines:
    - `virt_has_dmsi(...)` checks `misc_feature` bit.
    - `virt_is_veiointc_enabled(...)` checks `OnOffAuto`.

- **Dependencies**
  - Includes board core, queue, flash, PCI host (`gpex`), and `boot.h`.
  - Uses ACPI-related constants/macros (`ACPI_GED_*`, `MEMORY_HOTPLUG_IO_LEN`) from broader QEMU headers.

- **Integration role**
  - Central header for wiring LoongArch `virt` board subsystems.
  - Exposes machine-type declaration and setup entry points: `virt_acpi_setup(...)`, `virt_fdt_setup(...)`.

- **Risks**
  - Hard-coded physical map/IRQ values are compatibility-critical; accidental drift can break guest boot/device discovery.
  - `COMMAND_LINE_SIZE` can truncate long kernel args if not handled carefully upstream.
  - Feature toggles (`veiointc`, `dmsi`, `misc_feature`) can create mismatched guest-visible capabilities if not synchronized across ACPI/FDT/IOCSR reporting.

- **Study notes**
  - Trace `LoongArchVirtMachineState` initialization and finalization in the `virt` machine implementation.
  - Cross-check ACPI/FDT builders for consistency with address/IRQ constants in this header.
  - Review how `memmap_table`/`memmap_entries` are populated and consumed by boot path from `boot.h`.

