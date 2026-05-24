# Research: sources/virtualization-containers/qemu/hw/arm/stm32vldiscovery.c

Source group: `group-036218-a06094a1c7d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/hw/arm/stm32f100_soc.c`
- **Purpose**: Minimal STM32F100 SoC composition for QEMU (Cortex-M3 + flash/SRAM + USART/SPI), with many peripherals stubbed as unimplemented.
- **Important symbols/config**: `usart_addr/usart_irq`, `spi_addr/spi_irq`; `num-irq=61`, `num-prio-bits=4`, `cpu-type=cortex-m3`; flash alias at `0x00000000` mirrors `0x08000000`; mandatory `sysclk`, internal `refclk = sysclk/8`.
- **Dependencies**: ARMv7M core, STM32F2xx USART/SPI device models, QOM/sysbus APIs, memory-region APIs, board-provided clocks and chardevs (`serial_hd()`).
- **Integration role**: SoC building block used by board models (notably `stm32vldiscovery`) that wire clocks and load firmware.
- **Risks**: Large functional gaps via `create_unimplemented_device()` (RCC/GPIO/I2C/timers/etc.) mean guest firmware can hit unmapped/placeholder behavior; no RCC dynamic clock tree modeling.
- **Study notes**: Good reference for “skeleton SoC” pattern: child creation in `initfn`, strict clock validation, then MMIO/IRQ mapping in `realize`.

### `sources/virtualization-containers/qemu/hw/arm/stm32f205_soc.c`
- **Purpose**: STM32F205 SoC model extending the same pattern with more implemented blocks (timers, ADC aggregation, SYSCFG, USART/SPI).
- **Important symbols/config**: arrays for timer/usart/adc/spi MMIO+IRQ; ARMv7M set to `num-irq=96`, Cortex-M3; ADC IRQ fan-in via `TYPE_OR_IRQ` to `ADC_IRQ=18`; timers get fixed `clock-frequency=1000000000`.
- **Dependencies**: STM32F2xx timer/adc/usart/spi/syscfg models; OR-IRQ helper; ARMv7M; clock and sysbus framework.
- **Integration role**: Mid-complexity STM32 SoC for boards/tests that need more on-chip peripherals than F100.
- **Risks**: Timer clock hardcoded to 1 GHz (not RCC-derived), potentially diverging from real firmware expectations; RCC source switching still TODO.
- **Study notes**: ADC interrupt OR-gating pattern is reused in other SoCs; compare with F405 for more advanced variant.

### `sources/virtualization-containers/qemu/hw/arm/stm32f405_soc.c`
- **Purpose**: Richer STM32F405 SoC assembly (Cortex-M4, RCC, SYSCFG, EXTI, ADC OR-IRQ, USART/TIMER/SPI, flash/SRAM/CCM).
- **Important symbols/config**: `RCC_ADDR`, `SYSCFG_ADD`, `EXTI_ADDR`; IRQ tables (`usart_irq`, `timer_irq`, `spi_irq`, `exti_irq`); ARMv7M `num-irq=96`, `cpu-type=cortex-m4`; adds CCM RAM region.
- **Dependencies**: STM32 RCC/F4 SYSCFG/F4 EXTI + F2xx USART/TIMER/ADC/SPI device models, OR-IRQ, unimplemented-device stubs.
- **Integration role**: Main SoC model for STM32F4-class board emulation; demonstrates inter-peripheral wiring (`SYSCFG -> EXTI -> NVIC`).
- **Risks**: Some SPI IRQ entries are `0` (likely placeholders for unsupported IRQ routing); many peripherals still unimplemented; duplicate/unusual unimplemented mappings should be audited.
- **Study notes**: EXTI fanout and SYSCFG line routing are key for wakeup/interrupt correctness.

### `sources/virtualization-containers/qemu/hw/arm/stm32l4x5_soc.c`
- **Purpose**: Newer STM32L4x5 family SoC model with more explicit clock-tree hookups and detailed EXTI topology.
- **Important symbols/config**: flash-size subclasses (`xc/xe/xg` = 256KiB/512KiB/1MiB); SRAM1/SRAM2 split; large `exti_irq[]` map with `-1` entries requiring OR gates; GPIO reset defaults table; RCC-provided clocks to CPU/GPIO/SYSCFG/UARTs.
- **Dependencies**: L4x5-specific RCC/SYSCFG/EXTI/GPIO/USART/UART/LPUART models; OR-IRQ; ARMv7M Cortex-M4.
- **Integration role**: More accurate modern STM32 SoC scaffold; also exports SYSCFG GPIOs (`qdev_pass_gpios`) for board-level wiring.
- **Risks**: Heavy reliance on correct EXTI OR-gate configuration and RCC clock outputs; miswiring here causes subtle interrupt/timing bugs.
- **Study notes**: This file is a strong template for family-variant inheritance using abstract base type + class-specific capacities.

### `sources/virtualization-containers/qemu/hw/arm/stm32vldiscovery.c`
- **Purpose**: Machine definition for ST STM32VLDISCOVERY board using STM32F100 SoC.
- **Important symbols/config**: fixed board clock `SYSCLK_FRQ=24MHz`; creates SoC child and wires `sysclk`; loads firmware with `armv7m_load_kernel(..., FLASH_SIZE)`.
- **Dependencies**: `TYPE_STM32F100_SOC`, ARM machine/QOM framework, clock framework.
- **Integration role**: Board wrapper that provides required clock and boot path around the SoC model.
- **Risks**: Very minimal board peripherals beyond SoC; behavior constrained by F100 SoC unimplemented blocks.
- **Study notes**: Useful example of board-to-SoC clock contract (`sysclk must be wired` enforced in SoC realize).

### `sources/virtualization-containers/qemu/hw/arm/strongarm.c`
- **Purpose**: Full StrongARM SA-1110 platform component emulation in one file: PIC, RTC, GPIO, PPC, UART, SSP, and top-level `sa1110_init`.
- **Important symbols/config**: many register maps/bitfields (`IC*`, `RT*`, `GP*`, `PP*`, `UT*`, `SS*`); per-device `VMStateDescription`; UART timing/IRQ/FIFO logic; SSP SSI bus; TODO list notes missing subsystems.
- **Dependencies**: QEMU sysbus/qdev/migration/timers/chardev/SSI/ARM CPU APIs; `strongarm.h` IRQ numbering.
- **Integration role**: Core emulation backend for StrongARM-based boards; `sa1110_init()` instantiates CPU and all major on-chip peripherals with fixed MMIO/IRQ wiring.
- **Risks**: Known functional gaps (DMA, power modes, CP15 pieces, etc.); UART TX currently uses blocking write (`qemu_chr_fe_write_all`) with explicit FIXME; old-model corner cases may diverge.
- **Study notes**: High-value file for understanding legacy QEMU device style plus migration-safe stateful peripherals.

### `sources/virtualization-containers/qemu/hw/arm/strongarm.h`
- **Purpose**: StrongARM shared constants/state declarations.
- **Important symbols/config**: chip-select base address constants; `SA_PIC_*` interrupt source enum; `StrongARMState` aggregate; `sa1110_init()` prototype.
- **Dependencies**: ARM CPU QOM and memory interfaces.
- **Integration role**: Contract between StrongARM device implementation and board/machine code.
- **Risks**: IRQ enum ordering is ABI-like within emulation wiring; accidental reorder breaks interrupt routing.
- **Study notes**: Treat as canonical interrupt index map for any StrongARM peripheral hookup.

### `sources/virtualization-containers/qemu/hw/arm/trace-events`
- **Purpose**: Tracepoint declarations for `hw/arm` (including StrongARM UART/SSP and many other ARM subsystems).
- **Important symbols/config**: `strongarm_uart_update_parameters`, `strongarm_ssp_read_underrun`, plus ACPI/SMMU and board traces.
- **Dependencies**: QEMU trace backend generation; consumed via generated `trace-hw_arm.h`.
- **Integration role**: Observability hooks used for debugging runtime behavior without intrusive logging.
- **Risks**: Trace format changes can break tooling/tests expecting exact strings/args.
- **Study notes**: Start here when you need runtime introspection points before adding new logs.

### `sources/virtualization-containers/qemu/hw/arm/trace.h`
- **Purpose**: Local include shim to generated ARM trace header.
- **Important symbols/config**: single include `trace/trace-hw_arm.h`.
- **Dependencies**: QEMU trace codegen pipeline.
- **Integration role**: Enables `trace_*` calls in ARM hw sources.
- **Risks**: Build-time dependency on generated trace headers.
- **Study notes**: No logic; purely integration glue.

### `sources/virtualization-containers/qemu/hw/arm/versatilepb.c`
- **Purpose**: Versatile/PB and Versatile/AB machine emulation with broad peripheral composition and custom SIC device.
- **Important symbols/config**: `vpb_sic_state` (secondary interrupt controller) + VMState; memory cap 256MB; explicit memory map and peripheral instantiation (PL190, PL011, PCI, MMCI, RTC, flash, etc.); board IDs (`0x183`, `0x25e`).
- **Dependencies**: Large set of ARM PrimeCell/PCI/network/audio/storage device models; ARM boot loader path.
- **Integration role**: Legacy ARM reference machine for kernel/firmware testing with rich emulated motherboard.
- **Risks**: Complex fixed wiring; memory overlap guarded but many legacy assumptions remain; `ignore_memory_transaction_failures=true` can hide guest/device mapping issues.
- **Study notes**: Good map-centric machine-construction example; SIC behavior is local and migration-enabled.

### `sources/virtualization-containers/qemu/hw/arm/vexpress.c`
- **Purpose**: Versatile Express machine family (`vexpress-a9`, `vexpress-a15`) with daughterboard abstraction, configurable security/virtualization, DTB patching for virtio-mmio.
- **Important symbols/config**: dual motherboard maps (`legacy` vs `aseries`); `VEDBoardInfo` traits; CPU init via private GIC devices; flash/sram/vram setup; `NUM_VIRTIO_TRANSPORTS=4`; machine properties `secure` and `virtualization`.
- **Dependencies**: ARM boot flow, GIC/A9/A15 mpcore devices, PL peripherals, pflash, DT/FDT utilities, PCI/virtio models.
- **Integration role**: Main general-purpose ARM dev-board model; bridges board memory maps, CPU cluster setup, and kernel boot metadata.
- **Risks**: DT patching depends on finding expected interrupt-controller compatible string; differing maps can cause subtle address assumptions in guest configs.
- **Study notes**: Daughterboard pattern is reusable for multi-variant machine families sharing common motherboard wiring.

### `sources/virtualization-containers/qemu/hw/arm/virt-acpi-build.c`
- **Purpose**: ACPI table generation pipeline for `virt` ARM machine (DSDT/FADT/MADT/GTDT/IORT/SPCR/DBG2/SRAT/etc.), with runtime patch/update support.
- **Important symbols/config**: `ARM_SPI_BASE=32`; `ACPI_BUILD_TABLE_SIZE=0x20000`; extensive AML builders (`acpi_dsdt_add_*`); complex IORT/SMMUv3/RMR logic (`MSI_IOVA_BASE/LENGTH`); build-state with migration-visible `patched` flag.
- **Dependencies**: ACPI builder libs, AML helpers, fw_cfg linker/ROM blobs, virt machine state, PCI/CXL/SMMU/TPM/NUMA/NVDIMM subsystems.
- **Integration role**: Central firmware interface layer for ARM `virt` guests booting with ACPI instead of (or alongside) DT.
- **Risks**: Highly feature-conditional paths; IORT idmap/range computation correctness is critical for interrupt/IOMMU behavior; warns when table blob size grows beyond safe migration margin.
- **Study notes**: Key file for platform firmware correctness; follow `virt_acpi_setup()` -> `virt_acpi_build()` flow and then deep-dive per table builder.

