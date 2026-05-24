# Research: sources/virtualization-containers/qemu/include/hw/adc/stm32f2xx_adc.h

Source group: `group-036372-55c28ca11f36`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/include/hw/adc/aspeed_adc.h`

**Purpose**
- Declares QEMU QOM types and state layout for Aspeed ADC devices across multiple SoC variants (`ast2400/2500/2600/1030/2700`).
- Defines both a top-level ADC device and per-engine subdevice model.

**Important symbols / configuration**
- Type macros: `TYPE_ASPEED_ADC`, variant-specific `TYPE_ASPEED_*_ADC`, and engine type `TYPE_ASPEED_ADC_ENGINE`.
- Capacity constants: `ASPEED_ADC_NR_CHANNELS` (16), register array size `ASPEED_ADC_NR_REGS` (`0xD0 >> 2` words).
- `AspeedADCEngineState`: MMIO region, IRQ, `engine_id`, `nr_channels`, `regs[]`.
- `AspeedADCState`: top-level MMIO/IRQ plus fixed `engines[2]`.
- `AspeedADCClass`: class-level `nr_engines` (variant-tunable).

**Dependencies**
- `hw/core/sysbus.h` for `SysBusDevice`, `MemoryRegion`, `qemu_irq`.
- QOM declaration macros (`OBJECT_DECLARE_TYPE`, `OBJECT_DECLARE_SIMPLE_TYPE`).

**Integration role**
- Serves as interface contract between board/SoC code and ADC implementation in source `.c` files.
- Variant type names and `nr_engines` enable SoC-specific instantiation behavior.

**Risks**
- Potential mismatch between fixed `engines[2]` storage and class `nr_engines` if implementation does not clamp/validate.
- Register space sizing via macro assumes stable hardware map (`0xD0`); changes require coordinated updates.

**Study notes**
- Follow-up targets: implementation of MMIO read/write, IRQ behavior, and how engine/channel values are sourced.
- Check how per-SoC classes set `nr_engines` and channel count.


### `sources/virtualization-containers/qemu/include/hw/adc/npcm7xx_adc.h`

**Purpose**
- Defines state for Nuvoton NPCM7xx ADC emulation, including conversion timing, clocking, calibration, and input voltages.

**Important symbols / configuration**
- `NPCM7XX_ADC_NUM_INPUTS` = 8 input channels.
- `NPCM7XX_ADC_NUM_CALIB` = 2 calibration points; comment warns coupling to `write_adc_calibration` in `hw/arm/npcm7xx.c`.
- `NPCM7xxADCState` fields:
  - Core device plumbing: `iomem`, `irq`, `clock`, `conv_timer`.
  - Registers/state: `con`, `data`.
  - Analog model inputs: `adci[]` (uV), `vref`, `iref`.
  - Calibration storage: `calibration_r_values[]`.

**Dependencies**
- `hw/core/clock.h`, `hw/core/irq.h`, `hw/core/sysbus.h`, `qemu/timer.h`.

**Integration role**
- Integrates with NPCM7xx SoC model via memory-mapped ADC registers and GIC IRQ.
- Uses QEMU clock/timer framework to model conversion latency rather than immediate conversion.

**Risks**
- Hidden cross-file invariant: changing calibration count breaks board helper unless updated together.
- Voltage unit handling (uV) is explicit; unit mistakes can silently skew conversion behavior.
- Timer/clock interactions can produce edge-case timing bugs if clock changes are not handled carefully.

**Study notes**
- Inspect conversion scheduling path (`conv_timer` start/expire), interrupt enable semantics, and calibration formula usage.
- Confirm reset defaults for `iref/vref` and whether external input updates are runtime-configurable.


### `sources/virtualization-containers/qemu/include/hw/adc/stm32f2xx_adc.h`

**Purpose**
- Provides STM32F2xx ADC register map constants, control bit masks, and device state representation.

**Important symbols / configuration**
- Register offsets from `ADC_SR` through `ADC_DR` (+ injected/sequence/threshold registers).
- Key control bits:
  - `ADC_CR2_ADON`, `ADC_CR2_CONT`, `ADC_CR2_ALIGN`, `ADC_CR2_SWSTART`
  - `ADC_CR1_RES` resolution mask.
- `ADC_COMMON_ADDRESS` = `0x100` indicates a common register region offset context.
- `STM32F2XXADCState` mirrors register file as individual fields (`adc_*`), plus MMIO + IRQ.

**Dependencies**
- `hw/core/sysbus.h`, `qom/object.h`.

**Integration role**
- Header encodes software-visible register ABI expected by STM32 firmware.
- State fields likely used directly by MMIO handlers and conversion logic in implementation.

**Risks**
- Register constants/bitmasks must match STM32 reference manual; drift causes firmware incompatibility.
- Individual field representation (not packed array) increases maintenance burden when adding missing registers.
- `ADC_COMMON_ADDRESS` use needs consistency with bus map; ambiguity if multiple ADC instances share common block.

**Study notes**
- Validate implemented register side effects for `SWSTART`, continuous mode, alignment, and resolution.
- Check IRQ assertion conditions (`EOC`/threshold/injected conversions) in `.c` file.


### `sources/virtualization-containers/qemu/include/hw/adc/zynq-xadc.h`

**Purpose**
- Declares Zynq XADC controller model state, including host I/O register window, internal ADC register bank, and data FIFO.

**Important symbols / configuration**
- MMIO sizing: `ZYNQ_XADC_MMIO_SIZE` = `0x20`, yielding `ZYNQ_XADC_NUM_IO_REGS`.
- Internal ADC resources: `ZYNQ_XADC_NUM_ADC_REGS` = 128.
- FIFO depth: `ZYNQ_XADC_FIFO_DEPTH` = 15.
- `ZynqXADCState` includes:
  - `regs[]` for MMIO-visible interface.
  - `xadc_regs[]` internal register set.
  - `xadc_read_reg_previous` tracking prior read selection.
  - `xadc_dfifo[]` + `xadc_dfifo_entries` for queued sample data.
  - IRQ line.

**Dependencies**
- `hw/core/sysbus.h`, `qom/object.h`.

**Integration role**
- Bridges CPU MMIO transactions to XADC internal register protocol/state machine abstraction.
- FIFO and previous-read tracking suggest command/data sequencing semantics exposed to guest software.

**Risks**
- FIFO depth is small and fixed; overflow/underflow handling must be explicit to avoid guest-visible inconsistencies.
- Mixed 32-bit (`regs`) vs 16-bit (`xadc_regs`, FIFO) paths can introduce endian/packing bugs.
- `xadc_read_reg_previous` implies ordering dependency; incorrect reset/update logic could break readback behavior.

**Study notes**
- Review `.c` for MMIO command decoding, FIFO push/pop policy, and IRQ trigger/clear conditions.
- Confirm reset values of internal ADC registers against Zynq TRM for compatibility.

