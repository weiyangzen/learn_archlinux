# Research: sources/virtualization-containers/qemu/include/hw/gpio/stm32l4x5_gpio.h

Source group: `group-036384-f42b7fa6c9fe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/include/hw/gpio/aspeed_gpio.h`
- **Purpose:** Declares the ASPEED parallel GPIO SysBus device model state/class and register taxonomy.
- **Important symbols/configuration:** `TYPE_ASPEED_GPIO`; sizing constants (`ASPEED_GPIO_MAX_NR_SETS`, `ASPEED_GPIOS_PER_SET`, `ASPEED_REGS_PER_BANK`); `GPIORegType` and `GPIORegIndexType`; per-SoC class properties (`props`, `nr_gpio_pins`, `reg_table`, `mem_size`, `reg_ops`); runtime `sets[]` register bank plus shared `debounce_regs`.
- **Dependencies:** `hw/core/sysbus.h`, `qom/object.h`, `MemoryRegionOps`, `qemu_irq`.
- **Integration role:** Base abstraction for multiple ASPEED GPIO variants via class-provided register table/ops, with pin-level IRQ lines exposed through `gpios[set][pin]`.
- **Risks:** Dense register indirection (`reg_table` + enums) can cause mismapped offsets/types; fixed max array sizes rely on `nr_gpio_sets/pins` bounds discipline; interrupt/pending semantics are opaque here.
- **Study notes:** Read corresponding `.c` for offset decoding and interrupt generation path; verify how `data_value` vs `data_read` are synchronized and how `input_mask`/debounce interact.

## `sources/virtualization-containers/qemu/include/hw/gpio/aspeed_sgpio.h`
- **Purpose:** Declares AST2700-style serial GPIO controller model (SGPIO), including bitfield-described control registers.
- **Important symbols/configuration:** `TYPE_ASPEED_SGPIO`; `ASPEED_SGPIO_MAX_PIN_PAIR` (256) and `ASPEED_SGPIO_MAX_INT` (8); register offsets (`SGPIO_INT_STATUS_*`, `SGPIO_0_CONTROL`..`SGPIO_255_CONTROL`); shared bitfields like `SGPIO_INT_EN`, `SGPIO_PARALLEL_EN`, `SGPIO_WRITE_PROTECT`; state arrays `ctrl_regs[]`, `int_regs[]`.
- **Dependencies:** `sysbus`, `qom`, `registerfields.h` macros (`REG32`, `SHARED_FIELD`), `MemoryRegionOps`.
- **Integration role:** Provides pin-pair control/status MMIO surface and interrupt aggregation for ASPEED SGPIO blocks.
- **Risks:** Write-protect and reserved bits need strict masking behavior; per-pin control replicated 256 times is error-prone for indexing and reset defaults; interrupt status duplication (`int_regs[]` and control-bit `INT_STATUS`) needs consistent update rules.
- **Study notes:** Confirm whether control register stride and `mem_size` match AST2700 spec; trace edge/level interrupt type encoding (`SGPIO_INT_TYPE` 3 bits).

## `sources/virtualization-containers/qemu/include/hw/gpio/bcm2835_gpio.h`
- **Purpose:** Declares Raspberry Pi BCM2835 GPIO controller state.
- **Important symbols/configuration:** `TYPE_BCM2835_GPIO`; 54-pin arrays (`fsel[54]`, `out[54]`); level latches `lev0/lev1`; SD function selector `sd_fsel`; embedded `SDBus` switch pointers.
- **Dependencies:** `hw/sd/sd.h` (SDBus), `sysbus`, `qom`.
- **Integration role:** GPIO block also routes SD-related alternate function behavior between SDHCI and SDHOST via bus selectors.
- **Risks:** Alternate-function interactions with SD buses can regress boot/storage behavior; 54-pin hardcoding implies model-specific assumptions.
- **Study notes:** Inspect implementation for FSEL decoding, GPFSEL/GPSET/GPCLR coverage, and SD mux trigger conditions.

## `sources/virtualization-containers/qemu/include/hw/gpio/bcm2838_gpio.h`
- **Purpose:** BCM2838 GPIO header, derived from BCM2835 model, with extra pins and pull control registers.
- **Important symbols/configuration:** `TYPE_BCM2838_GPIO`; `BCM2838_GPIO_NUM` 58; MMIO size `0x1000`; `pup_cntrl_reg[4]` for pull-up/pull-down control; inherited-style fields (`fsel`, `lev0/lev1`, SD bus pointers).
- **Dependencies:** Same as BCM2835 (`sd.h`, `sysbus`, `qom`).
- **Integration role:** Pi 4-era GPIO variant with expanded pin count and newer pull control scheme.
- **Risks:** BCM2835 compatibility assumptions may miss BCM2838-specific register semantics; `lev0/lev1` for 58 pins requires careful high-word bit handling.
- **Study notes:** Compare `.c` against BCM2835 implementation for divergent register map and pull-control timing/commit behavior.

## `sources/virtualization-containers/qemu/include/hw/gpio/imx_gpio.h`
- **Purpose:** Declares i.MX GPIO MMIO layout and state for 32-pin banks.
- **Important symbols/configuration:** `TYPE_IMX_GPIO`; register offsets (`DR_ADDR`..`EDGE_SEL_ADDR`) within `IMX_GPIO_MEM_SIZE` (`0x20`); state regs (`dr`, `gdir`, `psr`, `icr`, `imr`, `isr`, `edge_sel`); feature flags `has_edge_sel`, `has_upper_pin_irq`; dual IRQ outputs `irq[2]`.
- **Dependencies:** `sysbus`, `qom`.
- **Integration role:** Common i.MX GPIO bank primitive; optional features let one model cover different i.MX generations.
- **Risks:** Feature-flag combinations can produce subtle SoC-specific mismatches (edge select presence, split IRQ behavior); `icr` stored as `uint64_t` spans ICR1/ICR2 and needs correct packing.
- **Study notes:** Validate variant initialization paths setting `has_edge_sel/has_upper_pin_irq`; review interrupt calculation for both IRQ lines.

## `sources/virtualization-containers/qemu/include/hw/gpio/npcm7xx_gpio.h`
- **Purpose:** Declares Nuvoton NPCM7xx GPIO controller state with reset-configurable properties.
- **Important symbols/configuration:** `TYPE_NPCM7XX_GPIO`; 32 pins; `NPCM7XX_GPIO_NR_REGS` derived from 0x80-byte register window; SoC-provided reset properties (`reset_pu`, `reset_pd`, `reset_osrc`, `reset_odsc`); levels (`pin_level`, `ext_level`, `ext_driven`); raw `regs[]`.
- **Dependencies:** `system/memory.h`, `hw/core/sysbus.h`; legacy `OBJECT_CHECK` macro form.
- **Integration role:** Generic NPCM7xx GPIO instance configured by SoC wiring/reset parameters.
- **Risks:** VM migration compatibility tied to `NPCM7XX_GPIO_NR_REGS` comment/versioning; maintaining both computed levels and raw regs can desynchronize if update paths are incomplete.
- **Study notes:** Check vmstate struct for versioning guarantees; inspect how external drive masks influence readback and interrupt state.

## `sources/virtualization-containers/qemu/include/hw/gpio/nrf51_gpio.h`
- **Purpose:** nRF51 GPIO model declaration, including documented QEMU line semantics and known fidelity limits.
- **Important symbols/configuration:** `TYPE_NRF51_GPIO`; 32 pins; MMIO size `0x1000`; key offsets (`OUT/OUTSET/OUTCLR/IN/DIR/.../CNF` range); pull constants (`NRF51_GPIO_PULLDOWN`, `NRF51_GPIO_PULLUP`); state includes `old_out`, `old_out_connected`, per-pin `cnf[]`, `detect` IRQ line.
- **Dependencies:** `sysbus`, `qom`.
- **Integration role:** Provides GPIO behavior plus detect signaling for Nordic SoC emulation.
- **Risks:** Header explicitly notes unmodeled drive-strength modes and missing pin sensing; guest code relying on those features may misbehave.
- **Study notes:** Use comments as accuracy contract; verify tri-state external input handling (`in_mask`) and detect interrupt generation logic in implementation.

## `sources/virtualization-containers/qemu/include/hw/gpio/pca9552.h`
- **Purpose:** Shared I2C GPIO/LED expander state for PCA9552/PCA955x/PCA9535-like devices.
- **Important symbols/configuration:** Types `TYPE_PCA9552`, `TYPE_PCA955X`, `TYPE_PCA9535`; `PCA955X_NR_REGS` 10; max 16 pins; state has I2C pointer auto-increment context (`len`, `pointer`), register file, per-pin outputs and external states.
- **Dependencies:** `hw/i2c/i2c.h`, `qom/object.h`.
- **Integration role:** Common backend struct reused by multiple related chip models with different register semantics.
- **Risks:** Reusing one state layout for different chips requires strict per-type access validation; `description` is debug-only heap pointer and needs lifecycle hygiene.
- **Study notes:** Cross-read with `pca9552_regs.h` and device `.c` type checks to see how semantics switch between LED blinker vs GPIO expander modes.

## `sources/virtualization-containers/qemu/include/hw/gpio/pca9552_regs.h`
- **Purpose:** Register index constants for PCA9552 and PCA9535 addressing/semantics.
- **Important symbols/configuration:** PCA9552 register numbers `INPUT0..LS3`; auto-increment bit `PCA9552_AUTOINC`; PCA9535 aliases (`OUTPUT*`, `POLARITY*`, `CONFIG*`) on overlapping addresses.
- **Dependencies:** None beyond C preprocessor.
- **Integration role:** Semantic map used by I2C transaction handlers to decode pointer/register operations.
- **Risks:** Same addresses with different meaning across chip types can cause wrong behavior if model type dispatch is incomplete.
- **Study notes:** Verify write/read permission enforcement per register and how auto-increment wraps across valid index range.

## `sources/virtualization-containers/qemu/include/hw/gpio/pca9554.h`
- **Purpose:** Declares PCA9554 8-bit I2C GPIO expander state.
- **Important symbols/configuration:** `TYPE_PCA9554`; `PCA9554_NR_REGS` 4; `PCA9554_PIN_COUNT` 8; same control fields pattern as PCA955x (`len`, `pointer`, `regs[]`, `gpio_out[]`, `ext_state[]`, `description`).
- **Dependencies:** `i2c`, `qom`.
- **Integration role:** Smaller single-port expander model with direct pin output signaling.
- **Risks:** Pointer/register sequencing bugs are common in I2C register devices; polarity/config semantics must align with datasheet.
- **Study notes:** Pair with `pca9554_regs.h` and `.c` to verify reset defaults and input-vs-output readback behavior.

## `sources/virtualization-containers/qemu/include/hw/gpio/pca9554_regs.h`
- **Purpose:** Register constants for PCA9554.
- **Important symbols/configuration:** 2-bit addressable registers: `INPUT`, `OUTPUT`, `POLARITY`, `CONFIG`.
- **Dependencies:** None.
- **Integration role:** Minimal decode table for PCA9554 MMIO-over-I2C state machine.
- **Risks:** Typo in comment (“inputs our ouputs”) is harmless but signals need to trust code, not comments.
- **Study notes:** Confirm configuration bit direction conventions (1=input or output) in implementation against datasheet.

## `sources/virtualization-containers/qemu/include/hw/gpio/pcf8574.h`
- **Purpose:** Minimal type declaration header for NXP PCF8574 I2C GPIO expander.
- **Important symbols/configuration:** Only `TYPE_PCF8574` and include guard.
- **Dependencies:** None in header.
- **Integration role:** Likely consumed by `.c` registration/object creation without exported state struct.
- **Risks:** Sparse header means external code cannot inspect state type; integration relies on internal implementation conventions.
- **Study notes:** Locate corresponding source file to understand whether QOM simple type macros are intentionally hidden.

## `sources/virtualization-containers/qemu/include/hw/gpio/sifive_gpio.h`
- **Purpose:** SiFive GPIO controller declaration with full register set for input/output and interrupt conditions.
- **Important symbols/configuration:** `TYPE_SIFIVE_GPIO`; 32 pins; MMIO size `0x100`; offsets for value, enables, rise/fall/high/low IE/IP, IOF, XOR; state mirrors each register plus `in`, `in_mask`, and configurable `ngpio`; per-pin `irq[]` and `output[]`.
- **Dependencies:** `sysbus`, `qom`.
- **Integration role:** Generic SiFive SoC GPIO block supporting both GPIO output and per-pin interrupt signaling.
- **Risks:** Many IE/IP combinations increase risk of inconsistent interrupt pending updates; `ngpio` config must be enforced against fixed-size arrays.
- **Study notes:** Check `.c` for write side effects on IP bits and IOF passthrough behavior; validate out_xor application order.

## `sources/virtualization-containers/qemu/include/hw/gpio/stm32l4x5_gpio.h`
- **Purpose:** STM32L4x5 GPIO model declaration with register state, reset fields, and external pin-drive tracking.
- **Important symbols/configuration:** `TYPE_STM32L4X5_GPIO`; `GPIO_NUM_PINS` 16; register mirrors (`moder`, `otyper`, `ospeedr`, `pupdr`, `idr`, `odr`, `afrl/afrh`, etc.); reset-value fields; external-drive masks (`disconnected_pins`, `pins_connected_high`); `Clock *clk`; per-pin IRQ array.
- **Dependencies:** `sysbus`, `qom`, clock framework type.
- **Integration role:** GPIO port peripheral for STM32 MCU machine models, including nuanced electrical-mode behavior.
- **Risks:** External-drive/disconnect rules are nuanced and easy to get wrong (push-pull/open-drain cases); clock coupling may affect timing-sensitive guest expectations.
- **Study notes:** Implementation likely has helper logic (`get_gpio_pinmask_to_disconnect()` referenced in comment); verify lock register (`lckr`) and alternate-function behavior coverage.

