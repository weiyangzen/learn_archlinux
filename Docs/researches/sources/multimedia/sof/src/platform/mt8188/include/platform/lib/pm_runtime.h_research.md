# Research: sources/multimedia/sof/src/platform/mt8188/include/platform/lib/pm_runtime.h

Source group: `group-026039-27a1878f2ab4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/platform/mt8188/include/platform/lib/clk.h`
- **Purpose**: MT8188 platform clock policy/constants for SOF core clock selection and PLL register field values.
- **Important symbols/config**: `CLK_DEFAULT_CPU_HZ` (26 MHz), `CLK_MAX_CPU_HZ` (800 MHz), `NUM_CLOCKS=1`, `NUM_CPU_FREQ=3`, `enum ADSP_HW_DSP_CLK` (`26M`, `400M`, `800M`), PLL ratios (`MTK_PLL_DIV_RATIO_800M/400M`), mux/update bitfields, `platform_clock_init(struct sof *)`.
- **Dependencies**: `stdint.h`; relies on external `BIT()` macro and register programming code elsewhere.
- **Integration role**: Feeds generic SOF clock framework (`sof/lib/clk.h`) with MT8188-specific frequencies and mux constants.
- **Risks**: Hardcoded register values/bit positions can drift vs SoC rev; only one clock domain modeled (`NUM_CLOCKS=1`) may underrepresent real hardware.
- **Study notes**: Trace where `platform_clock_init()` is implemented and where `ADSP_HW_DSP_CLK` maps into runtime PM/DVFS requests.

### `sources/multimedia/sof/src/platform/mt8188/include/platform/lib/cpu.h`
- **Purpose**: Declares primary DSP core ID for platform CPU abstraction.
- **Important symbols/config**: `PLATFORM_PRIMARY_CORE_ID 0`.
- **Dependencies**: None beyond wrapper include discipline.
- **Integration role**: Used by common startup/scheduler code expecting platform primary core constant.
- **Risks**: Assumes core 0 is always boot/primary; if topology changes, subtle boot/routing bugs.
- **Study notes**: Verify against platform multicore/SMP support (other files suggest no SMP).

### `sources/multimedia/sof/src/platform/mt8188/include/platform/lib/dai.h`
- **Purpose**: Platform DAI header placeholder.
- **Important symbols/config**: No symbols currently defined.
- **Dependencies**: None.
- **Integration role**: Satisfies expected include path/API surface for `sof/lib/dai.h`.
- **Risks**: Missing platform DAI-specific constants/macros may be silently expected elsewhere.
- **Study notes**: Check if MT8188 DAI definitions live in other headers (e.g., IPC/topology/audio driver side).

### `sources/multimedia/sof/src/platform/mt8188/include/platform/lib/dma.h`
- **Purpose**: Declares DMA controller count/IDs and IRQ mapping helpers.
- **Important symbols/config**: `PLATFORM_NUM_DMACS=2`, `PLATFORM_MAX_DMA_CHAN=32`, `DMA_ID_AFE_MEMIF=0`, `DMA_ID_HOST=1`, channel IRQ/name macros collapse to per-DMA IRQ.
- **Dependencies**: Expects `dma_irq()` / `dma_irq_name()` definitions from generic DMA layer.
- **Integration role**: Bridges MT8188 DMA topology into SOF DMA core.
- **Risks**: `dma_chan_irq()` ignoring `chan` implies shared IRQ model; incorrect if hardware has per-channel IRQs.
- **Study notes**: Confirm host/AFE DMA ID mapping in DMA driver tables and interrupt controller setup.

### `sources/multimedia/sof/src/platform/mt8188/include/platform/lib/mailbox.h`
- **Purpose**: Defines mailbox/debug/trace SRAM window mapping and host IRQ trigger API.
- **Important symbols/config**: Mailbox region aliases (`MAILBOX_DSPBOX_*`, `HOSTBOX`, `DEBUG`, `EXCEPTION`, `STREAM`, `TRACE`), IPI op codes (`ADSP_IPI_OP_REQ/RSP`), `trigger_irq_to_host_req/rsp()`, `mailbox_sw_reg_write()`.
- **Dependencies**: `sof/lib/memory.h` for `SRAM_*` bases/sizes; `stddef.h`, `stdint.h`.
- **Integration role**: Central for DSP↔host IPC shared memory layout and software debug register writes.
- **Risks**: Comment says “MT8186 SRAM” while file is MT8188; possible copy-forward mismatch. `mailbox_sw_reg_write()` has no bounds check on `offset`.
- **Study notes**: Validate region sizes against host driver expectations and crash/trace parsers.

### `sources/multimedia/sof/src/platform/mt8188/include/platform/lib/memory.h`
- **Purpose**: Full platform memory map: SRAM/DRAM layout, mailbox carveouts, heap partitions, stack, address translation helpers.
- **Important symbols/config**: `SRAM_BASE 0x4e100000`, `SRAM_SIZE 0x80000`, `DRAM_BASE 0x60000000`, `DRAM0_SIZE 0x500000`; mailbox region sizes totaling `SOF_MAILBOX_SIZE` (20KB); heap counts/sizes (`HEAP_RT_COUNT*`, `HEAP_SYS_RT_COUNT*`), stack (`SOF_STACK_SIZE` from `CONFIG_SOF_STACK_SIZE`), no-op cache/uncache and shared-data helpers.
- **Dependencies**: `rtos/cache.h` (`DCACHE_LINE_SIZE` etc.), build-time config macros, generic SOF memory contracts.
- **Integration role**: Foundational platform contract for linker/runtime allocators/IPC buffers/logging metadata placement.
- **Risks**: Multiple comments reference MT8186 in MT8188 path; indicates potential stale docs/constants. Size arithmetic is macro-heavy and brittle; misconfiguration can cause overlapping regions.
- **Study notes**: Cross-check with linker script and runtime heap init code; verify `HEAP_BUFFER_SIZE` remains positive for all config variants.

### `sources/multimedia/sof/src/platform/mt8188/include/platform/lib/pm_runtime.h`
- **Purpose**: Platform runtime PM hooks; currently stubbed out.
- **Important symbols/config**: Inline no-op init/get/put/enable/disable; `platform_pm_runtime_is_active()` always returns `false`.
- **Dependencies**: `stdint.h`; `bool` use depends on transitive include context (not explicitly included here).
- **Integration role**: Satisfies PM runtime API expected by common code while effectively disabling platform-level PM accounting.
- **Risks**: Callers may assume PM tracking works; always-false active state can alter power-state decisions.
- **Study notes**: Identify whether PM is intentionally handled elsewhere (e.g., firmware always-on mode) or this is unfinished MT8188 bring-up.

