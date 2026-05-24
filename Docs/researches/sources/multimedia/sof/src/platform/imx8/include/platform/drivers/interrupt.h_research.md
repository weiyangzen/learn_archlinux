# Research: sources/multimedia/sof/src/platform/imx8/include/platform/drivers/interrupt.h

Source group: `group-025968-349407e2fcdd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/platform/imx8/include/platform/drivers/idc.h`

**Purpose**
- Platform shim for IDC (inter-core/device communication) on i.MX8, but only when included through RTOS IDC headers.
- Provides minimal inline stubs (`idc_send_msg`, `idc_init`) that return success (`0`), effectively a no-op implementation.

**Important symbols / configuration**
- Inclusion gate: requires `__XTOS_RTOS_IDC_H__` or `__ZEPHYR_RTOS_IDC_H__`; otherwise hard compile error.
- API surface:
  - `int idc_send_msg(struct idc_msg *msg, uint32_t mode)` → always `0`
  - `int idc_init(void)` → always `0`
- Forward declaration only: `struct idc_msg;` (type owned elsewhere).

**Dependencies**
- `#include <stdint.h>`
- Depends on RTOS-owned include flow and definition of `struct idc_msg` in upstream IDC headers.

**Integration role**
- Satisfies platform driver interface expected by common SOF/RTOS code without enabling real IDC behavior on this path.
- Lets builds link/compile while deferring true messaging behavior to other platforms or layers.

**Risks**
- Silent no-op: callers may assume IPC happened successfully because return code is success.
- Easy to miss functional gaps in testing if no assertions/telemetry validate real IDC delivery.

**Study notes**
- Trace callsites of `idc_send_msg` to confirm whether this platform is intended to run without IDC or if this is temporary scaffolding.
- Check RTOS `rtos/idc.h` for expected semantics (sync/async, failure codes) to assess mismatch risk.

---

### `sources/multimedia/sof/src/platform/imx8/include/platform/drivers/interrupt.h`

**Purpose**
- i.MX8 platform interrupt mapping/config header for SOF, defining IRQ numbers/masks, IRQ_STEER register layout, and platform IRQ topology constants.

**Important symbols / configuration**
- Inclusion gate: must come from `sof/drivers/interrupt.h` (`__SOF_DRIVERS_INTERRUPT_H__`) or compile error.
- IRQ definitions are conditional by Xtensa interrupt level configs:
  - `CONFIG_XT_INTERRUPT_LEVEL_1`: `IRQ_NUM_SOFTWARE0`, mask.
  - `CONFIG_XT_INTERRUPT_LEVEL_2`: timer/MU/software1 and `IRQSTR_DSP0..7`, masks.
  - `CONFIG_XT_INTERRUPT_LEVEL_3`: `IRQ_NUM_TIMER1`, mask.
- Platform topology:
  - `PLATFORM_IRQ_HW_NUM = XCHAL_NUM_INTERRUPTS`
  - `PLATFORM_IRQ_CHILDREN = 64`
  - `PLATFORM_IRQ_FIRST_CHILD = 0`
- IRQ_STEER conversion API declaration:
  - `int irqstr_get_sof_int(int irqstr_int);`
- SoC base address selection:
  - `CONFIG_IMX8` → `0x510A0000`
  - `CONFIG_IMX8X` → `0x51080000`
  - otherwise compile error.
- IRQ_STEER register/geometry constants:
  - `IRQSTR_CH_MASK/SET/STATUS(n)` with reversed index mapping `(15 - n)`
  - 512 total IRQs, 16 registers, 64 per line, 32 reserved.

**Dependencies**
- `#include <rtos/bit.h>` for `BIT()`.
- `XCHAL_NUM_INTERRUPTS` from Xtensa/chip headers.
- Build-time SoC and interrupt-level Kconfig symbols.

**Integration role**
- Central platform contract used by interrupt controller/driver logic for:
  - hardware IRQ numbering and mask generation,
  - shared IRQ_STEER demux mapping into SOF logical interrupts,
  - MMIO access offsets for masking/status reads.

**Risks**
- Wrong `CONFIG_IMX8` vs `CONFIG_IMX8X` picks wrong MMIO base, causing invalid register access.
- Conditional IRQ definitions can produce missing symbols if code assumes a level not enabled.
- Non-intuitive reversed register indexing (`15 - n`) is error-prone for maintenance.
- Reserved/valid IRQ range handling must be correct to avoid spurious enable/ack behavior.

**Study notes**
- Inspect implementation of `irqstr_get_sof_int()` for exact logical-number mapping and bounds checks.
- Cross-check IRQ numbers (`MU`, `IRQSTR_DSP*`) against i.MX8 reference manual and board DTS/firmware config.
- Verify consumers correctly use `PLATFORM_IRQ_CHILDREN=64` for cascaded controller setup.

