# Research: sources/multimedia/sof/src/platform/mtk/include/platform/lib/pm_runtime.h

Source group: `group-026065-3142fa98f02f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/platform/mtk/include/platform/lib/clk.h`
- **Purpose**: Minimal MTK platform clock abstraction for SOF; currently mostly a pass-through shim.
- **Important symbols/config**:
  - `CLK_CPU(x) (x)`: no conversion/scaling, caller-provided value is used directly.
  - `CLK_MAX_CPU_HZ CONFIG_XTENSA_CCOUNT_HZ`: max CPU clock tied to Xtensa cycle counter config.
  - `FIXME` notes this should come from MTK ADSP layer, not static config.
- **Dependencies**: Relies on `CONFIG_XTENSA_CCOUNT_HZ` from build/Kconfig environment.
- **Integration role**: Satisfies platform clock API expected by common SOF code without MTK-specific runtime clock plumbing yet.
- **Risks**:
  - If `CONFIG_XTENSA_CCOUNT_HZ` mismatches real CPU rate, timing/timeout math can be wrong.
  - Placeholder implementation may hide missing DVFS/clock-domain behavior.
- **Study notes**: Trace users of `CLK_MAX_CPU_HZ` and confirm whether any logic assumes dynamic scaling support.

## `sources/multimedia/sof/src/platform/mtk/include/platform/lib/cpu.h`
- **Purpose**: Declares MTK platform primary core identity.
- **Important symbols/config**:
  - `PLATFORM_PRIMARY_CORE_ID 0`.
- **Dependencies**: None in-file; depends on multicore framework expectations elsewhere.
- **Integration role**: Used by scheduler/boot/IPC paths that need a canonical “master” DSP core.
- **Risks**:
  - Hardcoding `0` is correct only if SoC/firmware always boots core0 as primary.
- **Study notes**: Verify with MTK boot flow and any SoC variants that might remap logical core IDs.

## `sources/multimedia/sof/src/platform/mtk/include/platform/lib/dai.h`
- **Purpose**: Placeholder DAI platform header to satisfy include contracts.
- **Important symbols/config**: None defined.
- **Dependencies**: None.
- **Integration role**: Keeps build/include structure consistent even when MTK-specific DAI macros are unnecessary here.
- **Risks**:
  - Easy to miss missing DAI platform knobs because header is intentionally empty.
- **Study notes**: Check whether DAI definitions are fully handled in other MTK headers or common code.

## `sources/multimedia/sof/src/platform/mtk/include/platform/lib/dma.h`
- **Purpose**: MTK DMA platform constants and IRQ mapping helpers.
- **Important symbols/config**:
  - `PLATFORM_NUM_DMACS 2`
  - `PLATFORM_MAX_DMA_CHAN 32`
  - `dma_chan_irq(dma, chan)` and `dma_chan_irq_name(dma, chan)` ignore `chan` and map per-controller.
- **Dependencies**: Expects `dma_irq()`/`dma_irq_name()` from broader DMA subsystem.
- **Integration role**: Provides platform sizing and IRQ indirection for generic DMA multi-channel/domain code.
- **Risks**:
  - Channel-agnostic IRQ mapping assumes shared IRQ model; breaks if per-channel IRQ exists.
  - Constants may drift from real HW capabilities across SoC variants.
- **Study notes**: Confirm assumptions in `dma_multi_chan_domain.c` and MTK DMA driver IRQ topology.

## `sources/multimedia/sof/src/platform/mtk/include/platform/lib/mailbox.h`
- **Purpose**: Defines logical mailbox region base/size aliases for DSP↔host IPC windows.
- **Important symbols/config**:
  - `MAILBOX_DSPBOX_*` from `MTK_IPC_WIN_* (UPBOX)`
  - `MAILBOX_HOSTBOX_*` from `... (DOWNBOX)`
  - `MAILBOX_STREAM_*` from `... (STREAM)`
- **Dependencies**: Directly depends on `memory.h` window layout macros.
- **Integration role**: Bridges MTK memory window map into SOF mailbox API naming conventions.
- **Risks**:
  - UPBOX/DOWNBOX naming ambiguity (also documented in `memory.h`) can cause directionality bugs.
- **Study notes**: Validate mailbox direction semantics against host driver expectations and IPC protocol docs.

## `sources/multimedia/sof/src/platform/mtk/include/platform/lib/memory.h`
- **Purpose**: Core MTK platform memory definitions: cache alignment, address translation stubs, heap IDs, and IPC window layout.
- **Important symbols/config**:
  - `PLATFORM_DCACHE_ALIGN 128` with `BUILD_ASSERT(... == XCHAL_DCACHE_LINESIZE)`.
  - Identity mappings: `uncache_to_cache`, `cache_to_uncache`, `host_to_local`.
  - `platform_shared_get()` returns input pointer unchanged.
  - Heap IDs all set to `1` (`SYSTEM`, `SYSTEM_RUNTIME`, `RUNTIME`, `BUFFER`).
  - `MTK_IPC_BASE`: DRAM base + `0x800000` for `CONFIG_SOC_MT8195/MT8365`, else + `0x500000`.
  - Window size/offset tables and derived macros: `MTK_IPC_WIN_OFF/SIZE/BASE(reg)`.
- **Dependencies**:
  - `<xtensa/config/core-isa.h>` for cache line size.
  - `<ipc/info.h>`, device-tree macros (`DT_REG_ADDR`, `DT_NODELABEL`) from Zephyr/DT environment.
  - `BUILD_ASSERT` infrastructure.
- **Integration role**:
  - Central source for mailbox/trace/stream shared-memory physical layout (also consumed by rimage manifest assumptions).
  - Enforces cache-line contract used by DMA/IPC/shared buffers.
- **Risks**:
  - Identity cache/host-local conversions assume flat/coherent mapping; unsafe on systems requiring explicit aliasing.
  - Fixed IPC offsets are historical and intentionally “linkable”; accidental symbol placement risk is acknowledged in comments.
  - All heap classes collapsing to same ID may reduce memory isolation/tuning.
  - SoC-conditional IPC base can break cross-platform images if config is wrong.
- **Study notes**:
  - This header is high-impact: mailbox, trace, stream, and host IPC all depend on it.
  - Follow-up should compare these window addresses with kernel driver parsing of extended manifest.

## `sources/multimedia/sof/src/platform/mtk/include/platform/lib/pm_runtime.h`
- **Purpose**: Stub MTK runtime power-management platform hooks.
- **Important symbols/config**:
  - Empty inline implementations for `init/get/put/enable/disable`.
  - `platform_pm_runtime_is_active()` always returns `false`.
- **Dependencies**:
  - `stdint.h`; forward declaration of `struct pm_runtime_data`.
  - Uses `bool` without explicit `<stdbool.h>` include here (likely provided transitively in compile units).
- **Integration role**: Satisfies generic PM runtime interface while effectively disabling platform PM behavior.
- **Risks**:
  - Always-false “active” status can alter logic paths expecting real PM state.
  - No-op get/put means reference counting and device gating are absent.
- **Study notes**:
  - Treat as bring-up placeholder; verify whether common PM code guards against fully stubbed platform hooks.

