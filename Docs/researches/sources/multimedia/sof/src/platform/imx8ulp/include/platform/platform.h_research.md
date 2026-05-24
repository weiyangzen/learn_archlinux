# Research: sources/multimedia/sof/src/platform/imx8ulp/include/platform/platform.h

Source group: `group-025987-230ffc3f35d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/src/platform/imx8ulp/include/platform/platform.h`

**Purpose**
- Platform-specific SOF configuration header for i.MX8ULP.
- Defines core constants (IRQs, memory/page sizes, stream limits, trace timing) and exposes platform hooks/symbols needed by generic SOF code.
- Enforces inclusion discipline: intended to be included only through `sof/platform.h`.

**Important symbols / configuration**
- Clock/memory defaults:
  - `PLATFORM_DEFAULT_CLOCK` = `CLK_CPU(0)`
  - `LPSRAM_SIZE` = `16384`
- IPC/scheduling:
  - `PLATFORM_IPC_INTERRUPT` = `15`
  - `PLATFORM_SCHEDULE_IRQ` = `IRQ_NUM_SOFTWARE0`
- Host/page config:
  - `HOST_PAGE_SIZE` = `4096`
  - `PLATFORM_PAGE_TABLE_SIZE` = `256`
- Audio capability caps:
  - `PLATFORM_MAX_CHANNELS` = `4`
  - `PLATFORM_MAX_STREAMS` = `5`
- DMA trace behavior:
  - `DMA_TRACE_LOCAL_SIZE` = `HOST_PAGE_SIZE`
  - `DMA_FLUSH_TRACE_SIZE` = `MAILBOX_TRACE_SIZE >> 2`
  - `DMA_TRACE_PERIOD` = `500000`
  - `DMA_TRACE_RESCHEDULE_TIME` = `100`
- Panic/debug path:
  - `SRAM_REG_FW_STATUS` = `0x4`
  - `platform_panic(uint32_t p)` writes panic code via `mailbox_sw_reg_write()` and signals AP via MU register RMW.
- Declarations:
  - `void platform_wait_for_interrupt(int level);`
  - module init linker symbols: `_module_init_start`, `_module_init_end`.

**Dependencies**
- Headers: `sof/drivers/mu.h`, `sof/lib/mailbox.h`, plus std headers.
- Relies on MU register macros/functions (`imx_mu_xcr_rmw`, `IMX_MU_*`) and mailbox constants (`MAILBOX_TRACE_SIZE`).
- Forward declares `struct ll_schedule_domain`, `struct timer` (used elsewhere, not defined here).

**Integration role**
- Acts as the i.MX8ULP platform contract consumed by shared SOF subsystems (IPC, scheduler, tracing, panic/reporting, power idle hook).
- Links firmware fault signaling to host-visible mailbox + MU interrupt mechanism.

**Risks / caveats**
- Hardcoded limits (`MAX_STREAMS`, channels, IRQ IDs) can silently mismatch hardware/firmware evolution.
- `DMA_FLUSH_TRACE_SIZE` tied to mailbox sizing; mailbox layout changes could affect panic trace completeness.
- Include-guard gate (`#ifdef __SOF_PLATFORM_H__`) will fail direct includes; improper include paths trigger build errors.
- `platform_panic()` depends on MU/mailbox availability during fault states; partial hardware init could reduce observability.

**Study notes**
- Trace where `PLATFORM_*` macros are consumed (scheduler, IPC, DMA trace modules) to understand runtime impact.
- Verify MU GIR index (`...GIRn(..., 1)`) and `SRAM_REG_FW_STATUS` offset against i.MX8ULP platform docs.
- Check implementation of `platform_wait_for_interrupt()` for power/latency behavior at different interrupt levels.

