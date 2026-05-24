# Research: sources/multimedia/sof/src/audio/multiband_drc/tune/sof_crossover_gen_quant_coefs.m

Source group: `group-025782-1ef0a065d00b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/audio/multiband_drc/tune/sof_crossover_gen_quant_coefs.m`
- **Purpose**: Build fixed-size (3-stage) quantized crossover coefficients for SOF multiband DRC, supporting 1/2/3/4 bands.
- **Important symbols/config**:
  - `num_bands`: selects pass-through vs 2/3/4-way crossover logic.
  - `fc_low/fc_med/fc_high`: input as normalized-to-Nyquist, then denormalized to Hz.
  - `filter_len = 3`: output always padded/truncated to 3 LP + 3 HP biquads.
  - `flat_filter()`: identity biquad (`b0=1`, others zero) used for padding.
  - Packing loop writes 6 blocks of 7 values each (LP/HP interleaved per stage).
- **Dependencies**: `sof_crossover_gen_coefs`, `sof_crossover_coef_quant`.
- **Integration role**: Produces `crossover_coefs` consumed by blob builder; enforces SOF expected fixed crossover footprint regardless of active band count.
- **Risks**:
  - `else` path implicitly treats any non-1/2/3 as 4-band; invalid `num_bands` is not explicitly rejected.
  - Frequency range validation is absent (normalized inputs outside `[0,1]` can propagate).
  - Debug prints (`crossover.lp(i)`, `crossover.hp(i)`) may clutter batch runs.
- **Study notes**: Confirm ordering/length contract with the runtime struct and with `sof_multiband_drc_build_blob` packing order.

## `sources/multimedia/sof/src/audio/multiband_drc/tune/sof_drc_gen_quant_coefs.m`
- **Purpose**: Generate per-band DRC quantized configs.
- **Important symbols/config**:
  - Iterates `1:num_bands`, generates float-domain coefficients via `sof_drc_gen_coefs`, then quantized/packed config via `sof_drc_generate_config`.
- **Dependencies**: `sof_drc_gen_coefs`, `sof_drc_generate_config`.
- **Integration role**: Produces `drc_coefs` struct array used directly by blob serializer.
- **Risks**:
  - No shape/field validation of `params(i)` before downstream calls.
  - No guard for `num_bands > numel(params)`.
- **Study notes**: Verify field names emitted by `sof_drc_generate_config` match the exact fields serialized in blob builder.

## `sources/multimedia/sof/src/audio/multiband_drc/tune/sof_example_multiband_drc.m`
- **Purpose**: End-to-end example/export script creating multiband DRC configs (IPC3 + IPC4) and writing topology/control artifacts.
- **Important symbols/config**:
  - `prm` struct defines sample rate, band split frequencies, per-band compressor settings, optional emphasis/deemphasis.
  - `export_multiband_drc(prm)` performs full pipeline.
  - Output paths target SOF `tools/` tree (`topology1`, `topology2`, `ctl/ipc3`, `ctl/ipc4`).
  - `iir_params.anchor = 15000 / nyquist`; band-lower frequencies normalized by Nyquist.
- **Dependencies**: `sof_multiband_drc_paths`, `sof_iir_gen_quant_coefs`, `sof_crossover_gen_quant_coefs`, `sof_drc_gen_quant_coefs`, `sof_multiband_drc_build_blob`, plus write helpers (`sof_tplg_write`, `sof_tplg2_write`, `sof_ucm_blob_write`, `sof_alsactl_write`).
- **Integration role**: Primary orchestration entrypoint tying all coefficient generators and binary/text/topology export.
- **Risks**:
  - Minimal input validation; assumes all per-band vectors/matrices have length/shape 4.
  - Relative output paths assume specific repo layout.
  - Example sets `num_bands=2` passthrough with all bands disabled; behavior depends on downstream interpretation of disabled compressors.
- **Study notes**: Best file to trace full dataflow from high-level tuning params to final ABI blob outputs.

## `sources/multimedia/sof/src/audio/multiband_drc/tune/sof_iir_gen_quant_coefs.m`
- **Purpose**: Generate and quantize 2-stage emphasis/deemphasis IIR biquads for multiband DRC front/back filtering.
- **Important symbols/config**:
  - `stage_gain`, `stage_ratio`, `anchor` define two-stage pole/zero placement.
  - `emp_deemp_stage_biquad()` builds `[a2 a1 b2 b1 b0 shift gain]`-style stage vectors (with sign/storage convention used by SOF tools).
  - `stage_gain_adjust()` pushes combined emphasis gain into second stage (`rshift/gain` decomposition).
  - Quantization: IIR coeffs as Q2.30, gain as Q2.14 via `sof_eq_coef_quant`.
  - Optional plotting via `plot_emp_deem` if `enable`.
- **Dependencies**: `sof_eq_coef_quant`; MATLAB DSP funcs `conv`, `freqz`, plotting funcs.
- **Integration role**: Supplies `emp_coefs`/`deemp_coefs` arrays for blob inclusion and runtime filter setup.
- **Risks**:
  - No parameter bounds checks (`stage_ratio`, normalized frequencies, gain assumptions).
  - Gain decomposition loop only handles magnitude reduction; extreme/invalid gains may still be problematic.
  - Quantization/packing relies on implicit numeric types and sign conventions.
- **Study notes**: Verify coefficient ordering/sign convention against SOF biquad implementation; this is critical for correctness.

## `sources/multimedia/sof/src/audio/multiband_drc/tune/sof_multiband_drc_build_blob.m`
- **Purpose**: Serialize all multiband DRC config pieces into ABI-prefixed byte blob for IPC3/IPC4.
- **Important symbols/config**:
  - Endianness selector (`little`/`big`) maps to shift table `sh`.
  - `data_size` includes header words, reserved words, and all coefficient/config payload words.
  - ABI header from `sof_get_abi(data_size, ipc_ver)`.
  - Explicit field-by-field packing for each `drc_coefs(i)` struct.
  - `word2byte()` converts one 32-bit word to 4 bytes per endianness shift schedule.
- **Dependencies**: `sof_get_abi`.
- **Integration role**: Final binary contract layer between MATLAB tuning scripts and SOF firmware/control tooling.
- **Risks**:
  - Tight coupling to struct layout/order in `multiband_drc.h`; drift can silently break compatibility.
  - `drc_data_num` derived from field count, but packing is hardcoded field list; mismatch risk if generator changes.
  - Typing/sign handling in bit operations can be fragile for negative values if upstream types are inconsistent.
- **Study notes**: Cross-check serialized order with C struct definition and ABI version expectations first when debugging runtime config issues.

## `sources/multimedia/sof/src/audio/multiband_drc/tune/sof_multiband_drc_paths.m`
- **Purpose**: Add/remove MATLAB path entries needed by multiband DRC tuning scripts.
- **Important symbols/config**:
  - Paths for `common`, `crossover`, `drc`, `eq` tuning helpers.
  - `enable` boolean toggles `addpath` vs `rmpath`.
- **Dependencies**: MATLAB path management only.
- **Integration role**: Environment bootstrap/cleanup wrapper used by example export flow.
- **Risks**:
  - Relative paths assume script execution from expected directory context.
  - No existence checks before `addpath`/`rmpath`.
- **Study notes**: If functions are “not found,” this path helper and working directory are the first checks.

