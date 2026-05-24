# Research: sources/multimedia/sof/src/platform/ace30/lib/clk.c

Source group: `group-025923-9526abc08119`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/src/platform/ace30/lib/clk.c`

**Purpose**
- Defines the ACE30 platform CPU frequency table and exposes it through the global `cpu_freq` pointer expected by the clock/RTOS layer.

**Important symbols / configuration**
- `platform_cpu_freq` (`static const struct freq_table[]`):
  - `{ 38400000, 38400 }`
  - `{ 120000000, 120000 }`
  - `{ CLK_MAX_CPU_HZ, 400000 }`
- `STATIC_ASSERT(ARRAY_SIZE(platform_cpu_freq) == NUM_CPU_FREQ, ...)`:
  - Build-time guard ensuring table length matches platform-wide frequency-count contract.
- `const struct freq_table *cpu_freq = platform_cpu_freq;`
  - Public binding used by other code to read CPU frequency options.

**Dependencies**
- `<sof/common.h>`:
  - Provides common macros/utilities (`ARRAY_SIZE`, `STATIC_ASSERT` likely via common headers).
- `<rtos/clk.h>`:
  - Declares `struct freq_table`, `NUM_CPU_FREQ`, `CLK_MAX_CPU_HZ`, and `cpu_freq` extern contract.

**Integration role**
- Platform-specific implementation backing generic clock management code.
- Supplies discrete operating points (Hz + likely corresponding kHz/tick representation) used for CPU clock selection/scaling logic elsewhere.

**Risks / maintenance concerns**
- Tight coupling to `NUM_CPU_FREQ`; any mismatch causes compile failure (good safety, but requires synchronized updates).
- Meaning/units of second field (`38400`, `120000`, `400000`) must remain consistent with `freq_table` semantics; misinterpretation could break timing/perf behavior.
- `CLK_MAX_CPU_HZ` as last entry implies dependency on global max constant correctness.

**Study notes**
- Next step: inspect `rtos/clk.h` to confirm `freq_table` field semantics and how `cpu_freq` is consumed.
- Verify whether ordering of entries is assumed (ascending frequency) by clock-selection code.

