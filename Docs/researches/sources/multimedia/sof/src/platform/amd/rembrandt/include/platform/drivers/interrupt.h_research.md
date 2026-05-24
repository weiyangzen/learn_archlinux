# Research: sources/multimedia/sof/src/platform/amd/rembrandt/include/platform/drivers/interrupt.h

Source group: `group-025949-9597ac3b3ed6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/src/platform/amd/rembrandt/include/platform/drivers/interrupt.h`

**Purpose**
- Platform-specific interrupt definitions/API surface for AMD Rembrandt in SOF, scoped to Tensilica DSP IRQ layout.
- Provides numeric IRQ mapping, bit masks, control enums, and function prototypes for DSP<->host interrupt control/routing.

**Important symbols / configuration**
- Platform IRQ topology:
  - `PLATFORM_IRQ_HW_NUM` = `9`
  - `PLATFORM_IRQ_FIRST_CHILD` = `PLATFORM_IRQ_HW_NUM`
  - `PLATFORM_IRQ_CHILDREN` = `0` (no hierarchical child IRQ domains declared here)
- DSP IRQ number assignments:
  - `IRQ_NUM_TIMER0=0`, `IRQ_NUM_SOFTWARE0=1`, `IRQ_NUM_EXT_LEVEL3=3`, `IRQ_NUM_EXT_LEVEL4=4`, `IRQ_NUM_EXT_LEVEL5=5`, `IRQ_NUM_TIMER1=6`
- Bit masks:
  - `IRQ_MASK_*` macros derive by `(1 << IRQ_NUM_*)`
- Control/flags:
  - `INTERRUPT_ENABLE=1`, `INTERRUPT_DISABLE=0`, `INTERRUPT_CLEAR=0`
  - `HOST_TO_DSP_INTR=0x1`
- Enums:
  - `artos_interrupt_levels_t` (`acp_interrupt_level_3/4/5/nmi/max`)
  - `artos_timer_control_t` (`disable/oneshot/periodic/max`)
- API prototypes (implemented elsewhere):
  - `acp_dsp_sw_intr_disable/enable`
  - `acp_intr_route`, `acp_intr_enable/disable`
  - `acp_dsp_to_host_intr_trig`
  - `acp_ack_intr_from_host`

**Dependencies**
- Includes:
  - `<rtos/bit.h>`
  - `<sof/lib/cpu.h>`
  - `<sof/lib/memory.h>`
- Header inclusion contract:
  - Must be included via `sof/drivers/interrupt.h` (`#ifdef __SOF_DRIVERS_INTERRUPT_H__` gate), not directly from arbitrary code.

**Integration role**
- Acts as the Rembrandt platform backend contract under SOF’s generic interrupt layer.
- Supplies constants and function declarations that platform interrupt driver code and upper SOF interrupt abstractions rely on for routing and host/DSP signaling.

**Risks / caveats**
- Flag overlap: `INTERRUPT_DISABLE` and `INTERRUPT_CLEAR` are both `0`; misuse is possible if call sites rely on semantic distinction.
- Shift-mask macros assume IRQ numbers remain within integer bit width.
- Tight coupling to specific DSP IRQ numbering; portability to other AMD DSP generations requires separate headers.
- Inclusion-guard pattern is intentionally restrictive; direct include misuse will hard-fail build.

**Study notes**
- Trace implementations of declared `acp_*` functions to map actual register programming and interrupt flow.
- Verify where `HOST_TO_DSP_INTR` is consumed and whether additional host interrupt bits exist in adjacent platform files.
- Compare with other SOF platform interrupt headers to identify which parts are common abstraction vs. Rembrandt-specific mapping.

