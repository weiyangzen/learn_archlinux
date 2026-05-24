# Research: sources/multimedia/sof/src/platform/amd/renoir/include/platform/drivers/interrupt.h

Source group: `group-025955-868964e16d43`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/platform/amd/renoir/include/platform/drivers/interrupt.h`

### Purpose
Platform-specific interrupt definition header for AMD Renoir DSP (SOF on Tensilica). It provides IRQ IDs/masks, interrupt/timer level enums, and function declarations used by the platform interrupt driver layer.

### Important symbols / configuration
- Topology constants:
  - `PLATFORM_IRQ_HW_NUM 8`
  - `PLATFORM_IRQ_FIRST_CHILD PLATFORM_IRQ_HW_NUM`
  - `PLATFORM_IRQ_CHILDREN 0` (no child IRQ domain declared here)
- IRQ numbers (Tensilica-relative):
  - `IRQ_NUM_TIMER0=0`, `IRQ_NUM_SOFTWARE0=1`, `IRQ_NUM_EXT_LEVEL3=3`, `IRQ_NUM_EXT_LEVEL4=4`, `IRQ_NUM_EXT_LEVEL5=5`, `IRQ_NUM_TIMER1=6`
- IRQ masks:
  - `IRQ_MASK_*` all defined as `(1 << IRQ_NUM_*)`
- Host interrupt marker:
  - `HOST_TO_DSP_INTR 0x1`
- Utility macros:
  - `_XTSTR`, `XTSTR` stringification helpers
- Control flags:
  - `INTERRUPT_ENABLE 1`, `INTERRUPT_CLEAR 0`, `INTERRUPT_DISABLE 0`
- Enums:
  - `artos_interrupt_levels_t`: level3/4/5/nmi/max
  - `artos_timer_control_t`: disable/oneshot/periodic/max
- API declarations:
  - `acp_dsp_sw_intr_disable`, `acp_intr_route`, `acp_dsp_to_host_intr_trig`, `acp_ack_intr_from_host`, `acp_dsp_sw_intr_enable`, `acp_intr_enable`, `acp_intr_disable`

### Dependencies
- Includes:
  - `<rtos/bit.h>`
  - `<sof/lib/cpu.h>`
  - `<sof/lib/memory.h>`
- Include-guard policy:
  - Requires `__SOF_DRIVERS_INTERRUPT_H__` to be defined by the parent wrapper; otherwise emits `#error`.

### Integration role
Acts as the Renoir platform specialization under the generic SOF interrupt interface (`sof/drivers/interrupt.h`), supplying the platform IRQ numbering/masks and ACP interrupt control entry points used by low-level driver implementation.

### Risks / caveats
- Macro-value ambiguity: `INTERRUPT_CLEAR` and `INTERRUPT_DISABLE` are both `0`; safe only if callsites distinguish by API/semantic context.
- Bit-shift masks use plain `1 << n` (not `1U`/`BIT()`), which can be fragile if reused with wider IRQ spaces or signed contexts.
- Strong compile-time coupling to wrapper include order due to mandatory `__SOF_DRIVERS_INTERRUPT_H__`.

### Study notes
- Trace implementations of declared `acp_*` functions to map which hardware registers each operation touches (route/ack/trigger/enable flow).
- Compare this header with other SOF platform interrupt headers to spot shared abstractions vs Renoir-only behavior.
- Verify where `HOST_TO_DSP_INTR` is consumed to confirm interrupt handshake semantics.

