# Research: sources/multimedia/sof/src/platform/mt8188/include/platform/drivers/mt_reg_base.h

Source group: `group-026038-8db3edf9604f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/platform/mt8188/include/platform/drivers/idc.h`

- **Purpose**: Platform IDC shim for MT8188 that is only valid when included via Zephyr/XTOS `rtos/idc.h`; currently provides no-op inline implementations.
- **Important symbols/config**:
  - Include gate: `#if defined(__XTOS_RTOS_IDC_H__) || defined(__ZEPHYR_RTOS_IDC_H__)`
  - Platform guard: `__PLATFORM_DRIVERS_IDC_H__`
  - API stubs: `idc_send_msg(struct idc_msg *msg, uint32_t mode)`, `idc_init()`, both return `0`.
- **Dependencies**:
  - `stdint.h`
  - Forward declaration `struct idc_msg` (real definition expected elsewhere in RTOS layer).
- **Integration role**:
  - Satisfies platform hook points so common IDC-callers can compile even if MT8188 path does not implement active IDC transport here.
- **Risks**:
  - Silent success (`return 0`) can mask missing IDC functionality at runtime.
  - Strict include-path contract enforced by `#error`; wrong include order breaks build.
- **Study notes**:
  - Locate real IDC backend in RTOS/common layers to confirm whether MT8188 intentionally relies on other IPC mechanisms.

### `sources/multimedia/sof/src/platform/mt8188/include/platform/drivers/interrupt.h`

- **Purpose**: Defines MT8188 DSP interrupt numbering, limits, and grouped mailbox IRQ mapping for SOF interrupt framework.
- **Important symbols/config**:
  - Include contract: only via `sof/drivers/interrupt.h` (`__SOF_DRIVERS_INTERRUPT_H__`).
  - Capacity constants: `PLATFORM_IRQ_HW_NUM = XCHAL_NUM_INTERRUPTS`, `PLATFORM_IRQ_CHILDREN = 32`.
  - Masking: `MTK_DSP_OUT_IRQ_MASK = 0x3FF`, `MTK_DSP_MBOX_MASK = 0xF`.
  - IRQ table `MTK_DSP_IRQ_*` indices `0..31`, plus grouped mailbox pseudo-IRQs `32..36`.
  - Helper declaration: `int mtk_irq_group_id(uint32_t irq);`
- **Dependencies**:
  - `stdint.h`
  - `platform/drivers/mt_reg_base.h`
  - Xtensa config macro `XCHAL_NUM_INTERRUPTS` from toolchain/arch headers.
- **Integration role**:
  - Canonical mapping layer between MT8188 hardware IRQ lines and SOF generic interrupt subsystem; mailbox IRQ grouping likely used by shared handlers/demux logic.
- **Risks**:
  - Typos/ABI drift (e.g., `MTK_DSP_IRQ_LATENCT_MON`) can propagate into logs/debug scripts.
  - Any mismatch with silicon/TRM IRQ assignment causes hard-to-debug interrupt routing failures.
  - Grouped IRQ IDs extending beyond `MTK_MAX_IRQ_NUM` require careful handling in alloc/validation code.
- **Study notes**:
  - Cross-check `mtk_irq_group_id()` implementation and mailbox ISR to verify how IDs `32..36` are translated/masked.

### `sources/multimedia/sof/src/platform/mt8188/include/platform/drivers/mt_reg_base.h`

- **Purpose**: Central register map for MT8188 DSP platform: base addresses, block sizes, and per-register offsets for clocking, IRQ, watchdog, mailbox, and GPR access.
- **Important symbols/config**:
  - Major bases: `MTK_REG_TOPCKGEN_BASE`, `MTK_REG_APMIXDSYS_BASE`, `MTK_DSP_REG_BASE`.
  - DSP control/IRQ regs: `MTK_ADSP_IRQ_STATUS`, `MTK_ADSP_IRQ_MASK`, `MTK_ADSP_IRQ_EN`, `MTK_ADSP_GENERAL_IRQ_{SET,CLR}`.
  - Power/DVFS/mailbox regs: `MTK_ADSP_DVFSRC_REQ`, `MTK_ADSP2SPM_MBOX`, `MTK_SPM2ADSP_MBOX`.
  - Debug/GPR bank: `MTK_GPR_RW_REG0..29` (note explicit comment on REG28 tickless status).
  - PLL/clock cfg: `MTK_ADSPPLL_CON*`, `MTK_CLK_CFG_*`.
  - Mailbox window macros with index parameter: `MTK_ADSP_MBOX_REG_BASE(x)`, `*_IN_CMD(x)`, `*_OUT_CMD(x)`.
- **Dependencies**:
  - None directly; pure macro definitions consumed by multiple drivers.
- **Integration role**:
  - Single source of truth for MMIO constants used across interrupt, timer, mailbox, power, and clock-control drivers.
- **Risks**:
  - Hardcoded physical addresses are SoC-revision sensitive; wrong values can corrupt unrelated hardware blocks.
  - No bounds checking for macro parameter `x` in mailbox macros.
  - Mixed use of uppercase naming and comments suggests manual maintenance burden; regression risk during porting.
- **Study notes**:
  - Validate against MT8188 TRM and DTS/firmware memory map.
  - Track which registers are secure/privileged-only vs normal world accessible.

### `sources/multimedia/sof/src/platform/mt8188/include/platform/drivers/timer.h`

- **Purpose**: Defines MT8188 DSP timer register layout and bitfields for both per-channel OS timers and 64-bit system timer.
- **Important symbols/config**:
  - Timer enum: `OSTIMER0..OSTIMER3`, `NR_TMRS`.
  - Per-timer MMIO macros: `MTK_TIMER_CON(n)`, `MTK_TIMER_RST_VAL(n)`, `MTK_TIMER_CUR_VAL(n)`, `MTK_TIMER_IRQ_ACK(n)`.
  - Control bits: `MTK_TIMER_ENABLE_BIT`, `MTK_TIMER_IRQ_STA`, `MTK_TIMER_IRQ_CLEAR`, clock source bits/masks.
  - Clock source constants: `CLK_26M`, `BCLK`, `PCLK`, offset `MTK_TIMER_CLK_SRC_OFFSET`.
  - 64-bit systimer regs: `MTK_OSTIMER_CON`, `MTK_OSTIMER_CUR_{L,H}`, `MTK_OSTIMER_TVAL`, `MTK_OSTIMER_IRQ_ACK`.
- **Dependencies**:
  - `rtos/bit.h` for `BIT()`.
  - `platform/drivers/mt_reg_base.h` for base addresses.
- **Integration role**:
  - Hardware abstraction constants for timer driver, scheduler tick/tickless support, timeout/IRQ programming.
- **Risks**:
  - Bit naming ambiguity: `MTK_TIMER_IRQ_ENABLE` and `MTK_TIMER_ENABLE_BIT` both `BIT(0)` can confuse usage intent.
  - `MTK_TIMER_CLKSRC_BIT` composition and source constants require exact write semantics; mistakes can switch clock domain unexpectedly.
  - 64-bit timer read ordering (`CUR_L`/`CUR_H`) must be handled carefully in implementation for consistency.
- **Study notes**:
  - Inspect timer driver code for read-latch strategy and IRQ ack sequence.
  - Confirm whether all four `OSTIMER` channels are actively used or reserved by firmware/RTOS layers.

