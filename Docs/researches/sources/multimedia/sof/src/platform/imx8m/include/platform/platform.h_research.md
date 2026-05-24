# Research: sources/multimedia/sof/src/platform/imx8m/include/platform/platform.h

Source group: `group-025974-503c232f3cdf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/platform/imx8m/include/platform/platform.h`

### Purpose
Platform configuration header for SOF on i.MX8M. It defines platform-level constants and hooks used by core runtime code (clock defaults, IRQ IDs, memory/page sizing, stream limits, trace behavior, and idle/panic interfaces).

### Important symbols / configuration
- `PLATFORM_DEFAULT_CLOCK` = `CLK_CPU(0)`: default CPU clock selector.
- `LPSRAM_SIZE` = `16384`: local PSRAM size constant (unit implied by usage elsewhere).
- IPC:
  - `PLATFORM_IPC_INTERRUPT` = `7`
  - `PLATFORM_IPC_INTERRUPT_NAME` = `NULL`
- Memory/page:
  - `HOST_PAGE_SIZE` = `4096`
  - `PLATFORM_PAGE_TABLE_SIZE` = `256`
- Scheduling IRQ:
  - `PLATFORM_SCHEDULE_IRQ` = `IRQ_NUM_SOFTWARE0`
  - `PLATFORM_SCHEDULE_IRQ_NAME` = `NULL`
- Audio capabilities:
  - `PLATFORM_MAX_CHANNELS` = `8`
  - `PLATFORM_MAX_STREAMS` = `8`
- DMA trace tuning:
  - `DMA_TRACE_LOCAL_SIZE` = `HOST_PAGE_SIZE`
  - `DMA_FLUSH_TRACE_SIZE` = `(MAILBOX_TRACE_SIZE >> 2)`
  - `DMA_TRACE_PERIOD` = `500000`
  - `DMA_TRACE_RESCHEDULE_TIME` = `100`
- Timing:
  - `PLATFORM_DEFAULT_DELAY` = `12` cycles.
- Platform hooks:
  - `static inline void platform_panic(uint32_t p) {}` (no-op here)
  - `void platform_wait_for_interrupt(int level);` (implemented elsewhere)
- Module init range exported:
  - `_module_init_start`, `_module_init_end`

### Dependencies
- Includes:
  - `<rtos/clk.h>` for `CLK_CPU(...)`
  - `<sof/lib/mailbox.h>` for `MAILBOX_TRACE_SIZE`
  - `<stddef.h>`, `<stdint.h>`
- Forward declarations:
  - `struct ll_schedule_domain;`
  - `struct timer;`
- Relies on global include contract: only valid when `__SOF_PLATFORM_H__` is defined (enforced by preprocessor error).

### Integration role
Acts as the i.MX8M platform specialization consumed by generic SOF code via `sof/platform.h`. It binds architecture-independent subsystems (IPC, scheduler, DMA trace, pipelines) to platform-specific constants and hooks.

### Risks / caveats
- `platform_panic()` is empty: if no higher-level panic handling wraps this, platform-specific panic signaling is absent.
- Several numeric constants are hard-coded (`7`, `4096`, `256`, `500000`, etc.); mismatch with silicon/RTOS config could cause subtle runtime issues.
- `*_NAME` macros are `NULL`; diagnostics and IRQ naming visibility may be limited.
- Include-guard strategy depends on top-level include path discipline; direct include causes hard error by design.

### Study notes
- Verify where `platform_wait_for_interrupt()` is defined and how `level` maps to power states.
- Cross-check `PLATFORM_IPC_INTERRUPT` and `PLATFORM_SCHEDULE_IRQ` against i.MX8M interrupt map.
- Trace performance behavior depends on `DMA_TRACE_PERIOD` and `DMA_TRACE_RESCHEDULE_TIME`; review interaction with mailbox throughput and panic dump reliability.
- Confirm `LPSRAM_SIZE` units and consumers before using it in memory budgeting.

