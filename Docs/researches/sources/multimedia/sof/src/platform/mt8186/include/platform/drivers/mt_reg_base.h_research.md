# Research: sources/multimedia/sof/src/platform/mt8186/include/platform/drivers/mt_reg_base.h

Source group: `group-026031-0e1f8ea9cfab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/platform/mt8186/include/platform/drivers/idc.h`

**Purpose**
- Platform IDC shim for MT8186, intentionally only includable via RTOS IDC headers (`__XTOS_RTOS_IDC_H__` or `__ZEPHYR_RTOS_IDC_H__`).
- Provides no-op inline platform hooks so generic IDC call sites can compile on this platform.

**Important symbols/config**
- Include gate: errors out if included directly outside RTOS IDC context.
- `idc_send_msg(struct idc_msg *msg, uint32_t mode)` returns `0`.
- `idc_init(void)` returns `0`.

**Dependencies**
- `stdint.h`
- Forward declaration `struct idc_msg` (type is defined elsewhere in RTOS/IDC layer).

**Integration role**
- Acts as a stub compatibility layer between common SOF IDC API and MT8186 platform code.
- Indicates platform likely does not implement a dedicated IDC transport in this header path.

**Risks**
- Silent success behavior can mask missing IDC functionality at runtime.
- Callers may assume message delivery/init happened when it did not.

**Study notes**
- Check where `idc_send_msg` return value is trusted.
- Verify whether MT8186 uses mailbox/interrupt paths instead of IDC and whether this stub is expected.

---

### `sources/multimedia/sof/src/platform/mt8186/include/platform/drivers/interrupt.h`

**Purpose**
- Defines MT8186 DSP interrupt numbering, limits, and grouped-mailbox IRQ mapping for SOF interrupt subsystem.

**Important symbols/config**
- Include guard tied to `__SOF_DRIVERS_INTERRUPT_H__` (must be included through common interrupt header).
- Platform IRQ topology:
  - `PLATFORM_IRQ_HW_NUM = XCHAL_NUM_INTERRUPTS`
  - `PLATFORM_IRQ_FIRST_CHILD = PLATFORM_IRQ_HW_NUM`
  - `PLATFORM_IRQ_CHILDREN = 32`
- Output mask: `MTK_DSP_OUT_IRQ_MASK = 0x3FF`.
- IRQ IDs `0..31` (UART, SPM, MAILBOX, timers, WDT, NMI, SW, etc.), `MTK_MAX_IRQ_NUM = 32`.
- Grouped mailbox logical IRQs `32..36` (`MTK_DSP_IRQ_MBOX0..4`), `MTK_DSP_MBOX_MASK = 0xF`.
- API declaration: `int mtk_irq_group_id(uint32_t irq);`.

**Dependencies**
- `stdint.h`
- `platform/drivers/mt_reg_base.h`
- Xtensa config macro `XCHAL_NUM_INTERRUPTS` expected from toolchain/platform headers.

**Integration role**
- Central mapping contract used by interrupt controller code and mailbox IRQ demux logic.
- Bridges hardware IRQ lines and SOF logical child IRQ handling.

**Risks**
- Hardcoded numeric map must stay synchronized with silicon/TRM and firmware ISR table.
- `MTK_DSP_MBOX_MASK` (`0xF`) vs five mailbox IRQ defines (`MBOX0..4`) suggests potential off-by-one/coverage ambiguity.

**Study notes**
- Locate `mtk_irq_group_id` implementation and confirm mailbox grouping semantics.
- Cross-check `MTK_DSP_OUT_IRQ_MASK` usage with register definitions in `mt_reg_base.h`.

---

### `sources/multimedia/sof/src/platform/mt8186/include/platform/drivers/mt_reg_base.h`

**Purpose**
- Defines MT8186 memory-mapped register base addresses, region sizes, and key register offsets for DSP control, clocks, IRQ, watchdog, mailbox, and timers.

**Important symbols/config**
- Base regions: `TOPCKGEN`, `APMIXDSYS`, `DSP_CFGREG/CKCTRL/OS_TIMER/UART/TIMER/BUS/AFE`.
- DSP control/IRQ registers: `MTK_ADSP_IRQ_STATUS`, `MTK_ADSP_IRQ_MASK`, `MTK_ADSP_IRQ_EN`, SW interrupt set/clear, wakeup, semaphore, debug, WDT, etc.
- Shared/GPR register block `MTK_GPR_RW_REG0..29` (note comment on `REG28` tickless status).
- Clock/pll registers: `MTK_ADSPPLL_CON*`, `MTK_CLK_CFG_*` and set/clear/update regs.
- Mailbox register macros parameterized by channel index `x`:
  - `MTK_ADSP_MBOX_REG_BASE(x)`
  - IN/OUT command and clear registers.

**Dependencies**
- No includes; pure macro definition header.
- Consumed by many platform drivers (interrupt, timer, mailbox, clock/power).

**Integration role**
- Canonical hardware address map for low-level MMIO accesses across MT8186 SOF platform.
- Enables consistent register access composition by driver headers and source modules.

**Risks**
- Any incorrect constant causes direct MMIO misaddressing (high impact).
- `MTK_ADSP_MBOX_REG_SIZE` as fixed `0x5000` plus per-channel `0x1000` arithmetic needs consistency with actual channel count/address space.
- Lacks typed wrappers; correctness depends on external read/write helpers and call-site discipline.

**Study notes**
- Verify against MT8186 TRM and downstream kernel definitions for drift.
- Track all write paths to IRQ/clock/WDT regs for ordering/barrier requirements.

---

### `sources/multimedia/sof/src/platform/mt8186/include/platform/drivers/timer.h`

**Purpose**
- Declares MT8186 DSP timer register macros and bitfields for per-timer OSTIMER blocks and platform 64-bit system timer.

**Important symbols/config**
- `enum ostimer { OSTIMER0..OSTIMER3, NR_TMRS }`.
- Per-timer registers parameterized by `n`:
  - `MTK_TIMER_CON/RST_VAL/CUR_VAL/IRQ_ACK`.
- Control bits:
  - `MTK_TIMER_ENABLE_BIT`, `MTK_TIMER_IRQ_ENABLE`, `MTK_TIMER_IRQ_STA`, `MTK_TIMER_IRQ_CLEAR`.
  - Clock source fields: `MTK_TIMER_CLKSRC_BIT`, `MTK_TIMER_CLK_SRC_OFFSET`, `CLK_26M`, `BCLK`, `PCLK`.
- 64-bit system timer registers:
  - `MTK_OSTIMER_CON/INIT_L/INIT_H/CUR_L/CUR_H/TVAL/IRQ_ACK`.
  - Enable bit `MTK_OSTIMER_EN_BIT`.

**Dependencies**
- `rtos/bit.h` for `BIT()`.
- `platform/drivers/mt_reg_base.h` for `MTK_DSP_OS_TIMER_BASE`.

**Integration role**
- Hardware definition layer used by timer driver/clocksource code for scheduling, tick/tickless timing, and timer IRQ handling.

**Risks**
- Mixed use of `BIT(4)` in both status/clock-source domains requires careful register-context handling.
- Macro-only API provides no validation for timer index `n` bounds (`NR_TMRS` must be enforced by callers).

**Study notes**
- Check implementation code for atomic read of 64-bit current value (`CUR_H/CUR_L` ordering).
- Confirm clock-source selection assumptions (26M/BCLK/PCLK) match power/perf modes.

