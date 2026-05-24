# Research: sources/multimedia/sof/src/platform/amd/common/include/platform/drivers/idc.h

Source group: `group-025942-06b641023bce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/platform/amd/common/include/platform/drivers/idc.h`

### Purpose
Platform-specific AMD IDC shim header used only when included from RTOS IDC headers (`XTOS` or `Zephyr`). It provides minimal inline stubs so platform builds can satisfy IDC API references.

### Important Symbols / Configuration
- Include gate:
  - Requires `__XTOS_RTOS_IDC_H__` or `__ZEPHYR_RTOS_IDC_H__` to be defined.
  - Otherwise emits hard compile error:
    - `"This file shouldn't be included from outside of Zephyr/XTOS's rtos/idc.h"`.
- API stubs:
  - `static inline int idc_send_msg(struct idc_msg *msg, uint32_t mode) { return 0; }`
  - `static inline int idc_init(void) { return 0; }`
- Forward declaration:
  - `struct idc_msg;`
- Local include guard:
  - `__PLATFORM_DRIVERS_IDC_H__`

### Dependencies
- `<stdint.h>` for `uint32_t`.
- External definition of `struct idc_msg` expected from RTOS IDC context.
- Build/system macros from RTOS integration (`__XTOS_RTOS_IDC_H__`, `__ZEPHYR_RTOS_IDC_H__`).

### Integration Role
- Acts as a platform adapter layer under AMD common platform headers.
- Likely used where generic code expects IDC functions, but this platform path currently provides no-op behavior (always success).

### Risks
- Silent no-op semantics:
  - `idc_send_msg()` and `idc_init()` always return success (`0`) without performing work.
  - Can mask missing IDC wiring during bring-up/testing.
- Type completeness risk:
  - `struct idc_msg` is only forward-declared here; misuse requiring full definition in callers could fail elsewhere.
- Strict include-path enforcement:
  - Direct include from wrong context hard-fails compilation.

### Study Notes
- Verify where `platform/drivers/idc.h` is pulled in from Zephyr/XTOS `rtos/idc.h` wrappers.
- Confirm whether no-op return is intentional for this target (e.g., single-core/no IDC) or temporary placeholder.
- Cross-check call sites for assumptions that successful return implies message delivery/initialization.

