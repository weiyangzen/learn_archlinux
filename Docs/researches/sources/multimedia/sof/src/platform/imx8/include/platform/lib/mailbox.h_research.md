# Research: sources/multimedia/sof/src/platform/imx8/include/platform/lib/mailbox.h

Source group: `group-025969-c25708377cc8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/platform/imx8/include/platform/lib/clk.h`
- **Purpose:** i.MX8 platform clock-definition shim for SOF, exposing CPU clock defaults/limits and clock init entrypoint.
- **Important symbols/config:**
  - `CLK_CPU(x)` identity macro.
  - `CPU_DEFAULT_IDX=0`, `NUM_CLOCKS=1`, `NUM_CPU_FREQ=1` (single-clock/single-frequency model).
  - `CLK_DEFAULT_CPU_HZ` and `CLK_MAX_CPU_HZ` switch on `CONFIG_IMX8` (`666000000` vs `640000000`).
  - `platform_clock_init(struct sof *sof)`.
- **Dependencies:** `stdint.h`, forward decl `struct sof`; enforced include layering via `__SOF_LIB_CLK_H__`.
- **Integration role:** Supplies platform constants consumed by generic SOF clock code and startup init sequencing.
- **Risks:** Hard-coded single OPP/frequency means no DVFS headroom; wrong `CONFIG_IMX8` selection silently picks wrong CPU rate assumptions.
- **Study notes:** Confirm where `platform_clock_init` is implemented and whether runtime clock switching is intentionally unsupported.

### `sources/multimedia/sof/src/platform/imx8/include/platform/lib/cpu.h`
- **Purpose:** Minimal CPU topology definition for i.MX8 SOF platform.
- **Important symbols/config:** `PLATFORM_PRIMARY_CORE_ID=0`.
- **Dependencies:** Include-gate contract requires inclusion via `sof/lib/cpu.h`.
- **Integration role:** Gives common code a canonical boot core ID.
- **Risks:** No secondary-core metadata here; assumptions of uniprocessor behavior must hold across scheduler/IPC paths.
- **Study notes:** Cross-check with memory header comments (“IMX doesn’t support SMP”) for consistency.

### `sources/multimedia/sof/src/platform/imx8/include/platform/lib/dai.h`
- **Purpose:** Placeholder DAI platform header for i.MX8.
- **Important symbols/config:** None beyond guard macros.
- **Dependencies:** Include layering via `__SOF_LIB_DAI_H__`.
- **Integration role:** Satisfies platform header contract even when no i.MX8-specific DAI constants are needed here.
- **Risks:** Empty file can hide missing platform customizations if future DAI features assume per-platform definitions.
- **Study notes:** Track DAI specifics in other i.MX8 platform files/drivers; this file alone carries no functional config.

### `sources/multimedia/sof/src/platform/imx8/include/platform/lib/dma.h`
- **Purpose:** DMA platform constants and IRQ mapping helpers.
- **Important symbols/config:**
  - `PLATFORM_NUM_DMACS=2`, `PLATFORM_MAX_DMA_CHAN=32`.
  - DMA IDs: `DMA_ID_EDMA0=0`, `DMA_ID_HOST=1`.
  - `dma_chan_irq(dma, chan)` maps channel IRQ via `dma->plat_data.drv_plat_data` and `irqstr_get_sof_int(...)`.
  - `dma_chan_irq_name(dma, chan)` delegates to `dma_irq_name(dma)`.
- **Dependencies:** External `irqstr_get_sof_int`, `dma_irq_name`, and expected layout/type of `dma->plat_data.drv_plat_data`.
- **Integration role:** Bridges platform DMA metadata into common DMA engine/interrupt wiring.
- **Risks:** Cast to `(int *)` is type-fragile; bad `drv_plat_data` layout or channel bounds can cause invalid IRQ lookup.
- **Study notes:** Validate initialization path for `drv_plat_data` and bounds checks for `chan` in call sites.

### `sources/multimedia/sof/src/platform/imx8/include/platform/lib/mailbox.h`
- **Purpose:** Defines DSP/host mailbox regions (based on SRAM layout macros) and debug register write helper.
- **Important symbols/config:**
  - Region macros for DSP box, host box, debug, trace, exception, stream: `MAILBOX_*_{BASE,SIZE,OFFSET}` mapped from `SRAM_*`.
  - `mailbox_sw_reg_write(size_t offset, uint32_t src)` writes to `(MAILBOX_DEBUG_BASE + offset)` via volatile pointer.
- **Dependencies:** `sof/lib/memory.h` for `SRAM_*` macros, plus `stddef.h`, `stdint.h`.
- **Integration role:** Central mailbox address map used by IPC, tracing, debug, and exception paths.
- **Risks:** No bounds checking in `mailbox_sw_reg_write`; caller must ensure valid debug-region offset/alignment.
- **Study notes:** Verify mailbox partition sizes match host-side expectations and firmware linker/memory map.

### `sources/multimedia/sof/src/platform/imx8/include/platform/lib/memory.h`
- **Purpose:** Core i.MX8 memory map/config header: physical regions, mailbox layout, heap/stack sizing, cache/share semantics.
- **Important symbols/config:**
  - Address regions: IRAM/DRAM/SDRAM, MU, EDMA, ESAI, SAI, ELF-entry areas.
  - Mailbox carveout in `SDRAM1`: outbox/inbox/debug/except/stream/trace with cumulative `SOF_MAILBOX_SIZE`.
  - Heap config: system/runtime/buffer pools, block counts (`HEAP_RT_COUNT*`, `HEAP_SYS_RT_COUNT*`), derived `*_BASE`/`*_SIZE`.
  - Stack config from `CONFIG_SOF_STACK_SIZE`; `SOF_STACK_BASE/END`.
  - Cache/share behavior mostly identity/no-op (`host_to_local`, `cache_to_uncache`, `SHARED_DATA`), reflecting non-SMP assumptions.
  - API: `platform_init_memmap(struct sof *sof)`, `platform_shared_get`, `platform_rfree_prepare`.
- **Dependencies:** `rtos/cache.h` (`DCACHE_LINE_SIZE`), config macro `CONFIG_SOF_STACK_SIZE`, include contract `__SOF_LIB_MEMORY_H__`.
- **Integration role:** Foundational constants for allocator setup, IPC mailbox placement, linker/runtime memory assumptions, and platform abstraction behavior.
- **Risks:**
  - Heavy reliance on macro arithmetic; inconsistent size edits can silently overlap regions.
  - `HEAP_BUFFER_SIZE` depends on multiple totals and can underflow if config grows.
  - Identity cache/uncache macros assume memory attributes/platform behavior are correct elsewhere.
- **Study notes:**
  - Recompute derived sizes during config changes and compare against `SDRAM1_SIZE`.
  - Audit linker script and host IPC ABI for strict alignment with these constants.
  - Confirm non-SMP assumptions remain valid for all i.MX8 variants in this tree.

