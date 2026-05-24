# Research: sources/multimedia/sof/src/include/module/crossover/crossover_common.h

Source group: `group-025860-c837027e67e8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/include/module/crossover/crossover_common.h`

### Purpose
Shared header for SOF crossover module internals. It defines stream-count limits, per-channel filter state layout, split-function interface, and small lifecycle helpers (reset + split-function lookup).

### Important symbols / configuration
- `CROSSOVER_2WAY_NUM_SINKS`, `CROSSOVER_3WAY_NUM_SINKS`, `CROSSOVER_4WAY_NUM_SINKS`  
  Valid crossover output counts (2/3/4 way).
- `CROSSOVER_NUM_DELAYS_LR4`  
  Delay-slot count for LR4 filters (constant is declared here for consistency with LR4 handling).
- `CROSSOVER_MAX_LR4` = `3`  
  Max number of LR4 lowpass or highpass sections held per channel.
- `SOF_CROSSOVER_MAX_STREAMS` = `4`  
  Max sinks allowed by config.
- `struct crossover_state`  
  Per-channel state, with separate arrays:
  - `lowpass[CROSSOVER_MAX_LR4]`
  - `highpass[CROSSOVER_MAX_LR4]`
  each as `struct iir_state_df1`.
- `typedef crossover_split`  
  Function signature for one-sample split operation: input sample + output array + channel state.
- `extern const crossover_split crossover_split_fnmap[]`  
  Dispatch table used by `crossover_find_split_func`.
- `crossover_init_coef_ch(...)`  
  Declared initializer for one channel’s coefficients/state.
- Inline helpers:
  - `crossover_reset_state_lr4(...)`: frees `coef`/`delay`, nulls pointers.
  - `crossover_reset_state_ch(...)`: resets all low/high LR4 states.
  - `crossover_find_split_func(num_sinks)`: validates 2..4 and maps via offset `num_sinks - 2`.

### Dependencies
- `<sof/audio/module_adapter/module/generic.h>` for module memory helpers like `mod_free` and module context.
- `<sof/math/iir_df1.h>` for `iir_state_df1`.
- `<user/eq.h>` for `sof_eq_iir_biquad` coefficient type.

### Integration role
This header is a contract between crossover processing code and initialization/control code:
- Processing path uses `crossover_split` + `crossover_state`.
- Setup path uses `crossover_init_coef_ch`.
- Teardown/reconfigure path uses reset helpers.
- Runtime sink-count selection uses `crossover_find_split_func`.

### Risks / edge cases
- Ownership assumptions: `crossover_reset_state_lr4` always frees `coef`/`delay`; callers must ensure these pointers are module-allocated and not shared.
- Dispatch fragility: `crossover_find_split_func` relies on `crossover_split_fnmap` ordering aligned to 2/3/4-way convention.
- Null handling: invalid `num_sinks` returns `NULL`; callers must check before invoking split function.
- Partial init scenarios: reset helpers are safe with `NULL`, but correctness depends on consistent init/reset sequencing.

### Study notes
- Verify where `crossover_split_fnmap` is defined to confirm exact mapping and function implementations per sink count.
- Track `crossover_init_coef_ch` implementation to understand allocation size, LR4 section population, and channel-count behavior.
- Cross-check how `SOF_CROSSOVER_MAX_STREAMS` is validated against IPC/config parser inputs.

