# Research: sources/multimedia/ffmpeg/libavfilter/vf_maskedthreshold.c

Source group: `group-023518-06bb7a9b0731`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavfilter/vf_lut3d.c`
- **Purpose:** Shared implementation unit for `lut3d`, `haldclut`, and `lut1d` video filters; applies 3D/1D LUT color transforms across many planar/packed integer and float formats.
- **Important symbols/config:** `sanitizef`, interpolation kernels (`interp_nearest/trilinear/tetrahedral/pyramid/prism`), `apply_prelut`, large macro-generated per-pixel-format executors, parsers (`parse_dat/cube/3dl/m3d/cinespace`), and filter entries `ff_vf_lut3d`, `ff_vf_haldclut`, `ff_vf_lut1d`.
- **Dependencies:** `lut3d.h`, FFmpeg pixel format descriptors/utilities, `FFFrameSync` for `haldclut`, optional x86 SIMD init (`ff_lut3d_init_x86`).
- **Integration role:** Core color pipeline filter family; supports runtime interpolation switching and dynamic CLUT updates (second input stream for `haldclut`).
- **Risks/study notes:** Parser behavior depends heavily on file extension; macro-heavy code is hard to audit; index ordering differs by LUT format parser; CineSpace prelut path is complex and worth focused tests; float NaN/Inf sanitization avoids poison values but can hide upstream issues.

## `sources/multimedia/ffmpeg/libavfilter/vf_maskedclamp.c`
- **Purpose:** 3-input filter clamping base pixels between dark/bright references with configurable undershoot/overshoot.
- **Important symbols/config:** `MaskedClampContext`, options `undershoot`, `overshoot`, `planes`, DSP hook `MaskedClampDSPContext.maskedclamp`.
- **Dependencies:** `framesync.h` for temporal alignment of 3 inputs; optional x86 DSP replacement via `ff_maskedclamp_init_x86`.
- **Integration role:** Utility compositing/limit filter in multi-stream graphs, preserving non-selected planes by copy.
- **Risks/study notes:** Behavior assumes meaningful dark/bright ordering; depth clamps undershoot/overshoot at config time; disabled mode clones base frame.

## `sources/multimedia/ffmpeg/libavfilter/vf_maskedmerge.c`
- **Purpose:** 3-input masked blend: merges base and overlay using mask intensity.
- **Important symbols/config:** `MaskedMergeContext` (from `maskedmerge.h`), option `planes`, kernels `maskedmerge8/16/32`.
- **Dependencies:** `FFFrameSync`, format-aware setup via `AVPixFmtDescriptor`, optional x86 init `ff_maskedmerge_init_x86`.
- **Integration role:** General-purpose alpha-like merge where mask is provided as a full third stream.
- **Risks/study notes:** Assumes mask range is already normalized to bit depth/full scale; float path uses direct linear blend semantics; no explicit mask clamping.

## `sources/multimedia/ffmpeg/libavfilter/vf_maskedminmax.c`
- **Purpose:** 3-input selector filter (`maskedmin`/`maskedmax`) choosing between two candidate streams by minimum/maximum absolute difference to source.
- **Important symbols/config:** Shared `MaskedMinMaxContext`, runtime `planes`, mode encoded by `maskedmin` flag (`maskedmin_init` sets min variant).
- **Dependencies:** `FFFrameSync` synchronization and per-format dispatch for 8/16/float kernels.
- **Integration role:** Decision filter for temporal/spatial candidate fusion.
- **Risks/study notes:** Float comparisons can behave poorly with NaNs; non-selected planes are copied from source stream.

## `sources/multimedia/ffmpeg/libavfilter/vf_maskedthreshold.c`
- **Purpose:** 2-input threshold-based chooser/filtering between source/reference pixels.
- **Important symbols/config:** `threshold`, `planes`, `mode` (`abs` vs `diff`); kernels `threshold8_abs/diff`, `threshold16_abs/diff`.
- **Dependencies:** `FFFrameSync`; supports many planar YUV/GBR/GRAY integer formats.
- **Integration role:** Lightweight per-pixel gating/comparison stage in masking pipelines.
- **Risks/study notes:** `threshold` is runtime but not depth-clamped in config; non-selected planes copy from reference (not source), which matters for graph semantics.

## `sources/multimedia/ffmpeg/libavfilter/vf_maskfun.c`
- **Purpose:** Single-input mask shaping filter with low/high clipping, plus “empty frame fallback” when summed signal exceeds threshold.
- **Important symbols/config:** `low`, `high`, `fill`, `sum`, `planes`; `getsum8/16`, `maskfun8/16`, cached `empty` frame.
- **Dependencies:** Standard pixel format utilities; slice threading for transformation stage.
- **Integration role:** Produces hard-thresholded masks and can suppress frames to a constant fill when signal mass is high.
- **Risks/study notes:** `empty` output is cloned from prebuilt buffer (not per-input props except PTS assignment); runtime `fill/sum` reconfig paths are handled, but threshold extremes can zero/saturate whole planes.

## `sources/multimedia/ffmpeg/libavfilter/vf_mcdeint.c`
- **Purpose:** Motion-compensated deinterlacer using Snow encoder reconstructed frames as motion-comp reference.
- **Important symbols/config:** Options `mode`, `parity`, `qp`; encoder setup in `config_props`; field synthesis logic in `filter_frame`.
- **Dependencies:** `libavcodec` Snow encoder (`AV_CODEC_ID_SNOW`) with experimental compliance; limited to `YUV420P`/`YUV444P`.
- **Integration role:** Legacy high-cost deinterlace stage with temporal motion compensation.
- **Risks/study notes:** Strong dependency on Snow availability/behavior; parity toggles each frame; computationally expensive and brittle around difficult line patterns (as noted in file comments).

## `sources/multimedia/ffmpeg/libavfilter/vf_median.c`
- **Purpose:** Median/percentile spatial filter with independent horizontal/vertical radii.
- **Important symbols/config:** `radius`, `radiusV`, `percentile`, `planes`; per-depth implementations from `median_template.c`; hist helpers `hadd/hsub/hmuladd`.
- **Dependencies:** Depth-specific template instantiation for 8/9/10/12/14/16-bit planar formats.
- **Integration role:** Denoising/robust smoothing primitive in CPU video chains.
- **Risks/study notes:** Memory use scales with width, depth bins, and thread count (`coarse`/`fine` tables); runtime parameter changes adjust thresholds but do not rebuild format/thread allocations.

## `sources/multimedia/ffmpeg/libavfilter/vf_mergeplanes.c`
- **Purpose:** Reconstruct output frame planes from arbitrary planes of up to 4 inputs.
- **Important symbols/config:** Mapping via deprecated packed `mapping` or explicit `mapNs/mapNp`; dynamic input creation in `init`; format constraint logic in `query_formats`.
- **Dependencies:** `FFFrameSync`, format negotiation APIs, planar pixel format descriptors.
- **Integration role:** Structural utility for channel/plane routing and recombination in complex graphs.
- **Risks/study notes:** Strict geometry/depth/SAR validation prevents silent corruption; first input drives output timing; no colorspace semantic reconciliation beyond plane compatibility.

## `sources/multimedia/ffmpeg/libavfilter/vf_mestimate.c`
- **Purpose:** Software motion-vector generator that emits `AV_FRAME_DATA_MOTION_VECTORS` side data (metadata-only filter).
- **Important symbols/config:** `method`, `mb_size`, `search_param`; rolling frame window (`prev/cur/next`); predictor tables `mv_table`.
- **Dependencies:** `motion_estimation.h` search routines (`esa`, `tss`, `epzs`, `umh`, etc.), luma-plane ME only.
- **Integration role:** Analysis/preprocessing stage for downstream filters consuming motion-vector side data.
- **Risks/study notes:** Startup latency until enough buffered frames; macroblock grid uses floor division (edge pixels outside MB grid not modeled); relies on valid PTS to proceed.

## `sources/multimedia/ffmpeg/libavfilter/vf_mestimate_d3d12.c`
- **Purpose:** Hardware-accelerated motion estimation on D3D12 frames, exporting motion vectors as side data.
- **Important symbols/config:** `MEstimateD3D12Context`, option `mb_size` (8/16), D3D12 video motion estimator/heap objects, dual queues (video-encode + copy), readback buffers.
- **Dependencies:** D3D12 VA hwcontexts, `ID3D12VideoDevice1`, `ID3D12VideoEncodeCommandList`, `AV_PIX_FMT_D3D12`, Windows sync primitives.
- **Integration role:** GPU metadata-only alternative to CPU `mestimate`, intended for hw pipelines.
- **Risks/study notes:** Synchronous fence waits on both estimation and copy path can stall throughput; resource-state assumptions are strict; row-pitch/footprint handling during readback parsing is a critical review point; quarter-pel to pixel conversion truncates.

## `sources/multimedia/ffmpeg/libavfilter/vf_midequalizer.c`
- **Purpose:** Two-input “midway equalization” filter that remaps input0 intensities using histogram relation to input1.
- **Important symbols/config:** `planes` option; histogram buffers `histogram[2]`, mapping table `cchange`; core functions `compute_histogram*`, `compute_contrast_change`, `midequalizer8/16`.
- **Dependencies:** `FFFrameSync`; broad planar YUV/GBR/GRAY support up to 16-bit.
- **Integration role:** Contrast/style transfer-like operation between matched streams.
- **Risks/study notes:** Single shared histogram buffers imply per-plane sequential processing; histogram normalization is by histogram size (not pixel count), so mapping behavior should be validated empirically for intended effect.

