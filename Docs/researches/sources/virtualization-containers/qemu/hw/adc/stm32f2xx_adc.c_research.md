# Research: sources/virtualization-containers/qemu/hw/adc/stm32f2xx_adc.c

Source group: `group-036210-99a61fb37c7b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/hw/adc/Kconfig`

**Purpose**
- Declares `CONFIG_STM32F2XX_ADC` as a build-time boolean for the STM32F2xx ADC device model.

**Important symbols/configuration**
- `config STM32F2XX_ADC`
- No prompt/help/default shown here; likely selected by board/machine Kconfig elsewhere.

**Dependencies**
- Consumed by Meson (`when: 'CONFIG_STM32F2XX_ADC'`) to compile `stm32f2xx_adc.c`.

**Integration role**
- Thin bridge between QEMU Kconfig world and ADC device compilation selection.

**Risks**
- Sparse config metadata (no help/default) makes discoverability low.
- If never selected upstream, model is silently excluded.

**Study notes**
- Trace where `CONFIG_STM32F2XX_ADC` is selected to understand actual runtime availability.

---

## FILE: `sources/virtualization-containers/qemu/hw/adc/aspeed_adc.c`

**Purpose**
- Implements Aspeed ADC controller and per-engine MMIO models for multiple SoCs (AST2400/2500/2600/1030/2700), including register behavior, IRQ propagation, and migration state.

**Important symbols/configuration**
- Register map macros (`ENGINE_CONTROL`, `DATA_CHANNEL_*`, `BOUNDS_CHANNEL_*`, etc.).
- Bit masks for control and data shaping (`ASPEED_ADC_ENGINE_*`, `ASPEED_ADC_LH_MASK`, `ASPEED_ADC_HYST_EN`).
- Core behaviors:
  - `update_channels()` fake sample progression.
  - `breaks_threshold()` compares sampled values vs programmed bounds.
  - `read_channel_sample()` updates sample and sets interrupt source bit + raises IRQ.
- Object model:
  - `TYPE_ASPEED_ADC_ENGINE` child devices with properties `engine-id`, `nr-channels`.
  - Parent `TYPE_ASPEED_ADC` with variable `nr_engines` by SoC class init.
- VM migration:
  - Saves/restores `regs[]` per engine (`vmstate_aspeed_adc_engine`).

**Dependencies**
- QEMU sysbus/MMIO/IRQ APIs, qdev properties, VMState framework, tracing hooks (`trace_aspeed_adc_engine_*`).
- Depends on type/struct definitions in `hw/adc/aspeed_adc.h`.

**Integration role**
- Parent device aggregates engine subregions (`0x100` each) under a `0x1000` MMIO window.
- Engine IRQs are wired into parent GPIO inputs; parent computes pending bitmap and drives external IRQ.

**Risks**
- Sampling is intentionally synthetic; software relying on realistic ADC physics may misbehave.
- Threshold interrupt source uses `INTERRUPT_CONTROL` low bits as status path; semantics may diverge from hardware details.
- TODO notes missing AST2600 global IRQ status handling.
- Access gating for channels >8 is runtime-checked/logged but easy to misuse in guest drivers.

**Study notes**
- Good file to study QEMU “composite device with child sysbus devices” pattern.
- Check `aspeed_adc.h` for register count/structure layout constraints and channel constants.

---

## FILE: `sources/virtualization-containers/qemu/hw/adc/meson.build`

**Purpose**
- Build wiring for ADC device sources based on config symbols.

**Important symbols/configuration**
- Conditional compile entries:
  - `CONFIG_STM32F2XX_ADC` -> `stm32f2xx_adc.c`
  - `CONFIG_ASPEED_SOC` -> `aspeed_adc.c`
  - `CONFIG_NPCM7XX` -> `npcm7xx_adc.c`
  - `CONFIG_ZYNQ` -> `zynq-xadc.c`

**Dependencies**
- Consumes generated config namespace (`CONFIG_*`) from QEMU build system.

**Integration role**
- Controls which ADC models enter `system_ss` object set for system emulation.

**Risks**
- Mismatch between Kconfig/select logic and Meson conditions can produce missing devices at build time.

**Study notes**
- Cross-check with machine/SoC configs to map which targets expose which ADC models.

---

## FILE: `sources/virtualization-containers/qemu/hw/adc/npcm7xx_adc.c`

**Purpose**
- Emulates Nuvoton NPCM7xx ADC with timed conversion, configurable mux/reference, interrupt signaling, and migration support.

**Important symbols/configuration**
- Registers: `NPCM7XX_ADC_CON`, `NPCM7XX_ADC_DATA`.
- Control bits:
  - enable/reset/convert/int/ref/mux/div extraction macros.
- Timing model:
  - conversion and reset cycle constants.
  - `npcm7xx_adc_start_timer()` uses input clock + prescaler.
- Conversion path:
  - `npcm7xx_adc_convert_done()` reads selected input, converts against `vref`/`iref`, sets interrupt/status.
- Resettable phases:
  - `enter` resets state, `hold` lowers IRQ.
- Exposed properties:
  - `iref` device property, `adci[*]` and `vref` object properties.

**Dependencies**
- QEMU clock and timer framework, resettable interface, VMState, registerfield helpers, IRQ and sysbus APIs, tracing.

**Integration role**
- Sysbus MMIO device (4 KiB), single IRQ, clock input pin, guest-visible ADC input properties for board wiring/test injection.

**Risks**
- Calibration values computed in init from `iref`; runtime `iref` changes may not recalc unless explicitly handled elsewhere.
- Minimal register surface (2 regs) vs real hardware breadth; guest compatibility may depend on driver expectations.
- Invalid mux only logs guest error and aborts conversion completion path.

**Study notes**
- Strong example of cycle-based peripheral emulation in QEMU with virtual clock correctness and migratable timer state.

---

## FILE: `sources/virtualization-containers/qemu/hw/adc/stm32f2xx_adc.c`

**Purpose**
- Emulates STM32F2xx ADC register block with simple software-triggered conversion and state migration.

**Important symbols/configuration**
- Full register state fields in `STM32F2XXADCState` mirrored via read/write switch.
- `stm32f2xx_adc_generate_value()` fakes incrementing ADC data and applies resolution/alignment bits.
- Conversion trigger condition on `ADC_DR` read:
  - requires `ADC_CR2_ADON` and `ADC_CR2_SWSTART`; SWSTART bit toggled off after use.
- Injection-channel registers are compatibility placeholders with `LOG_UNIMP`.

**Dependencies**
- Sysbus/MMIO APIs, VMState, qemu logging/module infrastructure, register/bit definitions from `hw/adc/stm32f2xx_adc.h`.

**Integration role**
- Standalone sysbus ADC peripheral with MMIO window `0x100` and IRQ line (IRQ not actively used in shown logic).

**Risks**
- Highly simplified behavior:
  - no analog inputs, no sequencing/sampling timing, no interrupt generation path.
- Potential semantic oddity: `ADC_CR2` read masks to `0x0FFFFFFF`; verify against hardware spec/use.
- Uses `DEVICE_NATIVE_ENDIAN`; portability assumptions should match STM32 target expectations.

**Study notes**
- Treat as compatibility model for basic firmware flows, not accuracy model for analog behavior validation.

---

## FILE: `sources/virtualization-containers/qemu/hw/adc/trace-events`

**Purpose**
- Declares tracepoints for ADC operations used by generated trace backend.

**Important symbols/configuration**
- `npcm7xx_adc_read/write(...)`
- `aspeed_adc_engine_read/write(...)`

**Dependencies**
- Included through local `trace.h` and QEMU trace generation pipeline.

**Integration role**
- Enables low-overhead instrumentation for MMIO traffic and debugging peripheral behavior.

**Risks**
- No tracepoints declared for `stm32f2xx_adc` or `zynq-xadc`; observability is uneven across models.

**Study notes**
- If debugging missing behavior on STM32/Zynq models, adding trace events here is a straightforward first step.

---

## FILE: `sources/virtualization-containers/qemu/hw/adc/trace.h`

**Purpose**
- Local include shim to pull generated ADC trace header.

**Important symbols/configuration**
- `#include "trace/trace-hw_adc.h"`

**Dependencies**
- Depends on QEMU trace code generation from `trace-events`.

**Integration role**
- Standard per-directory trace include pattern used by source files.

**Risks**
- None substantial; failure modes are build-system trace generation issues.

**Study notes**
- Confirms directory trace namespace is `hw_adc`.

---

## FILE: `sources/virtualization-containers/qemu/hw/adc/zynq-xadc.c`

**Purpose**
- Emulates Xilinx Zynq XADC command/data FIFO interface, control/interrupt registers, and simple ADC register access commands.

**Important symbols/configuration**
- IO registers enum: `CFG`, `INT_STS`, `INT_MASK`, `MSTS`, `CMDFIFO`, `RDFIFO`, `MCTL`.
- Interrupt and FIFO status bitfields/macros (`INT_*`, `MSTS_*`, `CFG_*`).
- Command protocol:
  - `CMD_READ`, `CMD_WRITE`, `CMD_NOP` decoded from `CMDFIFO`.
  - Read responses staged through internal DFIFO with one-cycle “previous register” behavior via `xadc_read_reg_previous`.
- Reset:
  - initializes config defaults, masks interrupts, clears FIFOs/ADC regs.
- VM migration captures regs, ADC register file, FIFO state, and prior-read latch.

**Dependencies**
- QEMU sysbus/MMIO/IRQ, VMState, logging/module/timer headers (timer included but no timer behavior in shown file).

**Integration role**
- Provides MMIO-facing XADC block used by Zynq machine models; guest drivers interact through command FIFO rather than direct ADC register map.

**Risks**
- “Instant command execution” simplification keeps CFIFO effectively empty; timing-sensitive software may not match hardware behavior.
- Access validation is strict but limited to modeled register set.
- DFIFO push uses previous-read staging, which is subtle and easy to regress without tests.

**Study notes**
- Key area to verify against Linux XADC driver expectations is CMDFIFO/RDFIFO ordering and interrupt threshold semantics.

