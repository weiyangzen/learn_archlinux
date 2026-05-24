# Research: sources/multimedia/sof/src/platform/amd/acp_6_3/include/platform/drivers/interrupt.h

Source group: `group-025929-479220fd15ed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/platform/amd/acp_6_3/include/platform/drivers/interrupt.h`

### Purpose
Platform-specific interrupt interface for AMD ACP 6.3 in SOF, defining DSP IRQ IDs/masks, interrupt/timer level enums, and public prototypes for ACP interrupt control/routing/host signaling.

### Important symbols and configuration
- `PLATFORM_IRQ_HW_NUM 9`: platform-level hardware IRQ count hint.
- `PLATFORM_IRQ_FIRST_CHILD 5`, `PLATFORM_IRQ_CHILDREN 32`: likely IRQ-domain/child mapping constants.
- DSP IRQ numbers (Tensilica-relative):
  - `IRQ_NUM_TIMER0 0`, `IRQ_NUM_SOFTWARE0 1`, `IRQ_NUM_EXT_LEVEL3 3`, `IRQ_NUM_EXT_LEVEL4 4`, `IRQ_NUM_EXT_LEVEL5 5`, `IRQ_NUM_TIMER1 6`.
- Bitmask macros via `BIT()`:
  - `IRQ_MASK_*` for each IRQ number.
- `HOST_TO_DSP_INTR 0x1`: host->DSP software interrupt marker/bit.
- Utility stringify macros: `_XTSTR`, `XTSTR`.
- Control flags:
  - `INTERRUPT_ENABLE 1`, `INTERRUPT_DISABLE 0`, `INTERRUPT_CLEAR 0`.
- Enums:
  - `artos_interrupt_levels_t`: ACP interrupt levels 3/4/5/NMI.
  - `artos_timer_control_t`: disable/oneshot/periodic.
- Public API prototypes:
  - `acp_dsp_sw_intr_disable/enable`, `acp_intr_enable/disable`, `acp_intr_route`,
    `acp_dsp_to_host_intr_trig`, `acp_ack_intr_from_host`.

### Dependencies
- `<rtos/bit.h>` for `BIT()`.
- `<sof/lib/cpu.h>`, `<sof/lib/memory.h>` for platform/SOF low-level helpers (not directly used in this header body, but likely needed by inline/platform conventions).
- Inclusion contract enforced by outer guard:
  - Must be included through `sof/drivers/interrupt.h` (`__SOF_DRIVERS_INTERRUPT_H__` must be defined).

### Integration role
- Acts as ACP 6.3 backend contract under the common SOF interrupt driver abstraction.
- Consumers call these functions for:
  - global IRQ enable/disable,
  - host<->DSP interrupt signaling/ack,
  - platform routing setup.

### Risks / caveats
- `INTERRUPT_DISABLE` and `INTERRUPT_CLEAR` both equal `0`; semantic misuse is easy if call sites rely on value meaning instead of symbol name.
- Header is declaration-heavy; behavior/ordering requirements depend entirely on implementation elsewhere.
- Outer inclusion gate (`#ifdef __SOF_DRIVERS_INTERRUPT_H__`) is strict; direct include will hard-fail.
- Typedef names use `artos_*` prefix while file is ACP-specific; naming inconsistency may confuse maintenance.

### Study notes
- Trace implementations of declared APIs in ACP 6.3 platform driver sources to understand register-level side effects and required call order.
- Verify where `PLATFORM_IRQ_FIRST_CHILD`/`PLATFORM_IRQ_CHILDREN` are consumed (likely IRQ domain/dispatcher setup).
- Check whether timer/interrupt enums map directly to HW register fields or are internal abstraction values.

