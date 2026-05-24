# Research: sources/multimedia/ffmpeg/libavfilter/vf_vidstabtransform.c

Source group: `group-023528-79ba3d3732ec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavfilter/vf_vaguedenoiser.c`
- **Purpose:** Wavelet-based denoiser (`vaguedenoiser`) for planar gray/YUV/GBR formats (8–16 bit), with per-plane selectable processing.
- **Key symbols/config:** `VagueDenoiserContext`; options `threshold`, `method` (`hard`/`soft`/`garrote`), `nsteps`, `percent`, `planes`, `type` (`universal` vs `bayes`); fixed analysis/synthesis filter kernels.
- **Core flow:** `config_input()` allocates float work buffers and per-level subband sizes; `filter()` does forward multi-step wavelet transform, thresholding, inverse transform, then clips back to pixel depth.
- **Dependencies:** FFmpeg filter core (`avfilter.h`, `video.h`), pixel descriptors, image copy helpers, AVOption system.
- **Integration role:** Single-input/single-output video filter, timeline-generic, runtime behavior fixed by init-selected thresholding function pointer.
- **Risks:** Heavy float buffer allocation proportional to frame size; numerical sensitivity in `bayes_threshold()` (`sqrtf(mean - threshold)` path); transform/inverse indexing is intricate and error-prone for maintenance.
- **Study notes:** Good reference for manual separable wavelet decomposition/reconstruction in FFmpeg without external DSP backends.

### `sources/multimedia/ffmpeg/libavfilter/vf_varblur.c`
- **Purpose:** Variable-radius blur (`varblur`) driven by a second “radius” input frame.
- **Key symbols/config:** `VarBlurContext`, `FFFrameSync fs`; options `min_r`, `max_r`, `planes`; SAT buffers `sat[]`; depth-specialized `compute_sat*` and `blur_plane*`.
- **Core flow:** `config_output()` validates dual-input geometry, sets depth-specific function pointers, allocates summed-area tables, configures framesync; `blur_frame()` builds SAT per plane then threaded `blur_planes()` computes per-pixel box blur radius from radius frame.
- **Dependencies:** `framesync.h`, threaded `ff_filter_execute`, pixel format descriptors, plane copy helpers.
- **Integration role:** Two-input filter (`default` + `radius`) with internal timeline handling and slice threading.
- **Risks:** Potential division-by-zero in blur math when effective neighborhood degenerates at tiny radii/edges (`div`, `ndiv`); SAT memory cost is significant for high resolutions/depths.
- **Study notes:** Illustrates SAT-based O(1) box blur with per-pixel adaptive radius and linear interpolation between integer radii.

### `sources/multimedia/ffmpeg/libavfilter/vf_vectorscope.c`
- **Purpose:** Generates vectorscope visualization from video chroma/color distribution.
- **Key symbols/config:** `VectorscopeContext`; rich options (`mode`, `x/y` axes, `intensity`, `envelope`, `graticule`, `opacity`, thresholds, colorspace, tint); graticule presets/positions tables.
- **Core flow:** `query_formats()` enforces compatible input/output format families by RGB/YUV + bit depth; `config_input()` derives output size (`1<<depth`), plane geometry, function pointers (`vectorscope8/16`, graticule variants); `filter_frame()` renders scope then flips vertically by negative linesizes.
- **Dependencies:** format negotiation helpers, font data (`xga_font_data.h`) for labels, AVOption runtime commands.
- **Integration role:** Analysis/visualization filter producing synthetic frame output rather than transformed original frame.
- **Risks:** Very branch-heavy rendering paths; persistent `peak` envelope state can surprise users across frames; dense pointer arithmetic and per-depth duplication raises maintenance risk.
- **Study notes:** Useful for understanding FFmpeg diagnostic filter design, including custom format negotiation and overlay/graticule drawing.

### `sources/multimedia/ffmpeg/libavfilter/vf_vflip.c`
- **Purpose:** Vertical flip filter (`vflip`) with special Bayer handling.
- **Key symbols/config:** `FlipContext` (`vsub`, `bayer`); `get_video_buffer()` pre-inverts destination strides; `flip_bayer()` enforces even height and swaps 2-line Bayer pairs.
- **Core flow:** For non-Bayer formats, filter flips in-place by moving data pointers to last row and negating linesizes per plane.
- **Dependencies:** pixel descriptor flags (`AV_PIX_FMT_FLAG_BAYER`), generic ff video buffer helpers.
- **Integration role:** Lightweight geometric filter, timeline-generic.
- **Risks:** Bayer path rejects odd heights; relies on negative-linesize semantics throughout downstream pipeline.
- **Study notes:** Minimal example of zero-copy image inversion via pointer/stride manipulation.

### `sources/multimedia/ffmpeg/libavfilter/vf_vfrdet.c`
- **Purpose:** Detects variable frame rate behavior by tracking PTS deltas.
- **Key symbols/config:** `VFRDETContext` counters (`vfr`, `cfr`) and delta stats (`min/max/avg`).
- **Core flow:** `filter_frame()` compares current `pts - prev_pts` to previous delta; mismatches count as VFR events and update statistics; `uninit()` logs ratio and delta summary.
- **Dependencies:** common FF macros/utilities, metadata-only filter framework.
- **Integration role:** Pass-through analyzer (`AVFILTER_FLAG_METADATA_ONLY`) that logs at end-of-stream.
- **Risks:** Depends on meaningful monotonic PTS; `avg_delta` aggregates only varying deltas, not all deltas (interpretation nuance).
- **Study notes:** Straightforward reference for end-of-stream statistical logging filters.

### `sources/multimedia/ffmpeg/libavfilter/vf_vibrance.c`
- **Purpose:** Adjusts vibrance/saturation with per-channel balance and optional alternate behavior.
- **Key symbols/config:** `VibranceContext`; options `intensity`, `rbal/gbal/bbal`, `rlum/glum/blum`, `alternate`; depth/layout-specific slice functions (`8/16`, planar/packed).
- **Core flow:** Per pixel: normalize RGB, compute saturation/luma, derive channel-specific mix factors, lerp channel toward/away from luma, clip back; multithreaded via `ff_filter_execute`.
- **Dependencies:** drawutils for channel map (`ff_fill_rgba_map`), AVPixFmtDescriptor for planar/packed selection.
- **Integration role:** Single-stream color effect with runtime-adjustable AVOptions and slice threading.
- **Risks:** Extreme option values can push colors hard into clipping; equation stability depends on user parameters and sign logic (`alternate` + `FFSIGN`).
- **Study notes:** Clear example of one algorithm implemented across packed/planar + 8/16-bit paths.

### `sources/multimedia/ffmpeg/libavfilter/vf_vidstabdetect.c`
- **Purpose:** Pass 1 of vid.stab stabilization pipeline; estimates and writes per-frame local motions/transforms.
- **Key symbols/config:** `StabData`, `VSMotionDetect`, `VSMotionDetectConfig`; options include `result`, `shakiness`, `accuracy`, `stepsize`, `mincontrast`, `show`, `tripod`, optional `fileformat`.
- **Core flow:** `config_input()` maps FFmpeg pixfmt to vid.stab frame info, initializes detector, opens output file, prepares serialization; `filter_frame()` runs `vsMotionDetection` and writes results.
- **Dependencies:** external `libvidstab`, helper `vidstabutils.h`, UTF-8 file open utility.
- **Integration role:** Metadata-only analysis stage; intended upstream of `vidstabtransform`.
- **Risks:** External library ABI/feature coupling (`LIBVIDSTAB_FILE_FORMAT_VERSION`); file I/O failure stops filter; writable-frame path only when `show>0`.
- **Study notes:** Good template for wrapping third-party motion-analysis libs into FFmpeg filters.

### `sources/multimedia/ffmpeg/libavfilter/vf_vidstabtransform.c`
- **Purpose:** Pass 2 of vid.stab pipeline; reads transforms and applies geometric stabilization.
- **Key symbols/config:** `TransformContext`, `VSTransformData/Config`, options for smoothing, optimization algorithm, max shift/angle, crop, invert/relative, zoom, interpolation, tripod/debug.
- **Core flow:** `config_input()` initializes vid.stab transform context, reads transform file (new or old format), preprocesses transforms; `filter_frame()` maps AVFrame planes to `VSFrame`, runs `vsDoTransform`.
- **Dependencies:** external `libvidstab`, transform file parsing, `vidstabutils.h`.
- **Integration role:** Active frame modifier; companion to `vidstabdetect`.
- **Risks:** Hard dependency on transform file correctness; comments indicate historical memory hazard in mixed in-place/separate-buffer paths, mitigated by `AVFILTERPAD_FLAG_NEEDS_WRITABLE`.
- **Study notes:** Important example of safety hardening when third-party library has path-dependent internal ownership behavior.

### `sources/multimedia/ffmpeg/libavfilter/vf_vif.c`
- **Purpose:** Computes VIF quality metric between `main` and `reference` streams; attaches per-scale metadata.
- **Key symbols/config:** `VIFContext` + `FFFrameSync`; multi-buffer float workspace (`NUM_DATA_BUFS=13`), per-thread temp lines, per-scale stats accumulators.
- **Core flow:** framesync pairs frames; inputs converted to float-centered domain; 4-scale separable filtering/downsampling (`vif_filter1d`, `vif_dec2`), local statistics (`vif_statistic`), output metadata keys `lavfi.vif.scale.{0..3}`; uninit logs avg/min/max.
- **Dependencies:** `framesync.h`, slice threading, pixfmt descriptor for depth handling.
- **Integration role:** Two-input metadata-only metric filter with pass-through main video.
- **Risks:** Large float memory footprint; computationally expensive due to repeated filtering; precision/edge handling subtle in mirrored-border filtering.
- **Study notes:** Strong reference for implementing multi-scale full-reference quality metrics in FFmpeg’s filter model.

### `sources/multimedia/ffmpeg/libavfilter/vf_vignette.c`
- **Purpose:** Applies or reverses vignette intensity falloff with expression-controlled center/angle.
- **Key symbols/config:** `VignetteContext`; expressions `angle`, `x0`, `y0`; modes `forward/backward`; eval modes `init/frame`; dithering toggle; aspect compensation.
- **Core flow:** `config_props()` sets geometry/scaling and allocates precomputed factor map; `update_context()` evaluates expressions and fills map; `filter_frame()` multiplies RGB or luma/chroma samples by map (with optional pseudo-random dither).
- **Dependencies:** expression evaluator (`libavutil/eval.h`), pixel descriptors for planar/chroma subsampling behavior.
- **Integration role:** Single-input artistic effect, timeline-generic, runtime expression support.
- **Risks:** Backward mode computes reciprocal factor and can amplify noise strongly near edges; expression NaNs force per-frame eval; 8-bit-only pixel-format support in this implementation.
- **Study notes:** Demonstrates expression-driven parameterization plus precomputed per-pixel coefficient map optimization.

### `sources/multimedia/ffmpeg/libavfilter/vf_vmafmotion.c`
- **Purpose:** Computes VMAF motion feature (single-stream) and writes per-frame metadata/log stats.
- **Key symbols/config:** `VMAFMotionContext` with `VMAFMotionData`; option `stats_file`; fixed 5-tap Gaussian-like filter (`FILTER_5`); DSP function table (`convolution_x/y`, `sad`).
- **Core flow:** blur current frame (separable convolution), compare with previous blurred frame via SAD, normalize to 8-bit scale, set metadata `lavfi.vmafmotion.score`, optional stats output; uninit prints average.
- **Dependencies:** `vmaf_motion.h`, pixel format query restricting to suitable planar/mono 8/10-bit formats, file I/O utilities.
- **Integration role:** Metadata-only motion analyzer often used in VMAF feature pipelines.
- **Risks:** First frame score is forced 0 (expected but important for interpretation); only supports 8/10-bit paths; buffering/stride alignment assumptions are critical.
- **Study notes:** Useful compact implementation of temporal motion proxy used by VMAF feature extraction.

### `sources/multimedia/ffmpeg/libavfilter/vf_vpp_amf.c`
- **Purpose:** AMD AMF hardware VPP filter for scaling/format conversion/color handling (`vpp_amf`).
- **Key symbols/config:** Uses shared `AMFFilterContext`/`vf_amf_common.h`; options for `w/h/format`, scale type, color profile/range/primaries/TRC, aspect-ratio constraints.
- **Core flow:** `amf_filter_query_formats()` declares SW/HW input-output sets; `amf_filter_config_output()` creates AMF VideoConverter component, configures output format/size/scaler/color metadata/HDR metadata, then initializes component.
- **Dependencies:** AMF SDK headers, FFmpeg AMF hwcontext internals, optional D3D backends, common AMF filter helpers.
- **Integration role:** HW-device-aware filter (`AVFILTER_FLAG_HWDEVICE`, `FF_FILTER_FLAG_HWFRAME_AWARE`) for GPU pipeline transforms.
- **Risks:** Strong platform/runtime dependency on AMF + driver capability; extensive property-setting paths with many failure points; metadata conversion correctness is critical for HDR workflows.
- **Study notes:** Good integration example of FFmpeg filter layer with vendor hardware SDK component model.

### `sources/multimedia/ffmpeg/libavfilter/vf_vpp_qsv.c`
- **Purpose:** Intel QSV VPP framework powering multiple filters (`vpp_qsv`, `scale_qsv`, `deinterlace_qsv`) with crop/scale/format/deinterlace/rotate/mirror/procamp/color options.
- **Key symbols/config:** `VPPContext` wrapping `QSVVPPContext`; expression-evaluated geometry (`cw/ch/cx/cy/w/h`), enhancement ext-buffers, optional HDR tonemap metadata propagation (OneVPL path).
- **Core flow:** parse options/init; `config_input()` evaluates expressions and output dimensions; `config_output()` builds QSV ext-buffers based on enabled features and runtime version, initializes QSV VPP session or enters pass-through mode; `activate()` manages frame flow and EOF with/without QSV session.
- **Dependencies:** QSV/OneVPL APIs, FFmpeg hwcontext_qsv, qsvvpp helper module, transpose constants, color metadata APIs.
- **Integration role:** Core hardware-accelerated video processing path in FFmpeg for Intel GPUs, with macro-generated filter variants and format negotiation.
- **Risks:** Version-gated feature availability can silently downgrade behavior; complex state machine across pass-through vs active VPP; many interacting options can create hard-to-debug config failures.
- **Study notes:** Central file for understanding FFmpeg’s modern QSV filter architecture, including runtime capability checks and extensible ext-buffer wiring.

