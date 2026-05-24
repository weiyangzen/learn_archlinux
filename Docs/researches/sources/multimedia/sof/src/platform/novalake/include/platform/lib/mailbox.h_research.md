# Research: sources/multimedia/sof/src/platform/novalake/include/platform/lib/mailbox.h

Source group: `group-026069-17f07cebee62`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/platform/novalake/include/platform/lib/clk.h`

**Purpose**
- Novalake platform clock overlay for SOF’s common `sof/lib/clk.h` path.
- Defines CPU frequency index conventions and max CPU clock constant for this platform.

**Important symbols / configuration**
- `CLK_MAX_CPU_HZ` → `CONFIG_XTENSA_CCOUNT_HZ` (ties max CPU Hz to Xtensa cycle counter config).
- Frequency indices:
  - `CPU_WOVCRO_FREQ_IDX` = `0`
  - `CPU_LPRO_FREQ_IDX` = `1`
  - `CPU_HPRO_FREQ_IDX` = `2`
  - `CPU_LOWEST_FREQ_IDX` aliases WoV/CRO index
  - `CPU_DEFAULT_IDX` aliases high-performance index
  - `NUM_CPU_FREQ` = `3`
- Inclusion guard policy requires `__SOF_LIB_CLK_H__`; direct inclusion is blocked by `#error`.

**Dependencies**
- `#include <ace/lib/clk.h>`
- Kconfig symbol `CONFIG_XTENSA_CCOUNT_HZ`.

**Integration role**
- Supplies Novalake-specific clock/frequency table semantics while reusing ACE clock infrastructure.
- Likely consumed by CPU frequency selection/governor code that uses index-based frequency profiles.

**Risks**
- Index ordering is ABI-like within firmware logic; changing meanings/order can silently break policy assumptions.
- `CLK_MAX_CPU_HZ` correctness depends on Kconfig alignment with real silicon clocking.

**Study notes**
- Cross-check where `CPU_DEFAULT_IDX` and `NUM_CPU_FREQ` are consumed to confirm expected profile ordering.
- Verify whether WoV/CRO is always valid as “lowest” in all Novalake SKUs/power modes.

---

## `sources/multimedia/sof/src/platform/novalake/include/platform/lib/mailbox.h`

**Purpose**
- Thin Novalake mailbox platform header that delegates to ACE mailbox definitions.

**Important symbols / configuration**
- No new mailbox constants/macros defined here; acts as include indirection layer.
- Enforces inclusion via `sof/lib/mailbox.h` (`__SOF_LIB_MAILBOX_H__` gate + `#error` on misuse).

**Dependencies**
- `#include <ace/lib/mailbox.h>`.

**Integration role**
- Keeps platform include structure consistent while inheriting mailbox layout/behavior from ACE common platform support.

**Risks**
- Minimal local risk; main risk is hidden coupling to ACE mailbox contract without local overrides.
- Debugging can be harder since Novalake-specific mailbox behavior is not visible here.

**Study notes**
- For functional mailbox details, inspect `ace/lib/mailbox.h` and mailbox users (IPC paths, host/DSP message windows).

---

## `sources/multimedia/sof/src/platform/novalake/include/platform/lib/memory.h`

**Purpose**
- Defines Novalake DSP SRAM window layout, stack/heap configuration macros, and optional cold-section attributes.

**Important symbols / configuration**
- Prioritizes Zephyr SoC memory definitions first: `#include <adsp_memory.h>`.
- Window base macro:
  - `WIN_BASE(n)` uses devicetree (`DT_REG_ADDR(DT_PHANDLE(MEM_WINDOW_NODE(n), memory))`).
- HP SRAM mapping:
  - Window 0: `SRAM_SW_REG_BASE/SIZE`, `SRAM_OUTBOX_BASE/SIZE`
  - Window 1: `SRAM_INBOX_BASE/SIZE`
  - Window 2: `SRAM_DEBUG_BASE/SIZE`, `SRAM_EXCEPT_BASE/SIZE`, `SRAM_STREAM_BASE/SIZE`
- Stack and heaps:
  - `SOF_STACK_SIZE` from `CONFIG_SOF_STACK_SIZE`
  - Heap instance counts by type (`PLATFORM_HEAP_*`) mostly tied to `CONFIG_CORE_COUNT`
  - `HEAPMEM_SIZE` from `CONFIG_SOF_ZEPHYR_HEAP_SIZE`
- Conditional section attributes:
  - Defines `__cold` and `__cold_rodata` when `CONFIG_COLD_STORE_EXECUTE_DRAM` and extension-build conditions are satisfied.

**Dependencies**
- Headers: `adsp_memory.h`, `ace/lib/memory.h`, `mem_window.h`, `sof/lib/cpu.h`.
- Devicetree macros (`DT_*`) and memory window macros (`WIN*_OFFSET`, `WIN_SIZE`).
- Kconfig symbols: `CONFIG_CORE_COUNT`, `CONFIG_SOF_STACK_SIZE`, `CONFIG_SOF_ZEPHYR_HEAP_SIZE`, `CONFIG_COLD_STORE_EXECUTE_DRAM`, `CONFIG_LLEXT_TYPE_ELF_RELOCATABLE`, `LL_EXTENSION_BUILD`.

**Integration role**
- Central platform memory contract used by IPC/mailbox placement, debug/exception buffers, stream region, and heap allocator setup.
- Bridges Zephyr devicetree/Kconfig to SOF runtime memory model.

**Risks**
- Fixed subregion sizes/offset composition can overlap if upstream window constants change.
- Strong dependence on devicetree correctness (`MEM_WINDOW_NODE`, phandles, register addresses).
- Heap count sizing tied to core count may under/over-provision if workload assumptions change.
- Conditional `__cold` section behavior can differ across build modes, affecting placement/perf assumptions.

**Study notes**
- Validate resolved addresses/sizes against generated DTS and linker map for each build target.
- Trace consumers of `SRAM_*` regions (IPC, debug dump, exception handling, stream path) to confirm no region contention.
- Check how `__cold`/`.coldrodata` sections are linked and loaded in DRAM execute-cold-store configurations.

