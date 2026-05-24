# Research: sources/multimedia/ffmpeg/libavfilter/vf_colorchannelmixer.c

Source group: `group-023509-240a16af18bd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavfilter/vf_ciescope.c`
- **Purpose:** Implements `ciescope`, a visualization filter that maps input RGB/XYZ samples into CIE chromaticity diagrams (`xyY`, `UCS`, `Luv`) and renders a scope image.
- **Key symbols/config:** `CiescopeContext`; options `system`, `cie`, `gamuts`, `size`, `intensity`, `contrast`, `corrgamma`, `showwhite`, `fill`; static `color_systems[]`; `spectral_chromaticity[]`.
- **Core flow:** `config_input()` builds RGB↔XYZ matrices and chooses per-format sampler (`filter_rgb24`, `filter_rgba64`, `filter_xyz`, etc.); `filter_frame()` accumulates point density, composites cached background (`s->f`), overlays white-point and selected gamut triangles.
- **Dependencies:** FFmpeg filter core (`avfilter.h`, `filters.h`, `video.h`), pixel-format negotiation (`formats.h`, `pixdesc.h`), math/path routines local to file (matrix inversion, gamma, CIE transforms).
- **Integration role:** Diagnostic/analysis sink-like video filter: transforms arbitrary supported RGB/XYZ input into fixed `RGBA64` scope output.
- **Risks/notes:** heavy per-pixel float math; assumes valid chromaticity math domains (several divisions can blow up near singular regions); cached background invalidation is minimal (`background` flag), so runtime option changes may need reinit/reconfig semantics to refresh expected visuals.

### `sources/multimedia/ffmpeg/libavfilter/vf_codecview.c`
- **Purpose:** `codecview` overlays codec debug info: motion vectors, QP visualization, and optional block partition rectangles.
- **Key symbols/config:** `CodecViewContext`; flags `mv`, `mv_type`, `frame_type`, `qp`, `block`; bitmasks `MV_*`, `FRAME_TYPE_*`.
- **Core flow:** `filter_frame()` pulls side data (`AV_FRAME_DATA_MOTION_VECTORS`, `AV_FRAME_DATA_VIDEO_ENC_PARAMS`) and draws into writable Y plane/chroma planes (`YUV420P` only).
- **Dependencies:** `motion_vector.h`, `video_enc_params.h`, `qp_table.h`; line/arrow raster helpers in this file.
- **Integration role:** In-place visual debugger for encoded streams in filter graphs, useful post-decoder where side data is present.
- **Risks/notes:** strict format limitation (`FILTER_SINGLE_PIXFMT(AV_PIX_FMT_YUV420P)`); behavior depends entirely on side-data availability/quality; drawing saturates by simple additive writes and can clip/alias.

### `sources/multimedia/ffmpeg/libavfilter/vf_colorbalance.c`
- **Purpose:** `colorbalance` performs shadows/midtones/highlights channel balancing on RGB-family formats, optionally preserving lightness.
- **Key symbols/config:** `ColorBalanceContext`; `Range` structs for `cyan_red`, `magenta_green`, `yellow_blue`; options `rs/gs/bs/rm/.../bh` and `pl`.
- **Core flow:** `config_output()` picks 8/16-bit and packed/planar kernels; per-pixel path computes luminance proxy, adjusts each channel with `get_component()`, optional `preservel()`, then clips.
- **Dependencies:** FFmpeg draw/pixdesc helpers (`drawutils.h`, `ff_fill_rgba_map`), slice threading via `ff_filter_execute`.
- **Integration role:** Runtime-adjustable color grading primitive (`AV_OPT_FLAG_RUNTIME_PARAM`).
- **Risks/notes:** lightness preservation uses HSL-like reconstruction and may shift hue near clipping; no explicit gamma/linear-light handling, so operations are in sample space.

### `sources/multimedia/ffmpeg/libavfilter/vf_colorchannelmixer.c`
- **Purpose:** `colorchannelmixer` applies a 4x4 channel mixing matrix (including alpha contributions) with optional “preserve color” modes.
- **Key symbols/config:** matrix options `rr..aa`; `preserve_color` + `preserve_amount`; LUT table `lut[4][4]`; template-generated kernels in `colorchannelmixer_template.c`.
- **Core flow:** `config_output()` builds LUTs for current depth/coefficients and dispatch table for many pixel formats; `filter_frame()` chooses normal vs preserve kernel branch.
- **Dependencies:** `preserve_color.h`, drawutils mapping, template specializations for DEPTH 8/16/32.
- **Integration role:** General-purpose channel remapper with broad RGB packed/planar support and runtime reconfiguration (`process_command` rebuilds LUT).
- **Risks/notes:** LUT memory scales with bit depth (`16 * 2^depth ints`); coefficient extremes can clip strongly; preserve modes add cost and can alter intended matrix response.

### `sources/multimedia/ffmpeg/libavfilter/vf_colorconstancy.c`
- **Purpose:** Implements `greyedge` color-constancy algorithm (illumination estimation + diagonal adaptation) for `GBRP`.
- **Key symbols/config:** `ColorConstancyContext`; options `difford`, `minknorm`, `sigma`; Gaussian derivative setup `set_gauss()`, derivative pipeline (`get_derivative`, `slice_normalize`, `filter_slice_grey_edge`).
- **Core flow:** estimate scene illumination per frame from derivative statistics, normalize vector, then divide channels by estimated illumination (`diagonal_transformation`).
- **Dependencies:** heavy math (`exp`, `pow`, `sqrt`), slice threading, custom intermediate buffer management.
- **Integration role:** algorithmic white-balance/illumination correction filter in planar RGB workflows.
- **Risks/notes:** per-frame temporary allocations are expensive; only `AV_PIX_FMT_GBRP` currently supported; sigma/difford constraints can fail config; numerical sensitivity when illumination estimate is near zero.

### `sources/multimedia/ffmpeg/libavfilter/vf_colorcontrast.c`
- **Purpose:** `colorcontrast` adjusts opponent-channel contrasts (red-cyan, green-magenta, blue-yellow) with weighted combination and optional lightness preservation blend.
- **Key symbols/config:** options `rc/gm/by`, weights `rcw/gmw/byw`, `pl`; macro `PROCESS(max)` encapsulates transform.
- **Core flow:** per-pixel computes opponent deltas, three corrected variants, weighted mix, then luminance-ratio correction and interpolation via `preserve`.
- **Dependencies:** packed + planar RGB support, depth-dependent slice kernels, `ff_fill_rgba_map`.
- **Integration role:** creative color grading operator for RGB pipelines with runtime tunability.
- **Risks/notes:** if all weights are ~0, slice loop skips (`sum > FLT_EPSILON` guard), effectively no-op; macro-heavy code is compact but harder to audit; operations are sample-domain, not scene-linear.

### `sources/multimedia/ffmpeg/libavfilter/vf_colorcorrect.c`
- **Purpose:** `colorcorrect` performs selective white-balance correction in YUV by modifying U/V based on luma and user/analyzed shadow/highlight anchors.
- **Key symbols/config:** `AnalyzeMode` (`MANUAL`, `AVERAGE`, `MINMAX`, `MEDIAN`); options `rl/bl/rh/bh`, `saturation`, `analyze`; analyzers + correction slices.
- **Core flow:** optional analysis computes U/V statistics/histograms then updates internal offsets; correction scales chroma around luma-dependent ramps.
- **Dependencies:** YUV planar formats (8–16bpc variants), histogram buffers, multithread analyzers (except median forced single-thread).
- **Integration role:** auto/manual chroma bias corrector for YUV mastering/restoration pipelines.
- **Risks/notes:** `analyzeret` sized by input height (can over-allocate for large frames); median path is O(pixels + levels) and single-threaded; extreme saturation/offsets clip aggressively.

### `sources/multimedia/ffmpeg/libavfilter/vf_colordetect.c`
- **Purpose:** `colordetect` metadata-only detector for likely YUV range (limited vs full) and alpha mode (none/opaque/transparent/straight).
- **Key symbols/config:** `ColorDetectContext`; mode flags `COLOR_DETECT_COLOR_RANGE`, `COLOR_DETECT_ALPHA_MODE`; atomics `detected_range`, `detected_alpha`.
- **Core flow:** `activate()` drives frame consumption and final report; per-frame workers `detect_range`/`detect_alpha` update atomic state until conclusions are reached.
- **Dependencies:** DSP backend in `vf_colordetectdsp.h` (+ arch init), planar integer formats only via `query_format`.
- **Integration role:** analysis pass in filter graphs; does not alter frame pixels (`AVFILTER_FLAG_METADATA_ONLY`).
- **Risks/notes:** detection is heuristic and one-way (once marked full/straight it stays); assumes plane 0 for range probing; alpha inference cannot positively prove premultiplied, only detect straight violations.

### `sources/multimedia/ffmpeg/libavfilter/vf_colordetectdsp.h`
- **Purpose:** Shared DSP interface + C fallbacks for colordetect range/alpha scans, with optional arch overrides.
- **Key symbols/config:** `FFAlphaDetect` enum semantics; `FFColorDetectDSPContext` function pointers; `ff_color_detect_dsp_init()`.
- **Core flow:** depth/range-aware function selection (`8/16-bit`, full vs limited alpha checks), then optional `aarch64`/`x86` replacement.
- **Dependencies:** `config.h`, `pixfmt.h`, architecture macros.
- **Integration role:** performance-critical backend abstraction consumed by `vf_colordetect.c`.
- **Risks/notes:** limited-range alpha inequality uses integer arithmetic with offsets to absorb rounding; correctness depends on consistent interpretation of color range and sample depth.

### `sources/multimedia/ffmpeg/libavfilter/vf_colorize.c`
- **Purpose:** `colorize` overlays a user-selected HSL color onto YUV video by replacing chroma and blending luma toward computed target luma.
- **Key symbols/config:** options `hue`, `saturation`, `lightness`, `mix`; conversions `hsl2rgb()` and `rgb2yuv()`.
- **Core flow:** per frame compute target YUV from HSL; run two slice passes (Y blend, U/V replace) across planes.
- **Dependencies:** YUV/YUVA planar formats up to 16-bit; threading via `ff_filter_execute`.
- **Integration role:** stylistic tinting effect for YUV-domain pipelines.
- **Risks/notes:** conversion constants are fixed (BT.709-like coefficients) and may not match source matrix/range metadata; chroma is fully overridden, so subtle source hue detail is discarded.

### `sources/multimedia/ffmpeg/libavfilter/vf_colorkey.c`
- **Purpose:** CPU implementations of `colorkey` (key to transparency) and `colorhold` (desaturate keyed colors).
- **Key symbols/config:** shared `ColorkeyContext`; options `color`, `similarity`, `blend`; per-depth slice macros `COLORKEY_SLICE` / `COLORHOLD_SLICE`.
- **Core flow:** computes normalized RGB distance from key color; outputs alpha (colorkey) or grayscale blend (colorhold) per pixel.
- **Dependencies:** RGB(A)/RGBA64 packed formats; runtime path selected by filter name in `config_output()`.
- **Integration role:** classic chroma-key style operator in software filter graphs.
- **Risks/notes:** Euclidean distance in gamma-coded RGB is perceptually rough; `blend==0` path uses hard threshold; `colorhold` integer math may show banding at low depths.

### `sources/multimedia/ffmpeg/libavfilter/vf_colorkey_opencl.c`
- **Purpose:** OpenCL GPU variant of colorkey for hardware frames (`AV_PIX_FMT_OPENCL`).
- **Key symbols/config:** `ColorkeyOpenCLContext`; lazy init `colorkey_opencl_init()`, kernel selection (`colorkey` vs `colorkey_blend`), normalized key color vector.
- **Core flow:** validate hw frame + sw_format (ARGB/RGBA/ABGR/BGRA), enqueue kernel over image extent, finish queue, forward output hw frame.
- **Dependencies:** FFmpeg OpenCL helpers (`opencl.h`, `opencl_source.h`, `ff_source_colorkey_cl`), OpenCL runtime APIs.
- **Integration role:** GPU-accelerated equivalent of colorkey for hw pipelines.
- **Risks/notes:** explicit `clFinish` every frame can limit overlap/throughput; partial init failure cleanup exists but error paths still call `clFinish` unconditionally (requires valid queue state).

### `sources/multimedia/ffmpeg/libavfilter/vf_colorlevels.c`
- **Purpose:** `colorlevels` remaps per-channel input/output black/white points, with optional color-preservation modes.
- **Key symbols/config:** `Range range[4]` options (`rimin...aomax`), `preserve` mode from `preserve_color.h`, many per-depth/per-layout slice funcs via `DO_COMMON`.
- **Core flow:** compute per-channel coefficients (optionally auto min/max when input min/max < 0), then threaded per-pixel affine remap + optional preserve-color compensation.
- **Dependencies:** packed/planar RGB incl. float GBRP(F32), `ff_fill_rgba_map`, `preserve_color()` helper.
- **Integration role:** channel levels/contrast normalization primitive for grading pipelines.
- **Risks/notes:** potential divide-by-zero if `imax == imin` for a channel; macro-heavy path is efficient but difficult to maintain; auto min/max scans full frame each call.

### `sources/multimedia/ffmpeg/libavfilter/vf_colormap.c`
- **Purpose:** `colormap` learns a color transform from source/target patch maps and applies it to an input stream (3-input filter with framesync).
- **Key symbols/config:** `ColorMapContext`; options `patch_size`, `nb_patches`, `type` (relative/absolute), `kernel` (euclidean/weighted); coefficients `icoeff` + RBF-like `coeff`.
- **Core flow:** `import_map()` samples patch centers from map frames; `build_map()` solves mapping coefficients (small closed forms for <=4 maps, larger linear system otherwise); `colormap_slice()` applies affine + kernel terms.
- **Dependencies:** `framesync.h`, double-precision solvers (`gauss_make_triangular`, `gauss_solve_triangular`), float GBRP input/output (`GBRPF32`/`GBRAPF32`).
- **Integration role:** advanced color transfer/calibration component requiring synchronized reference streams.
- **Risks/notes:** numerical stability depends on map conditioning; fixed `MAX_SIZE=64`; no explicit regularization for ill-conditioned systems; only float planar RGB formats supported.

