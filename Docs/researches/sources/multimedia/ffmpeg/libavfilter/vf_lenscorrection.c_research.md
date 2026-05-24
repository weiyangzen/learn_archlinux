# Research: sources/multimedia/ffmpeg/libavfilter/vf_lenscorrection.c

Source group: `group-023517-2fa7f6522a45`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavfilter/vf_lcevc.c`
- **Purpose**: FFmpeg video filter `lcevc` that feeds base video + `AV_FRAME_DATA_LCEVC` enhancement side data into an LCEVC decoder and outputs enhanced frames.
- **Important symbols/config**: `LCEVCContext` (decoder handle, output size), `map_format`, `alloc_base_frame`, `send_frame`, `receive_frame`, `generate_output`, `flush_bases`, `init/uninit`. Pixel-format whitelist in `pix_fmts`.
- **Dependencies**: External `LCEVC/lcevc_dec.h`; FFmpeg filter core APIs (`ff_inlink_consume_frame`, `ff_filter_frame`, status forwarding macros).
- **Integration role**: Acts as a transform stage in lavfi; doubles nominal output size in `config_props`, then updates actual output metadata per decoded picture descriptor.
- **Risks**:
  - `generate_output` assigns `out->color_range = map_range(desc.colorRange)` (likely should use `map_av_range`), so color-range mapping looks suspicious.
  - Many external calls return `AVERROR_EXTERNAL`; debugging depends heavily on LCEVC logs/callback.
  - Dynamic input geometry/SAR changes are handled in `activate`, but frequent reconfiguration could be fragile.
- **Study notes**: Verify color-range conversion path and ownership/lifetime of base frame userdata (`LCEVC_SetPictureUserData` + `flush_bases`) under error paths.

---

### `sources/multimedia/ffmpeg/libavfilter/vf_lenscorrection.c`
- **Purpose**: CPU lens-distortion correction (frei0r-derived) using per-plane precomputed radial correction and nearest/bilinear resampling.
- **Important symbols/config**: `LenscorrectionCtx` fields (`cx/cy`, `k1/k2`, `interpolation`, `fill_rgba`), `calc_correction`, macro-generated kernels `filter8/16_slice` and `_bilinear`, runtime command handling via `process_command`.
- **Dependencies**: FFmpeg pixdesc/colorspace helpers (`RGB_TO_Y/U/V_BT709`, plane geometry), slice threading (`ff_filter_execute`).
- **Integration role**: Single-input/single-output spatial filter supporting many planar YUV/GBR/GRAY formats and alpha variants.
- **Risks**:
  - Correction tables are recomputed on config/command updates; large-frame cost can be high.
  - `interpolation` option range is broad, but logic effectively treats non-zero as bilinear.
  - Fixed-point arithmetic is dense; overflow/precision behavior should be validated at extreme `k1/k2`.
- **Study notes**: Good target for profiling memory bandwidth and LUT recompute cost; confirm behavior on subsampled chroma planes.

---

### `sources/multimedia/ffmpeg/libavfilter/vf_lensfun.c`
- **Purpose**: Lens correction driven by lensfun DB (vignetting, geometry, chromatic aberration) for known camera/lens combinations.
- **Important symbols/config**: `LensfunContext` (`make/model/lens_model`, `mode`, `target_geometry`, `interpolation_type`, `reverse`), `init` DB lookup/load, `config_props` modifier/distortion map generation, threaded `vignetting_filter_slice` + `distortion_correction_filter_slice`.
- **Dependencies**: External `lensfun` (`lf_db_*`, `lf_modifier_*`), FFmpeg threading/filter plumbing.
- **Integration role**: RGB24-only correction filter (`FILTER_SINGLE_PIXFMT(AV_PIX_FMT_RGB24)`), metadata-driven optics correction stage.
- **Risks**:
  - Hard dependency on installed lensfun DB and exact model names.
  - CPU-heavy nested per-pixel/per-channel interpolation loops.
  - Supports runtime modes but most heavy structures are built in config; dynamic changes may require careful re-init in graph usage.
- **Study notes**: Check interpolation quality/perf tradeoffs (`NEAREST/LINEAR/LANCZOS`) and validate DB path handling in deployment.

---

### `sources/multimedia/ffmpeg/libavfilter/vf_libopencv.c`
- **Purpose**: Wrapper filter `ocv` exposing selected legacy OpenCV operations (`smooth`, `dilate`, `erode`) on FFmpeg frames.
- **Important symbols/config**: `OCVContext` dispatch table (`init/uninit/end_frame_filter`), `ocv_filter_entries`, kernel parser (`parse_iplconvkernel`), shape-file parser (`read_shape_from_file`).
- **Dependencies**: OpenCV C API (`IplImage`, `cvSmooth`, `cvDilate`, `cvErode`), FFmpeg file utilities (`av_file_map`) and options.
- **Integration role**: Bridge layer converting AVFrame planes to OpenCV image headers and back; supports `BGR24`, `BGRA`, `GRAY8`.
- **Risks**:
  - Uses deprecated OpenCV C API; long-term maintenance risk.
  - User parameter parsing is permissive (`sscanf`-based), so malformed strings can fail late.
  - Extra copy/adapter overhead on every frame.
- **Study notes**: If extending, consider migrating to modern OpenCV C++ API wrappers with explicit bounds/validation.

---

### `sources/multimedia/ffmpeg/libavfilter/vf_libplacebo.c`
- **Purpose**: High-capability GPU filter/compositor using libplacebo + Vulkan: scaling, tone mapping, gamut mapping, deinterlace, deband, LUT/shader hooks, multi-input compositing.
- **Important symbols/config**: `LibplaceboContext` (very large option/state surface), per-input `LibplaceboInput` queues/renderers, `update_settings`, `libplacebo_init/config_input/config_output/activate`, `output_frame`, expression-driven crop/placement (`crop_*`, `pos_*`).
- **Dependencies**: libplacebo APIs (with `PL_API_VER` compatibility shims), FFmpeg Vulkan context (`vulkan_filter.h`), AVExpr parser, optional shader cache/options.
- **Integration role**: Dynamic-input lavfi node (`inputs` option) that can consume HW Vulkan frames or software frames, queue/mix by timestamp, and render to selected output format.
- **Risks**:
  - Very complex state machine (multi-input queueing, FPS modes, EOF handling); regressions likely in edge timing cases.
  - Behavior gated by libplacebo version macros; feature matrix differs by build.
  - Expression-based geometry can yield invalid/NaN layouts if user formulas are poor.
- **Study notes**: Focus tests on mixed-FPS/mixed-EOF inputs, dynamic command updates, and HW/SW format negotiation paths.

---

### `sources/multimedia/ffmpeg/libavfilter/vf_libvmaf.c`
- **Purpose**: Quality-analysis filters `libvmaf` and optional `libvmaf_cuda` computing VMAF between distorted/reference streams.
- **Important symbols/config**: `LIBVMAFContext`, framesync callback `do_vmaf`/`do_vmaf_cuda`, `parse_models`, `parse_features`, pooled scoring + optional log output in `uninit`.
- **Dependencies**: External `libvmaf` (+ `libvmaf_cuda` when enabled), FFmpeg `FFFrameSync`, pixel format depth/pixfmt mapping.
- **Integration role**: Two-input analysis node that forwards distorted video while accumulating VMAF metrics across synchronized frames.
- **Risks**:
  - Strict input matching (size/pixfmt) for correctness.
  - Model/feature string parsing is flexible but easy to misconfigure.
  - CUDA path supports only a narrow set of SW formats mapped via CUDA hwframes.
- **Study notes**: Validate model configs (`version` vs `path`) and ensure end-of-stream flush runs to emit final pooled scores/logs.

---

### `sources/multimedia/ffmpeg/libavfilter/vf_limitdiff.c`
- **Purpose**: Three-way (or two-way) limiting filter: keep filtered result only where deviation from reference is within threshold/elastic band.
- **Important symbols/config**: `LimitDiffContext` (`threshold`, `elasticity`, optional `reference` input, `planes`), per-depth kernels `limitdiff8/16`, framesync-driven `process_frame`.
- **Dependencies**: FFmpeg framesync, pixdesc/imgutils, slice threading.
- **Integration role**: Dynamic-input filter (2 or 3 inputs) for conservative restoration/denoise pipelines.
- **Risks**:
  - Thresholds are quantized from float to integer depth domain; parameter intuition varies by bit depth.
  - Requires geometric parity across inputs; hard fail otherwise.
- **Study notes**: Evaluate visually with/without dedicated reference stream (`reference=1`) to understand gating behavior.

---

### `sources/multimedia/ffmpeg/libavfilter/vf_limiter.c`
- **Purpose**: Clamp selected pixel planes to `[min,max]`.
- **Important symbols/config**: `LimiterContext` (`min`, `max`, `planes`), DSP hook `LimiterDSPContext.limiter`, scalar kernels `limiter8/16`, runtime `process_command` reconfig.
- **Dependencies**: FFmpeg pixdesc/imgutils + optional x86 SIMD init (`ff_limiter_init_x86`).
- **Integration role**: Lightweight generic per-plane clip filter in many YUV/GBR/GRAY formats.
- **Risks**:
  - User-provided `min/max` are global, not per-plane semantic ranges (e.g., luma/chroma/legal range awareness is caller responsibility).
  - Runtime command updates trigger `config_input`; malformed values can fail mid-run.
- **Study notes**: Benchmark with writable vs non-writable frames (in-place vs copy path).

---

### `sources/multimedia/ffmpeg/libavfilter/vf_lumakey.c`
- **Purpose**: Converts luminance range to alpha transparency with tolerance/softness ramp.
- **Important symbols/config**: `LumakeyContext` (`threshold`, `tolerance`, `softness`), depth-specific workers `do_lumakey_slice8/16`, cached `white/black/so/max`.
- **Dependencies**: YUVA pixel formats only; FFmpeg threading and writable-frame requirement.
- **Integration role**: Keying utility filter that edits alpha plane from luma plane in-place.
- **Risks**:
  - Operates only where alpha plane exists; unsuitable for non-alpha formats.
  - Softness math depends on depth scaling; extreme values can create hard transitions or almost no effect.
- **Study notes**: Re-run `config_input` after runtime option changes (already done via `process_command`) to keep cached thresholds coherent.

---

### `sources/multimedia/ffmpeg/libavfilter/vf_lut.c`
- **Purpose**: Builds per-component LUTs from expressions and applies them (`lut`, `lutyuv`, `lutrgb`).
- **Important symbols/config**: `LutContext` (`comp_expr_str`, parsed `AVExpr`, `lut[4][65536]`, format flags), helper expression functions `clip`, `gammaval`, `gammaval709`, multiple execution kernels (packed/planar, 8/16-bit).
- **Dependencies**: FFmpeg expression engine (`av_expr_*`), pixdesc/drawutils, threaded execution.
- **Integration role**: Core color/value remapping primitive for scripted tone/color operations.
- **Risks**:
  - LUT precompute cost occurs at config/command update and scales with 16-bit domain.
  - Invalid expressions fail filter init/reconfig; NaNs are treated as hard errors.
  - Removes color-dependent side data after transform; downstream expectations must account for this.
- **Study notes**: Distinguish filter variants: `lut` (auto), `lutyuv`, `lutrgb` constrain accepted formats and reduce accidental misuse.

---

### `sources/multimedia/ffmpeg/libavfilter/vf_lut2.c`
- **Purpose**: Two-input LUT expression filter (`lut2`) and temporal variant (`tlut2` using previous frame) for combining signals by formula.
- **Important symbols/config**: `LUT2Context` (`comp_expr_str`, `odepth`, per-plane LUTs sized by `depthx+depthy`, framesync state), generated kernels `lut2_*`, config validators (`lut2_config_output`), temporal path `tlut2_filter_frame`.
- **Dependencies**: FFmpeg expressions + framesync + pixfmt negotiation.
- **Integration role**: Binary pixel-combine primitive for compositing/math effects; `tlut2` enables frame-to-frame operations without second stream.
- **Risks**:
  - LUT memory can grow quickly with higher combined bit depths (`1 << (depthx+depthy)` per plane).
  - Strict plane geometry/depth compatibility checks can reject many input pairings.
  - Temporal mode holds `prev_frame`; first frame produces no output by design.
- **Study notes**: When `odepth=0`, both inputs must share pixfmt; explicit `odepth` enables more cross-depth combinations but needs careful clipping expectations.

