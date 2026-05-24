# Research: sources/multimedia/sof/src/platform/mt8365/include/platform/drivers/mt_reg_base.h

Source group: `group-026059-23fd7935efc0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/platform/mt8365/include/platform/drivers/idc.h`

**Purpose**
- Platform IDC shim for MT8365, but only when included via RTOS IDC headers (`__XTOS_RTOS_IDC_H__` or `__ZEPHYR_RTOS_IDC_H__`).

**Important symbols/config**
- `idc_send_msg(struct idc_msg *msg, uint32_t mode)` and `idc_init()` are `static inline` no-ops returning `0`.
- Strict include guard policy with hard `#error` if included directly/out of expected path.

**Dependencies**
- `stdint.h`.
- Forward declaration `struct idc_msg` (type owned elsewhere).

**Integration role**
- Satisfies IDC API surface for this platform/RTOS combination without implementing transport logic here.

**Risks**
- Silent success behavior (`return 0`) can mask missing IDC functionality at runtime.
- Easy to misread as real implementation.

**Study notes**
- Check RTOS `rtos/idc.h` and callsites to confirm whether MT8365 intentionally disables IDC or expects stubs.

---

## `sources/multimedia/sof/src/platform/mt8365/include/platform/drivers/interrupt.h`

**Purpose**
- MT8365 DSP interrupt layout and register binding layer for SOF interrupt core.

**Important symbols/config**
- Topology constants: `PLATFORM_IRQ_HW_NUM`, `PLATFORM_IRQ_FIRST_CHILD`, `PLATFORM_IRQ_CHILDREN`.
- IRQ IDs for internal/external/cascaded lines (`L1_DSP_TIMER_IRQ0_B`, `LX_CQDMA_IRQ0_B`, etc.).
- Cascaded group settings: `IRQ_EXT_GROUP1_BASE`, `IRQ_EXT_GROUP1_BIT_OFFSET`.
- Register bindings: `RG_DSP_IRQ_EN`, `RG_DSP_IRQ_STATUS` mapped to `DSP_RG_INT_EN_CTL0`, `DSP_RG_INT_STATUS0`.
- API hook: `int mtk_irq_group_id(uint32_t irq);`
- Include contract enforced via `__SOF_DRIVERS_INTERRUPT_H__`.

**Dependencies**
- `stdint.h`
- `platform/drivers/mt_reg_base.h`
- Xtensa/platform defines like `XCHAL_NUM_INTERRUPTS`.

**Integration role**
- Bridges generic SOF IRQ framework to MT8365 hardware numbering and status/enable registers.

**Risks**
- Bit-offset mapping is fragile (`IRQ_EXT_BIT_OFFSET` is `-2`), prone to off-by-one/sign mistakes.
- Incorrect cascade mapping can route/ack wrong IRQs.
- Tight coupling to Xtensa interrupt count/config macros.

**Study notes**
- Trace `mtk_irq_group_id()` implementation and all uses of `IRQ_EXT_MASK`/offset macros to validate bit math.

---

## `sources/multimedia/sof/src/platform/mt8365/include/platform/drivers/mt_reg_base.h`

**Purpose**
- Central MMIO base-address and register-offset catalog for MT8365 DSP subsystem.

**Important symbols/config**
- Core bases: `DSP_REG_BASE`, `DSP_TIMER_BASE`, `DSP_IRQ_BASE`, SRAM/TCM/DRAM bases.
- Large set of DSPCFG offsets (`DSP_RG_INT_EN_CTL0`, `DSP_RG_INT_STATUS0`, semaphores, debug regs, etc.).
- Watchdog register block and magic keys (`ADSP_WDT_SWRST_KEY`, `ADSP_WDT_RESTART_RELOAD`).
- IPI-related bits: `CPU2DSP_IRQ`, `DSP2CPU_IRQ`, `DSP2SPM_IRQ_B`.
- Tickless reuse: `TICKLESS_STATUS_REG` aliased to `DSP_RESERVED_1`.

**Dependencies**
- External address config macros (`CFG_HIFI4_DTCM_ADDRESS`, `CFG_HIFI4_ITCM_ADDRESS`, `CFG_HIFI4_DRAM_ADDRESS`).
- `BIT()` macro expected from included contexts (not defined locally).

**Integration role**
- Foundational hardware definition header consumed by timer/interrupt/IPC/watchdog/platform drivers.

**Risks**
- Any mismatch with silicon/TRM causes system-wide faults.
- Macro-only register modeling lacks type safety and access abstraction.
- “not used” labels may become stale over time.

**Study notes**
- Validate against MT8365 TRM/revision docs; audit which “reserved/not used” entries are actually referenced in code.

---

## `sources/multimedia/sof/src/platform/mt8365/include/platform/drivers/timer.h`

**Purpose**
- Timer register and bitfield definitions for OS timers and system counter on MT8365 DSP.

**Important symbols/config**
- Timer instances: `enum ostimer { OSTIMER0..OSTIMER3, NR_TMRS }`.
- Per-timer regs: `TIMER_CON(n)`, `TIMER_CNT_VAL(n)`.
- Control/status bits: `TIMER_ENABLE_BIT`, `TIMER_IRQ_ENABLE`, `TIMER_IRQ_STA/CLEAR`.
- System counter map (`CNTCR`, `CNTCV_L/H`, `CNTFID*`) and control bits (`CNT_EN_BIT`, `CLKSRC_*`, `COMP_*`).
- Delay conversion macros assume 13MHz:
  - `DELAY_TIMER_1US_TICK = 13`
  - `DELAY_TIMER_1MS_TICK = 13000`
  - `TIME_TO_TICK_US/MS(...)`
- `SYSTICK_TIMER_IRQ` bound to `L1_DSP_TIMER_IRQ0_B`.

**Dependencies**
- `rtos/bit.h` for `BIT()`.
- `platform/drivers/mt_reg_base.h`.
- Implicit dependency on interrupt ID macro (`L1_DSP_TIMER_IRQ0_B`) from interrupt definitions.

**Integration role**
- Low-level constants used by scheduler tick, delays, and timer-driver IRQ handling.

**Risks**
- Hardcoded 13MHz assumption can break timing if clock source/divider differs.
- Conversion macros can overflow with large inputs.
- Include-order coupling risk for `L1_DSP_TIMER_IRQ0_B` if not brought in transitively.

**Study notes**
- Verify actual runtime clock source setup before trusting `TIME_TO_TICK_*`.
- Check callsites for safe input ranges and explicit integer widths.

