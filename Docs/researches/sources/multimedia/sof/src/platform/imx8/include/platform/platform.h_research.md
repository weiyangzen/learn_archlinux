# Research: sources/multimedia/sof/src/platform/imx8/include/platform/platform.h

Source group: `group-025967-4a4b11d11df9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/src/platform/imx8/include/platform/platform.h`

**Purpose**
- i.MX8 platform configuration header for SOF, defining core platform constants (IRQs, memory/page sizes, stream limits, trace behavior) and platform panic signaling behavior.
- Enforces inclusion discipline: it must be included via `sof/platform.h` (`__SOF_PLATFORM_H__` gate).

**Important symbols / configuration**
- Clock/memory:
  - `PLATFORM_DEFAULT_CLOCK` = `CLK_CPU(0)`
  - `LPSRAM_SIZE` = `16384`
- IPC/scheduling:
  - `PLATFORM_IPC_INTERRUPT` = `7`
  - `PLATFORM_SCHEDULE_IRQ` = `IRQ_NUM_SOFTWARE0`
- Memory/page:
  - `HOST_PAGE_SIZE` = `4096`
  - `PLATFORM_PAGE_TABLE_SIZE` = `256`
- Stream capabilities:
  - `PLATFORM_MAX_CHANNELS` = `4`
  - `PLATFORM_MAX_STREAMS` = `5`
- DMA trace tuning:
  - `DMA_TRACE_LOCAL_SIZE` = `HOST_PAGE_SIZE`
  - `DMA_FLUSH_TRACE_SIZE` = `MAILBOX_TRACE_SIZE >> 2`
  - `DMA_TRACE_PERIOD` = `500000`
  - `DMA_TRACE_RESCHEDULE_TIME` = `100`
- Timing/defaults:
  - `PLATFORM_DEFAULT_DELAY` = `12`
- Panic path:
  - `SRAM_REG_FW_STATUS` = `0x4`
  - `platform_panic(uint32_t p)` writes status to mailbox SW reg, then triggers MU notification interrupt to application processor.

**Dependencies**
- Headers:
  - `<sof/drivers/mu.h>` for MU register/bit helpers and `imx_mu_xcr_rmw(...)`
  - `<sof/lib/mailbox.h>` for `mailbox_sw_reg_write(...)` and mailbox sizing macros
  - `<stddef.h>`, `<stdint.h>`
- Forward declarations:
  - `struct ll_schedule_domain;`
  - `struct timer;`
- External linker symbols:
  - `_module_init_start`, `_module_init_end`

**Integration role**
- Central platform contract for i.MX8-specific runtime behavior used by SOF core/platform code:
  - IRQ routing and scheduler IRQ identity
  - Host/DSP paging and trace buffering defaults
  - Panic reporting handshake from DSP firmware to host/AP via mailbox + MU interrupt
  - Declares platform idle entry hook: `platform_wait_for_interrupt(int level)`.

**Risks / constraints**
- Many hardcoded constants (interrupt IDs, channel/stream caps, SRAM status offset) are platform-fragile if SoC variants diverge.
- `platform_panic()` assumes mailbox + MU are operational in failure context; if either is unavailable, host-visible panic signaling may fail.
- Header inclusion is intentionally restricted; direct inclusion outside `sof/platform.h` breaks build (`#error` path).

**Study notes**
- Cross-check implementation/call sites of:
  - `platform_wait_for_interrupt(int level)` for power/latency behavior.
  - `platform_panic()` usage paths (panic/assert handlers).
- Verify how `MAILBOX_TRACE_SIZE` is defined on i.MX8 to interpret `DMA_FLUSH_TRACE_SIZE`.
- Compare these constants with other SOF platform headers to identify portability assumptions.

