# Research: sources/multimedia/ffmpeg/libavfilter/yadif_common.c

Source group: `group-023533-07996cdc5490`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavfilter/window_func.h`

- **Purpose**: Defines window-function selection and generation for libavfilter components that need spectral/windowed processing (LUT generation + suggested overlap factor).
- **Important symbols/config**:
  - `enum WindowFunc` with 21 window types + `NB_WFUNC`.
  - `WIN_FUNC_OPTION(...)` macro: expands FFmpeg AVOption entries (`AV_OPT_TYPE_INT` + named `AV_OPT_TYPE_CONST`s) for CLI/API configuration.
  - `generate_window_func(float *lut, int N, int win_func, float *overlap)`: core inline generator.
- **Dependencies**:
  - `math.h` (`cos`, `sin`, `exp`, `fabs`, `powf`, `cosh`, `sqrt`, `M_PI`).
  - `libavutil/avassert.h` (`av_assert0`).
  - `libavutil/common.h` (`FFABS`, `FFMIN`, `av_bessel_i0`).
- **Integration role**: Shared helper header for filters that expose selectable window functions and need consistent option strings + formulas.
- **Risks/edge cases**:
  - Many formulas divide by `(N - 1)`; `N <= 1` would be unsafe unless callers guarantee minimum size.
  - `default` case hard-aborts via `av_assert0(0)` if enum/config mismatch occurs.
  - Overlap values are hardcoded heuristics; misuse may cause reconstruction/OLA behavior issues in callers.
- **Study notes**:
  - Track all call sites of `generate_window_func` to confirm `N` validation and how `*overlap` is consumed.
  - Verify whether option names in `WIN_FUNC_OPTION` fully match user-facing docs/help text in each filter.

---

### `sources/multimedia/ffmpeg/libavfilter/xpsnr.h`

- **Purpose**: Public DSP interface for XPSNR filter internals via function pointers.
- **Important symbols/config**:
  - `XPSNRDSPContext` with three ops:
    - `highds_func(...)`
    - `diff1st_func(...)`
    - `diff2nd_func(...)`
- **Dependencies**:
  - Standard integer/size headers.
  - `libavutil/x86/cpu.h` (likely used by implementation-side CPU dispatch/init, though not directly referenced in this header’s fields).
- **Integration role**: Decouples algorithm code from architecture-specific implementations; runtime init can assign optimized kernels.
- **Risks/edge cases**:
  - Function-pointer ABI/signature coupling is strict; mismatch in implementations can silently corrupt results.
  - Header exposes no null-safety guarantees; callers must ensure function pointers are initialized before use.
- **Study notes**:
  - Inspect corresponding `xpsnr*.c` init/dispatch files to map scalar vs SIMD bindings and fallback behavior.
  - Confirm buffer stride parameter `o` semantics at all call sites (critical for correctness/perf).

---

### `sources/multimedia/ffmpeg/libavfilter/yadif.h`

- **Purpose**: Shared declarations/state for YADIF deinterlacing filter family.
- **Important symbols/config**:
  - Enums:
    - `YADIFMode` (`send_frame`, `send_field`, and `*_nospatial` variants).
    - `YADIFParity` (`tff`, `bff`, `auto`).
    - `YADIFDeint` (`all`, `interlaced`).
    - `YADIFCurrentField` (sequence-boundary markers).
  - `YADIFContext`:
    - Runtime options (`mode`, `parity`, `deint`), frame pipeline state (`prev/cur/next/out`), function hooks (`filter`, `filter_line`, `filter_edges`), colorspace descriptor, CC FIFO, `pts_multiplier`.
  - Public functions: init/request/filter/config/uninit and exported `ff_yadif_options`.
- **Dependencies**:
  - FFmpeg filter core (`avfilter.h`), pixel descriptors, options API, CC FIFO utility.
- **Integration role**: Contract layer between common YADIF flow and architecture-/variant-specific implementations.
- **Risks/edge cases**:
  - Function hooks imply strict init ordering; uninitialized hooks would crash.
  - `current_field` lifecycle is partly algorithm-managed (explicit comment), easy to misuse in derived implementations.
- **Study notes**:
  - Read per-arch init (`ff_yadif_init_x86`) and concrete `filter_line/filter_edges` implementations to understand quality/perf tradeoffs.

---

### `sources/multimedia/ffmpeg/libavfilter/yadif_common.c`

- **Purpose**: Implements common frame-flow, option table, timing, stride normalization, and EOF handling for YADIF.
- **Important symbols/config**:
  - `return_frame(...)`: emits first/second output field/frame, parity handling, PTS interpolation, CC injection.
  - `ff_yadif_filter_frame(...)`: main ingest path, frame rotation (`prev/cur/next`), conditional bypass vs deinterlace, output duration/PTS scaling.
  - `ff_yadif_request_frame(...)`: pull model integration + EOF tail synthesis.
  - `ff_yadif_config_output_common(...)`: output timebase/frame-rate setup, min-dimension guard, CC FIFO init.
  - `ff_yadif_uninit(...)`: frame/CC cleanup.
  - `ff_yadif_options[]`: AVOptions mapping for `mode`, `parity`, `deint`.
- **Dependencies**:
  - `libavutil` assert/imgutils, filter/video helpers, YADIF declarations, CC FIFO APIs.
- **Integration role**: Core reusable control-path used by YADIF variants; pixel-level filtering is delegated through function pointers in `YADIFContext`.
- **Risks/edge cases**:
  - Return values from `return_frame(...)` are ignored in two places (`frame_pending` branches), potentially masking downstream failures.
  - `fixstride` silently returns on allocation failure; later checks catch mismatch but error context is coarse.
  - EOF synthesized PTS (`next->pts * 2 - cur->pts`) assumes meaningful timestamps; `AV_NOPTS_VALUE` handling is not explicit there.
  - Multiple realloc/copy passes for stride mismatch can be expensive on pathological inputs.
- **Study notes**:
  - Verify callers/variants that set `yadif->filter` and line filters.
  - Review timestamp behavior with variable frame rate and missing PTS streams.
  - Validate CC FIFO interactions when bypass path is taken (`deint=interlaced` + mixed flags).

