# Research: sources/multimedia/ffmpeg/libavfilter/vf_waveform.c

Source group: `group-023529-abc396ce9483`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavfilter/vf_w3fdif.c`

- **Purpose**: Implements `w3fdif` deinterlacing (BBC Weston 3-field method), outputting either one frame per input frame (`mode=frame`) or one frame per field (`mode=field`).
- **Key symbols/config**:
  - `W3FDIFContext`: runtime state (`prev/cur/next`, `field`, `parity`, `deint`, per-plane sizes, thread work buffers).
  - Options: `filter={simple,complex}`, `mode={frame,field}`, `parity={tff,bff,auto}`, `deint={all,interlaced}`.
  - Coefficients: `coef_lf`/`coef_hf` and `n_coef_*` define LF/HF taps for simple/complex modes.
  - DSP indirection: `W3FDIFDSPContext` set to 8-bit or 16-bit paths; optional x86 asm init via `ff_w3fdif_init_x86`.
- **Dependencies**: FFmpeg filter core (`avfilter.h`, `video.h`, `filters.h`), pixel/format utilities (`pixdesc`, `imgutils`), `w3fdif.h` DSP interface.
- **Integration role**:
  - Keeps a 3-frame window and interpolates missing field lines from current + adjacent field.
  - Adjusts timing: output `time_base` is halved; in field mode output frame rate is doubled.
  - Handles EOF by synthesizing a final frame (PTS extrapolated from last two inputs).
- **Risks / tricky points**:
  - Parity/TFF selection logic is deeply nested; easy to regress.
  - PTS arithmetic (`*2`, summed neighboring PTS) can behave poorly with missing/irregular timestamps.
  - Line wrap-around at top/bottom uses manual while-loops; boundary mistakes would artifact quickly.
- **Study notes**:
  - Compare behavior with `yadif`/`bwdif` on mixed interlaced/progressive streams.
  - Inspect `w3fdif.h` + x86 DSP for optimized paths and precision differences.

---

## `sources/multimedia/ffmpeg/libavfilter/vf_waveform.c`

- **Purpose**: Implements `waveform` video-scope visualization filter with many display/analysis modes (luma/chroma/color variants), graticules, envelope overlays, and orientation/layout controls.
- **Key symbols/config**:
  - `WaveformContext`: central state for mode/filter/display/scale/envelope/tints/graticule, format descriptors, function pointers, and peak/envelope buffers.
  - Major enums/options:
    - Filter modes: `LOWPASS`, `FLAT`, `AFLAT`, `CHROMA`, `COLOR`, `ACOLOR`, `XFLAT`, `YFLAT`.
    - Display: `OVERLAY`, `STACK`, `PARADE`; orientation `row/column`; `mirror`.
    - Scale: `DIGITAL`, `MILLIVOLTS`, `IRE`; optional graticule types/flags.
    - Runtime-tunable: intensity, envelope mode, opacities, tint.
  - Dispatch model:
    - `config_input()` picks `waveform_slice` from `(filter, bitdepth>8, mode, mirror)` bit-packed switch.
    - Envelope and graticule functions also chosen by bit depth/orientation/style.
  - Large static `GraticuleLines` tables map labeled reference lines by filter/scale/bit-depth.
- **Dependencies**: FFmpeg frame/filter plumbing, pixel format descriptors, memory utils, `xga_font_data` for built-in text rendering.
- **Integration role**:
  - `query_formats()` enforces compatible in/out formats per selected waveform mode.
  - `config_output()` computes output geometry from selected components/layout and allocates `peak` workspace used by instant/peak envelopes.
  - `filter_frame()` clears background, runs per-component threaded draw, applies envelope + graticule, then forwards a scope frame (`color_range` forced to JPEG, SAR set from fit mode).
- **Risks / tricky points**:
  - Very high complexity and macro-generated code paths; maintenance/regression risk is high.
  - Heavy pointer arithmetic with mirror/orientation/subsampling and 8/16-bit branches; easy OOB risk if modified carelessly.
  - Format negotiation intentionally rejects many combinations via `EAGAIN`; behavior depends on upstream negotiation.
  - `color_range` override to JPEG may surprise downstream pipelines expecting inherited range.
- **Study notes**:
  - Build a compact matrix: `{filter × bits × mode × mirror}` → selected function.
  - Validate envelope/graticule behavior across `STACK/PARADE` and subsampled chroma formats.
  - Focus on shared helper patterns (`update*`, envelope functions, draw/blend text/lines) before mode-specific kernels.

---

## `sources/multimedia/ffmpeg/libavfilter/vf_weave.c`

- **Purpose**: Implements `weave` and `doubleweave` filters that combine fields from adjacent frames into interlaced output frames.
- **Key symbols/config**:
  - `WeaveContext`: `first_field`, `double_weave`, per-plane geometry/linesize, `prev` frame buffer.
  - Option: `first_field={top,bottom}`.
  - `init()` sets `double_weave` when filter name is `"doubleweave"`.
- **Dependencies**: FFmpeg filter core + `imgutils` for plane copying and `pixdesc` for chroma-plane heights.
- **Integration role**:
  - Buffers one previous frame; output starts from second input.
  - `weave_slice()` writes alternating lines from current and previous frames into output planes.
  - `weave`: halves frame rate / doubles time base; `doubleweave`: keeps rate semantics to emit woven frames continuously.
- **Risks / tricky points**:
  - One-frame latency and first-frame drop are expected but easy to misinterpret in pipelines.
  - Field order logic depends on `first_field` and output frame parity (`frame_count_out`) in double-weave mode.
  - PTS handling differs by mode (`in->pts/2` vs `prev->pts`), which can expose timestamp granularity issues.
- **Study notes**:
  - Test odd heights/chroma subsampling paths (`compensation` logic) for edge-line correctness.
  - Verify interlace flags (`INTERLACED`, `TOP_FIELD_FIRST`) against downstream deinterlacers.

---

## `sources/multimedia/ffmpeg/libavfilter/vf_xbr.c`

- **Purpose**: Implements `xbr` pixel-art upscaler (2x/3x/4x) for depixelization/edge-aware enlargement.
- **Key symbols/config**:
  - `XBRContext`: scale factor `n`, selected worker `func`, and `rgbtoyuv` LUT (`1<<24` entries).
  - Option: `n` in `[2,4]`.
  - Core logic:
    - `pixel_diff()` and `eq()` evaluate color similarity in YUV space.
    - `FILT2/FILT3/FILT4` macros apply edge rules for each scale.
    - `xbr_filter()` processes neighborhoods and emits `n×n` output blocks.
- **Dependencies**: FFmpeg filter/video core; single supported pixel format is `AV_PIX_FMT_0RGB32`.
- **Integration role**:
  - `init()` precomputes RGB→YUV table and picks `xbr2x/3x/4x`.
  - `config_output()` scales dimensions by `n`.
  - `filter_frame()` runs slice-threaded scaling and forwards enlarged frame.
- **Risks / tricky points**:
  - Large LUT (~16M entries) increases init cost and memory footprint.
  - Macro-heavy implementation is hard to modify safely.
  - Strict single-pixfmt support can force upstream colorspace conversion costs.
  - Boundary handling is subtle (manual neighborhood clamping), so small edits can introduce artifacts.
- **Study notes**:
  - Compare output against known shader references for regression testing.
  - Profile startup (LUT generation) vs per-frame runtime for short clips/tooling use-cases.

