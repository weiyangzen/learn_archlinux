# Research: sources/multimedia/sof/src/platform/imx95/lib/clk.c

Source group: `group-026002-931c958c8db0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/platform/imx95/lib/clk.c`

**Purpose**
- Defines i.MX95 platform clock metadata used by SOF at startup.
- Initializes per-core `clock_info` entries and attaches them to `sof->clocks`.

**Important symbols / configuration**
- `platform_cpu_freq[]` (`struct freq_table`, single entry):
  - `.freq = CONFIG_SYS_CLOCK_HW_CYCLES_PER_SEC`
  - `.ticks_per_msec = CONFIG_SYS_CLOCK_TICKS_PER_SEC * 1000`
- `platform_clocks_info[NUM_CLOCKS]`: static storage for runtime clock descriptors.
- `platform_clock_init(struct sof *sof)`:
  - Assigns `sof->clocks = platform_clocks_info`.
  - For each core `i < CONFIG_CORE_COUNT`, sets:
    - `freqs_num = NUM_CPU_FREQ`
    - `freqs = platform_cpu_freq`
    - `default_freq_idx = CPU_DEFAULT_IDX`
    - `current_freq_idx = CPU_DEFAULT_IDX`
    - `notification_id = NOTIFIER_ID_CPU_FREQ`
    - `notification_mask = NOTIFIER_TARGET_CORE_MASK(i)`
    - `set_freq = NULL` (no runtime frequency switch callback)

**Dependencies**
- `#include <rtos/clk.h>` for clock/frequency structures and constants.
- `#include <sof/lib/notifier.h>` for notifier IDs/masks.
- Build-time macros: `CONFIG_SYS_CLOCK_HW_CYCLES_PER_SEC`, `CONFIG_SYS_CLOCK_TICKS_PER_SEC`, `CONFIG_CORE_COUNT`, `NUM_CLOCKS`, `NUM_CPU_FREQ`, `CPU_DEFAULT_IDX`.

**Integration role**
- Early platform hook populating SOF clock topology/state.
- Connects clock state to notifier infrastructure for per-core CPU-frequency events.

**Risks / caveats**
- `set_freq = NULL` implies fixed-frequency behavior unless handled elsewhere.
- Only indices `[0 .. CONFIG_CORE_COUNT-1]` are initialized; any additional `NUM_CLOCKS` entries remain default-zero.
- `ticks_per_msec` uses `* 1000`; naming suggests this may need semantic verification against `freq_table` expectations.

**Study notes**
- Confirm `NUM_CLOCKS` vs `CONFIG_CORE_COUNT` relationship on i.MX95.
- Trace consumers of `clock_info.set_freq` to verify no runtime DVFS path is required.
- Validate intended unit contract for `ticks_per_msec` in `struct freq_table` to rule out conversion mismatch.

