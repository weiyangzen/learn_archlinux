# Research: sources/multimedia/sof/src/platform/mt8195/include/platform/drivers/mt_reg_base.h

Source group: `group-026045-9673771f4121`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/platform/mt8195/include/platform/drivers/idc.h`
- **Purpose:** Platform IDC shim for MT8195 that satisfies the IDC API shape when included through RTOS IDC headers.
- **Important symbols/configuration:** `idc_send_msg()` and `idc_init()` are `static inline` no-ops returning `0`; `struct idc_msg` is only forward-declared.
- **Dependencies:** Requires include path through `__XTOS_RTOS_IDC_H__` or `__ZEPHYR_RTOS_IDC_H__`; includes `<stdint.h>`.
- **Integration role:** Prevents direct platform IDC implementation requirements by providing compile-time-compatible stubs.
- **Risks:** Silent success can mask missing inter-core communication behavior; callers may assume message delivery happened.
- **Study notes:** Trace where `idc_send_msg()` is called on MT8195 and confirm whether real IPC is intentionally disabled or handled elsewhere.

## `sources/multimedia/sof/src/platform/mt8195/include/platform/drivers/interrupt.h`
- **Purpose:** MT8195 interrupt mapping/config header bridging SOF generic interrupt layer to Xtensa/MediaTek IRQ layout.
- **Important symbols/configuration:**  
  `PLATFORM_IRQ_*` sizing; `IRQ_NUM_*` definitions behind `CONFIG_XT_INTERRUPT_LEVEL_1/2`; IRQ type flags (`EDGE/LEVEL`); packed IRQ encoding helpers (`INT_LEVEL`, `GET_INTERRUPT_ID`, `GET_INTLEVEL`); many `LX_*_IRQ_B` platform IRQ IDs; register aliases (`DSP_IRQ_*`, `RG_DSP_IRQ_*`); `mtk_get_irq_domain_id()` declaration.
- **Dependencies:** Must be included via `sof/drivers/interrupt.h` (`__SOF_DRIVERS_INTERRUPT_H__`); uses `<stdint.h>`, `mt_reg_base.h`, and external macros like `BIT`, `XCHAL_NUM_INTERRUPTS`, `IRQ_NUM_GROUP16/17`.
- **Integration role:** Supplies canonical IRQ numbers, level packing, and register addresses used by platform interrupt controller/dispatch code.
- **Risks:** Hardcoded IRQ IDs can drift from silicon/firmware revisions; compile-time config branches can produce mismatched masks; naming typos (`LEVEL_SHFIT`, `TIMTER`) reduce maintainability.
- **Study notes:** Review implementation of `mtk_get_irq_domain_id()` and dispatch path to verify how packed level/domain bits are decoded and masked.

## `sources/multimedia/sof/src/platform/mt8195/include/platform/drivers/mt_reg_base.h`
- **Purpose:** Central MMIO base/offset map for MT8195 DSP subsystem (DSPCFG, IRQ, timers, UART, WDT, mailbox, semaphores, debug regs).
- **Important symbols/configuration:**  
  Base regions (`MTK_DSP_*_BASE`, `*_SIZE`), large register address table (`MTK_DSP_*`), mailbox helpers (`MTK_DSP_MBOX_*`), watchdog keys/reload constants, timeout macro `MTK_WDT_LENGTH_TIMEOUT(n)`.
- **Dependencies:** None at header level; consumed by many platform drivers.
- **Integration role:** Single source of truth for physical register addresses used across interrupt, timer, mailbox, WDT, and low-level DSP control code.
- **Risks:** Pure macro addresses lack type safety/range checks; any mapping mismatch causes broad hardware failures; possible inconsistency: `MTK_TICKLESS_STATUS_REG` references `DSP_RESERVED_1` (not defined in this file) instead of the local naming pattern.
- **Study notes:** Cross-check addresses with MT8195 TRM and verify the `MTK_TICKLESS_STATUS_REG` symbol resolves correctly in build targets.

## `sources/multimedia/sof/src/platform/mt8195/include/platform/drivers/timer.h`
- **Purpose:** Register/bit definitions for MT8195 OSTIMER blocks and 64-bit system counter used by platform timing.
- **Important symbols/configuration:**  
  `enum ostimer` (`OSTIMER0..3`); per-instance register macros (`TIMER_CON`, `TIMER_RST_VAL`, `TIMER_CUR_VAL`, `TIMER_IRQ_ACK`); control bits and clock-source selection (`TIMER_CLK_SRC_*`, `TIMER_CLK_SRC_SHIFT`); global OSTIMER regs; system counter regs (`CNTCR`, `CNTCV_L/H`, etc.) and bits (`CNT_EN_BIT`, `CLKSRC_*`, `COMP_*`).
- **Dependencies:** `rtos/bit.h` for `BIT()`, and `mt_reg_base.h` for base addresses.
- **Integration role:** Hardware contract for timer driver/scheduler code (tick, timeout, possibly tickless/timekeeping).
- **Risks:** Macro-only interface can hide sequencing requirements; duplicate bit usage names (`TIMER_ENABLE_BIT` and `TIMER_IRQ_ENABLE` both bit 0) may confuse call sites; 64-bit counter reads need correct high/low ordering to avoid torn values.
- **Study notes:** Inspect timer driver implementation for clock source selection policy and safe read/write order for `CNTCV_H/L` and IRQ ack flow.

