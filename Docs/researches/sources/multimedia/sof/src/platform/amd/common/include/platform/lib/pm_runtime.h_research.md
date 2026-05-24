# Research: sources/multimedia/sof/src/platform/amd/common/include/platform/lib/pm_runtime.h

Source group: `group-025943-09612e1be66d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/platform/amd/common/include/platform/lib/clk.h`

- **Purpose**: AMD platform clock-definition header for SOF, exposing CPU clock constants and platform clock init/notification APIs.
- **Important symbols/config**:
  - `CLK_CPU(x)` identity macro for CPU clock index mapping.
  - `CPU_DEFAULT_IDX`, `CLK_DEFAULT_CPU_HZ`, `CLK_MAX_CPU_HZ`, `NUM_CLOCKS`, `NUM_CPU_FREQ` all imply a single fixed CPU frequency model (`600000000` Hz).
  - ACP/SMU register-related constants: `ACP_MASTER_REG_ACCESS_ADDRESS`, `MP1_APERTURE_ID`, `ACP_FIRST_REG_OFFSET`, `ACP_SMU_MSG_SET_ACLK`.
  - APIs: `acp_change_clock_notify(uint32_t clockFreq)`, `platform_clock_init(struct sof *sof)`.
- **Dependencies**: `sof/lib/io.h`, `<stdint.h>`, forward-declared `struct sof`; gated by `__SOF_LIB_CLK_H__` (must be included via `sof/lib/clk.h`).
- **Integration role**: Bridges SOF generic clock layer to AMD ACP/SMU-specific clock control paths.
- **Risks**:
  - Hardcoded single frequency and max==default can hide scaling assumptions.
  - Magic register constants require strict HW alignment; wrong values are high-impact.
- **Study notes**: Trace implementations of `acp_change_clock_notify` and `platform_clock_init` to confirm whether real DVFS exists or this is fixed-clock scaffolding.

## FILE: `sources/multimedia/sof/src/platform/amd/common/include/platform/lib/cpu.h`

- **Purpose**: Defines AMD platform DSP core topology limits/IDs.
- **Important symbols/config**:
  - `PLATFORM_CORE_COUNT` from `CONFIG_CORE_COUNT`.
  - `MAX_CORE_COUNT 1`, `PLATFORM_MASTER_CORE_ID 0`, `PLATFORM_PRIMARY_CORE_ID 0`.
- **Dependencies**: Kconfig symbol `CONFIG_CORE_COUNT`; include guard contract via `__SOF_LIB_CPU_H__`.
- **Integration role**: Provides platform values consumed by scheduler/core-management code in generic SOF layers.
- **Risks**:
  - Compile-time config may declare more cores than platform max (`1`) unless validated elsewhere.
  - Single-core assumptions can block multi-core feature reuse.
- **Study notes**: Check where `PLATFORM_CORE_COUNT` vs `MAX_CORE_COUNT` is validated to prevent mismatched builds.

## FILE: `sources/multimedia/sof/src/platform/amd/common/include/platform/lib/dai.h`

- **Purpose**: Enumerates AMD SoundWire-related channel and DAI endpoint IDs.
- **Important symbols/config**:
  - Channel enable indexes `SDW0_*`/`SDW1_*` (0..11).
  - DAI IDs `DI_SDW0_*` (0..5) and `DI_SDW1_*` (64..69), showing a split ID space.
- **Dependencies**: None beyond wrapper include contract `__SOF_LIB_DAI_H__`.
- **Integration role**: Shared numeric contract for DAI routing/configuration between platform and audio pipeline/driver code.
- **Risks**:
  - ID collisions or off-by-one errors are easy with raw macros.
  - Sparse numbering (jump to 64) must match all switch/case tables.
- **Study notes**: Verify these IDs against DAI registration tables and IPC topology mappings.

## FILE: `sources/multimedia/sof/src/platform/amd/common/include/platform/lib/dma.h`

- **Purpose**: AMD platform DMA capability and DMA engine/channel ID definitions.
- **Important symbols/config**:
  - `PLATFORM_NUM_DMACS 4`, `PLATFORM_MAX_DMA_CHAN 12`.
  - DMA IDs for host/DAI variants (`DMA_ID_HOST`, `DMA_ID_DAI`, virtual IDs, etc.).
  - `dma_chan_irq(dma, chan)` and `dma_chan_irq_name(dma, chan)` ignore `chan` and map to controller-level IRQ helpers.
- **Dependencies**: Wrapper include contract `__SOF_LIB_DMA_H__`; expects generic `dma_irq()`/`dma_irq_name()` in scope.
- **Integration role**: Defines platform DMA inventory and IRQ abstraction behavior for DMA framework.
- **Risks**:
  - Per-channel IRQ expectations may break because `chan` is ignored.
  - Many DMA IDs imply multiple logical uses; misuse can cause routing conflicts.
- **Study notes**: Inspect DMA driver IRQ model to confirm controller-level interrupt handling is intentional.

## FILE: `sources/multimedia/sof/src/platform/amd/common/include/platform/lib/mailbox.h`

- **Purpose**: Maps platform mailbox regions to SRAM layout and provides a debug mailbox write helper.
- **Important symbols/config**:
  - Mailbox base/size/offset macros for DSPBOX, HOSTBOX, DEBUG, TRACE, EXCEPTION, STREAM, all aliased from `SRAM_*`.
  - `mailbox_sw_reg_write(size_t offset, uint32_t src)` writes directly to `MAILBOX_DEBUG_BASE + offset`.
- **Dependencies**: `sof/lib/memory.h` for `SRAM_*`; wrapper include contract `__SOF_LIB_MAILBOX_H__`.
- **Integration role**: Connects generic mailbox/trace/exception interfaces to AMD SRAM address map.
- **Risks**:
  - No bounds/alignment checks in `mailbox_sw_reg_write`.
  - Raw volatile pointer writes rely on memory mapping correctness and cache/coherency expectations.
- **Study notes**: Confirm debug region size checks are enforced by callers and that offsets are word-safe.

## FILE: `sources/multimedia/sof/src/platform/amd/common/include/platform/lib/pm_runtime.h`

- **Purpose**: Platform runtime PM shim with no-op inline implementations.
- **Important symbols/config**:
  - Stubbed APIs: init/get/put/enable/disable all empty.
  - `platform_pm_runtime_is_active()` always returns `false`.
- **Dependencies**: `<stdint.h>`, forward declaration `struct pm_runtime_data`; wrapper include contract `__SOF_LIB_PM_RUNTIME_H__`.
- **Integration role**: Satisfies SOF PM runtime interface while effectively disabling platform-specific runtime PM behavior.
- **Risks**:
  - Callers may assume PM reference tracking exists when it does not.
  - Always-false activity state can suppress paths that depend on active PM.
  - Uses `bool` without including `<stdbool.h>` in this header; relies on transitive includes.
- **Study notes**: Audit generic PM call sites to ensure no functional dependency on these hooks for AMD common builds.

