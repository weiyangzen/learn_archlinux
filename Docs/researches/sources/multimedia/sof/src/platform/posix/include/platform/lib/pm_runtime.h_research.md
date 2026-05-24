# Research: sources/multimedia/sof/src/platform/posix/include/platform/lib/pm_runtime.h

Source group: `group-026075-900d2d3d5acc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/platform/posix/include/platform/lib/clk.h`
- **Purpose:** Posix-platform clock constants plus a legacy declaration for generic clock-frequency query.
- **Important symbols/config:**
  - `CLK_MAX_CPU_HZ` maps directly to `CONFIG_SYS_CLOCK_HW_CYCLES_PER_SEC`.
  - `CPU_LPRO_FREQ_IDX` and `CPU_LOWEST_FREQ_IDX` are both `1`, implying a minimal frequency-index model.
  - `uint32_t clock_get_freq(int clock);` is declared here for historical layering reasons, but implemented in common `src/lib/clk.c`.
- **Dependencies:** Requires `CONFIG_SYS_CLOCK_HW_CYCLES_PER_SEC` from build config/Kconfig domain; function implementation lives outside this platform header.
- **Integration role:** Lets generic SOF code compile against platform clock limits while reusing common clock logic.
- **Risks:** Frequency-index model may be oversimplified for tests that assume richer DVFS behavior; declaration location can obscure ownership.
- **Study notes:** Track all call sites of `clock_get_freq()` to confirm they tolerate posix’s simplified frequency model.

### `sources/multimedia/sof/src/platform/posix/include/platform/lib/cpu.h`
- **Purpose:** Minimal CPU/platform hooks for posix target.
- **Important symbols/config:**
  - `PLATFORM_PRIMARY_CORE_ID 0` hardcodes single-primary-core identity.
  - `platform_wait_for_interrupt(int lvl)` is declared (implementation elsewhere).
- **Dependencies:** Depends on platform implementation file for WFI behavior; no local includes.
- **Integration role:** Provides CPU abstraction entry points expected by scheduler/idle paths.
- **Risks:** If posix emulation is single-threaded or synthetic, `platform_wait_for_interrupt()` semantics may diverge from hardware expectations.
- **Study notes:** Verify whether `lvl` is used or ignored in posix implementation and how wake conditions are simulated.

### `sources/multimedia/sof/src/platform/posix/include/platform/lib/dai.h`
- **Purpose:** Defines static DAI topology/capacity constants for posix build.
- **Important symbols/config:**
  - `DAI_NUM_ALH_BI_DIR_LINKS_GROUP 4`
  - `DAI_NUM_HDA_IN 10`, `DAI_NUM_HDA_OUT 9`
  - `DAI_NUM_SSP_BASE 6`
  - `DAI_NUM_ALH_BI_DIR_LINKS 16`
- **Dependencies:** Consumed by DAI enumeration/allocation logic in broader SOF audio pipeline code.
- **Integration role:** Supplies compile-time limits that shape virtual interface availability in tests/simulation.
- **Risks:** Mismatch with real platform capabilities can hide bugs or create false positives in topology tests.
- **Study notes:** Compare these constants with actual posix DAI drivers and any topology manifests to ensure consistency.

### `sources/multimedia/sof/src/platform/posix/include/platform/lib/dma.h`
- **Purpose:** Posix DMA platform constants and IRQ macros.
- **Important symbols/config:**
  - `FIXME_DMA_IRQ 999`
  - `dma_chan_irq(dma, chan)` and `dma_chan_irq_name(dma, chan)` return placeholder values.
  - `PLATFORM_NUM_DMACS 6`, `PLATFORM_MAX_DMA_CHAN 9`
- **Dependencies:** Included by generic DMA framework expecting platform IRQ/channel mapping.
- **Integration role:** Provides enough compile-time surface for DMA code on posix despite lacking real interrupt wiring.
- **Risks:** Placeholder IRQ/name can mask IRQ-routing issues; tests relying on realistic IRQ identity may be misleading.
- **Study notes:** Identify whether DMA tests on posix are polling-only or if any path consumes IRQ metadata meaningfully.

### `sources/multimedia/sof/src/platform/posix/include/platform/lib/mailbox.h`
- **Purpose:** Stubbed mailbox software-register accessors for posix.
- **Important symbols/config:**
  - Includes `platform/lib/memory.h`.
  - `mailbox_sw_reg_read*()` always return `0`.
  - `mailbox_sw_reg_write()` / `mailbox_sw_regs_write()` are no-ops.
- **Dependencies:** Depends on mailbox memory definitions from `memory.h`; used by IPC/mailbox abstractions.
- **Integration role:** Satisfies interface contracts when posix build does not model hardware mailbox registers.
- **Risks:** Read/write no-op behavior can hide state synchronization bugs and invalidate tests expecting side effects.
- **Study notes:** Check if higher layers bypass these accessors in posix (e.g., direct shared-memory paths) to understand real IPC data flow.

### `sources/multimedia/sof/src/platform/posix/include/platform/lib/memory.h`
- **Purpose:** Core posix memory/platform mapping definitions for mailbox regions, cache conversions, and heap presence flags.
- **Important symbols/config:**
  - `PLATFORM_DCACHE_ALIGN 64`.
  - `uncache_to_cache(addr)` / `cache_to_uncache(addr)` are identity macros.
  - Declares external mailbox backing arrays: `posix_hostbox`, `posix_dspbox`, `posix_stream`, `posix_trace`.
  - Mailbox base/size macros (`MAILBOX_*_BASE`, `MAILBOX_*_SIZE`).
  - Heap flags all set to `1`: `PLATFORM_HEAP_SYSTEM`, `..._RUNTIME`, `..._BUFFER`.
  - `host_to_local(addr)` identity mapping.
  - `platform_shared_get(ptr, bytes)` returns `ptr`; `SHARED_DATA` empty.
- **Dependencies:** Requires `<stdint.h>` and external definitions of `posix_*` arrays in a source file.
- **Integration role:** Acts as the central compatibility layer that makes host-process memory look like DSP-addressable regions.
- **Risks:** Identity mappings and empty sharing annotations can conceal cache-coherency/address-translation issues that exist on real hardware.
- **Study notes:** Locate definitions and allocation sizes of `posix_*` arrays to validate alignment, bounds, and lifetime.

### `sources/multimedia/sof/src/platform/posix/include/platform/lib/pm_runtime.h`
- **Purpose:** No-op posix implementation of runtime power-management hooks.
- **Important symbols/config:**
  - Forward decl: `struct pm_runtime_data;`
  - Init/get/put/enable/disable all inline empty functions.
  - `platform_pm_runtime_is_active()` always returns `false`.
- **Dependencies:** Relies on caller-visible `uint32_t`/`bool` types via prior includes in translation units.
- **Integration role:** Lets generic PM-runtime-aware code compile/run in posix without actual device power-state management.
- **Risks:** Always-inactive status may alter control flow and skip behavior exercised on hardware; PM regressions may be invisible in posix tests.
- **Study notes:** Audit call sites that branch on `platform_pm_runtime_is_active()` to understand what functionality is effectively disabled on posix.

