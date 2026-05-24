# Research: sources/multimedia/sof/src/platform/imx8m_cm7/lib/clk.c

Source group: `group-025983-f5349b0ad0c3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/src/platform/imx8m_cm7/lib/clk.c`

**Purpose**
- Provides platform clock metadata initialization for SOF on `imx8m_cm7`.
- Defines a single CPU frequency entry and wires per-core `clock_info` records into the top-level `sof` object.

**Important symbols / configuration**
- `platform_cpu_freq[]` (`static const struct freq_table`):
  - One frequency point from `CONFIG_SYS_CLOCK_HW_CYCLES_PER_SEC`.
  - Tick conversion from `CONFIG_SYS_CLOCK_TICKS_PER_SEC / 1000`.
- `platform_clocks_info[NUM_CLOCKS]`:
  - Static storage backing `sof->clocks`.
- `platform_clock_init(struct sof *sof)`:
  - Assigns `sof->clocks` to platform storage.
  - Initializes entries for `i in [0, CONFIG_CORE_COUNT)`.
  - Sets:
    - `.freqs_num = NUM_CPU_FREQ`
    - `.freqs = platform_cpu_freq`
    - `.default_freq_idx = CPU_DEFAULT_IDX`
    - `.current_freq_idx = CPU_DEFAULT_IDX`
    - `.notification_id = NOTIFIER_ID_CPU_FREQ`
    - `.notification_mask = NOTIFIER_TARGET_CORE_MASK(i)`
    - `.set_freq = NULL` (no runtime frequency switch handler)

**Dependencies**
- Header/API dependencies:
  - `<rtos/clk.h>` for `freq_table`, `clock_info`, and clock constants/macros.
  - `<sof/lib/notifier.h>` for notifier IDs/masks.
- Build-time config/macros:
  - `CONFIG_SYS_CLOCK_HW_CYCLES_PER_SEC`
  - `CONFIG_SYS_CLOCK_TICKS_PER_SEC`
  - `CONFIG_CORE_COUNT`
  - `NUM_CLOCKS`, `NUM_CPU_FREQ`, `CPU_DEFAULT_IDX`

**Integration role**
- Platform hook that seeds SOF core clock model at startup.
- Enables notifier-based CPU-frequency event targeting per core, even though actual frequency change callback is unset.

**Risks / edge cases**
- Potential bounds mismatch: loop uses `CONFIG_CORE_COUNT`, storage is `NUM_CLOCKS`; safety depends on config consistency.
- `NUM_CPU_FREQ`/`CPU_DEFAULT_IDX` must match the single-entry table, or indices/count can become invalid.
- `set_freq = NULL` implies no DVFS action; any caller expecting active clock switching must handle null behavior.

**Study notes**
- Verify where `platform_clock_init()` is invoked in platform boot sequence.
- Cross-check macro definitions (`NUM_CLOCKS`, `NUM_CPU_FREQ`, `CPU_DEFAULT_IDX`) for this target to confirm invariants.
- Inspect notifier consumers for `NOTIFIER_ID_CPU_FREQ` to understand whether this is informational-only vs. functional DVFS flow.

