# Research: sources/multimedia/ffmpeg/libavfilter/vf_threshold_init.h

Source group: `group-023525-7b9898f837bc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/multimedia/ffmpeg/libavfilter/vf_sr.c](/home/sansha/Github/learn_archlinux/sources/multimedia/ffmpeg/libavfilter/vf_sr.c)
- **Purpose:** DNN-based super-resolution (`sr`) video filter; supports model-driven upscale paths (SRCNN-style pre-upscale + refine, or model-resize path like ESPCN).
- **Key symbols/config:** `SRContext` (`DnnContext`, `scale_factor`, `sws_pre_scale`, `sws_uv_scale`), options `dnn_backend`, `scale_factor`; `config_output()` decides output geometry and swscale setup; `filter_frame()` runs `ff_dnn_execute_model()`.
- **Dependencies:** `dnn_filter_common.h` for backend lifecycle/inference; `libswscale` for luma/chroma resizing; standard AVFilter frame plumbing.
- **Integration role:** Registered as `ff_vf_sr`; pixel formats limited to planar YUV/GRAY; synchronous output with async DNN polling (`ff_dnn_get_result` loop).
- **Risks/study notes:** `sws_getContext()` return values are not checked; async failure path returns `EINVAL` without explicit local cleanup; chroma planes are bicubic-rescaled from input when only luma is inferred.

## [sources/multimedia/ffmpeg/libavfilter/vf_sr_amf.c](/home/sansha/Github/learn_archlinux/sources/multimedia/ffmpeg/libavfilter/vf_sr_amf.c)
- **Purpose:** Hardware-accelerated super-resolution/upscale filter (`sr_amf`) via AMD AMF HQScaler.
- **Key symbols/config:** Uses shared `AMFFilterContext`; options for `w/h`, `format`, `algorithm` (`bilinear/bicubic/sr1-0/sr1-1/...`), `sharpness`, `keep-ratio`, `fill`; `amf_filter_config_output()` initializes HQScaler component and AMF properties.
- **Dependencies:** AMF SDK (`HQScaler`, `ColorSpace`), FFmpeg AMF hwcontext helpers (`vf_amf_common.h`), D3D backends when enabled.
- **Integration role:** `ff_vf_sr_amf` is HW-frame-aware (`FF_FILTER_FLAG_HWFRAME_AWARE`) and `AVFILTER_FLAG_HWDEVICE`; format negotiation is delegated to AMF helpers.
- **Risks/study notes:** Enforces upscaling-only; property sets for optional params don’t always check individual failures immediately; relies on valid AMF device/context setup from upstream.

## [sources/multimedia/ffmpeg/libavfilter/vf_ssim.c](/home/sansha/Github/learn_archlinux/sources/multimedia/ffmpeg/libavfilter/vf_ssim.c)
- **Purpose:** Computes per-frame and aggregate SSIM between two synchronized video streams.
- **Key symbols/config:** `SSIMContext` (framesync, per-component stats, thread temp buffers, DSP hooks), `do_ssim()` main event callback, metadata keys `lavfi.ssim.*`, optional `stats_file`.
- **Dependencies:** `framesync` for dual-input sync, `ssim.h`/`SSIMDSPContext` (with optional x86 init), pixel format descriptors for planar geometry.
- **Integration role:** Metadata-only comparison filter (`AVFILTER_FLAG_METADATA_ONLY`) that forwards main input frames with SSIM annotations; logs final averages in `uninit()`.
- **Risks/study notes:** Requires matching frame size; warns on mismatched timebases/ranges; very small dimensions can stress block-based denominator assumptions (`8x8`-style reduced grid).

## [sources/multimedia/ffmpeg/libavfilter/vf_ssim360.c](/home/sansha/Github/learn_archlinux/sources/multimedia/ffmpeg/libavfilter/vf_ssim360.c)
- **Purpose:** SSIM variant for 360 video, with projection-aware weighting and optional tape-based cross-projection comparison.
- **Key symbols/config:** `SSIM360Context` (projection/stereo config, density maps, tape maps, histograms/percentiles), options for projections/stereo/padding/heatmaps/frame skipping, `do_ssim360()` execution path.
- **Dependencies:** `framesync`, projection mapping math (equirect/cubemap/barrel), bilinear resampling maps, optional heatmap parsing for view-weighted scoring.
- **Integration role:** Registers `ssim360`; auto-switches to tape mode when geometry/projection/stereo differ; emits `lavfi.ssim360.*` metadata and logs percentile summaries.
- **Risks/study notes:** High memory/CPU footprint in tape mode (maps + histograms); heatmap parser is permissive (`atof`-based); projection support is explicitly limited for tape path.

## [sources/multimedia/ffmpeg/libavfilter/vf_stack.c](/home/sansha/Github/learn_archlinux/sources/multimedia/ffmpeg/libavfilter/vf_stack.c)
- **Purpose:** Software `hstack`/`vstack`/`xstack` compositor for multiple video inputs.
- **Key symbols/config:** `StackContext`, dynamic input pad creation in `init()`, placement metadata in `StackItem`, layout modes: horizontal, vertical, grid, custom expression layout, optional fill color.
- **Dependencies:** `framesync` for multi-input cadence, `drawutils` for fill background, `imgutils` for plane strides/copy.
- **Integration role:** Produces a composed output frame by per-plane copies in threaded `process_slice()`; supports variable frame-rate output when input rates differ.
- **Risks/study notes:** Strict geometric compatibility checks per mode (row/column constraints); custom layout parser is complex and error-prone for malformed tokens; memory/copy cost scales with full output area.

## [sources/multimedia/ffmpeg/libavfilter/vf_stack_qsv.c](/home/sansha/Github/learn_archlinux/sources/multimedia/ffmpeg/libavfilter/vf_stack_qsv.c)
- **Purpose:** QSV-backed hardware stack filters (`hstack_qsv`, `vstack_qsv`, `xstack_qsv`) using VPP composite.
- **Key symbols/config:** `StackQSVContext` (`StackBaseContext`, `QSVVPPParam`, `mfxExtVPPComposite`), `qsv_stack_init()`, `config_output()` populates `InputStream` regions and optional fill color conversion.
- **Dependencies:** `qsvvpp.h`, Media SDK/ext buffers, shared stack layout logic via `stack_internal.h/.c`.
- **Integration role:** Offloads composition to QSV VPP and feeds frames through `ff_qsvvpp_filter_frame`; callback sets output PTS from framesync.
- **Risks/study notes:** Requires consistent QSV device across all inputs; software/hardware mixing is rejected in QSV path checks; output timing depends on explicit callback PTS assignment.

## [sources/multimedia/ffmpeg/libavfilter/vf_stack_vaapi.c](/home/sansha/Github/learn_archlinux/sources/multimedia/ffmpeg/libavfilter/vf_stack_vaapi.c)
- **Purpose:** VAAPI-backed hardware stack filters (`hstack_vaapi`, `vstack_vaapi`, `xstack_vaapi`) via VA VPP composition.
- **Key symbols/config:** `StackVAAPIContext` (`StackBaseContext`, destination `VARectangle` array), per-input `VAProcPipelineParameterBuffer` setup in `process_frame()`.
- **Dependencies:** `vaapi_vpp.h`, VAAPI hw frames context, shared stack geometry logic from `stack_internal`.
- **Integration role:** Allocates VAAPI output frame, maps each input surface into output regions, invokes `ff_vaapi_vpp_render_pictures`.
- **Risks/study notes:** Software frames unsupported; all inputs must share VAAPI device and underlying software format; allocates per-frame temporary VA parameter arrays.

## [sources/multimedia/ffmpeg/libavfilter/vf_stereo3d.c](/home/sansha/Github/learn_archlinux/sources/multimedia/ffmpeg/libavfilter/vf_stereo3d.c)
- **Purpose:** Converts between many stereoscopic layouts and anaglyph encodings (`stereo3d`).
- **Key symbols/config:** `Stereo3DContext`, extensive `StereoCode` enum, input/output mode options (`in`, `out`), anaglyph coefficient tables (`ana_coeff`), per-mode geometry setup in `config_output()`.
- **Dependencies:** `stereo3d.h` DSP hooks (including x86), draw/pixel descriptor helpers, many packed/planar RGB/YUV formats.
- **Integration role:** Single-input transform filter with frame pairing logic for alternating modes and threaded anaglyph generation.
- **Risks/study notes:** Mode matrix is large and stateful (`prev` frame buffering), so edge cases around alternating/flush are important; strict even width/height constraints for several formats; pointer/stride math is dense and sensitive.

## [sources/multimedia/ffmpeg/libavfilter/vf_subtitles.c](/home/sansha/Github/learn_archlinux/sources/multimedia/ffmpeg/libavfilter/vf_subtitles.c)
- **Purpose:** Subtitle burn-in via libass (`ass` filter for ASS files, `subtitles` filter for container subtitle streams).
- **Key symbols/config:** `AssContext` (libass library/renderer/track, styling and font options), `overlay_ass_image()`, `filter_frame()` renders at PTS time.
- **Dependencies:** Always libass; `subtitles` variant additionally depends on libavformat/libavcodec to demux/decode text subtitles and load font attachments.
- **Integration role:** Software draw filter over writable frames; configures renderer size/aspect/shaping; adds per-frame subtitle bitmaps into video planes.
- **Risks/study notes:** `subtitles` does full subtitle decode during init (startup cost); only text subtitle codecs accepted; style override parsing mutates option string and depends on comma tokenization.

## [sources/multimedia/ffmpeg/libavfilter/vf_super2xsai.c](/home/sansha/Github/learn_archlinux/sources/multimedia/ffmpeg/libavfilter/vf_super2xsai.c)
- **Purpose:** 2x pixel-art upscaler implementing Super2xSaI heuristic interpolation.
- **Key symbols/config:** `Super2xSaIContext` masks (`hi/lo`, `q_hi/q_lo`), byte-per-pixel mode (`2/3/4`), core kernel `super2xsai()` with neighborhood rule set.
- **Dependencies:** Packed RGB formats only; uses per-format endian-aware reads/writes (`intreadwrite` macros).
- **Integration role:** Standard single-input video filter; doubles output dimensions in `config_output()`, processes slices in parallel.
- **Risks/study notes:** Algorithm is branch-heavy and format-specific; memory reads use mixed direct casts/macros, so portability/alignment behavior deserves attention on non-x86 targets.

## [sources/multimedia/ffmpeg/libavfilter/vf_swaprect.c](/home/sansha/Github/learn_archlinux/sources/multimedia/ffmpeg/libavfilter/vf_swaprect.c)
- **Purpose:** Swaps two rectangular regions within each frame; coordinates/dimensions are expressions and runtime-tunable.
- **Key symbols/config:** `SwapRectContext` expressions `w/h/x1/y1/x2/y2`, per-frame `av_expr_parse_and_eval()`, temporary row buffer `temp`.
- **Dependencies:** Expression evaluator (`libavutil/eval`), generic software pixel formats (non-pal/hw/bitstream), writable frame requirement.
- **Integration role:** In-place transform with timeline-generic + runtime command support (`ff_filter_process_command`).
- **Risks/study notes:** Heavy per-frame expression parsing overhead; rectangle values are clipped but negative/degenerate expression outputs can still produce no-op/edge behavior; swaps only when chroma-aligned plane dimensions match computed region.

## [sources/multimedia/ffmpeg/libavfilter/vf_swapuv.c](/home/sansha/Github/learn_archlinux/sources/multimedia/ffmpeg/libavfilter/vf_swapuv.c)
- **Purpose:** Swaps U and V chroma planes in planar YUV formats.
- **Key symbols/config:** `do_swap()` swaps `data[1]/data[2]`, `linesize`, and backing buffers; custom `get_video_buffer()` pre-swaps freshly allocated frames.
- **Dependencies:** Planar YUV format detection via descriptor checks (`is_planar_yuv`).
- **Integration role:** Lightweight in-place-like filter, timeline-generic.
- **Risks/study notes:** Correctness depends on strict planar assumptions; intentionally excludes interleaved/hardware/atypical layouts.

## [sources/multimedia/ffmpeg/libavfilter/vf_telecine.c](/home/sansha/Github/learn_archlinux/sources/multimedia/ffmpeg/libavfilter/vf_telecine.c)
- **Purpose:** Applies telecine field repetition pattern (e.g., `"23"`) to convert progressive cadence to interlaced-style output cadence.
- **Key symbols/config:** `TelecineContext` pattern parser/state, `first_field`, frame buffers (`frame[]`, `temp`), timing factors `pts/ts_unit`.
- **Dependencies:** Software pixel formats; field-wise plane copy via `av_image_copy_plane`; expects valid constant input frame rate.
- **Integration role:** Generates 0..N output frames per input frame according to pattern, sets interlaced/TFF flags and recomputed PTS.
- **Risks/study notes:** Pattern must be numeric; output cadence math is explicit and sensitive to frame-count-based PTS; buffered odd field (`occupied`) behavior at stream end should be validated in end-of-stream scenarios.

## [sources/multimedia/ffmpeg/libavfilter/vf_threshold.c](/home/sansha/Github/learn_archlinux/sources/multimedia/ffmpeg/libavfilter/vf_threshold.c)
- **Purpose:** Per-pixel conditional select: if `in <= threshold` choose `min`, else `max`, with 4 synchronized input streams.
- **Key symbols/config:** `ThresholdContext` (`planes`, width/height/depth, function pointer `threshold`), `process_frame()` via `FFFrameSync`, slice worker `filter_slice()`.
- **Dependencies:** `framesync` (4 inputs), `threshold.h` + initializer header for depth-specific kernels.
- **Integration role:** Internal-timeline multi-input compositor producing one output stream; runtime plane mask changes supported.
- **Risks/study notes:** Requires all four inputs to match geometry/time sync; throughput cost is high (four full-frame reads + one write per frame).

## [sources/multimedia/ffmpeg/libavfilter/vf_threshold_init.h](/home/sansha/Github/learn_archlinux/sources/multimedia/ffmpeg/libavfilter/vf_threshold_init.h)
- **Purpose:** Provides scalar 8-bit/16-bit threshold kernels and dispatch initializer.
- **Key symbols/config:** `threshold8()`, `threshold16()`, `ff_threshold_init()` selects kernel and bytes-per-component; optional x86 override hook.
- **Dependencies:** `ThresholdContext` contract from `threshold.h`, compile-time arch flags.
- **Integration role:** Shared implementation detail used by `vf_threshold.c` during input configuration.
- **Risks/study notes:** Straightforward branch-per-pixel loops; 16-bit path assumes packed `uint16_t` samples and line-size divisibility by 2.

## [sources/multimedia/ffmpeg/libavfilter/vf_thumbnail.c](/home/sansha/Github/learn_archlinux/sources/multimedia/ffmpeg/libavfilter/vf_thumbnail.c)
- **Purpose:** Picks a representative frame from each batch of `n` frames using histogram-distance-to-average heuristic.
- **Key symbols/config:** `ThumbContext` (`n_frames`, cached `frames[]`, threaded histograms), `get_best_frame()` SSE-like score on 3x256 histogram bins.
- **Dependencies:** Pixel-format negotiation includes packed RGB and selected planar/gray formats; threaded slice histogram builder.
- **Integration role:** Buffers frames until batch full, emits one selected frame, and on EOF emits best from remaining buffered set.
- **Risks/study notes:** Memory usage grows with `n_frames` (full frame refs retained); adds latency of up to `n_frames-1`; metric is global color distribution, so scene composition similarity can still mis-rank semantically “bad” frames.

