# Research: sources/virtualization-containers/qemu/hw/mips/loongson3_bootp.c

Source group: `group-036273-2cc641238c68`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/hw/mips/Kconfig`
- **Purpose:** Declares MIPS machine/feature build switches and wiring (`MALTA`, `JAZZ`, `FULOONG`, `LOONGSON3V`, `MIPS_BOSTON`, `MIPS_CPS`, `FW_CFG_MIPS`).
- **Important symbols/config:** Uses `depends on`, `select`, and `imply` to pull board-required devices (for example `PIIX`, `GT64120`, `PCI_BONITO`, `LOONGSON_IPI`, `DEVICE_TREE`, `FITLOADER`).
- **Dependencies:** Strong ties to target endianness (`!TARGET_BIG_ENDIAN`), ISA width (`MIPS` vs `MIPS64`), optional subsystems (`SPICE`, `FDT`, `TCG`).
- **Integration role:** Controls which board source files can compile and which shared devices are linked into each machine model.
- **Risks:** `select` can force-enable components and hide dependency mistakes; `imply` is weaker and may yield partially featured builds if not satisfied by user config.
- **Study notes:** `LOONGSON3V` and `MIPS_BOSTON` are feature-rich modern virtual boards; `JAZZ`/`FULOONG` look legacy and mostly TCG-oriented.

### `sources/virtualization-containers/qemu/hw/mips/bootloader.c`
- **Purpose:** Instruction emitter for tiny in-memory MIPS boot stubs used by board models.
- **Important symbols/config:** `bl_reg` register enum; ISA-sensitive emitters (`bl_gen_li`, `bl_gen_dli`, `bl_gen_jalr`, `bl_gen_sw`/`sd`); top-level helpers `bl_gen_jump_kernel`, `bl_gen_write_u32/u64/ulong`.
- **Dependencies:** `cpu_supports_isa` via `first_cpu`; bitfield helpers (`deposit32`, `extract*`); endian-aware store helpers (`stl_p`, `stw_p`).
- **Integration role:** Shared primitive used by multiple boards (`malta`, `fuloong`, `boston`) to set registers/MMIO then transfer control to kernel.
- **Risks:** Uses `first_cpu` capability probing during generation; unsupported ISA paths hard-assert (`g_assert_not_reached`), so wrong CPU type can crash setup.
- **Study notes:** NanoMIPS encodings are explicitly handled (`st_nm32_p`), preserving compatibility with Release 6 style constraints.

### `sources/virtualization-containers/qemu/hw/mips/boston.c`
- **Purpose:** Full machine model for MIPS Boston dev board.
- **Important symbols/config:** `BostonState`, `boston_memmap[]`, platform register map (`PLAT_*`), FIT/FDT paths (`boston_fit_loader`, `create_fdt`, `boston_fdt_filter`), firmware stub generator (`gen_firmware`).
- **Dependencies:** MIPS CPS (`TYPE_MIPS_CPS`), Xilinx PCIe host, AHCI, serial MMIO, libfdt/qemu_fdt, loader/FIT support, reset and runstate APIs.
- **Integration role:** Realizes CPUs+interrupt fabric, memory map, PCIe hierarchy, UART/LCD/platform regs, boot flow (`-bios`, ELF kernel + generated DTB, or FIT image).
- **Risks:** RAM constrained to exactly 1 or 2 GiB; unsupported accesses mostly logged as unimplemented; boot depends on correct DT/FIT structure and CPS-capable CPU type.
- **Study notes:** UHI boot contract is explicit (`a0=-2`, `a1=fdt`); FDT gets runtime `rng-seed` and command line injection.

### `sources/virtualization-containers/qemu/hw/mips/cps.c`
- **Purpose:** Emulates MIPS Coherent Processing System container (VPs + GIC/CPC/GCR/optional ITU).
- **Important symbols/config:** `MIPSCPSState`, `get_cps_irq`, `mips_cps_realize`, properties (`num-vp`, `num-irq`, `cpu-type`, `cpu-big-endian`).
- **Dependencies:** QOM child devices `TYPE_MIPS_ITU`, `TYPE_MIPS_CPC`, `TYPE_MIPS_GIC`, `TYPE_MIPS_GCR`; TCG check for ITU availability.
- **Integration role:** Shared SMP fabric used by boards (notably Malta/Boston) when CPU supports CPS SMP.
- **Risks:** Requires connected input clock or realize fails; GCR base derived from first CPU CP0 state, so mismatched CPU setup can misplace register region.
- **Study notes:** All VPs start powered off; CPC is expected to handle bring-up behavior.

### `sources/virtualization-containers/qemu/hw/mips/fuloong2e.c`
- **Purpose:** Machine model for Lemote Fuloong 2E mini PC.
- **Important symbols/config:** Fixed RAM/BIOS constants (`256 MiB`, `BIOS_SIZE 512 KiB`), PROM env builder (`prom_set`), kernel loader path (`load_kernel`), PMON fallback BIOS.
- **Dependencies:** Bonito northbridge, VT82C686 southbridge, IDE/RTC/AC97/SMBus EEPROM, optional ATI VGA and RTL8139 NIC.
- **Integration role:** Provides legacy Loongson-2E PC-like platform booting either kernel+generated bootloader or PMON BIOS image.
- **Risks:** Hard RAM size requirement (exact 256 MiB); firmware handling is raw image load (no flash semantics); several board specifics are TODO/minimal.
- **Study notes:** Boot args protocol is PMON-style env table at fixed physical address, not FDT/fw_cfg based.

### `sources/virtualization-containers/qemu/hw/mips/fw_cfg.c`
- **Purpose:** MIPS-specific fw_cfg key-name helper.
- **Important symbols/config:** `fw_cfg_arch_key_name()` maps `FW_CFG_MACHINE_VERSION` and `FW_CFG_CPU_FREQ` to textual names.
- **Dependencies:** Shared fw_cfg headers (`hw/nvram/fw_cfg.h`) and MIPS key definitions.
- **Integration role:** Improves discoverability/debug naming for architecture-local fw_cfg entries.
- **Risks:** Only handles a tiny key set; unknown keys intentionally return `NULL`.
- **Study notes:** Pairs with Loongson virtual platform fw_cfg population.

### `sources/virtualization-containers/qemu/hw/mips/fw_cfg.h`
- **Purpose:** Declares MIPS-local fw_cfg key IDs.
- **Important symbols/config:** `FW_CFG_MACHINE_VERSION`, `FW_CFG_CPU_FREQ` offsets from `FW_CFG_ARCH_LOCAL`.
- **Dependencies:** Generic fw_cfg namespace from QEMU core.
- **Integration role:** Shared contract between producer (machine code) and consumer (firmware/BIOS).
- **Risks:** Key numbering must remain stable across firmware expectations.
- **Study notes:** Minimal but central for Loongson fw_cfg boot metadata.

### `sources/virtualization-containers/qemu/hw/mips/jazz.c`
- **Purpose:** Emulates MIPS Jazz family (`magnum`, `pica61`) machines.
- **Important symbols/config:** `mips_jazz_init`, dual model switch, RC4030 chipset integration, ISA bridge/peripherals, model-specific framebuffer path (`g364` vs `vga-mmio`).
- **Dependencies:** RC4030 DMA/IOMMU, i8259/i8257/i8254, ESP SCSI, floppy, RTC, i8042, serial/parallel, NVRAM (`ds1225y`), NIC (`dp8393x`).
- **Integration role:** Legacy workstation-style platform with rich MMIO map and chipset-specific interrupt/DMA routing.
- **Risks:** Comments note hardware behavior ambiguity for invalid instruction fetches; many fixed addresses and legacy assumptions increase regression risk.
- **Study notes:** Uses custom MAC PROM checksum logic for dp8393x and explicitly suppresses data abort behavior via CPU class hook.

### `sources/virtualization-containers/qemu/hw/mips/loongson3_bootp.c`
- **Purpose:** Builds LEFI/boot-parameter blobs for Loongson3 virtual boot flow.
- **Important symbols/config:** Initializers for CPU info, memory map, system/IRQ/interface/board/special blocks; `init_loongson_params`; `init_reset_system`.
- **Dependencies:** Struct layout/constants from `loongson3_bootp.h`; global `virt_memmap` for UART/PCI ranges; little-endian serialization helpers.
- **Integration role:** Supplies firmware-like metadata block consumed by Loongson guest kernel/boot code when booting without external BIOS path.
- **Risks:** Some fields are placeholder/static (for example UART clock comment “Random value”, fixed mem frequency), which may diverge from strict guest expectations.
- **Study notes:** Offsets are 64-byte aligned and stored relative to `loongson_params`, matching packed firmware table style.

### `sources/virtualization-containers/qemu/hw/mips/loongson3_bootp.h`
- **Purpose:** Defines LEFI-compatible data structures and platform memory-layout enums for Loongson3 boot params.
- **Important symbols/config:** Packed structs (`efi_memory_map_loongson`, `efi_cpuinfo_loongson`, `system_loongson`, `irq_source_routing_table`, `boot_params`), enum maps (`VIRT_*`, loader layout), `LOONGSON3_CORE_PER_NODE`.
- **Dependencies:** External `virt_memmap[]` declaration consumed across translation units.
- **Integration role:** ABI contract between QEMU-generated blobs and guest firmware/kernel parser.
- **Risks:** Packed ABI structures are brittle; field/order changes can silently break boot compatibility.
- **Study notes:** Includes much larger capacity arrays than currently populated; most runtime code fills only a subset.

### `sources/virtualization-containers/qemu/hw/mips/loongson3_virt.c`
- **Purpose:** Main machine model for generic Loongson-3 virtualization platform (`loongson3-virt`).
- **Important symbols/config:** `virt_memmap[]`, boot ROM/param layouts, PM control register behavior, loader path (`load_kernel`, cmdline setup), fw_cfg path, device bring-up helper (`loongson3_virt_devices_init`).
- **Dependencies:** Loongson interrupt controllers (`loongson_ipi`, `loongson_liointc`), GPEX PCIe host, fw_cfg, serial/RTC, USB/NIC/pci-vga, bootp helpers.
- **Integration role:** Supports two boot modes: direct kernel with generated ROM/params, or BIOS firmware with fw_cfg; wires SMP CPUs, IPI topology, IOCSR aliases, PCIe windows.
- **Risks:** Requires Loongson3 ISA CPU and >=512 MiB RAM; node-0-only LIOINTC wiring may limit nonuniform SMP behaviors; emulates “invalid MMIO doesn’t trap” via broad unimplemented regions.
- **Study notes:** Sets `msi_nonbroken = true` and exposes machine metadata through fw_cfg keys defined in `fw_cfg.h`.

### `sources/virtualization-containers/qemu/hw/mips/malta.c`
- **Purpose:** Default MIPS Malta Core LV machine model with rich legacy compatibility.
- **Important symbols/config:** `MaltaFPGAState` MMIO emulation (LED/ASCII display, soft reset, I2C bit-banged EEPROM), PROM arg/env setup, GT64120+PIIX board wiring, optional CPS SMP path.
- **Dependencies:** Bootloader generator, CPS framework, pflash CFI, PIIX4 southbridge, GT64120 northbridge, SMBus EEPROM, SuperIO, PCI NIC/VGA.
- **Integration role:** Canonical MIPS board for firmware or direct kernel boot; includes endian-handling hacks for BIOS words and dual BIOS mapping.
- **Risks:** Complex legacy behavior (I2C emulation, boot ROM patching, mixed aliases) is regression-prone; many hardcoded addresses/assumptions.
- **Study notes:** Kernel boot path injects `rngseed` into PROM and re-randomizes on reset without snapshot load.

### `sources/virtualization-containers/qemu/hw/mips/meson.build`
- **Purpose:** Build graph for MIPS hardware sources.
- **Important symbols/config:** Always includes `bootloader.c`/`mips_int.c`; conditional adds via `CONFIG_*`; TCG-gated inclusion of `jazz.c`, `fuloong2e.c`, `boston.c`.
- **Dependencies:** Kconfig symbols and accelerator config (`CONFIG_TCG`).
- **Integration role:** Ensures board/object files are compiled only when their feature matrix is enabled.
- **Risks:** Misaligned Kconfig/Meson conditions can produce missing-symbol or dead-code situations.
- **Study notes:** `fw_cfg.c` and `loongson3_bootp.c` are in `common_ss`, enabling reuse beyond strict `mips_ss` when configured.

### `sources/virtualization-containers/qemu/hw/mips/mips_int.c`
- **Purpose:** Core MIPS CPU interrupt line plumbing.
- **Important symbols/config:** `cpu_mips_irq_request`, `cpu_mips_irq_init_cpu`, `cpu_mips_soft_irq`; CP0 cause bit manipulation and `CPU_INTERRUPT_HARD` signaling.
- **Dependencies:** QEMU IRQ framework, MIPS CPU state (`CP0_Cause`, `CP0Ca_IP_mask`), BQL guard.
- **Integration role:** Backend used by all MIPS machines/devices to deliver hard/soft interrupt levels into CPU state.
- **Risks:** Valid IRQ ranges are strict (`0..7` hardware, soft helper `0..2`), so out-of-range callers fail silently.
- **Study notes:** Interrupt assertion is level-driven; hard interrupt is cleared when no pending IP bits remain.

### `sources/virtualization-containers/qemu/hw/mips/trace-events`
- **Purpose:** Declares tracepoints for MIPS hw module.
- **Important symbols/config:** `malta_fpga_leds`, `malta_fpga_display`.
- **Dependencies:** QEMU trace generation pipeline.
- **Integration role:** Runtime observability for Malta FPGA display/LED behavior.
- **Risks:** Minimal; mainly diagnostic coverage is narrow (only Malta display paths).
- **Study notes:** Useful for verifying guest writes to Malta front-panel MMIO.

### `sources/virtualization-containers/qemu/hw/mips/trace.h`
- **Purpose:** Includes generated trace header for this module.
- **Important symbols/config:** `#include "trace/trace-hw_mips.h"`.
- **Dependencies:** Build-generated trace artifacts from `trace-events`.
- **Integration role:** Enables C sources to call trace macros without per-file include complexity.
- **Risks:** Build break if trace generation is misconfigured.
- **Study notes:** Standard QEMU trace wiring shim; no logic by itself.

