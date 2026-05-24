# Research: sources/multimedia/sof/src/platform/library/include/platform/lib/ll_schedule.h

Source group: `group-026017-0e2780296456`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/platform/library/include/platform/lib/clk.h`
- **Purpose**: Platform clock constants for the `library` target (likely host/test-oriented), defining CPU/SSP clock IDs, default/max Hz, and frequency index mapping.
- **Important symbols/config**: `CLK_CPU(x)`, `CLK_SSP`, `CLK_DEFAULT_CPU_HZ` (50 MHz), `CLK_MAX_CPU_HZ` (343 MHz), `CPU_*_FREQ_IDX`, `CPU_DEFAULT_IDX`, `NUM_CPU_FREQ`, `NUM_SSP_FREQ`.
- **Dependencies**: Gated by `__SOF_LIB_CLK_H__`; intended inclusion path is through `sof/lib/clk.h`.
- **Integration role**: Supplies platform-specific compile-time values consumed by generic clock/runtime code when selecting frequencies or validating indices.
- **Risks**: Hardcoded index counts (`NUM_CPU_FREQ=3`, `NUM_SSP_FREQ=3`) can diverge from actual tables; mismatch between default/max Hz and runtime behavior can cause unrealistic test assumptions.
- **Study notes**: Verify where CPU/SSP freq tables are defined and confirm indices align with this header.

### `sources/multimedia/sof/src/platform/library/include/platform/lib/cpu.h`
- **Purpose**: Minimal platform CPU mapping, primarily defining primary core identity.
- **Important symbols/config**: `PLATFORM_PRIMARY_CORE_ID` set to `0`.
- **Dependencies**: Include guard handshake with `__SOF_LIB_CPU_H__`; intended via `sof/lib/cpu.h`.
- **Integration role**: Used by scheduler/init paths that require canonical “master” core selection.
- **Risks**: Assumes core 0 is always primary; multi-core test scenarios with different topology cannot be modeled here.
- **Study notes**: Cross-check with any platform core-count/topology definitions to ensure no conflicting assumptions.

### `sources/multimedia/sof/src/platform/library/include/platform/lib/dai.h`
- **Purpose**: Compile-time DAI capacity definitions (SSP/HDA/ALH link counts) for this platform variant.
- **Important symbols/config**: `DAI_NUM_SSP_BASE=6`, `DAI_NUM_HDA_OUT=6`, `DAI_NUM_HDA_IN=7`, `DAI_NUM_ALH_BI_DIR_LINKS=16`, grouped size `4`.
- **Dependencies**: Guarded by `__SOF_LIB_DAI_H__`; expected include path `sof/lib/dai.h`.
- **Integration role**: Bounds DAI enumeration/resource allocation in common DAI management code.
- **Risks**: If driver code expects different link counts, array sizing and routing logic may become inconsistent.
- **Study notes**: Check DAI instantiation tables and IPC/topology definitions for count consistency.

### `sources/multimedia/sof/src/platform/library/include/platform/lib/dma.h`
- **Purpose**: Lightweight DMA platform config/stubs for library/test environment.
- **Important symbols/config**: DMA IDs (`DMA_ID_DMAC0/1`), device types (`DMA_DEV_PCM`, `DMA_DEV_WAV`), capacities (`PLATFORM_NUM_DMACS=1`, `PLATFORM_MAX_DMA_CHAN=1`), fixed IRQ helpers returning `0`/`"chan0-irq"`.
- **Dependencies**: Gated by `__SOF_LIB_DMA_H__`.
- **Integration role**: Lets common DMA code compile without real IRQ/channel topology.
- **Risks**: Constants are intentionally restrictive; tests using multi-DMAC/multi-channel behavior may silently become invalid or unrepresentative.
- **Study notes**: Locate call sites of `dma_chan_irq*` to confirm they tolerate single-channel stub semantics.

### `sources/multimedia/sof/src/platform/library/include/platform/lib/ll_schedule.h`
- **Purpose**: API surface for low-latency scheduler integration on this platform.
- **Important symbols/config**: `schedule_ll_run_tasks`, `scheduler_init_ll`, `schedule_task_init_ll`; task init includes UUID, type, priority, callback, core, flags.
- **Dependencies**: Includes `<rtos/task.h>`, `<stdint.h>`; forward-declares `task`, `sof_uuid_entry`, `ll_schedule_domain`.
- **Integration role**: Bridge between platform scheduler domain setup and generic task framework.
- **Risks**: Header provides declarations only; behavior and constraints come from implementation elsewhere, so misuse risk is mostly around incorrect init parameters.
- **Study notes**: Review corresponding `.c` implementations for priority model, core affinity handling, and flag semantics.

### `sources/multimedia/sof/src/platform/library/include/platform/lib/mailbox.h`
- **Purpose**: Defines mailbox memory map layout and provides no-op software mailbox register accessors for host/library builds.
- **Important symbols/config**: Region offsets/sizes/bases for DSPBOX, HOSTBOX, EXCEPTION, DEBUG, STREAM, TRACE; `MAILBOX_STREAM_SIZE=0x2000`.
- **Dependencies**: Includes `<sof/lib/memory.h>`, `<stddef.h>`, `<stdint.h>`; relies on `MAILBOX_BASE` from platform memory layer.
- **Integration role**: Establishes shared mailbox address contract while allowing compilation without hardware MMIO access.
- **Risks**: Accessor stubs (`write` no-op, `read` returns `0`) can hide integration bugs if tests expect actual side effects/data exchange.
- **Study notes**: Confirm which tests intentionally rely on this stubbed behavior vs. require real mailbox emulation.

### `sources/multimedia/sof/src/platform/library/include/platform/lib/memory.h`
- **Purpose**: Core memory/platform layout definition for library/test target, including heap partition sizing, SRAM map, cache/uncache helpers, and mailbox base binding.
- **Important symbols/config**: `PLATFORM_DCACHE_ALIGN`, `SOF_STACK_SIZE`, heap class counts/sizes (`HEAP_*`), fake SRAM map (`HP_SRAM_BASE`, `LP_SRAM_BASE`, `HP_SRAM_SIZE`), `MAILBOX_BASE` via `get_library_mailbox()`, identity address translation macros.
- **Dependencies**: Includes `<inttypes.h>`, `<stddef.h>`; optional Zephyr include `<adsp_memory.h>` under `__ZEPHYR__`; references build configs like `CONFIG_CORE_COUNT`, `CONFIG_SOF_STACK_SIZE`.
- **Integration role**: Central compile-time contract used by allocator, scheduler/core memory setup, and mailbox-related code in non-hardware runs.
- **Risks**: “FAKE Memory configurations” may diverge from production SoC behavior; many identity/no-op cache macros can mask cache-coherency or address-translation issues.
- **Study notes**: Track which unit tests assume these sizes; compare with real platform memory headers to identify potential portability gaps.

### `sources/multimedia/sof/src/platform/library/include/platform/lib/pm_runtime.h`
- **Purpose**: Runtime PM platform hooks for host-side testing; all hooks are inline stubs.
- **Important symbols/config**: `platform_pm_runtime_init/get/put/enable/disable`, `platform_pm_runtime_is_active` (always `false`).
- **Dependencies**: Includes `<stdint.h>`, `<stdbool.h>`; forward declares `pm_runtime_data`; gated by `__SOF_LIB_PM_RUNTIME_H__`.
- **Integration role**: Satisfies PM runtime API expected by common code without real device power transitions.
- **Risks**: No-op PM can conceal ordering/refcount bugs and makes activity-state dependent paths hard to validate.
- **Study notes**: Identify modules that branch on `platform_pm_runtime_is_active()` and assess test coverage impact of always-false behavior.

