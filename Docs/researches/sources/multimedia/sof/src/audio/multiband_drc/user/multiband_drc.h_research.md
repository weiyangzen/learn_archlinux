# Research: sources/multimedia/sof/src/audio/multiband_drc/user/multiband_drc.h

Source group: `group-025783-db052a1b2ac3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/audio/multiband_drc/user/multiband_drc.h`

### Purpose
Defines the user-facing IPC/config blob layout for the SOF multiband DRC component. This header describes how one compound processing block is configured: optional emphasis EQ -> crossover (1–4 bands) -> per-band DRC -> summed deemphasis EQ.

### Important symbols and configuration
- `SOF_MULTIBAND_DRC_MAX_BANDS`
  - Aliased to `SOF_CROSSOVER_MAX_STREAMS`; ties DRC band count to crossover stream capacity.
- `SOF_CROSSOVER_MAX_LR4`
  - `((SOF_CROSSOVER_MAX_STREAMS - 1) * 2)`; max count of LR4 high/low-pass biquad entries used by crossover stage.
- `SOF_EMP_DEEMP_BIQUADS`
  - Fixed at `2`; emphasis and deemphasis each use 2 cascaded biquads.
- `SOF_MULTIBAND_DRC_MAX_BLOB_SIZE`
  - Max IPC blob size `1024` bytes.
- `struct sof_multiband_drc_config`
  - `size`: blob size/validation field.
  - `num_bands`: runtime band count (`<= 4` per comments).
  - `enable_emp_deemp`: toggles EQ stages (`1` enable, `0` bypass).
  - `reserved[8]`: forward-compat/padding.
  - `emp_coef[2]`, `deemp_coef[2]`: EQ coefficients.
  - `crossover_coef[SOF_CROSSOVER_MAX_LR4]`: LR4 crossover coeff slots (unused entries zero-filled).
  - `drc_coef[]`: flexible array of per-band `sof_drc_params` (variable-length tail).

### Dependencies
- `<stdint.h>` for fixed-width integers.
- `<user/eq.h>` for `sof_eq_iir_biquad`.
- `<module/crossover/crossover_common.h>` for crossover stream limits.
- `"../../drc/drc_user.h"` for `sof_drc_params`.

### Integration role
Acts as the ABI contract between configuration producer (topology/tools/host IPC side) and DSP multiband DRC module implementation. It unifies EQ, crossover, and DRC sub-configurations into one packed blob consumed by a single-source/single-sink compound component.

### Risks / edge cases
- Flexible array `drc_coef[]` requires strict size calculation; malformed `size` or wrong `num_bands` can cause parse/overrun bugs.
- Hard limits (`<=4` bands, blob `<=1024`) must be enforced by both producer and consumer.
- Coefficient slot semantics depend on crossover mode; unused slots must be zeroed as documented.
- ABI fragility: changes to dependent structs (`sof_eq_iir_biquad`, `sof_drc_params`) can break binary compatibility if not versioned carefully.

### Study notes
- This header is primarily a schema/ABI definition, not DSP logic.
- To understand coefficient ordering/meaning, follow referenced crossover and DRC user headers (`user/crossover.h`, `user/drc.h` per comments).
- The reserved block suggests expected future extension without immediate struct breakage.

