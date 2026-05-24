# Research: sources/multimedia/sof/src/platform/mt8196/include/platform/lib/pm_runtime.h

Source group: `group-026053-b1d1ce363534`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/platform/mt8196/include/platform/lib/clk.h`
- **Purpose:** MT8196 platform clock constants and clock init entrypoint for SOF core clock layer.
- **Important symbols/config:**
  - `CPU_DEFAULT_IDX = 0`
  - `CLK_DEFAULT_CPU_HZ = 26_000_000`, `CLK_MAX_CPU_HZ = 800_000_000`
  - `NUM_CLOCKS = 1`, `NUM_CPU_FREQ = 2`
  - `CLK_CPU(x)` is identity mapping.
  - `platform_clock_init(struct sof *sof)` declaration.
- **Dependencies:** `stdint.h`, forward-declared `struct sof`; enforced inclusion via `__SOF_LIB_CLK_H__`.
- **Integration role:** Supplies platform-specific values consumed by generic SOF clock code.
- **Risks:** Hardcoded single-clock model may be insufficient if MT8196 later exposes multiple independent clock domains.
- **Study notes:** Trace where `NUM_CPU_FREQ` and CPU freq tables are actually defined/consumed to confirm valid OPP set.

### `sources/multimedia/sof/src/platform/mt8196/include/platform/lib/cpu.h`
- **Purpose:** Defines primary DSP core identity.
- **Important symbols/config:** `PLATFORM_PRIMARY_CORE_ID = 0`.
- **Dependencies:** Wrapper-guarded by `__SOF_LIB_CPU_H__`.
- **Integration role:** Used by core boot/scheduler paths that need canonical “master core.”
- **Risks:** Assumes single-core or core0-led boot model.
- **Study notes:** Verify if any SMP bring-up paths exist for MT8196; this header currently implies non-SMP baseline.

### `sources/multimedia/sof/src/platform/mt8196/include/platform/lib/dai.h`
- **Purpose:** Placeholder platform DAI header.
- **Important symbols/config:** None defined.
- **Dependencies:** Wrapper guard `__SOF_LIB_DAI_H__`.
- **Integration role:** Keeps platform include structure compatible with SOF’s expected header layout.
- **Risks:** Missing platform DAI-specific definitions may shift complexity elsewhere or indicate incomplete enablement.
- **Study notes:** Inspect MT8196 DAI driver sources for where platform-specific DAI constants are actually located.

### `sources/multimedia/sof/src/platform/mt8196/include/platform/lib/dma.h`
- **Purpose:** Platform DMA topology and IRQ macro bindings.
- **Important symbols/config:**
  - `PLATFORM_NUM_DMACS = 2`
  - `PLATFORM_MAX_DMA_CHAN = 32`
  - DMA IDs: `DMA_ID_AFE_MEMIF = 0`, `DMA_ID_HOST = 1`
  - `dma_chan_irq()` / `dma_chan_irq_name()` ignore channel and map to controller-level IRQ helpers.
- **Dependencies:** Expects generic `dma_irq()`/`dma_irq_name()` availability from broader DMA stack.
- **Integration role:** Bridges SOF DMA framework to MT8196 controller count and ID mapping.
- **Risks:** Per-channel IRQ is abstracted away; if hardware uses channel IRQs, this macro model can hide mismatches.
- **Study notes:** Confirm driver interrupt model (controller-shared vs per-channel) in MT8196 DMA implementation.

### `sources/multimedia/sof/src/platform/mt8196/include/platform/lib/mailbox.h`
- **Purpose:** Maps DSP-host mailbox/debug/trace SRAM windows and exposes host-IRQ trigger hooks.
- **Important symbols/config:**
  - Region aliases for DSP box, host box, debug, exception, stream, trace (`MAILBOX_*_{BASE,SIZE,OFFSET}`) derived from `SRAM_*`.
  - IPI op codes: `ADSP_IPI_OP_REQ = 0x1`, `ADSP_IPI_OP_RSP = 0x2`.
  - `trigger_irq_to_host_req()` / `trigger_irq_to_host_rsp()` declarations.
  - `mailbox_sw_reg_write(offset, src)` writes to `MAILBOX_DEBUG_BASE + offset` via `io_reg_write`.
- **Dependencies:** `sof/lib/io.h`, `sof/lib/memory.h`, std types.
- **Integration role:** Central contract for interprocessor messaging and firmware diagnostics placement.
- **Risks:** No bounds check in `mailbox_sw_reg_write`; caller must guarantee `offset < MAILBOX_DEBUG_SIZE`.
- **Study notes:** Confirm ownership/protocol of debug window offsets to avoid overlap with other debug producers.

### `sources/multimedia/sof/src/platform/mt8196/include/platform/lib/memory.h`
- **Purpose:** Full MT8196 memory map and heap/stack/mailbox sizing macros, plus platform memory helper stubs.
- **Important symbols/config:**
  - Physical layout bases/sizes: `SRAM_BASE`, `SRAM_SIZE`, `DRAM_BASE`, `DRAM0_SIZE`, `MAILBOX_BASE`, `DSP_SYS_SIZE`.
  - ELF metadata regions: `UUID_ENTRY_ELF_BASE/SIZE`, `LOG_ENTRY_ELF_BASE/SIZE`, `EXT_MANIFEST_ELF_*`.
  - Mailbox partition windows (`SRAM_OUTBOX/INBOX/DEBUG/EXCEPT/STREAM/TRACE`) and `SOF_MAILBOX_SIZE`.
  - Runtime/system/buffer heap count constants and derived sizes (`HEAP_SYSTEM_*`, `HEAP_RUNTIME_*`, `HEAP_BUFFER_*`).
  - Stack: `SOF_STACK_SIZE` from `CONFIG_SOF_STACK_SIZE`, derived `SOF_STACK_BASE/END`.
  - Coherency/sharing helpers are no-ops (`SHARED_DATA`, address conversion macros, `platform_shared_get`, `platform_rfree_prepare`) with explicit non-SMP assumption.
  - `platform_init_memmap(struct sof *sof)` declaration.
- **Dependencies:** `rtos/cache.h`, `CONFIG_SOF_STACK_SIZE`, outer SOF memory framework.
- **Integration role:** Foundational constants for linker/runtime allocators/mailbox/trace and host-DSP shared memory contracts.
- **Risks:**
  - Comment text references MT8186/MT8189 while file is MT8196 (documentation drift risk).
  - Many derived sizes rely on macro arithmetic with limited compile-time validation.
  - Identity cache/uncache macros assume architecture mapping compatibility.
- **Study notes:** Cross-check with linker script and platform defconfig; add/verify static asserts for region non-overlap and DRAM budget closure.

### `sources/multimedia/sof/src/platform/mt8196/include/platform/lib/pm_runtime.h`
- **Purpose:** Platform runtime-PM API surface with currently empty/no-op implementation.
- **Important symbols/config:**
  - No-op inlines: `platform_pm_runtime_init/get/put/enable/disable`.
  - `platform_pm_runtime_is_active()` always returns `false`.
- **Dependencies:** `stdint.h`, forward-declared `struct pm_runtime_data`; uses `bool` type.
- **Integration role:** Satisfies SOF PM-runtime hooks so generic code can compile even without MT8196 runtime PM support wired.
- **Risks:**
  - Functional PM is effectively disabled; any caller expecting reference counting/activity state may get misleading behavior.
  - `bool` is used without local `<stdbool.h>` include (works only if included transitively).
- **Study notes:** Audit callsites that gate behavior on `is_active()`; this stub may force conservative/disabled power transitions.

