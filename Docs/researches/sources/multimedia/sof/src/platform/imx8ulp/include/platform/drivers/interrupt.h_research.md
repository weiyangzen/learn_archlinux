# Research: sources/multimedia/sof/src/platform/imx8ulp/include/platform/drivers/interrupt.h

Source group: `group-025988-7ddc8bf77592`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/platform/imx8ulp/include/platform/drivers/idc.h`

**Purpose**
- Platform IDC shim for i.MX8ULP, only valid when included through RTOS IDC headers (`__XTOS_RTOS_IDC_H__` or `__ZEPHYR_RTOS_IDC_H__`).
- Provides minimal platform-facing IDC API surface without exposing implementation here.

**Important symbols / configuration**
- Include gate enforcement:
  - Accepts inclusion only if one of:
    - `__XTOS_RTOS_IDC_H__`
    - `__ZEPHYR_RTOS_IDC_H__`
  - Otherwise hard-fails with `#error`.
- `struct idc_msg;` forward declaration only.
- Inline stubs:
  - `idc_send_msg(struct idc_msg *msg, uint32_t mode) -> 0`
  - `idc_init(void) -> 0`
- Guard: `__PLATFORM_DRIVERS_IDC_H__`.

**Dependencies**
- `<stdint.h>` for `uint32_t`.
- Implicit dependency on RTOS-layer IDC definitions (actual `struct idc_msg` layout and real behavior elsewhere).

**Integration role**
- Acts as a platform compatibility placeholder so higher layers can compile when this platform does not provide active IDC behavior in this header.
- Keeps call sites API-compatible across RTOS variants.

**Risks**
- Silent no-op behavior: callers may think messaging/init succeeded because both return success (`0`).
- If code path expects real cross-core signaling, failures may manifest as missing functionality rather than explicit errors.
- Forward declaration limits compile-time type validation for message contents in this translation boundary.

**Study notes**
- Track where real IDC logic lives for i.MX8ULP (likely RTOS/common layer), since this file intentionally does not implement it.
- Audit call sites for assumptions that `idc_send_msg` performs actual transport on this platform.

---

## FILE: `sources/multimedia/sof/src/platform/imx8ulp/include/platform/drivers/interrupt.h`

**Purpose**
- i.MX8ULP platform interrupt mapping/constants for SOF, intended only via SOF interrupt driver umbrella include.

**Important symbols / configuration**
- Include gate enforcement:
  - Requires `__SOF_DRIVERS_INTERRUPT_H__`, else `#error`.
- IRQ numeric definitions:
  - `IRQ_DSP_SYS_NMI 0`
  - `IRQ_NUM_SOFTWARE0 1`
  - `IRQ_NUM_TIMER0 2`
  - `IRQ_NUM_TIMER1 3`
  - `IRQ_NUM_MU2 14`
  - `IRQ_NUM_MU3 15`
  - `IRQ_SAI5_NUM 23`
  - `IRQ_SAI6_NUM 24`
  - `IRQ_SAI7_NUM 25`
- Platform IRQ topology macros:
  - `PLATFORM_IRQ_HW_NUM XCHAL_NUM_INTERRUPTS`
  - `PLATFORM_IRQ_CHILDREN 0`
  - `PLATFORM_IRQ_FIRST_CHILD 0`
- Declares (not defines):
  - `int irqstr_get_sof_int(int irqstr_int);`
- Guard: `__PLATFORM_DRIVERS_INTERRUPT_H__`.

**Dependencies**
- `<rtos/bit.h>` (and indirectly Xtensa config for `XCHAL_NUM_INTERRUPTS`).
- SOF core interrupt header inclusion flow (`sof/drivers/interrupt.h`).

**Integration role**
- Supplies platform-specific IRQ IDs used by drivers/scheduler/ISR registration on i.MX8ULP.
- Signals no cascaded interrupt children in this platform config (`PLATFORM_IRQ_CHILDREN 0`).

**Risks**
- Hardcoded IRQ numbers must stay aligned with SoC reference/manual and firmware integration; mismatch causes incorrect ISR routing.
- `irqstr_get_sof_int` contract is opaque here; incorrect mapping implementation elsewhere can break interrupt steering.
- Strict include-gate means direct inclusion in ad hoc code will fail build.

**Study notes**
- Verify all defined IRQ IDs against current i.MX8ULP interrupt map and any board-level steering.
- Locate implementation of `irqstr_get_sof_int` to understand IRQ steering behavior and edge cases.

