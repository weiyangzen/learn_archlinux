# Research: sources/multimedia/ffmpeg/libavfilter/vf_program_opencl.c

Source group: `group-023522-9d43b1fcfcf1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/multimedia/ffmpeg/libavfilter/vf_procamp_vaapi.c](/home/sansha/Github/learn_archlinux/sources/multimedia/ffmpeg/libavfilter/vf_procamp_vaapi.c)
- **Purpose:** VAAPI hardware ProcAmp filter for brightness/contrast/hue/saturation.
- **Important symbols/config:** `ProcampVAAPIContext` embeds `VAAPIVPPContext` first; `map()` remaps user ranges to driver capability ranges; options `b/c/h/s` plus long names.
- **Dependencies:** VA-API (`vaQueryVideoProcFilterCaps`, `VAProcFilterParameterBufferColorBalance`) and FFmpeg VAAPI VPP helpers (`ff_vaapi_vpp_*`).
- **Integration role:** `ff_vf_procamp_vaapi` is HW-frame-aware; builds one VA color-balance filter buffer and renders through VAAPI VPP pipeline.
- **Risks/study notes:** Capability array indexing uses enum-1 assumptions; passthrough only when params are exactly defaults; option alias typo `"saturatio"` appears intentional/legacy-compat-sensitive.

### [sources/multimedia/ffmpeg/libavfilter/vf_program_opencl.c](/home/sansha/Github/learn_archlinux/sources/multimedia/ffmpeg/libavfilter/vf_program_opencl.c)
- **Purpose:** Generic OpenCL programmable video filter (`program_opencl`) and source generator (`openclsrc`).
- **Important symbols/config:** `ProgramOpenCLContext` (`source_file`, `kernel_name`, `nb_inputs`, `framesync`, `index`); kernel args are fixed as dst, frame index, then each input image.
- **Dependencies:** OpenCL runtime, FFmpeg OpenCL filter framework, `FFFrameSync` for multi-input sync.
- **Integration role:** Dynamic input pads are created at init for `program_opencl`; `openclsrc` has no inputs and emits frames on `request_frame`.
- **Risks/study notes:** Kernel signature contract is strict and unchecked beyond `clSetKernelArg`; command queue/kernel creation failure paths are fragile for retry scenarios; high coupling to `AV_PIX_FMT_OPENCL`.

### [sources/multimedia/ffmpeg/libavfilter/vf_pseudocolor.c](/home/sansha/Github/learn_archlinux/sources/multimedia/ffmpeg/libavfilter/vf_pseudocolor.c)
- **Purpose:** Recolors grayscale/component-indexed values into pseudocolor using expressions or predefined palettes/presets.
- **Important symbols/config:** Large `Curve`/`Preset` tables; runtime options `c0..c3`, `index`, `preset`, `opacity`; LUT storage `lut[4][256*256]`.
- **Dependencies:** Expression engine (`AVExpr`), pixel format descriptors, slice threading.
- **Integration role:** At input config, compiles expressions or builds preset LUTs, selects per-format/per-subsampling filter function (`pseudocolor_filter*`), then applies plane-wise in threads.
- **Risks/study notes:** Reconfiguration (`process_command`) rebuilds LUTs and can be expensive; BT.709 RGB<->YUV constants are hardcoded regardless source colorspace metadata; many format-specific paths increase maintenance risk.

### [sources/multimedia/ffmpeg/libavfilter/vf_psnr.c](/home/sansha/Github/learn_archlinux/sources/multimedia/ffmpeg/libavfilter/vf_psnr.c)
- **Purpose:** Computes per-frame and aggregate PSNR between main and reference video streams.
- **Important symbols/config:** `PSNRContext` tracks MSE accumulators, per-plane maxima/weights, optional stats file (`stats_version`, `output_max`); metadata keys `lavfi.psnr.*`.
- **Dependencies:** `FFFrameSync` dual-input flow, `PSNRDSPContext` (`sse_line`), file I/O utilities.
- **Integration role:** Passes main frame through while attaching PSNR metadata and optional log rows; prints final summary in `uninit`.
- **Risks/study notes:** Timebase mismatch only warns (results may be misleading); zero-MSE frames imply infinite PSNR behavior; stats format compatibility depends on `stats_version`.

### [sources/multimedia/ffmpeg/libavfilter/vf_pullup.c](/home/sansha/Github/learn_archlinux/sources/multimedia/ffmpeg/libavfilter/vf_pullup.c)
- **Purpose:** Field-pattern analysis filter to reconstruct progressive frames from telecined/interlaced field streams.
- **Important symbols/config:** Heuristic metrics (`diff`, `comb`, `var`), field queue (`PullupField` ring), break/affinity logic, options for junk borders/metric plane/strict breaks.
- **Dependencies:** Local structs from `vf_pullup.h`, image copy helpers, optional x86 optimized metric functions.
- **Integration role:** Buffers incoming fields, computes metrics, decides output frame length/composition, packs fields into output frames.
- **Risks/study notes:** Complex state machine and lock accounting are error-prone; allocation paths (notably buffer plane alloc) have weak failure handling; behavior quality is content-dependent heuristic, not deterministic inverse telecine.

### [sources/multimedia/ffmpeg/libavfilter/vf_pullup.h](/home/sansha/Github/learn_archlinux/sources/multimedia/ffmpeg/libavfilter/vf_pullup.h)
- **Purpose:** Internal data model for pullup filter buffers, fields, frames, and context.
- **Important symbols/config:** `PullupBuffer` lock-per-field, `PullupField` metric arrays and linked list links, `PullupFrame` selected input/output fields, `PullupContext` global state and function pointers.
- **Dependencies:** `avfilter.h`; optional `ff_pullup_init_x86()` hook.
- **Integration role:** Shared contract between pullup core C logic and architecture-specific acceleration.
- **Risks/study notes:** Lock semantics and pointer lifecycle are central correctness constraints; structure changes must stay aligned with C and asm paths.

### [sources/multimedia/ffmpeg/libavfilter/vf_qp.c](/home/sansha/Github/learn_archlinux/sources/multimedia/ffmpeg/libavfilter/vf_qp.c)
- **Purpose:** Rewrites frame quantization parameters via expression, metadata-only (does not modify pixels).
- **Important symbols/config:** `qp` expression with vars `known, qp, x, y, w, h`; LUT precompute for fast non-per-MB mode; optional per-macroblock evaluation.
- **Dependencies:** `AVExpr` parser/evaluator, `AV_FRAME_DATA_VIDEO_ENC_PARAMS`.
- **Integration role:** Reads MPEG2 `AVVideoEncParams` side data if available, emits rewritten MPEG2 side data in output frame clone.
- **Risks/study notes:** Only MPEG2-style block layout is accepted; expressions using `x/y` force expensive per-block parsing/eval; absent/unsupported side data falls back to global qp behavior.

### [sources/multimedia/ffmpeg/libavfilter/vf_quirc.c](/home/sansha/Github/learn_archlinux/sources/multimedia/ffmpeg/libavfilter/vf_quirc.c)
- **Purpose:** Detects/decodes QR codes with libquirc and writes results to frame metadata.
- **Important symbols/config:** `QuircContext` owns `quirc*`; metadata includes count, corner coordinates, and payload strings.
- **Dependencies:** External `quirc` library; FFmpeg metadata and plane copy helpers.
- **Integration role:** Copies luma plane into quirc buffer per frame, decodes all codes, then forwards original frame unchanged.
- **Risks/study notes:** Works from plane 0 only (quality tied to luma format/scaling); payload handling assumes printable string-like data; decoding failures are non-fatal and logged.

### [sources/multimedia/ffmpeg/libavfilter/vf_random.c](/home/sansha/Github/learn_archlinux/sources/multimedia/ffmpeg/libavfilter/vf_random.c)
- **Purpose:** Outputs random prior frames from a rolling cache.
- **Important symbols/config:** `frames` cache size option (`2..512`), `seed` option, `AVLFG` RNG, stored `pts`/`duration` arrays.
- **Dependencies:** `libavutil/lfg` RNG and random seed utility.
- **Integration role:** Buffers initial frames, then on each input emits a random cached frame while inserting the newest frame; flushes remaining cache on EOF.
- **Risks/study notes:** Intentional temporal scrambling can break motion continuity; flush stage is deterministic order by internal bookkeeping, not random.

### [sources/multimedia/ffmpeg/libavfilter/vf_readeia608.c](/home/sansha/Github/learn_archlinux/sources/multimedia/ffmpeg/libavfilter/vf_readeia608.c)
- **Purpose:** Scans video lines for EIA-608 closed-caption waveform and writes decoded bytes to metadata.
- **Important symbols/config:** Options `scan_min/scan_max/spw/chp/lp`; per-line `ScanItem` with histogram, thresholded transitions, run-length code periods.
- **Dependencies:** Pixel-format/depth handling, multithread execution, metadata writing.
- **Integration role:** Parallel line scanning per frame, detects valid sync/clock pattern, decodes two CC bytes, annotates `lavfi.readeia608.*`.
- **Risks/study notes:** Heuristic thresholds and constants are content/noise sensitive; algorithm normalizes using fixed `255.f` despite high-bit-depth formats (potential scaling bias); runtime command can reconfigure scan range.

### [sources/multimedia/ffmpeg/libavfilter/vf_readvitc.c](/home/sansha/Github/learn_archlinux/sources/multimedia/ffmpeg/libavfilter/vf_readvitc.c)
- **Purpose:** Reads VITC timecode from top video lines and exports metadata.
- **Important symbols/config:** Options `scan_max`, `thr_b`, `thr_w`; CRC check (`get_vitc_crc`), BCD decode, timecode string builder.
- **Dependencies:** FFmpeg timecode/common utilities; metadata API.
- **Integration role:** Per frame, scans for sync groups and valid CRC, sets `lavfi.readvitc.found` and `lavfi.readvitc.tc_str`.
- **Risks/study notes:** Operates on 8-bit luma assumptions; threshold tuning is source-specific; `scan_max` bounds search but missed lines can hide valid VITC.

### [sources/multimedia/ffmpeg/libavfilter/vf_remap.c](/home/sansha/Github/learn_archlinux/sources/multimedia/ffmpeg/libavfilter/vf_remap.c)
- **Purpose:** CPU pixel remapping using `xmap`/`ymap` images (GRAY16 coordinates).
- **Important symbols/config:** 3-input framesync (`source`, `xmap`, `ymap`), output `format` option (`color`/`gray`), `fill` color for unmapped pixels.
- **Dependencies:** FrameSync, draw/color conversion helpers, per-format remap kernels (planar/packed, 8/16-bit).
- **Integration role:** Uses `xmap/ymap` size as output size; source stream supplies pixel data and timing master.
- **Risks/study notes:** Nearest-neighbor only in CPU path; coordinate maps are absolute and unchecked beyond bounds test; map streams must stay dimension-matched.

### [sources/multimedia/ffmpeg/libavfilter/vf_remap_opencl.c](/home/sansha/Github/learn_archlinux/sources/multimedia/ffmpeg/libavfilter/vf_remap_opencl.c)
- **Purpose:** OpenCL-accelerated remap equivalent of CPU remap.
- **Important symbols/config:** `interp` (`near`/`linear`), `fill` color, kernel source `ff_source_remap_cl`, lazy OpenCL kernel/queue initialization.
- **Dependencies:** OpenCL filter framework, FrameSync, OpenCL runtime.
- **Integration role:** 3 synchronized OpenCL inputs; per-plane kernel dispatch and single output HW frame.
- **Risks/study notes:** Initialization deferred to first frame (runtime failure surfaces late); `xmap_format`/`ymap_format` are passed but not explicitly validated in loader logic; OpenCL-only graph requirement.

### [sources/multimedia/ffmpeg/libavfilter/vf_removegrain.c](/home/sansha/Github/learn_archlinux/sources/multimedia/ffmpeg/libavfilter/vf_removegrain.c)
- **Purpose:** Neighborhood-based grain/noise suppression with 25 selectable algorithms per plane.
- **Important symbols/config:** Mode functions `mode01..mode24`, per-plane mode options `m0..m3`, optional x86 SIMD dispatch.
- **Dependencies:** Pixel format descriptors, slice threading, optional asm init (`ff_removegrain_init_x86`).
- **Integration role:** Copies borders, processes interior pixels plane-by-plane with selected mode function.
- **Risks/study notes:** Only 8-bit family formats supported here; some modes toggle global `skip_even/skip_odd` behavior affecting scanline parity; many branch-heavy modes complicate verification/perf tuning.

### [sources/multimedia/ffmpeg/libavfilter/vf_removelogo.c](/home/sansha/Github/learn_archlinux/sources/multimedia/ffmpeg/libavfilter/vf_removelogo.c)
- **Purpose:** Mask-driven logo removal using adaptive circular blur from non-logo neighboring pixels.
- **Important symbols/config:** Required `filename` mask; mask preprocessing to distance/strength map; generated circular masks up to `max_mask_size`.
- **Dependencies:** Image loading/scaling helpers, bounding-box utility, YUV420P-only processing.
- **Integration role:** Precomputes full-res and half-res masks (luma/chroma), then blurs only within logo bounding boxes each frame.
- **Risks/study notes:** Input size must exactly match mask size; initialization has many allocations and partial-failure cleanup complexity; algorithm is CPU intensive for large masks/radii.

### [sources/multimedia/ffmpeg/libavfilter/vf_repeatfields.c](/home/sansha/Github/learn_archlinux/sources/multimedia/ffmpeg/libavfilter/vf_repeatfields.c)
- **Purpose:** Materializes MPEG repeat-field signaling into explicit repeated output fields/frames.
- **Important symbols/config:** `RepeatFieldsContext` state machine, cached previous frame, field-based line copy logic.
- **Dependencies:** Interlaced frame flags (`TOP_FIELD_FIRST`, `repeat_pict`), image plane copy utilities.
- **Integration role:** Emits one or more frames depending on state and repeat flags; updates output PTS only for certain NTSC-like rate/timebase combinations.
- **Risks/study notes:** Unexpected field flag sequences trigger warning and state flip; outside special PTS case, timestamps become `AV_NOPTS_VALUE`; limited pixel format set.

### [sources/multimedia/ffmpeg/libavfilter/vf_rotate.c](/home/sansha/Github/learn_archlinux/sources/multimedia/ffmpeg/libavfilter/vf_rotate.c)
- **Purpose:** Arbitrary-angle image rotation with expression-controlled angle and configurable output geometry.
- **Important symbols/config:** Expressions for `angle`, `out_w`, `out_h`; helper funcs `rotw/roth`; `fillcolor`; optional bilinear interpolation.
- **Dependencies:** `AVExpr`, draw utilities, many packed/planar pixel formats, slice threading.
- **Integration role:** Evaluates dynamic angle per frame (`n`, `t` vars), computes fixed-point sin/cos, applies per-plane rotation with fast paths for multiples of 90°.
- **Risks/study notes:** Output size expressions are configured once (angle can vary later, potentially clipping); CPU-heavy for large frames; bilinear choice trades speed vs quality.

### [sources/multimedia/ffmpeg/libavfilter/vf_sab.c](/home/sansha/Github/learn_archlinux/sources/multimedia/ffmpeg/libavfilter/vf_sab.c)
- **Purpose:** Shape Adaptive Blur (edge-aware-ish smoothing) for planar YUV formats.
- **Important symbols/config:** Separate `FilterParam` for luma/chroma (`radius`, `pre_filter_radius`, `strength`); Gaussian prefilter (`sws_scale`) and distance/color-diff coefficient tables.
- **Dependencies:** `libswscale` Gaussian vectors/contexts, YUV planar format info.
- **Integration role:** Config stage builds per-plane filter contexts and coefficient matrices; frame stage blurs luma and chroma with mirrored border handling.
- **Risks/study notes:** Computationally expensive (radius window per pixel); only 8-bit YUV planar supported in this implementation; parameter extremes can strongly soften detail.

