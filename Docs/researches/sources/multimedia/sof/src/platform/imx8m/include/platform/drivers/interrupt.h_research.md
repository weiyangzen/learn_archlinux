# Research: sources/multimedia/sof/src/platform/imx8m/include/platform/drivers/interrupt.h

Source group: `group-025975-095eb580238d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/platform/imx8m/include/platform/drivers/idc.h`

**Purpose**
- Platform IDC shim for i.MX8M that is only valid when included from RTOS IDC headers (`__XTOS_RTOS_IDC_H__` or `__ZEPHYR_RTOS_IDC_H__`).
- Provides no-op inline implementations to satisfy interface expectations on this platform/config path.

**Important symbols / configuration**
- Include gate: hard-fails with `#error` if included from outside expected RTOS wrappers.
- Forward declaration: `struct idc_msg`.
- API stubs:
  - `idc_send_msg(struct idc_msg *msg, uint32_t mode)` returns `0`.
  - `idc_init(void)` returns `0`.

**Dependencies**
- `<stdint.h>` only.
- Logical dependency on RTOS include layering (`rtos/idc.h` in XTOS/Zephyr trees) and shared `struct idc_msg` definition elsewhere.

**Integration role**
- Acts as a compatibility placeholder so common SOF code can compile/call IDC APIs even when no real IDC transport is implemented for this platform variant.

**Risks**
- Silent success semantics: callers may assume message delivery/init occurred when these are no-ops.
- Misuse outside intended include path triggers compile-time error (good safety, but can surprise during refactors).

**Study notes**
- Track where `idc_send_msg` return values are checked; this file can mask missing functionality.
- Compare with other platform `idc.h` implementations to identify expected real behavior.

---

## FILE: `sources/multimedia/sof/src/platform/imx8m/include/platform/drivers/interrupt.h`

**Purpose**
- i.MX8M platform interrupt mapping/config header layered under generic SOF interrupt driver (`__SOF_DRIVERS_INTERRUPT_H__` include contract).
- Defines IRQ numbers/masks by Xtensa interrupt level and IRQ_STEER-related constants/register layout.

**Important symbols / configuration**
- Conditional IRQ definitions by config:
  - `CONFIG_XT_INTERRUPT_LEVEL_1`: `IRQ_NUM_SOFTWARE0`, `IRQ_MASK_SOFTWARE0`.
  - `CONFIG_XT_INTERRUPT_LEVEL_2`: timer/MU/software1 plus `IRQSTR_DSP0..7` numbers and masks.
  - `CONFIG_XT_INTERRUPT_LEVEL_3`: `IRQ_NUM_TIMER1`, mask.
- Platform IRQ topology:
  - `PLATFORM_IRQ_HW_NUM = XCHAL_NUM_INTERRUPTS`.
  - `PLATFORM_IRQ_CHILDREN = 64`.
  - `PLATFORM_IRQ_FIRST_CHILD = 0` with commentary on i.MX8MP vs i.MX8QXP/QM numbering behavior.
- API declaration: `int irqstr_get_sof_int(int irqstr_int);`.
- IRQ_STEER MMIO definitions:
  - Base `IRQSTR_BASE_ADDR 0x30A80000`.
  - Register macros `IRQSTR_CH_MASK/SET/STATUS(n)`, master regs.
  - Capacity constants: reserved count, total IRQs (`192`), register count (`5`), per-line (`64`).

**Dependencies**
- `<rtos/bit.h>` for `BIT()`.
- Xtensa config/macros such as `CONFIG_XT_INTERRUPT_LEVEL_*`, `XCHAL_NUM_INTERRUPTS`.
- Downstream implementation of `irqstr_get_sof_int()` and low-level MMIO access code.

**Integration role**
- Central platform contract used by interrupt registration/enabling logic to translate hardware IRQ_STEER numbering into SOF logical interrupt IDs and to program mask/status registers.

**Risks**
- Numbering mismatch between hardware docs and SOF logical IDs can cause wrong interrupt routing if translation is bypassed.
- Config-dependent macros may disappear at compile time; code assuming always-present IRQ symbols can break.
- Hardcoded base/offset assumptions tie behavior tightly to SoC variant correctness.

**Study notes**
- Verify where `irqstr_get_sof_int()` is implemented and whether it accounts for reserved IRQ overlap per SoC.
- Cross-check uses of `IRQSTR_CH_*` macros for correct `n` indexing (0..4 register windows expected).
- Confirm that interrupt registration paths consistently use logical SOF IDs, not raw IRQ_STEER IDs.

