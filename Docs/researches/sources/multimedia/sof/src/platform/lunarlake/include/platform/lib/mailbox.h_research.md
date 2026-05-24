# Research: sources/multimedia/sof/src/platform/lunarlake/include/platform/lib/mailbox.h

Source group: `group-026021-142ed78c22d1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/platform/lunarlake/include/platform/lib/clk.h`

**Purpose**
Platform-specific clock policy layer for Lunar Lake, intended to be included only via `sof/lib/clk.h`.

**Important symbols / configuration**
- `CLK_MAX_CPU_HZ = CONFIG_XTENSA_CCOUNT_HZ`
- CPU frequency indices:
  - `CPU_WOVCRO_FREQ_IDX = 0`
  - `CPU_IPLL_FREQ_IDX = 1`
  - `CPU_LOWEST_FREQ_IDX = CPU_WOVCRO_FREQ_IDX`
  - `CPU_DEFAULT_IDX = CPU_IPLL_FREQ_IDX`
  - `NUM_CPU_FREQ = 2`
- Core base CPS usage constants:
  - `PRIMARY_CORE_BASE_CPS_USAGE = 20000`
  - `SECONDARY_CORE_BASE_CPS_USAGE = 10000`

**Dependencies**
- Includes `ace/lib/clk.h`
- Build-time configs from Kconfig (`CONFIG_XTENSA_CCOUNT_HZ`)

**Integration role**
Defines Lunar Lake CPU frequency indexing and baseline scheduling/load assumptions used by common clock/perf code.

**Risks**
- Index/value drift if underlying ACE clock tables change but this header is not updated.
- Hardcoded CPS usage values may misrepresent real per-core cost on future steppings/tuning.

**Study notes**
- The outer `#ifdef __SOF_LIB_CLK_H__` enforces include discipline (must come through SOF public clock header).

---

## `sources/multimedia/sof/src/platform/lunarlake/include/platform/lib/mailbox.h`

**Purpose**
Thin Lunar Lake mailbox platform wrapper, enforcing correct include path.

**Important symbols / configuration**
- No new mailbox constants/macros defined here; only include gating.

**Dependencies**
- Includes `ace/lib/mailbox.h`

**Integration role**
Acts as platform hook point while currently delegating implementation/details fully to ACE layer.

**Risks**
- Minimal in current form; main risk is hidden coupling to ACE mailbox contract without local overrides.

**Study notes**
- Same enforced include pattern: only valid when included from `sof/lib/mailbox.h`.

---

## `sources/multimedia/sof/src/platform/lunarlake/include/platform/lib/memory.h`

**Purpose**
Lunar Lake memory map/config header: SRAM window layout, heap topology, stack sizing, and optional cold-section placement.

**Important symbols / configuration**
- Zephyr-priority SoC memory defs:
  - `#ifdef __ZEPHYR__` include `<adsp_memory.h>`
- Window base macro:
  - `WIN_BASE(n) = DT_REG_ADDR(DT_PHANDLE(MEM_WINDOW_NODE(n), memory))`
- SRAM regions:
  - Window0: `SRAM_SW_REG_BASE/SIZE`, `SRAM_OUTBOX_BASE/SIZE`
  - Window1: `SRAM_INBOX_BASE/SIZE`
  - Window2: `SRAM_DEBUG_BASE/SIZE`, `SRAM_EXCEPT_BASE/SIZE`, `SRAM_STREAM_BASE/SIZE`
- Stack/heap:
  - `SOF_STACK_SIZE = 0x1000`
  - Heap counts keyed to `CONFIG_CORE_COUNT` for per-core system/runtime heaps
  - `HEAPMEM_SIZE = CONFIG_SOF_ZEPHYR_HEAP_SIZE`
- Conditional section attributes:
  - `__cold`, `__cold_rodata` mapped to `.cold` / `.coldrodata` when cold-store + extension conditions are met.

**Dependencies**
- `ace/lib/memory.h`, `mem_window.h`, `sof/lib/cpu.h`
- Zephyr Devicetree macros (`DT_*`, `MEM_WINDOW_NODE`, `WIN*_OFFSET`, `WIN_SIZE`)
- Kconfig flags (`CONFIG_CORE_COUNT`, `CONFIG_SOF_ZEPHYR_HEAP_SIZE`, cold-store/extension flags)

**Integration role**
Central platform memory contract consumed by mailbox/debug/stream subsystems and allocator setup; bridges Zephyr DT memory description to SOF/ACE runtime macros.

**Risks**
- Strong compile-time coupling to DT/Kconfig correctness; missing/incorrect window nodes or offsets will break layout.
- Region sizes/offset arithmetic are hardcoded and can cause overlaps if platform memory map changes.
- Conditional `__cold` macros only exist under specific configs, which may create portability/annotation inconsistency across builds.

**Study notes**
- Include guard pattern again enforces inclusion via `sof/lib/memory.h`.
- Region layout is sequential in window 2 (`DEBUG -> EXCEPT -> STREAM`), worth cross-checking against linker/runtime users when debugging memory corruption.

