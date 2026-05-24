# Research: sources/multimedia/sof/src/platform/intel/cavs/include/cavs/lib/power_down.h

Source group: `group-026012-3e5b5ad9df2d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/src/platform/intel/cavs/include/cavs/lib/mailbox.h`

- **Purpose**
  - Defines cAVS mailbox window layout bindings (trace/debug/exception/stream/inbox/outbox/SW registers) and inline helpers for SW register access.
  - Enforces layering: can only be included via `platform/lib/mailbox.h` (`__PLATFORM_LIB_MAILBOX_H__` gate).

- **Important symbols / configuration**
  - Window macros map directly to platform SRAM macros: `MAILBOX_*_{BASE,SIZE,OFFSET}` from `SRAM_*`.
  - SW register accessors:
    - `mailbox_sw_reg_write`, `mailbox_sw_reg_read`
    - `mailbox_sw_reg_write64`, `mailbox_sw_reg_read64`
    - `mailbox_sw_regs_write` (bulk copy via `memcpy_s`).

- **Dependencies**
  - `sof/lib/memory.h` for cache alias conversion (`cache_to_uncache`) and sparse-cache typing.
  - `rtos/string.h` for `memcpy_s`.
  - Relies on platform SRAM region constants defined elsewhere (comment points to platform `memory.h` files).

- **Integration role**
  - Low-level bridge for firmware↔host/shared mailbox communication regions.
  - Centralizes cache/uncache pointer conversion before MMIO-like SRAM window access.

- **Risks / caveats**
  - No explicit bounds checks on `offset` in scalar read/write helpers.
  - `mailbox_sw_regs_write` provides destination-size to `memcpy_s`, but return value is ignored.
  - 64-bit accesses may require natural alignment; header does not enforce alignment.
  - Heavy reliance on correct `SRAM_*` layout definitions outside this file.

- **Study notes**
  - Cross-check with actual cAVS platform SRAM layout definitions and mailbox protocol users to validate offsets/sizes.
  - Verify expected error handling policy for ignored `memcpy_s` status.

---

### FILE: `sources/multimedia/sof/src/platform/intel/cavs/include/cavs/lib/memory.h`

- **Purpose**
  - Defines platform memory/cache conventions for cAVS: alignment, cached/uncached alias conversion, shared-memory handling, and memmap init API.
  - Also include-gated to enforce inclusion through `platform/lib/memory.h`.

- **Important symbols / configuration**
  - Alignment and stack sizing:
    - `PLATFORM_DCACHE_ALIGN`, `HEAP_BUF_ALIGNMENT`
    - `PLATFORM_TASK_DEFAULT_STACK_SIZE` (`0x2000` when `CONFIG_COMP_RTNR` or `CONFIG_COMP_GOOGLE_RTC_AUDIO_PROCESSING`, else `0x1000`).
  - Shared data annotation:
    - `SHARED_DATA` section/align attribute (disabled for unit test/Zephyr).
  - Alias constants/conversion:
    - `SRAM_ALIAS_BASE`, `SRAM_ALIAS_MASK`, `SRAM_ALIAS_OFFSET`
    - `uncache_to_cache`, `cache_to_uncache`, `is_uncached`, `cache_to_uncache_init`.
  - Shared-memory helper:
    - `platform_shared_get` invalidates D-cache and returns uncached pointer on SMP non-Zephyr.
  - API/mapping:
    - `platform_init_memmap(struct sof *sof)`
    - `host_to_local` / `local_to_host` identity macros.

- **Dependencies**
  - `rtos/cache.h` (`DCACHE_LINE_SIZE`, invalidate routines).
  - `sof/common.h`, optional `sof/lib/cpu.h`.
  - Build-time flags: `UNIT_TEST`, `__ZEPHYR__`, `CONFIG_CORE_COUNT`, component config flags.

- **Integration role**
  - Core platform contract used by allocators/shared-memory users and code that must move between cacheable and uncacheable aliases.
  - Enables consistent behavior across production, test, and Zephyr builds via conditional macros.

- **Risks / caveats**
  - Correctness depends on platform-provided `SRAM_UNCACHED_ALIAS` and SRAM alias bit layout.
  - Pointer math uses integer casts and alias-bit operations; portability assumes target address model.
  - Unit-test/Zephyr paths bypass alias behavior, so cache-coherency issues can be masked in those environments.

- **Study notes**
  - Inspect platform-specific definitions of `SRAM_UNCACHED_ALIAS` and memory map initialization implementation.
  - Trace callers of `platform_shared_get` to confirm shared buffers are consistently converted/invalidate-managed.

---

### FILE: `sources/multimedia/sof/src/platform/intel/cavs/include/cavs/lib/power_down.h`

- **Purpose**
  - Declares platform power-down entrypoint for cAVS DSP shutdown flow.

- **Important symbols / configuration**
  - `void power_down(bool disable_lpsram, uint32_t __sparse_cache *hpsram_pwrgating_mask);`
  - Contract in comment: routine locks code in L1 cache, powers down memories, and never returns.

- **Dependencies**
  - `sof/compiler_attributes.h` for sparse-cache annotations.
  - Standard `stdbool.h`, `stdint.h`.

- **Integration role**
  - Serves as API boundary for low-power transition logic (LPSRAM toggle + HPSRAM segment gating mask input).

- **Risks / caveats**
  - “Never quits” behavior is documented but not enforced in signature (no explicit `noreturn` attribute shown here).
  - Caller must provide valid power-gating mask pointer semantics (cached/uncached expectations implied by `__sparse_cache`).

- **Study notes**
  - Review implementation site to confirm non-return semantics, cache residency handling, and mask bit-to-EBB mapping.

