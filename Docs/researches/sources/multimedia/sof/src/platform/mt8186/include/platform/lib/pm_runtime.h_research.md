# Research: sources/multimedia/sof/src/platform/mt8186/include/platform/lib/pm_runtime.h

Source group: `group-026032-4cd3598fc0b3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/platform/mt8186/include/platform/lib/clk.h`
- **Purpose:** MT8186 platform clock definitions for SOF: CPU frequency limits, ADSP clock source selectors, PLL control bits, and clock init hook.
- **Important symbols/config:**
  - `CLK_DEFAULT_CPU_HZ` = 26 MHz, `CLK_MAX_CPU_HZ` = 300 MHz (comment notes vcore check above 300 MHz).
  - Clock topology constants (`NUM_CLOCKS=1`, `NUM_CPU_FREQ=3`, `ADSP_HW_DSP_CLK` enum with 26M/300M/400M).
  - Register-field macros for ADSP core clock and bus clock selection (`MTK_CLK_CFG_11`, `MTK_CLK_CFG_15` bitfields/masks/offsets).
  - PLL control and ratio values (`MTK_PLL_BASE_EN`, `MTK_PLL_DIV_RATIO_300M`, `...400M`).
  - API: `platform_clock_init(struct sof *sof)`.
- **Dependencies:** `stdint.h`; `BIT()` macro expected from broader SOF headers; `struct sof` forward declaration.
- **Integration role:** Platform-specialized backend consumed via generic `sof/lib/clk.h`; likely used by clock/power bring-up and frequency switching paths.
- **Risks:** Hardcoded PLL ratios/clock mux values are SoC-specific and fragile if reused across variants; mismatch with silicon/PMIC constraints can cause instability.
- **Study notes:** Trace `platform_clock_init()` implementation and callers to confirm runtime transitions and any voltage-scaling coordination.

### `sources/multimedia/sof/src/platform/mt8186/include/platform/lib/cpu.h`
- **Purpose:** Minimal CPU platform metadata.
- **Important symbols/config:** `PLATFORM_PRIMARY_CORE_ID 0`.
- **Dependencies:** None beyond inclusion through `sof/lib/cpu.h`.
- **Integration role:** Provides core-ID constant to generic scheduler/boot logic.
- **Risks:** Assumes single primary core mapping; if future SMP variant exists, this header alone is insufficient.
- **Study notes:** Check whether MT8186 build enables SMP anywhere else; this file suggests single-core assumptions.

### `sources/multimedia/sof/src/platform/mt8186/include/platform/lib/dai.h`
- **Purpose:** Platform DAI header placeholder.
- **Important symbols/config:** None defined.
- **Dependencies:** Include-order guard via `__SOF_LIB_DAI_H__`.
- **Integration role:** Satisfies platform header contract even when no MT8186-specific DAI macros are needed here.
- **Risks:** Easy to overlook if DAI-specific constants are later required; additions may be scattered elsewhere.
- **Study notes:** Locate MT8186 DAI configuration in other headers/source (`ipc`, `topology`, or driver files).

### `sources/multimedia/sof/src/platform/mt8186/include/platform/lib/dma.h`
- **Purpose:** MT8186 DMA platform constants and irq helper mappings.
- **Important symbols/config:**
  - `PLATFORM_NUM_DMACS 2`, `PLATFORM_MAX_DMA_CHAN 32`.
  - DMA IDs: `DMA_ID_AFE_MEMIF=0`, `DMA_ID_HOST=1`.
  - `dma_chan_irq()` and `dma_chan_irq_name()` map channel IRQ lookup to controller-level IRQ (`dma_irq(dma)`).
- **Dependencies:** Expects generic DMA API to provide `dma_irq()`/`dma_irq_name()`.
- **Integration role:** Connects SOF DMA framework to MT8186 DMA instance indexing and interrupt model.
- **Risks:** Channel-agnostic IRQ macros imply shared IRQ handling; incorrect assumptions in per-channel logic could break interrupt routing/debugging.
- **Study notes:** Verify DMA driver actually uses shared IRQ per controller and how channel demux is performed.

### `sources/multimedia/sof/src/platform/mt8186/include/platform/lib/mailbox.h`
- **Purpose:** Defines MT8186 mailbox region mapping (outbox/inbox/debug/exception/stream/trace) and host-IRQ trigger interface.
- **Important symbols/config:**
  - Mailbox size/base/offset macros alias SRAM region macros from platform memory header.
  - `mailbox_sw_reg_write(offset, src)` writes to `MAILBOX_DEBUG_BASE + offset`.
  - IPI operation codes: `ADSP_IPI_OP_REQ`, `ADSP_IPI_OP_RSP`.
  - APIs: `trigger_irq_to_host_req()`, `trigger_irq_to_host_rsp()`.
- **Dependencies:** `sof/lib/memory.h`, `stddef.h`, `stdint.h`; relies on shared SRAM layout definitions.
- **Integration role:** Central contract between DSP firmware and host for IPC payloads, debug data, exception data, and trace windows.
- **Risks:** No bounds check in `mailbox_sw_reg_write`; incorrect offsets can corrupt adjacent mailbox regions. Region size drift versus host driver expectations is high-impact.
- **Study notes:** Cross-check mailbox offsets with host-side driver ABI and linker/runtime placement.

### `sources/multimedia/sof/src/platform/mt8186/include/platform/lib/memory.h`
- **Purpose:** Full MT8186 memory map and heap/stack/mailbox layout for SOF firmware.
- **Important symbols/config:**
  - Physical regions: `SRAM_BASE/SIZE`, `DRAM_BASE`, `DRAM0_SIZE`, `MAILBOX_BASE`.
  - ELF metadata placement: UUID/log/manifest bases and sizes.
  - Mailbox subregions (`SRAM_OUTBOX/INBOX/DEBUG/EXCEPT/STREAM/TRACE`) and aggregate `SOF_MAILBOX_SIZE`.
  - Heap partitioning:
    - System heap: `HEAP_SYSTEM_BASE/SIZE`.
    - System runtime heap: `HEAP_SYS_RUNTIME_SIZE` from bucket counts.
    - Runtime heap: `HEAP_RUNTIME_SIZE` from bucket counts.
    - Buffer heap: residual DRAM formula (`HEAP_BUFFER_SIZE`).
  - Stack: `SOF_STACK_BASE/END`, size from `CONFIG_SOF_STACK_SIZE`.
  - Non-SMP behavior: `SHARED_DATA` no-op, cache/uncache transforms are identity, shared sync helpers are no-op.
  - Address mapping macros: `host_to_local` and `local_to_host` are identity.
- **Dependencies:** `rtos/cache.h`; config symbols such as `CONFIG_SOF_STACK_SIZE`, `DCACHE_LINE_SIZE`; include guards enforce use via `sof/lib/memory.h`.
- **Integration role:** Foundational platform contract for linker expectations, allocator sizing, mailbox ABI placement, and runtime memory APIs.
- **Risks:** Many hardcoded arithmetic relationships; any single size change can silently overlap regions. Identity cache/uncache macros assume memory attributes are already correct. Comments and formulas should stay synchronized with actual constants.
- **Study notes:** Validate computed boundaries end-to-end (linker script, heap init, host mailbox parser). Confirm `HEAP_BUFFER_SIZE` remains non-negative under all configs.

### `sources/multimedia/sof/src/platform/mt8186/include/platform/lib/pm_runtime.h`
- **Purpose:** Stubbed platform runtime-PM hooks for MT8186.
- **Important symbols/config:**
  - Inline no-op functions: `platform_pm_runtime_init/get/put/enable/disable`.
  - `platform_pm_runtime_is_active()` always returns `false`.
- **Dependencies:** `stdint.h`; forward-declared `struct pm_runtime_data`; uses `bool` type (provided elsewhere in SOF include chain).
- **Integration role:** Satisfies generic runtime PM interface while effectively disabling platform-specific RPM behavior.
- **Risks:** Callers may assume real reference counting/state transitions; always-false activity state can affect power-aware decisions or gating logic.
- **Study notes:** Check compile path for `bool` definition and audit whether MT8186 intentionally disables RPM or lacks implementation pending enablement.

