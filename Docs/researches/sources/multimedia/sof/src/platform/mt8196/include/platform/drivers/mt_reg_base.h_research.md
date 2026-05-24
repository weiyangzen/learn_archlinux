# Research: sources/multimedia/sof/src/platform/mt8196/include/platform/drivers/mt_reg_base.h

Source group: `group-026052-41f05f86cb3a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/platform/mt8196/include/platform/drivers/idc.h`

- **Purpose**: Platform IDC shim for MT8196 that is only valid when included through RTOS IDC headers (`xtos` or `zephyr` paths).  
- **Important symbols/configuration**:
  - Include gate: `__XTOS_RTOS_IDC_H__ || __ZEPHYR_RTOS_IDC_H__`.
  - Stub APIs: `idc_send_msg(struct idc_msg *msg, uint32_t mode)` and `idc_init()` both return `0`.
  - Hard compile stop if included directly (`#error` branch).
- **Dependencies**: `stdint.h`; forward declaration `struct idc_msg` (real type expected elsewhere).
- **Integration role**: Satisfies platform IDC interface without implementing transport logic; likely a no-op backend for builds where IDC is handled differently or currently unused.
- **Risks**:
  - Silent success semantics (`return 0`) can hide missing IDC functionality.
  - Runtime behavior depends on other layers not expecting real message delivery.
- **Study notes**:
  - Verify where `idc_send_msg` callers assume side effects.
  - Check RTOS-specific `rtos/idc.h` for the true contract of `mode` and error codes.

---

### `sources/multimedia/sof/src/platform/mt8196/include/platform/drivers/intc.h`

- **Purpose**: Primary MT8196 interrupt-controller definition header: IRQ numbering, register addressing macros, group model, and config structs.
- **Important symbols/configuration**:
  - `enum IRQn_Type`: external interrupt IDs `0..58`, `IRQ_MAX_CHANNEL=59`, `NO_IRQ`.
  - Bit math helpers: `INTC_WORD`, `INTC_BIT`, `INTC_WORD_OFS`, `INTC_GROUP_OFS`.
  - Register offset macros built from `mt_reg_base.h` (`INTC_IRQ_STA/EN/POL/...`).
  - 16 interrupt groups (`INTC_GRP0..INTC_GRP15`) and Xtensa-level mappings (`INTC_GRPx_LEVEL` via `XCHAL_INT*`).
  - Data models: `intc_irq_desc_t`, `intc_desc_t`, wake config structs.
  - Extern maps/config: `grp_pri`, `irq2grp_map`, `grp2hifi_irq_map`; API: `intc_init()`.
  - Feature flags: `CFG_TICKLESS_SUPPORT`, `CFG_CORE_OFF_SUPPORT` expose wake tables.
- **Dependencies**: `rtos/bit.h`, `stdint.h`, `platform/drivers/mt_reg_base.h`, Xtensa `XCHAL_*` definitions from toolchain/arch headers.
- **Integration role**: Central contract shared by interrupt setup, masking/unmasking logic, power/tickless wake policy, and mapping from hardware IRQs to HiFi interrupt lines/groups.
- **Risks**:
  - Tight coupling to SoC register map and `XCHAL` constants; mismatch causes broken routing.
  - Array dimensions rely on `IRQ_MAX_CHANNEL`/`INTC_GRP_LEN`; off-by-one bugs can corrupt config.
  - Macro `INTC_BIT(irq)` uses `1 << ...` (signed literal) rather than `1U`; potential type/shift edge warnings.
- **Study notes**:
  - Trace where `irq2grp_map` and `grp2hifi_irq_map` are defined to confirm routing policy.
  - Confirm whether group priorities (`grp_pri`) are static or board/power-mode dependent.

---

### `sources/multimedia/sof/src/platform/mt8196/include/platform/drivers/interrupt.h`

- **Purpose**: Platform overlay for SOF generic interrupt driver, adding MT8196-specific IRQ counts, aliases, wake defaults, and control API declarations.
- **Important symbols/configuration**:
  - Include gate requires `__SOF_DRIVERS_INTERRUPT_H__`.
  - Platform sizing: `PLATFORM_IRQ_HW_NUM`, `PLATFORM_IRQ_FIRST_CHILD`, `PLATFORM_IRQ_CHILDREN`.
  - DSP outward IRQ mask: `MTK_DSP_OUT_IRQ_MASK`, grouped mailbox constants (`MTK_DSP_IRQ_MBOX0..4`).
  - Wake defaults: `DEFALUT_WAKEUP_SRC_MASK_BIT` (typo in name), `DEFAULT_WAKEUP_SRC_EN0_BIT`, `DEFAULT_WAKEUP_SRC_EN1_BIT`.
  - Alias mappings from generic names to core-0 IRQs (`IPC0_IRQn`, `DMA_IRQn`, `WAKEUP_SRC_IRQn`, etc.).
  - Control APIs: `mtk_irq_group_id`, `intc_irq_unmask/mask`, `intc_irq_enable/disable`.
- **Dependencies**: `stdint.h`, `platform/drivers/mt_reg_base.h`, `platform/drivers/intc.h`, and upstream SOF interrupt header contract.
- **Integration role**: Bridges SOF interrupt framework with MT8196 numbering/grouping and exposes platform functions used by runtime IRQ management.
- **Risks**:
  - Core-0 aliasing hardcoded; multi-core behavior may require careful separation elsewhere.
  - Spelling inconsistency (`DEFALUT...`) can propagate config mistakes.
  - Multiple “max” constants (`HIFI_IRQ_MAX_CHANNEL`, `MTK_MAX_IRQ_NUM`, grouped mailbox IDs) may confuse bounds handling.
- **Study notes**:
  - Inspect implementation of `mtk_irq_group_id()` to see whether grouped mailbox IDs (`59+`) are virtualized.
  - Validate users of wake-default macros during suspend/tickless initialization.

---

### `sources/multimedia/sof/src/platform/mt8196/include/platform/drivers/mt_reg_base.h`

- **Purpose**: MT8196 DSP memory-mapped register base/offset catalog for core control, INTC, timer, UART, mailbox, watchdog, wake and shared GPR registers.
- **Important symbols/configuration**:
  - Root base: `MTK_DSP_CFGREG_BASE = 0x1A000000`.
  - Large register families:
    - ADSP control/IRQ/DVFS/SPM/WDT/wakeup registers.
    - INTC block (`MTK_ADSP_INTC_BASE + offsets`).
    - GPR scratch regs `MTK_GPR_RW_REG0..29` (note comment: reg28 for tickless status).
    - Sub-block bases and sizes (`CKCTRL`, `OS_TIMER`, `UART0`, `BT_UART`, `BUS`).
    - Secure region + mailbox IRQ in.
    - Mailbox window macros parameterized by channel `x`.
- **Dependencies**: None (pure macro header), but consumed by most platform drivers.
- **Integration role**: Single source of truth for hardware addressing; all low-level drivers build register access macros on top of this file.
- **Risks**:
  - Any wrong constant affects all dependent drivers globally.
  - No type safety: raw arithmetic macros can be misused with wrong channel/index values.
  - Mixed naming conventions (e.g., secure/mailbox vs cfgreg) can obscure ownership boundaries.
- **Study notes**:
  - Cross-check against MT8196 TRM for offset correctness, especially INTC and mailbox windows.
  - Track which registers are core-specific vs shared to avoid SMP-side effects.

---

### `sources/multimedia/sof/src/platform/mt8196/include/platform/drivers/timer.h`

- **Purpose**: Register/mask definitions for MT8196 OS timers (per-timer 32-bit blocks and a 64-bit system timer view).
- **Important symbols/configuration**:
  - Timer IDs: `enum ostimer { OSTIMER0..OSTIMER3, NR_TMRS }`.
  - Per-instance register macros: `MTK_TIMER_CON/RST_VAL/CUR_VAL/IRQ_ACK(n)` with `0x10` stride.
  - Control bits: enable/IRQ enable/status/clear bits; clock source select masks/values (`26M`, `BCLK`, `PCLK`).
  - 64-bit timer regs: `MTK_OSTIMER_CON/CUR_L/CUR_H/TVAL/IRQ_ACK`, `MTK_OSTIMER_EN_BIT`.
- **Dependencies**: `rtos/bit.h` for `BIT()`, `platform/drivers/mt_reg_base.h` for base address.
- **Integration role**: Hardware contract for timer driver(s), scheduler ticks, and possibly tickless/timekeeping paths.
- **Risks**:
  - Bit naming implies overlap (`MTK_TIMER_ENABLE_BIT` and `MTK_TIMER_IRQ_ENABLE` both `BIT(0)`), easy to misread intent.
  - Clock source configuration must match system clock tree; wrong source breaks timing accuracy.
  - 64-bit read consistency depends on driver read sequence (not defined here).
- **Study notes**:
  - Inspect timer driver implementation for safe `CUR_H/CUR_L` sampling and IRQ ack semantics.
  - Confirm which timer instance is used for OS tick vs free-running counter.

