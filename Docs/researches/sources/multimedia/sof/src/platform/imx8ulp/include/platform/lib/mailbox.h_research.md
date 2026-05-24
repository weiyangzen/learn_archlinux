# Research: sources/multimedia/sof/src/platform/imx8ulp/include/platform/lib/mailbox.h

Source group: `group-025989-5e56e75d9626`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/platform/imx8ulp/include/platform/lib/clk.h`
- **Purpose**: i.MX8ULP platform clock definitions for SOF core clock abstraction.
- **Important symbols/config**:
  - `CLK_CPU(x)` passthrough macro (no platform remap).
  - `CPU_DEFAULT_IDX = 0`.
  - `CLK_DEFAULT_CPU_HZ = 528000000`, `CLK_MAX_CPU_HZ = 600000000`.
  - `NUM_CLOCKS = 1`, `NUM_CPU_FREQ = 1` (single-clock/single-frequency model).
  - `platform_clock_init(struct sof *sof)` declaration.
- **Dependencies**: `stdint.h`, forward decl `struct sof`; include-gated by `__SOF_LIB_CLK_H__`.
- **Integration role**: Feeds generic SOF clock framework with platform constants; suggests fixed CPU frequency operation on this target.
- **Risks**:
  - Hard-coded frequencies may drift from silicon/firmware reality.
  - `NUM_CPU_FREQ=1` implies no DVFS path; generic code assuming multiple OPPs may be constrained.
- **Study notes**: Verify `platform_clock_init()` implementation and whether runtime clock switching is intentionally unsupported.

## `sources/multimedia/sof/src/platform/imx8ulp/include/platform/lib/cpu.h`
- **Purpose**: Minimal CPU topology declaration.
- **Important symbols/config**: `PLATFORM_PRIMARY_CORE_ID = 0`.
- **Dependencies**: include-gated by `__SOF_LIB_CPU_H__`.
- **Integration role**: Anchors core-id assumptions in scheduler/IPC/boot logic for a single primary DSP core.
- **Risks**: If multicore is introduced later, this header is currently too minimal to express topology.
- **Study notes**: Confirm all call sites assume single-core semantics for i.MX8ULP.

## `sources/multimedia/sof/src/platform/imx8ulp/include/platform/lib/dai.h`
- **Purpose**: Platform DAI include hook; currently empty.
- **Important symbols/config**: None defined.
- **Dependencies**: include-gated by `__SOF_LIB_DAI_H__`.
- **Integration role**: Placeholder to satisfy platform header structure and future DAI-specific constants/types.
- **Risks**: Silent dependency on generic defaults; platform-specific DAI quirks may be missing unless defined elsewhere.
- **Study notes**: Track DAI implementation files to see where i.MX8ULP-specific IDs/capabilities are actually declared.

## `sources/multimedia/sof/src/platform/imx8ulp/include/platform/lib/dma.h`
- **Purpose**: DMA controller/channel platform constants and IRQ mapping helpers.
- **Important symbols/config**:
  - `PLATFORM_NUM_DMACS = 2`.
  - `PLATFORM_MAX_DMA_CHAN = 32`.
  - DMA IDs: `DMA_ID_EDMA2 = 0`, `DMA_ID_HOST = 1`.
  - `dma_chan_irq(dma, chan)` indexes `((int *)dma->plat_data.drv_plat_data)[chan]`.
  - `dma_chan_irq_name(dma, chan)` defers to `dma_irq_name(dma)`.
- **Dependencies**: Requires `dma` object layout with `plat_data.drv_plat_data`; include-gated by `__SOF_LIB_DMA_H__`.
- **Integration role**: Bridges platform DMA IRQ metadata into generic DMA framework.
- **Risks**:
  - Type-punning cast to `int *` is brittle; depends on exact storage format and alignment.
  - No bounds checks on `chan` in macro.
- **Study notes**: Inspect DMA platform data initialization to validate IRQ table size/order and host-vs-EDMA2 channel partitioning.

## `sources/multimedia/sof/src/platform/imx8ulp/include/platform/lib/mailbox.h`
- **Purpose**: Mailbox region mapping (host<->DSP/debug/trace/exception/stream) over SRAM layout.
- **Important symbols/config**:
  - `MAILBOX_*_{SIZE,BASE,OFFSET}` macros mirror `SRAM_*` definitions from memory map.
  - `mailbox_sw_reg_write(size_t offset, uint32_t src)` writes to `MAILBOX_DEBUG_BASE + offset` via volatile pointer.
- **Dependencies**: `sof/lib/memory.h`, `stddef.h`, `stdint.h`; include-gated by `__SOF_LIB_MAILBOX_H__`.
- **Integration role**: Centralizes mailbox address contract used by IPC, tracing, debug, and exception reporting.
- **Risks**:
  - `mailbox_sw_reg_write` has no bounds/alignment validation for `offset`.
  - Correctness depends on strict consistency with `memory.h` SRAM partition macros.
- **Study notes**: Check all mailbox writers/readers for offset validation and synchronization expectations with host side.

## `sources/multimedia/sof/src/platform/imx8ulp/include/platform/lib/memory.h`
- **Purpose**: Core platform memory map and heap/stack/mailbox layout for i.MX8ULP SOF.
- **Important symbols/config**:
  - Physical regions: `IRAM_BASE`, `DRAM0_BASE`, `SDRAM0/1_BASE`, `EDMA2_BASE`, `MU_BASE`, `SAI_5/6/7_BASE`, ELF log/manifest regions.
  - Host-reserved base: `MEM_RESERVED = 0x8e000000`.
  - Mailbox partitioning in `SDRAM1`: `SRAM_OUTBOX/INBOX/DEBUG/EXCEPT/STREAM/TRACE`.
  - Heap sizing formulas: system/runtime/module buffer pools (`HEAP_*` counts/sizes/bases).
  - Stack: `SOF_STACK_SIZE` from `CONFIG_SOF_STACK_SIZE`; `SOF_STACK_BASE/END`.
  - Cache/shared helpers: `uncache_to_cache`, `cache_to_uncache`, `is_uncached` as no-ops; `SHARED_DATA` empty due to non-SMP assumption.
  - Address translation: `host_to_local(addr)`, `local_to_host(addr)`.
  - API: `platform_init_memmap(struct sof *sof)`.
- **Dependencies**: `rtos/cache.h`, build-time `CONFIG_SOF_STACK_SIZE`, `DCACHE_LINE_SIZE`; include-gated by `__SOF_LIB_MEMORY_H__`.
- **Integration role**: Foundational contract for linker/runtime allocators/mailbox/IPC/driver MMIO mappings.
- **Risks**:
  - Large fixed-address design: overlap/overflow risk if any size constant changes.
  - `HEAP_BUFFER_SIZE` computed by subtraction; can underflow if config grows.
  - Cache no-op helpers assume coherent/non-SMP behavior; fragile if platform capabilities change.
  - `host_to_local/local_to_host` assume linear mapping and valid input ranges.
- **Study notes**:
  - Validate against linker script and boot firmware memory reservations.
  - Confirm heap totals at build time with assertions.
  - Review all users of translation macros for range checks.

