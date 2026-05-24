# Research: sources/virtualization-containers/qemu/hw/microblaze/petalogix_s3adsp1800_mmu.c

Source group: `group-036272-89cec36f3e95`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/hw/microblaze/Kconfig`

**Purpose**
- Declares build-time machine options for QEMU MicroBlaze boards/SoC targets.

**Important symbols/configuration**
- `PETALOGIX_S3ADSP1800`: enabled by default, requires `MICROBLAZE && FDT`, selects `PFLASH_CFI01`, `XILINX`, `XILINX_AXI`, `XILINX_ETHLITE`, `UNIMP`.
- `PETALOGIX_ML605`: enabled by default, requires `MICROBLAZE && FDT`, selects `PFLASH_CFI01`, `SERIAL_MM`, `SSI_M25P80`, `XILINX`, `XILINX_AXI`, `XILINX_ETHLITE`, `XILINX_SPI`.
- `XLNX_ZYNQMP_PMU`: enabled by default, requires `MICROBLAZE`, selects `XLNX_ZYNQMP`.

**Dependencies**
- Hard-gates board code on MicroBlaze target support.
- FDT dependency exists for the two Petalogix machines but not explicitly for PMU machine.

**Integration role**
- Drives conditional compilation in `meson.build` via `CONFIG_*` symbols.

**Risks**
- Default-`y` across all three can increase build surface and regression exposure.
- FDT requirement mismatch across machines can surprise users if boot expectations differ.

**Study notes**
- Track these symbols when mapping which machine files are compiled and which peripheral models become mandatory.

---

### `sources/virtualization-containers/qemu/hw/microblaze/boot.c`

**Purpose**
- Implements MicroBlaze guest boot loading: kernel image placement, initrd placement, DTB injection, and reset-time register/PC setup.

**Important symbols/configuration**
- Global `boot_info` stores reset callback and boot artifacts (`bootstrap_pc`, `cmdline`, `initrd_start/end`, `fdt`).
- `main_cpu_reset()` sets MicroBlaze ABI-relevant registers:
- `r5` = cmdline pointer
- `r6` = initrd start
- `r7` = fdt pointer
- `cpu_set_pc()` to kernel entry.
- `microblaze_load_dtb()` loads DTB, sets `/chosen/rng-seed`, optional `/chosen/bootargs`, optional initrd DT properties.
- `translate_kernel_address()` remaps virtual `0xC0000000`-based kernels by subtracting `0x30000000`.
- `microblaze_load_kernel()` fallback order: ELF -> uImage -> raw image.

**Dependencies**
- Loader stack: `load_elf`, `load_uimage`, `load_image_targphys`, `load_ramdisk`.
- DT helpers: `load_device_tree`, `qemu_fdt_setprop*`.
- Machine globals from `current_machine` (`kernel_filename`, `kernel_cmdline`, `dtb`).

**Integration role**
- Shared boot path used by multiple MicroBlaze machine definitions (`petalogix_*`, `xlnx-zynqmp-pmu`).

**Risks**
- `boot_info` is static/global: not multi-machine-safe in-process if multiple MicroBlaze instances were expected concurrently.
- Register conventions are implicit; changing kernel ABI expectations would break boot.
- Address arithmetic mixes `uint32_t`, `hwaddr`, `uint64_t`; overflow/placement assumptions depend on guest memory layout.
- DTB load silently returns `0` on missing DTB object (no hard failure).

**Study notes**
- Key entrypoint for debugging “kernel boots but hangs early”: inspect reset register values and DTB placement.
- Verify high-water-mark math around `high`, cmdline, and initrd when changing loader behavior.

---

### `sources/virtualization-containers/qemu/hw/microblaze/boot.h`

**Purpose**
- Public declaration for MicroBlaze kernel-loading helper.

**Important symbols/configuration**
- Exposes `microblaze_load_kernel(...)` with CPU, endianness, RAM base/size, initrd/DTB, and optional machine-specific reset hook.

**Dependencies**
- Relies on `MicroBlazeCPU`, `hwaddr`, and bool types from included translation units.

**Integration role**
- Thin interface consumed by board/machine source files.

**Risks**
- Single function API hides global `boot_info` statefulness from callers.

**Study notes**
- Keep signature stable; all MicroBlaze machines depend on it.

---

### `sources/virtualization-containers/qemu/hw/microblaze/meson.build`

**Purpose**
- Registers MicroBlaze hardware source set and conditional machine file inclusion.

**Important symbols/configuration**
- Always includes `boot.c`.
- Conditionally includes:
- `petalogix_s3adsp1800_mmu.c` via `CONFIG_PETALOGIX_S3ADSP1800`
- `petalogix_ml605_mmu.c` via `CONFIG_PETALOGIX_ML605`
- `xlnx-zynqmp-pmu.c` via `CONFIG_XLNX_ZYNQMP_PMU`
- Publishes as `hw_common_arch['microblaze']`.

**Dependencies**
- Build-time coupling to Kconfig symbols.

**Integration role**
- Central compile wiring for MicroBlaze machine models.

**Risks**
- Kconfig/meson symbol drift would silently drop machine binaries.

**Study notes**
- First place to check when a machine disappears from build artifacts.

---

### `sources/virtualization-containers/qemu/hw/microblaze/petalogix_ml605_mmu.c`

**Purpose**
- Defines QEMU machine `petalogix-ml605` (MicroBlaze, little-endian) with memory map and Xilinx peripherals.

**Important symbols/configuration**
- Memory regions:
- LMB BRAM at `0x00000000` (`128 KiB`)
- DDR RAM at `0x50000000` (machine RAM size)
- PFlash at `0x86000000` (`32 MiB`, bank-width 2, little-endian mode)
- CPU properties: version `8.10.a`, FPU enabled, dcache writeback enabled, little-endian.
- Peripherals/IRQs:
- XPS INTC (`kind-of-intr` marks timer as edge/level per bitmask usage)
- `serial-mm`, XPS timer @ 100MHz
- AXI Ethernet + AXI DMA streaming linkage via object links
- XPS SPI with 4 `n25q128` flashes (`IF_MTD`, chip-select mapped via GPIO IRQ lines)
- PVR registers manually set to match kernel expectations.
- Boot DTB file constant: `petalogix-ml605.dtb`.

**Dependencies**
- Xilinx device models: `xlnx.xps-intc`, `xlnx.xps-timer`, `xlnx.axi-ethernet`, `xlnx.axi-dma`, `xlnx.xps-spi`.
- Storage/NIC plumbing: `drive_get`, `blk_by_legacy_dinfo`, `qemu_configure_nic_device`.
- Shared boot loader: `microblaze_load_kernel`.

**Integration role**
- Concrete board instantiation with full peripheral topology for Linux reference design emulation.

**Risks**
- Several hardcoded clocks/addresses/IRQ indices; mismatches with guest DTS/kernel config will fail subtly.
- Comment notes `FIXME: attach to the sysbus instead` for ethernet/dma parentage, indicating technical debt.
- Manual PVR pokes are brittle against CPU model changes.

**Study notes**
- Strong reference file for complex Xilinx AXI stream inter-device wiring inside QOM/QDev.

---

### `sources/virtualization-containers/qemu/hw/microblaze/petalogix_s3adsp1800_mmu.c`

**Purpose**
- Defines `petalogix-s3adsp1800` machine with selectable endianness and older Spartan-3A DSP reference layout.

**Important symbols/configuration**
- Machine state adds `endianness` property (`EndianMode` enum exposed as machine property).
- Default machine (`mc->is_default = true`).
- Memory map:
- BRAM at `0x00000000` (`128 KiB`)
- DDR at `0x90000000`
- PFlash at `0xA0000000` (`16 MiB`, bank-width 1, big-endian flag set in pflash registration call)
- CPU version `7.10.d`; little-endian property derived from machine `endianness`.
- Peripherals:
- XPS INTC, UARTLite, XPS timer @ 62MHz, EthernetLite.
- Stubbed GPIO via `create_unimplemented_device("xps_gpio", ...)`.
- Boot DTB file constant: `petalogix-s3adsp1800.dtb`.

**Dependencies**
- `target_big_endian()` determines default endianness string.
- Uses `UNIMP`-related device creation path (consistent with Kconfig `select UNIMP`).

**Integration role**
- Baseline/default MicroBlaze machine for this directory; simpler than ML605, includes runtime endianness configurability.

**Risks**
- Endianness impacts CPU + peripheral behavior; mixed assumptions in guest images can break boot/peripheral IO.
- Unimplemented GPIO signals functional gap for software expecting real device behavior.
- As default machine, regressions here have outsized impact.

**Study notes**
- Good example of QOM machine property exposure (`object_class_property_add_enum`) and defaulting from target endianness.

---

### `sources/virtualization-containers/qemu/hw/microblaze/xlnx-zynqmp-pmu.c`

**Purpose**
- Emulates Xilinx ZynqMP PMU as a MicroBlaze-based SoC device plus machine wrapper (`xlnx-zynqmp-pmu`).

**Important symbols/configuration**
- Defines SoC type `xlnx-zynqmp-pmu-soc` with embedded:
- `MicroBlazeCPU`
- `XlnxPMUIOIntc`
- 4 `XlnxZynqMPIPI` instances
- Fixed memory/interrupt map:
- ROM `0xFFD00000` size `0x8000`
- RAM base `0xFFDC0000`
- PMU INTC at `0xFFD40000`
- IPI MMIO at `0xFF34_0000`..`0xFF37_0000`, IRQs 19..22
- CPU is configured as constrained PMU core: no FPU/HW MUL/MMU, little-endian, version `8.40.b`, base vectors in ROM.
- `dc->user_creatable = false` for SoC device due to cold-plug crash if instantiated twice.

**Dependencies**
- ZynqMP-specific interrupt/IPI models (`hw/intc/xlnx-zynqmp-ipi.h`, `hw/intc/xlnx-pmu-iomod-intc.h`).
- Shared MicroBlaze boot loader for firmware/kernel load into PMU RAM.

**Integration role**
- Bridges generic MicroBlaze boot infrastructure with ZynqMP PMU-specific platform topology.

**Risks**
- Explicit note about crash on double cold-plug indicates lifecycle/instantiation fragility.
- Hardcoded IRQ routing and address map require strict compatibility with PMU firmware expectations.
- ROM is created but loader path in this file does not explicitly show ROM image population logic (depends on kernel/load inputs).

**Study notes**
- Clean example of split between SoC device type and machine type, and of child-object initialization + realize-time wiring in QOM.

