# Research: sources/multimedia/sof/src/platform/amd/acp_7_0/include/platform/drivers/interrupt.h

Source group: `group-025937-fd4d3628ac65`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/platform/amd/acp_7_0/include/platform/drivers/interrupt.h`

**Purpose**
Defines AMD ACP 7.0 platform-specific interrupt constants, interrupt-level/timer-control enums, and interrupt control API declarations used by SOF’s interrupt driver layer on Tensilica DSP.

**Important symbols / configuration**
- `PLATFORM_IRQ_HW_NUM` = `9`: platform IRQ hardware count.
- `PLATFORM_IRQ_FIRST_CHILD` = `5`, `PLATFORM_IRQ_CHILDREN` = `32`: child IRQ routing/indexing layout.
- IRQ IDs (Tensilica view):
- `IRQ_NUM_TIMER0`=`0`, `IRQ_NUM_SOFTWARE0`=`1`, `IRQ_NUM_EXT_LEVEL3`=`3`, `IRQ_NUM_EXT_LEVEL4`=`4`, `IRQ_NUM_EXT_LEVEL5`=`5`, `IRQ_NUM_TIMER1`=`6`.
- Bitmask macros:
- `IRQ_MASK_*` built via `BIT(...)` from `<rtos/bit.h>`.
- Flags:
- `INTERRUPT_ENABLE`=`1`, `INTERRUPT_DISABLE`=`0`, `INTERRUPT_CLEAR`=`0` (shared numeric value for two semantic actions).
- `HOST_TO_DSP_INTR`=`0x1`: host-to-DSP interrupt marker.
- Enums:
- `artos_interrupt_levels_t`: level3/4/5/nmi ordering.
- `artos_timer_control_t`: disable/oneshot/periodic timer modes.
- API declarations:
- `acp_dsp_sw_intr_disable`, `acp_dsp_sw_intr_enable`, `acp_intr_enable`, `acp_intr_disable`, `acp_intr_route`, `acp_dsp_to_host_intr_trig`, `acp_ack_intr_from_host`.

**Dependencies**
- `<rtos/bit.h>` for `BIT`.
- `<sof/lib/cpu.h>`, `<sof/lib/memory.h>` likely for low-level register/CPU interaction in corresponding implementation.
- Inclusion is gated by `__SOF_DRIVERS_INTERRUPT_H__`, forcing use through higher-level SOF interrupt header.

**Integration role**
Acts as the ACP 7.0 backend contract for generic SOF interrupt code: maps generic operations to ACP/Tensilica IRQ numbers, masks, and control function entry points.

**Risks / gotchas**
- Leading preprocessor check is `#ifdef __SOF_DRIVERS_INTERRUPT_H__`; direct includes fail intentionally, but this is easy to trip in refactors.
- `INTERRUPT_DISABLE` and `INTERRUPT_CLEAR` both `0`: safe only if call sites distinguish by context/API, otherwise semantic confusion risk.
- Numeric IRQ mappings are architecture-specific; reuse across variants without audit can break interrupt routing.
- Typedef names use `artos_*` prefix while file/platform is ACP; naming inconsistency may hinder grep-based maintenance.

**Study notes**
- Pair this header with its `.c` implementation to document exact register writes and routing path.
- Trace where `acp_intr_route()` is called during boot/init to understand interrupt topology setup timing.
- Verify host/DSP handshake flow by following `acp_dsp_to_host_intr_trig()` and `acp_ack_intr_from_host()` call chains.

