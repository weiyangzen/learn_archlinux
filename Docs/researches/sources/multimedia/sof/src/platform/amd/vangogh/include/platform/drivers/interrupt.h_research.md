# Research: sources/multimedia/sof/src/platform/amd/vangogh/include/platform/drivers/interrupt.h

Source group: `group-025962-02bf70f923b7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/platform/amd/vangogh/include/platform/drivers/interrupt.h`

### Purpose
Platform-specific interrupt interface for AMD Vangogh in SOF, defining DSP IRQ numbering/masks and exposing ACP interrupt control APIs used by lower-level interrupt/runtime code.

### Important symbols and configuration
- Top-level include gating:
  - Requires `__SOF_DRIVERS_INTERRUPT_H__` to be defined first.
  - Emits error if included outside `sof/drivers/interrupt.h` umbrella path.
- Platform sizing:
  - `PLATFORM_IRQ_HW_NUM = 9`
  - `PLATFORM_IRQ_FIRST_CHILD = 5`
  - `PLATFORM_IRQ_CHILDREN = 32`
- DSP IRQ indices (Tensilica view):
  - `IRQ_NUM_TIMER0=0`, `IRQ_NUM_SOFTWARE0=1`, `IRQ_NUM_EXT_LEVEL3=3`, `IRQ_NUM_EXT_LEVEL4=4`, `IRQ_NUM_EXT_LEVEL5=5`, `IRQ_NUM_TIMER1=6`
- Bit masks (via `BIT()`):
  - `IRQ_MASK_*` for each IRQ number.
- Control/flag macros:
  - `HOST_TO_DSP_INTR=0x1`
  - `INTERRUPT_ENABLE=1`, `INTERRUPT_DISABLE=0`, `INTERRUPT_CLEAR=0`
- Enums:
  - `artos_interrupt_levels_t` (`level_3/4/5/nmi`)
  - `artos_timer_control_t` (`disable/oneshot/periodic`)
- Declared platform APIs:
  - `acp_dsp_sw_intr_disable/enable()`
  - `acp_intr_route()`
  - `acp_dsp_to_host_intr_trig()`
  - `acp_ack_intr_from_host()`
  - `acp_intr_enable/disable()`

### Dependencies
- `<rtos/bit.h>` for `BIT()`.
- `<sof/lib/cpu.h>`, `<sof/lib/memory.h>` included (not directly used in this header’s declarations, but likely expected by related platform code).

### Integration role
Acts as the Vangogh platform binding layer beneath generic SOF interrupt abstractions: maps hardware/DSP interrupt lines and provides ACP-specific interrupt routing, host↔DSP signaling, and global enable/disable entry points.

### Risks / caveats
- Include policy is strict; direct inclusion will hard-fail build.
- `INTERRUPT_CLEAR` and `INTERRUPT_DISABLE` both equal `0`; call-site semantics must be clear to avoid misuse.
- Hardware constants and IRQ mapping are platform-specific; incorrect reuse on other AMD DSP variants could break interrupt routing.
- `artos_*` naming suggests legacy or cross-RTOS carryover; may confuse maintainers if other code uses different naming conventions.

### Study notes
- Trace implementations of declared `acp_*` functions to identify actual register-level side effects and required call ordering.
- Compare this mapping with SoC interrupt controller docs and generic SOF interrupt driver expectations.
- Verify where `PLATFORM_IRQ_FIRST_CHILD` / `PLATFORM_IRQ_CHILDREN` are consumed (IRQ domain setup, child IRQ dispatch).

