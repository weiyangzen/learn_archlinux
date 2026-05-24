# Research: sources/multimedia/sof/src/include/sof/audio/mfcc/mfcc_comp.h

Source group: `group-025882-08a03809867e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/include/sof/audio/mfcc/mfcc_comp.h`

### Purpose
Defines the MFCC component’s internal interface/state for SOF audio processing: buffer management, FFT/DCT/Mel/lifter pipeline state, format-specific processing hooks, and setup/teardown helpers.

### Important symbols and configuration
- `MFCC_MAGIC` (`0x6d666363`): output marker (`"mfcc"`) used for stream framing/sync semantics.
- `MFCC_FFT_BITS` (`32`): FFT numeric width assumption in this component path.
- ISA selection macros:
  - `MFCC_HIFI4`, `MFCC_HIFI3`, `MFCC_GENERIC` chosen via Xtensa `XCHAL_HAVE_HIFI*`.
  - Controls optimized implementation selection at compile time.
- Function pointer type and map:
  - `typedef mfcc_func(...)` and `struct mfcc_func_map` enable runtime dispatch by source format.
- Core state containers:
  - `mfcc_buffer` (ring buffer pointers/counters),
  - `mfcc_pre_emph` (pre-emphasis coeff/delay/enable),
  - `mfcc_fft` (FFT plans/sizes/work buffers),
  - `mfcc_cepstral_lifter` (lifter matrix + params),
  - `mfcc_state` (full pipeline state, scratch pointers, output pacing flags),
  - `mfcc_comp_data` (component-private object with model/config and selected proc func).
- Inline helpers:
  - `mfcc_buffer_samples_without_wrap`, `mfcc_buffer_wrap` for circular addressing.
- Format-gated APIs by build config:
  - `CONFIG_FORMAT_S16LE/S24LE/S32LE` control availability of source-copy and default processing functions.

### Dependencies
- SOF module framework: `module_adapter/module/generic.h` (`processing_module`, stream buffers).
- DSP math libs:
  - `auditory.h` (Mel filterbank),
  - `dct.h` (cepstral transform),
  - `fft.h` (FFT plan/data types).
- Blob/model/config linkage through `comp_data_blob_handler` and `sof_mfcc_config` (types declared elsewhere).

### Integration role
- Serves as the MFCC module contract between processing implementation files and SOF framework.
- Centralizes all state needed for frame-by-frame operation, including:
  - input accumulation and pre-emphasis,
  - FFT windowing path,
  - Mel/cepstral conversion,
  - optional Mel-only output mode,
  - multi-period sink writes via `out_data_ptr*` + `out_remain`.
- `mfcc_setup()` and `mfcc_free_buffers()` are lifecycle hooks expected during component init/reset/free.

### Risks / edge cases
- Ring-buffer correctness depends on consistent `s_avail/s_free/s_length` maintenance; wrap bugs can corrupt spectral input.
- Multiple size fields (`fft_size`, padded/buffer sizes, `prev_data_size`) must stay coherent; mismatch risks OOB or invalid transforms.
- Mixed output widths (`int16_t` vs `int32_t` in Mel-only mode) increase risk of sink-format mismatch.
- ISA macro branching may produce divergent behavior/perf across targets; generic fallback should be validated.
- `magic_pending` framing flag implies protocol-sensitive output; missed transitions can break downstream parsing.

### Study notes
- Trace where `mfcc_func` is selected and how `mfcc_func_map` is populated for format dispatch.
- Verify lifecycle ownership/allocation of scratch pointers in `mfcc_state` (`mel_spectra`, `power_spectra`, `window`, etc.).
- Inspect implementation of `mfcc_fill_fft_buffer`, `mfcc_apply_window`, and `mfcc_fill_prev_samples` for overlap/add and history handling.
- Check how `mel_only` changes output tensor shape, datatype, and framing (`MFCC_MAGIC`).

