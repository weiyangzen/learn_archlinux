# Research: sources/multimedia/sof/src/platform/meteorlake/include/platform/lib/mailbox.h

Source group: `group-026025-d068f7fb82c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/platform/meteorlake/include/platform/lib/clk.h`

- **Purpose**
  - Meteorlake platform clock overlay for SOF, intended to be included only through `sof/lib/clk.h`.
  - Selects CPU frequency index semantics and core baseline CPS usage constants.

- **Important symbols / configuration**
  - `CLK_MAX_CPU_HZ` → `CONFIG_XTENSA_CCOUNT_HZ` (ties max CPU Hz to Xtensa counter clock Kconfig).
  - Frequency index mapping:
    - `CPU_WOVCRO_FREQ_IDX = 0`
    - `CPU_IPLL_FREQ_IDX = 1`
    - `CPU_LOWEST_FREQ_IDX = CPU_WOVCRO_FREQ_IDX`
    - `CPU_DEFAULT_IDX = CPU_IPLL_FREQ_IDX`
    - `NUM_CPU_FREQ = 2`
  - Core base load constants:
    - `PRIMARY_CORE_BASE_CPS_USAGE = 20000`
    - `SECONDARY_CORE_BASE_CPS_USAGE = 10000`

- **Dependencies**
  - Includes `ace/lib/clk.h`.
  - Requires `__SOF_LIB_CLK_H__` to be pre-defined (enforced include path contract).

- **Integration role**
  - Provides platform-specific compile-time clock/frequency policy used by common SOF clock code.

- **Risks**
  - Hard-coded frequency index ordering must stay aligned with actual platform frequency table in lower layers.
  - If `CONFIG_XTENSA_CCOUNT_HZ` or DVFS assumptions drift, scheduling/load heuristics may become inaccurate.
  - Direct include outside intended wrapper triggers build error.

- **Study notes**
  - Cross-check where `CPU_*_FREQ_IDX` are consumed to verify index-to-HW mapping.
  - Trace usage of `*_BASE_CPS_USAGE` in scheduler/perf accounting paths.

---

### `sources/multimedia/sof/src/platform/meteorlake/include/platform/lib/mailbox.h`

- **Purpose**
  - Thin Meteorlake mailbox platform wrapper; effectively delegates to ACE mailbox definitions.

- **Important symbols / configuration**
  - No new mailbox constants/macros defined here; this file is a gate + include shim.

- **Dependencies**
  - Includes `ace/lib/mailbox.h`.
  - Inclusion restricted by `__SOF_LIB_MAILBOX_H__` guard contract.

- **Integration role**
  - Maintains consistent platform include structure while reusing ACE mailbox implementation.

- **Risks**
  - Minimal local risk; primary risk is hidden coupling to ACE mailbox layout/API changes.
  - Mis-include path causes compile-time `#error`.

- **Study notes**
  - Real mailbox addressing/protocol details are in `ace/lib/mailbox.h`; this file is only an indirection layer.

---

### `sources/multimedia/sof/src/platform/meteorlake/include/platform/lib/memory.h`

- **Purpose**
  - Defines Meteorlake memory map fragments (SRAM windows/regions), heap topology counts, stack size, and optional cold-section placement attributes.

- **Important symbols / configuration**
  - Zephyr-preferred SoC memory defs:
    - `#ifdef __ZEPHYR__` includes `adsp_memory.h` first.
  - Window base helper:
    - `WIN_BASE(n) = DT_REG_ADDR(DT_PHANDLE(MEM_WINDOW_NODE(n), memory))`
  - SRAM region layout:
    - Window 0: `SRAM_SW_REG_BASE/SIZE`, `SRAM_OUTBOX_BASE/SIZE`
    - Window 1: `SRAM_INBOX_BASE/SIZE` (`WIN_SIZE(1)`-driven)
    - Window 2: `SRAM_DEBUG_BASE/SIZE`, `SRAM_EXCEPT_BASE/SIZE`, `SRAM_STREAM_BASE/SIZE`
  - Stack/heap config:
    - `SOF_STACK_SIZE = 0x1000`
    - Heap instance counts by class (`PLATFORM_HEAP_SYSTEM`, `..._RUNTIME`, shared/buffer heaps).
    - `HEAPMEM_SIZE = CONFIG_SOF_ZEPHYR_HEAP_SIZE`
  - Conditional cold placement:
    - Defines `__cold`/`__cold_rodata` when `CONFIG_COLD_STORE_EXECUTE_DRAM` and extension-build conditions match.

- **Dependencies**
  - `ace/lib/memory.h`, `mem_window.h`, `sof/lib/cpu.h`.
  - Devicetree macros (`DT_*`, `MEM_WINDOW_NODE`, `WIN*_OFFSET`, `WIN_SIZE`).
  - Kconfig symbols (`CONFIG_CORE_COUNT`, `CONFIG_SOF_ZEPHYR_HEAP_SIZE`, cold/extension flags).
  - Include restricted by `__SOF_LIB_MEMORY_H__`.

- **Integration role**
  - Central platform memory contract used by mailbox/debug/exception/stream paths and allocator setup.
  - Bridges Zephyr SoC memory description with SOF/ACE shared memory abstractions.

- **Risks**
  - Region offsets/sizes are partially hard-coded; mismatch with real memory windows can corrupt mailbox/debug/stream buffers.
  - Heavy compile-time dependency on DT + Kconfig consistency.
  - Heap count assumptions (`one per core`) depend on runtime/core topology staying aligned with `CONFIG_CORE_COUNT`.
  - Conditional `__cold` attributes may change section placement behavior across build modes.

- **Study notes**
  - Verify `WIN*_OFFSET` and `WIN_SIZE()` definitions in `mem_window.h` and board DT for exact physical mapping.
  - Trace allocators that consume `PLATFORM_HEAP_*` counts to confirm per-core/shared heap instantiation.
  - Inspect linker script/section map to validate `.cold` and `.coldrodata` placement when enabled.

