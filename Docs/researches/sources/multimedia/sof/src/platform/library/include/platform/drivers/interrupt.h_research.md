# Research: sources/multimedia/sof/src/platform/library/include/platform/drivers/interrupt.h

Source group: `group-026016-db0d320ccebf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/src/platform/library/include/platform/drivers/idc.h`

- **Purpose**: Platform-library IDC shim for Zephyr/XTOS paths; provides inline no-op implementations so callers can compile even when real IDC transport is absent in this platform layer.
- **Important symbols/configuration**:
  - `idc_send_msg(struct idc_msg *msg, uint32_t mode)` returns `0`.
  - `idc_process_msg_queue(void)` empty.
  - `idc_init(void)` and `idc_restore(void)` return `0`.
  - Inclusion is gated by `__POSIX_RTOS_IDC_H__`; otherwise hard error.
- **Dependencies**:
  - `<stdint.h>` for `uint32_t`.
  - Forward declaration `struct idc_msg` (real layout must come from higher-level IDC header).
- **Integration role**: Acts as platform override behind `rtos/idc.h` include flow; keeps common code linkable on this target by satisfying IDC API symbols inline.
- **Risks**:
  - Silent success/no-op behavior can mask missing inter-core signaling during runtime validation.
  - Callers may assume message delivery happened because return code is always success.
- **Study notes**:
  - Confirm where `__POSIX_RTOS_IDC_H__` is defined and which builds select this stub vs real IDC backend.
  - Trace callsites that depend on side effects from `idc_process_msg_queue()`.

### FILE: `sources/multimedia/sof/src/platform/library/include/platform/drivers/interrupt.h`

- **Purpose**: Defines platform IRQ numbers and bitmasks for this library target, mirroring SOF interrupt API expectations.
- **Important symbols/configuration**:
  - IRQ IDs such as `IRQ_NUM_SOFTWARE0=0`, timers, external IRQs (`EXT_IA`, `EXT_PMC`, `EXT_DMAC*`, `EXT_SSP*`), and `IRQ_NUM_NMI=20`.
  - Bitmask macros `IRQ_MASK_*` built as `(1 << IRQ_NUM_*)`.
  - Inclusion is gated by `__SOF_DRIVERS_INTERRUPT_H__`; direct include triggers error.
- **Dependencies**: No includes; pure macro header dependent on upstream include contract.
- **Integration role**: Supplies platform-specific numeric mapping consumed by generic interrupt control/registration code via `sof/drivers/interrupt.h`.
- **Risks**:
  - Hardcoded mapping is SoC/platform-specific; wrong reuse across targets causes incorrect IRQ routing.
  - Shift-based masks assume IRQ IDs fit word width; currently safe here but fragile if expanded without type widening.
  - No `IRQ_MASK_NMI` macro despite `IRQ_NUM_NMI` existing; likely intentional but worth confirming.
- **Study notes**:
  - Cross-check these IRQ numbers against DSP/TRM interrupt matrix for this platform.
  - Identify users of each `IRQ_MASK_*` to verify no stale/unused entries.

### FILE: `sources/multimedia/sof/src/platform/library/include/platform/drivers/pmc.h`

- **Purpose**: Declares platform PMC IPC interface used by SOF power-management communication paths.
- **Important symbols/configuration**:
  - `platform_ipc_pmc_init(void)`
  - `ipc_pmc_send_msg(uint32_t message)`
  - `pmc_process_msg_queue(void)`
  - Include gate `__SOF_DRIVERS_PMC_H__` enforces inclusion through canonical driver header.
- **Dependencies**: `<stdint.h>` for `uint32_t`; implementation must be provided elsewhere.
- **Integration role**: Platform-facing contract for PMC message initialization/send/queue handling, likely used by IPC and power state coordination code.
- **Risks**:
  - Header-only declarations with no local defaults mean link-time failure if platform implementation is missing.
  - Message format is opaque here (`uint32_t` only), so semantic mismatches can occur across producer/consumer sides.
- **Study notes**:
  - Locate implementation file(s) to document message encoding and queue semantics.
  - Verify whether return codes follow SOF-wide error conventions or platform-specific ones.

