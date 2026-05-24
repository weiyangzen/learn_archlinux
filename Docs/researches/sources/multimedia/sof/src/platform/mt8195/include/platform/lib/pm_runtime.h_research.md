# Research: sources/multimedia/sof/src/platform/mt8195/include/platform/lib/pm_runtime.h

Source group: `group-026046-6724fa654be0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/platform/mt8195/include/platform/lib/clk.h`

- **Purpose**: MT8195 platform clock definition surface for SOF: CPU clock defaults/limits, DSP PLL register map, mux selections, and clock init API.
- **Important symbols/configuration**:
  - Frequency policy: `CPU_DEFAULT_IDX`, `CLK_DEFAULT_CPU_HZ`, `CLK_MAX_CPU_HZ`, `CLK_SUSPEND_CPU_HZ`, `NUM_CPU_FREQ`.
  - Register bases and offsets: `REG_TOPCKGEN_BASE`, `REG_APMIXDSYS_BASE`, `REG_SCP_BASE`, `DSPPLL_CON*`, `CLK_CFG_*`.
  - PLL/clock control bits: `PLL_BASE_EN`, `PLL_PWR_ON`, `PLL_ISO_EN`, `PLL_EN`.
  - Clock mux IDs/selections: `enum mux_id_t`, `CLK_ADSP_SEL_*`, `CLK_AUDIO_LOCAL_BUS_SEL_*`.
  - DSP clock abstraction: `enum DSP_HW_DSP_CLK`.
  - API: `void platform_clock_init(struct sof *sof);`
- **Dependencies**:
  - `<stdint.h>`, `struct sof` forward decl.
  - Uses `BIT(...)` macro from broader SOF headers (not defined here).
  - Protected by `__SOF_LIB_CLK_H__` wrapper contract (must be included via `sof/lib/clk.h`).
- **Integration role**: Central platform constants for clock driver/runtime code that programs MT8195 clock tree and DSP operating points.
- **Risks**:
  - Hardcoded MMIO addresses/bit positions: silicon variant mismatch is high-impact.
  - `NUM_CPU_FREQ` and `enum DSP_HW_DSP_CLK` may drift from real selectable mux/rates.
  - `CLK_CPU(x) (x)` is a pass-through; any expected translation layer is absent here.
- **Study notes**:
  - Trace usage of `MUX_CLK_*` and `DSP_CLK_*` in platform clock implementation to map enum values to actual register writes.
  - Verify suspend/default frequencies against power-management policy code.

## `sources/multimedia/sof/src/platform/mt8195/include/platform/lib/cpu.h`

- **Purpose**: Defines primary DSP core ID for MT8195 SOF port.
- **Important symbols/configuration**:
  - `PLATFORM_PRIMARY_CORE_ID 0`.
- **Dependencies**:
  - Include-gate contract: only via `sof/lib/cpu.h`.
- **Integration role**: Used by core bring-up/scheduler/IPC paths that need the canonical “main core”.
- **Risks**:
  - Assumes core 0 primary; if topology/boot core differs on derivative platforms, behavior can break.
- **Study notes**:
  - Confirm whether any multicore paths exist for MT8195; this header suggests single-primary assumptions.

## `sources/multimedia/sof/src/platform/mt8195/include/platform/lib/dai.h`

- **Purpose**: Platform DAI header placeholder for MT8195.
- **Important symbols/configuration**:
  - No platform-specific symbols currently defined.
- **Dependencies**:
  - Inclusion constrained by `__SOF_LIB_DAI_H__`.
- **Integration role**: Satisfies platform header structure even when no extra DAI macros/types are needed.
- **Risks**:
  - Empty header can hide missing platform-specific DAI definitions until later compile/link stages.
- **Study notes**:
  - Check DAI implementations under platform drivers to confirm no required constants are expected from this header.

## `sources/multimedia/sof/src/platform/mt8195/include/platform/lib/dma.h`

- **Purpose**: Declares DMA controller/channel capacity and platform DMA IDs.
- **Important symbols/configuration**:
  - `PLATFORM_NUM_DMACS 2`, `PLATFORM_MAX_DMA_CHAN 32`.
  - DMA IDs: `DMA_ID_AFE_MEMIF 0`, `DMA_ID_HOST 1`.
  - IRQ mapping macros collapse per-channel IRQ to controller IRQ:
    - `dma_chan_irq(dma, chan) dma_irq(dma)`
    - `dma_chan_irq_name(dma, chan) dma_irq_name(dma)`
- **Dependencies**:
  - Expects generic `dma_irq()` / `dma_irq_name()` APIs in common DMA layer.
  - Include gating via `__SOF_LIB_DMA_H__`.
- **Integration role**: Platform capability/config input for DMA subsystem and audio/frontend DMA routing.
- **Risks**:
  - Per-channel IRQ granularity is not modeled; drivers assuming channel-specific IRQ lines may mis-handle interrupts.
  - Static channel count may not reflect runtime partitioning/reservations.
- **Study notes**:
  - Verify DMA driver uses shared IRQ handling compatible with these macros.

## `sources/multimedia/sof/src/platform/mt8195/include/platform/lib/mailbox.h`

- **Purpose**: Maps mailbox/debug/trace/exception/stream windows onto SRAM layout and provides host IRQ trigger API.
- **Important symbols/configuration**:
  - Region aliases to memory map from `memory.h`: `MAILBOX_*_{BASE,SIZE,OFFSET}`.
  - Debug SW register writer:
    - `mailbox_sw_reg_write(size_t offset, uint32_t src)` writes to `MAILBOX_DEBUG_BASE + offset`.
  - IPI op codes: `ADSP_IPI_OP_REQ`, `ADSP_IPI_OP_RSP`.
  - Host IRQ hooks: `trigger_irq_to_host_req()`, `trigger_irq_to_host_rsp()`.
- **Dependencies**:
  - `<sof/lib/memory.h>`, `<stddef.h>`, `<stdint.h>`.
  - Volatile MMIO-like pointer write semantics.
- **Integration role**: Defines shared memory contract with host-side IPC/diagnostics and enables DSP-to-host signaling.
- **Risks**:
  - No bounds checking in `mailbox_sw_reg_write`; bad offsets can corrupt adjacent regions.
  - Correctness depends on exact mailbox layout consistency with host firmware/driver expectations.
- **Study notes**:
  - Cross-check host driver mailbox offsets/sizes and IRQ semantics for request vs response flows.

## `sources/multimedia/sof/src/platform/mt8195/include/platform/lib/memory.h`

- **Purpose**: Full MT8195 SOF memory layout/config header (DRAM/SRAM partitioning, mailbox windows, heap pools, stack, address translation helpers).
- **Important symbols/configuration**:
  - `BOOT_WITH_DRAM` enabled: uses DRAM as SRAM1-equivalent heap region.
  - Physical map: `DRAM_BASE`, `DRAM_SIZE`, `DRAM_AUDIO_SHARED_SIZE`, `SRAM0_BASE/SIZE`, `SRAM1_BASE/SIZE`.
  - Reserved ELF regions: `UUID_ENTRY_ELF_*`, `LOG_ENTRY_ELF_*`, `EXT_MANIFEST_ELF_*`.
  - Mailbox layout chain: `SRAM_OUTBOX/INBOX/DEBUG/EXCEPT/STREAM/TRACE_*`, `SOF_MAILBOX_SIZE`.
  - Heap config:
    - Runtime bucket counts `HEAP_RT_COUNT*`.
    - System runtime counts `HEAP_SYS_RT_COUNT*`.
    - Region bases/sizes: `HEAP_SYSTEM_*`, `HEAP_SYS_RUNTIME_*`, `HEAP_RUNTIME_*`, `HEAP_BUFFER_*`.
  - Stack: `SOF_STACK_SIZE`, `SOF_STACK_BASE`, `SOF_STACK_END`.
  - SMP/cache helpers mostly no-op for this platform: `SHARED_DATA`, `platform_shared_get`, `platform_rfree_prepare`, `cache_to_uncache(...)` etc.
  - Address translation identity: `host_to_local(addr)`, `local_to_host(addr)`.
  - API: `platform_init_memmap(struct sof *sof);`
- **Dependencies**:
  - `<rtos/cache.h>`, `<xtensa/config/core-isa.h>`.
  - Conditional C-only section excludes assembler/linker.
- **Integration role**: Authoritative platform memory contract used by linker assumptions, allocator setup, mailbox IPC, and runtime stack/task sizing.
- **Risks**:
  - Heavy macro arithmetic; small constant mismatch can overlap heap/mailbox/stack/reserved areas.
  - Comments conflict with values in places (example stack comment vs `0x8000`), which can mislead maintenance.
  - Identity cache/address helpers assume non-SMP/non-aliased memory behavior; portability risk for future variants.
- **Study notes**:
  - Validate computed end addresses for all regions against linker script and host expectations.
  - Audit reserved region sizing synchronization with host side (comment explicitly says DRAM size must sync).

## `sources/multimedia/sof/src/platform/mt8195/include/platform/lib/pm_runtime.h`

- **Purpose**: Stubbed platform runtime PM interface for MT8195.
- **Important symbols/configuration**:
  - Inline no-op implementations:
    - `platform_pm_runtime_init/get/put/enable/disable`.
    - `platform_pm_runtime_is_active(...)` always returns `false`.
- **Dependencies**:
  - `<stdint.h>`, forward decl `struct pm_runtime_data`.
  - Uses `bool` return type without including `<stdbool.h>` here (likely provided by upstream include chain).
  - Include-gate contract via `__SOF_LIB_PM_RUNTIME_H__`.
- **Integration role**: Satisfies generic runtime PM API while effectively disabling platform-level runtime PM behavior.
- **Risks**:
  - Always-false `is_active` may affect logic that assumes real PM state tracking.
  - Hidden compile dependency on `bool` definition from external headers.
- **Study notes**:
  - Check callers for reliance on side effects from `get/put`; on this platform they currently do nothing.
  - Confirm whether power gating is intentionally unmanaged or handled elsewhere (outside this interface).

