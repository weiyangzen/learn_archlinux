# Research: sources/multimedia/sof/src/platform/novalake/lib/clk.c

Source group: `group-026071-e798209f913f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/src/platform/novalake/lib/clk.c`

**Purpose**
- Defines Nova Lake platform CPU frequency options for SOF clock code.
- Exposes the platform-specific frequency table through a common symbol (`cpu_freq`) used by generic clock/runtime logic.

**Important symbols / configuration**
- `platform_cpu_freq[]` (`static const struct freq_table`):
  - `{ 38400000, 38400 }`
  - `{ 120000000, 120000 }`
  - `{ CLK_MAX_CPU_HZ, CLK_MAX_CPU_HZ / 1000 }`
- `STATIC_ASSERT(ARRAY_SIZE(platform_cpu_freq) == NUM_CPU_FREQ, ...)`:
  - Compile-time contract that table length matches framework expectation (`NUM_CPU_FREQ`).
- `const struct freq_table *cpu_freq = platform_cpu_freq;`:
  - Global pointer hook consumed elsewhere in clock code.

**Dependencies**
- `<sof/common.h>` for common macros/types (`ARRAY_SIZE`, `STATIC_ASSERT`).
- `<rtos/clk.h>` for `struct freq_table`, `NUM_CPU_FREQ`, `CLK_MAX_CPU_HZ` and clock API contracts.

**Integration role**
- Platform layer contribution to shared `rtos/clk` flow.
- Lets common clock selection/governor code use Nova Lake-specific supported CPU frequencies without hardcoding per-platform logic in generic code.

**Risks / caveats**
- Tight coupling to `NUM_CPU_FREQ`: any header-side change must update this table or build breaks.
- `CLK_MAX_CPU_HZ / 1000` assumes integer truncation is acceptable for the second field unit.
- If `CLK_MAX_CPU_HZ` is redefined unexpectedly, runtime behavior and limits change indirectly.

**Study notes**
- Follow references to where `cpu_freq` is consumed (likely in generic clock init/switch paths) to confirm meaning of second `freq_table` field.
- Compare with other platform `clk.c` files to understand required shape and whether ordering has semantic meaning (e.g., low-to-high freq).

