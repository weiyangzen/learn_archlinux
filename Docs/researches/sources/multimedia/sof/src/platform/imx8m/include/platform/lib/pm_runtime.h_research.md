# Research: sources/multimedia/sof/src/platform/imx8m/include/platform/lib/pm_runtime.h

Source group: `group-025976-4344e8ee43f6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/platform/imx8m/include/platform/lib/clk.h`
- **Purpose:** i.MX8M platform clock constants and init hook for SOF’s generic clock layer.
- **Important symbols/config:** `CLK_CPU(x)` identity macro, `CPU_DEFAULT_IDX=0`, fixed CPU rate (`CLK_DEFAULT_CPU_HZ` and `CLK_MAX_CPU_HZ` both `800000000`), `NUM_CLOCKS=1`, `NUM_CPU_FREQ=1`.
- **Dependencies:** `stdint.h`; forward-declared `struct sof`; `platform_clock_init(struct sof *)` implemented elsewhere.
- **Integration role:** Declares a single, fixed-frequency CPU clock model (effectively no DVFS table).
- **Risks:** Hardcoded 800 MHz can drift from real board config; single-frequency assumptions can block future scaling logic.
- **Study notes:** Check `platform_clock_init()` implementation and any generic SOF clock code that expects multiple OPPs/frequencies.

## `sources/multimedia/sof/src/platform/imx8m/include/platform/lib/cpu.h`
- **Purpose:** Minimal CPU-core identity for platform abstraction.
- **Important symbols/config:** `PLATFORM_PRIMARY_CORE_ID=0`.
- **Dependencies:** None beyond wrapper include contract.
- **Integration role:** Gives generic code the primary DSP core ID.
- **Risks:** Encodes single-core assumptions; would need revisit for SMP-capable variants.
- **Study notes:** Trace uses of `PLATFORM_PRIMARY_CORE_ID` in boot/IPC/core-management paths.

## `sources/multimedia/sof/src/platform/imx8m/include/platform/lib/dai.h`
- **Purpose:** Placeholder for platform DAI-specific definitions.
- **Important symbols/config:** None (empty body).
- **Dependencies:** None beyond wrapper include contract.
- **Integration role:** Keeps platform header surface consistent even when no extra DAI overrides are needed.
- **Risks:** Easy to assume DAI platform tuning exists when it does not; behavior likely comes from shared/default layers.
- **Study notes:** Inspect i.MX8M DAI driver sources for actual configuration points.

## `sources/multimedia/sof/src/platform/imx8m/include/platform/lib/dma.h`
- **Purpose:** DMA platform constants and IRQ mapping for i.MX8M SDMA/host paths.
- **Important symbols/config:** `PLATFORM_NUM_DMACS=2`, `PLATFORM_MAX_DMA_CHAN=32`; IDs `DMA_ID_SDMA2=0`, `DMA_ID_HOST=1`, `DMA_ID_SDMA3=2`; IRQ mapping macros and constants (`SDMA2_IRQ=7`/`irqsteer2`, `SDMA3_IRQ=2`/`irqsteer1`); `SDMA_CORE_RATIO=1`.
- **Dependencies:** Relies on external `dma_irq()` / `dma_irq_name()`; comments assume irqsteer behavior.
- **Integration role:** Bridges SOF DMA abstraction to SoC-specific interrupt steering details.
- **Risks:** `PLATFORM_NUM_DMACS` vs defined IDs can be misread; `dma_chan_irq()` ignores `chan`; hardcoded irqsteer math is fragile across SoC/firmware config changes.
- **Study notes:** Verify how `DMA_ID_HOST` is treated (controller vs logical path) and cross-check with DT/irqsteer setup.

## `sources/multimedia/sof/src/platform/imx8m/include/platform/lib/mailbox.h`
- **Purpose:** Mailbox/debug/trace region mapping and a debug write helper.
- **Important symbols/config:** `MAILBOX_*` macros alias `SRAM_*` layout; `mailbox_sw_reg_write(offset, src)` writes to `MAILBOX_DEBUG_BASE + offset`.
- **Dependencies:** `sof/lib/memory.h` for region bases/sizes; `stddef.h`, `stdint.h`.
- **Integration role:** Defines DSP-host shared window partitions used for IPC/debug/trace/exception/stream data.
- **Risks:** No bounds/alignment checks in `mailbox_sw_reg_write`; correctness depends entirely on memory-map macros staying consistent.
- **Study notes:** Confirm consumers enforce offset safety and mailbox protocol sizes.

## `sources/multimedia/sof/src/platform/imx8m/include/platform/lib/memory.h`
- **Purpose:** Core memory map and allocator topology for i.MX8M SOF platform.
- **Important symbols/config:** Physical bases/sizes for IRAM/DRAM/SDRAM and peripherals; mailbox partitioning (`SRAM_OUTBOX/INBOX/DEBUG/EXCEPT/STREAM/TRACE`); heap sizing/count buckets (`HEAP_RT_COUNT*`, `HEAP_SYS_RT_COUNT*`); derived regions (`HEAP_SYSTEM`, `HEAP_SYS_RUNTIME`, `HEAP_RUNTIME`, `HEAP_BUFFER`); stack placement from `CONFIG_SOF_STACK_SIZE`; cache alignment (`PLATFORM_DCACHE_ALIGN`, `HEAP_BUF_ALIGNMENT`); no-op SMP/cache-sharing helpers.
- **Dependencies:** `rtos/cache.h`, external config macros like `CONFIG_SOF_STACK_SIZE`, `DCACHE_LINE_SIZE`; `struct sof` for `platform_init_memmap()`.
- **Integration role:** Single source of truth for linker/runtime memory boundaries, mailbox layout, and heap behavior.
- **Risks:** Heavy macro arithmetic can silently overlap/underflow regions if configs change; several expression-style macros lack defensive parentheses; identity cache/uncache macros assume no address aliasing/coherency complications.
- **Study notes:** Validate computed region boundaries against linker script and runtime assertions; prioritize checking `HEAP_BUFFER_SIZE` margin under different stack/config values.

## `sources/multimedia/sof/src/platform/imx8m/include/platform/lib/pm_runtime.h`
- **Purpose:** Platform runtime-PM API stubs.
- **Important symbols/config:** Inline no-op init/get/put/enable/disable; `platform_pm_runtime_is_active()` always returns `false`.
- **Dependencies:** `stdint.h`; `bool` type must be provided by upstream includes.
- **Integration role:** Satisfies generic PM runtime interface without implementing platform-specific power gating/accounting.
- **Risks:** Ignoring `context/index/flags` can mask PM integration gaps; always-inactive state may affect logic that gates behavior on PM activity.
- **Study notes:** Audit PM callers to ensure this stub behavior is intentional and not causing latent functional/perf issues.

Common pattern across all files: strict wrapper-guarding (`__SOF_LIB_*`) enforces inclusion via SOF public headers, reducing direct platform-header misuse.

