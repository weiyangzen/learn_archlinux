# Research: sources/multimedia/sof/src/platform/ace30/include/platform/lib/mailbox.h

Source group: `group-025921-a37604330efb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/platform/ace30/include/platform/lib/clk.h`

- **Purpose**: ACE30 platform specialization of clock-related constants for SOF’s common `sof/lib/clk.h` path. It maps CPU frequency indices and baseline CPS usage to platform/Kconfig values.
- **Important symbols/config**:
  - `CLK_MAX_CPU_HZ` -> `CONFIG_XTENSA_CCOUNT_HZ` (ties max CPU Hz to Xtensa cycle counter config).
  - Frequency indices: `CPU_WOVCRO_FREQ_IDX` (`0`), `CPU_LPRO_FREQ_IDX` (`1`), `CPU_HPRO_FREQ_IDX` (`2`).
  - Policy defaults: `CPU_LOWEST_FREQ_IDX` = WoV/CRO index, `CPU_DEFAULT_IDX` = HPRO.
  - `NUM_CPU_FREQ` = `3`.
  - Core baseline load model: `PRIMARY_CORE_BASE_CPS_USAGE` (`20000`), `SECONDARY_CORE_BASE_CPS_USAGE` (`10000`).
- **Dependencies**:
  - Includes `ace/lib/clk.h`.
  - Requires `__SOF_LIB_CLK_H__` (enforced include layering through top-level SOF header).
  - Uses Kconfig symbol `CONFIG_XTENSA_CCOUNT_HZ`.
- **Integration role**: Supplies platform constants consumed by generic clock/governor logic, especially index-based frequency selection and per-core CPS assumptions.
- **Risks**:
  - Index constants are hardcoded; mismatch with real DVFS table ordering would cause wrong frequency selection.
  - CPS baseline constants are static and may drift from silicon/firmware behavior.
  - Strict include guard pattern can break direct includes in out-of-tree code.
- **Study notes**:
  - Trace where `CPU_*_FREQ_IDX` are dereferenced in runtime clock policy.
  - Verify `NUM_CPU_FREQ` matches actual ACE30 available operating points.

---

### `sources/multimedia/sof/src/platform/ace30/include/platform/lib/mailbox.h`

- **Purpose**: Thin ACE30 platform wrapper for mailbox definitions routed through SOF’s common include structure.
- **Important symbols/config**:
  - No new mailbox addresses/sizes defined here; purely includes `ace/lib/mailbox.h`.
  - Include contract enforced by `__SOF_LIB_MAILBOX_H__`.
- **Dependencies**:
  - `ace/lib/mailbox.h` holds actual platform mailbox details.
  - Top-level `sof/lib/mailbox.h` must be the entry point.
- **Integration role**: Keeps platform include tree consistent while centralizing mailbox implementation in ACE shared layer.
- **Risks**:
  - Very low local risk; primary risk is hidden in transitive dependency (`ace/lib/mailbox.h`).
  - Direct include misuse triggers compile-time error.
- **Study notes**:
  - For mailbox layout/protocol, inspect `ace/lib/mailbox.h` and users of `sof/lib/mailbox.h`.

---

### `sources/multimedia/sof/src/platform/ace30/include/platform/lib/memory.h`

- **Purpose**: Defines ACE30 memory window layout, mailbox/debug/exception/stream SRAM regions, stack size, heap topology, and optional cold-section attributes.
- **Important symbols/config**:
  - Window base macro: `WIN_BASE(n)` via devicetree (`DT_REG_ADDR(DT_PHANDLE(...))`).
  - SRAM regions:
    - `SRAM_SW_REG_BASE/SIZE` (window 0, `0x1000`).
    - `SRAM_OUTBOX_BASE/SIZE` (after SW_REG, `0x1000`).
    - `SRAM_INBOX_BASE/SIZE` (window 1, dynamic size via `WIN_SIZE(1)`).
    - `SRAM_DEBUG_BASE/SIZE` (`0x800`), `SRAM_EXCEPT_BASE/SIZE` (`0x800`), `SRAM_STREAM_BASE/SIZE` (`0x1000`) in window 2.
  - Stack: `SOF_STACK_SIZE` = `0x1000`.
  - Heap counts:
    - `PLATFORM_HEAP_SYSTEM`/`_RUNTIME` = `CONFIG_CORE_COUNT` (per-core heaps),
    - shared/runtime/system/buffer heap counts: `1/1/1/2`.
  - Heap memory size: `HEAPMEM_SIZE` = `CONFIG_SOF_ZEPHYR_HEAP_SIZE`.
  - Optional section attrs under config gate:
    - `__cold` -> `.cold`, `__cold_rodata` -> `.coldrodata` when cold-store execute DRAM plus LLEXT condition is true.
- **Dependencies**:
  - Includes: `adsp_memory.h` (prioritized), `ace/lib/memory.h`, `mem_window.h`, `sof/lib/cpu.h`.
  - Strong dependence on Zephyr devicetree macros and Kconfig symbols (`CONFIG_CORE_COUNT`, `CONFIG_SOF_ZEPHYR_HEAP_SIZE`, cold-store/LLEXT configs).
  - Requires `__SOF_LIB_MEMORY_H__` include path discipline.
- **Integration role**: Core platform memory contract consumed by allocators, IPC/mailbox paths, debug/exception handlers, and stack/heap setup during boot/runtime.
- **Risks**:
  - Region arithmetic is manual; offset/size drift can cause overlap/corruption.
  - Devicetree window definitions must match these assumptions (`WINx_OFFSET`, `WIN_SIZE`).
  - Heap-count macros tied to core count; misconfiguration impacts memory pressure/per-core isolation.
  - Conditional section placement (`.cold`, `.coldrodata`) can affect linker layout and runtime access if configs change.
- **Study notes**:
  - Validate actual linker script + devicetree against these region boundaries.
  - Check where `SRAM_*` bases are consumed (IPC, logs, exception dumps) to confirm alignment/size expectations.
  - Review allocator init for mapping of `PLATFORM_HEAP_*` counts to concrete heap instances.

