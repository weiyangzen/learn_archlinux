# Research: sources/multimedia/ffmpeg/libavfilter/silenceremove_template.c

Source group: `group-023506-4a84e459c703`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavfilter/signature.h`
- **Purpose:** Core data model/constants for MPEG-7 video signature extraction + lookup in lavfi `signature` filter.
- **Important symbols/config:** `ELEMENT_COUNT`, `SIGELEM_SIZE`, `COARSE_SIZE`; enums `lookup_mode`/`formats`; linked-list structs `FineSignature`, `CoarseSignature`, `MatchingInfo`; per-stream state in `StreamContext`; filter-level options/state in `SignatureContext`.
- **Dependencies/integration:** Includes `avfilter.h` and libavutil helpers; static `ElemCat`/`Block` geometry tables (`elem_a*`, `elem_d*`) define spatial regions used by signature computation in companion `.c` files.
- **Risks/study notes:** Large hardcoded block tables are correctness-critical and hard to audit; comments/field naming around `w/h` appear swapped (`w /* height */`, `h /* width */`), worth verifying usage sites.

### `sources/multimedia/ffmpeg/libavfilter/signature_lookup.c`
- **Purpose:** Implements multi-stage signature matching (coarse Jaccard prefilter -> fine L1/Hough parameter estimation -> sequence evaluation).
- **Important symbols/config:** `HOUGH_MAX_OFFSET`, `MAX_FRAMERATE`; LUT builder `fill_l1distlut`; distance funcs `intersection_word`, `union_word`, `get_l1dist`; candidate pipeline `find_next_coarsecandidate`, `get_matching_parameters`, `evaluate_parameters`, `lookup_signatures`.
- **Dependencies/integration:** Consumes `SignatureContext` thresholds (`thworddist`, `thcomposdist`, `thl1`, `thdi`, `thit`) and linked signature lists from `signature.h`; uses `av_malloc`, `av_popcount`, `av_log`.
- **Risks/study notes:** O(n^4)-like nested loops in Hough stage can be expensive; threshold tuning strongly affects false positives/negatives; careful with boundary logic in frame iteration and offset/rate quantization.

### `sources/multimedia/ffmpeg/libavfilter/silenceremove_template.c`
- **Purpose:** Precision-generic template (`DEPTH` 32/64) implementing silence detection/removal primitives for `silenceremove`.
- **Important symbols/config:** Macro specialization (`fn(...)`, `SAMPLE_FORMAT`); detectors `compute_avg/median/peak/ptp/rms/dev`; queue/window helpers `queue_sample`, `flush`; main state machines `filter_start` and `filter_stop`.
- **Dependencies/integration:** Works on `SilenceRemoveContext` (from owning filter source); uses per-channel caches/front-back deques and thresholds/modes (`T_ANY`, detection mode enums).
- **Risks/study notes:** Macro-heavy code is hard to debug; deque-based `PEAKS` logic is subtle; off-by-one/window-size behavior and circular-buffer index handling are key review points.

### `sources/multimedia/ffmpeg/libavfilter/split.c`
- **Purpose:** Implements `split`/`asplit`: clone one input stream to N outputs.
- **Important symbols/config:** `SplitContext.nb_outputs`; dynamic output pad creation in `split_init`; pull-based forwarding in `activate`; option `"outputs"` default 2.
- **Dependencies/integration:** Uses lavfi scheduler primitives (`ff_inlink_consume_frame`, status forwarding macros/functions); clones frames with `av_frame_clone`.
- **Risks/study notes:** Memory pressure scales with output count due to cloning; behavior when some outputs already EOF is explicitly handled and important for graph termination.

### `sources/multimedia/ffmpeg/libavfilter/src_avsynctest.c`
- **Purpose:** Source filter `avsynctest` generating synchronized test audio beeps + video flashes/overlays for A/V sync validation.
- **Important symbols/config:** `AVSyncTestContext`; options for size/fps/samplerate/amplitude/period/delay/cycle/duration/colors; signal generators `sin32`, `audio_frame`, `video_frame`; dual outputs (`audio`, `video`).
- **Dependencies/integration:** Uses draw utils/font data for on-frame text/graphics; emits mono `S32` audio and negotiated video formats; runtime-changeable params flagged with `R`.
- **Risks/study notes:** Sync depends on precise pts math/rescaling; delay cycling logic and rounding around frame boundaries (`intpart`) are subtle and worth validating with extreme rates.

### `sources/multimedia/ffmpeg/libavfilter/src_movie.c`
- **Purpose:** Source filters `movie`/`amovie`: demux/decode external media into filtergraph outputs, with stream selection, seek, loop, discontinuity correction.
- **Important symbols/config:** `MovieContext`/`MovieStream`; options (`filename`, `streams`, `seek_point`, `loop`, `discontinuity`, `dec_threads`, `format_opts`); core flow `movie_common_init`, `decode_packet`, `activate`, `process_command`.
- **Dependencies/integration:** Heavy libavformat/libavcodec integration; dynamic output pads per selected stream; custom `get_buffer2` path to allocate output-compatible frames.
- **Risks/study notes:** Multi-stream loop unsupported by design; timestamp discontinuity correction mutates `ts_offset`; seek/loop/eof edge cases and stream-spec parsing ambiguity are major behavior hotspots.

### `sources/multimedia/ffmpeg/libavfilter/ssim.h`
- **Purpose:** DSP interface for SSIM computations.
- **Important symbols/config:** `SSIMDSPContext` callbacks `ssim_4x4_line`, `ssim_end_line`; arch init hook `ff_ssim_init_x86`.
- **Dependencies/integration:** Used by SSIM filter implementation to swap scalar/SIMD backends.
- **Risks/study notes:** ABI of function pointers must stay stable; width/stride assumptions in DSP backends should match caller alignment guarantees.

### `sources/multimedia/ffmpeg/libavfilter/stack_internal.c`
- **Purpose:** Shared stack-layout core for hstack/vstack/xstack (including HW-aware variants via macros).
- **Important symbols/config:** `init_framesync`, `config_comm_output`, `stack_init/uninit/activate`; layout parsing for custom `layout`, grid handling, tile sizing, `shortest`; filter-definition macros.
- **Dependencies/integration:** Relies on `StackBaseContext` and framesync; sets output dimensions/timebase/frame-rate behavior.
- **Risks/study notes:** Layout string parser is error-prone and order-dependent; mixed input framerates degrade to VFR; region sizing uses rescale and can cause rounding artifacts.

### `sources/multimedia/ffmpeg/libavfilter/stack_internal.h`
- **Purpose:** Shared declarations/types for stack internals (guarded by `#ifdef HWContext`).
- **Important symbols/config:** mode enum (`STACK_H/V/X`), `StackItemRegion`, `StackBaseContext` (options + `FFFrameSync` + fill color/state), internal function prototypes.
- **Dependencies/integration:** Intended for inclusion by backend-specific stack implementations that define `HWContext`.
- **Risks/study notes:** Conditional compilation means include-order/define mistakes can silently hide declarations.

### `sources/multimedia/ffmpeg/libavfilter/stereo3d.h`
- **Purpose:** DSP interface for stereo3d anaglyph conversion.
- **Important symbols/config:** `Stereo3DDSPContext.anaglyph(...)` callback and `ff_stereo3d_init_x86`.
- **Dependencies/integration:** Called by stereo3d filter to process RGB planes with channel matrices.
- **Risks/study notes:** Matrix interpretation and stride correctness are critical; SIMD and C paths must match numerically.

### `sources/multimedia/ffmpeg/libavfilter/textutils.c`
- **Purpose:** Generic text/template expansion and formatting utilities used by text-capable filters.
- **Important symbols/config:** `%{func:args}` parser (`ff_expand_text*`), time/pts formatters (`ff_print_pts`, `ff_print_time`), expression evaluators (`ff_print_eval_expr`, formatted variant), `ff_load_textfile`.
- **Dependencies/integration:** Built on `AVBPrint`, `av_expr_parse_and_eval`, `av_parse_time`, file/time utilities.
- **Risks/study notes:** Robust error handling for malformed templates is central; `%N` fractional-time parsing is custom and easy to regress; float->int conversion checks depend on fenv availability.

### `sources/multimedia/ffmpeg/libavfilter/textutils.h`
- **Purpose:** Public/internal header for text utility API and text-expansion function contracts.
- **Important symbols/config:** `FFExpandTextFunction`, `FFExpandTextContext`, prototypes for expansion/time/expr/file helpers, newline helper `ff_is_newline`.
- **Dependencies/integration:** Shared by filters that implement dynamic text templates (drawtext-like workflows).
- **Risks/study notes:** Header guard comment typo (`TEXTUTILS__H`) is cosmetic; keep function argument contracts synchronized with implementation.

### `sources/multimedia/ffmpeg/libavfilter/threshold.h`
- **Purpose:** Context/API definition for threshold filter internals.
- **Important symbols/config:** `ThresholdContext` with pixel-depth/plane geometry, function pointer `threshold(...)`, `frames[4]`, and `FFFrameSync fs`; x86 init `ff_threshold_init_x86`.
- **Dependencies/integration:** Multi-input threshold operations rely on framesync and per-plane function dispatch.
- **Risks/study notes:** Plane dimension bookkeeping (`width/height[4]`) must match subsampling; SIMD init must honor `bpc/depth`.

### `sources/multimedia/ffmpeg/libavfilter/tinterlace.h`
- **Purpose:** Types/flags for temporal interlace filter implementation.
- **Important symbols/config:** flags (`TINTERLACE_FLAG_*`), mode enums, `TInterlaceContext` (state frames, draw state, lowpass callback, CC FIFO), x86 init.
- **Dependencies/integration:** Used by tinterlace source for mode-dependent field weaving and optional lowpass.
- **Risks/study notes:** Interlace mode/time-base semantics are sensitive; black-line buffers and chroma subsampling (`vsub`) require careful plane handling.

### `sources/multimedia/ffmpeg/libavfilter/transform.c`
- **Purpose:** Generic affine transform helpers (pixel-plane level) for filters needing geometric warps.
- **Important symbols/config:** interpolation methods (`nearest`, `bilinear`, `biquadratic`), matrix builder `ff_get_matrix`, runner `ff_affine_transform` with fill modes.
- **Dependencies/integration:** Uses `transform.h` enums and libavutil helpers (`av_clipf`, `avpriv_mirror`).
- **Risks/study notes:** Bilinear/biquadratic are float-based and may differ from higher-quality resamplers; `FILL_ORIGINAL/CLAMP/MIRROR` edge behavior affects visual artifacts.

### `sources/multimedia/ffmpeg/libavfilter/transform.h`
- **Purpose:** API header for affine transform utility module.
- **Important symbols/config:** enums `InterpolateMethod`, `FillMethod`; defaults (`INTERPOLATE_DEFAULT`, `FILL_DEFAULT`); prototypes for matrix generation and transform.
- **Dependencies/integration:** Shared by filter implementations calling reusable transform logic.
- **Risks/study notes:** Doc matrix example/comments should be cross-checked with implementation sign conventions before reuse.

### `sources/multimedia/ffmpeg/libavfilter/transpose.h`
- **Purpose:** Shared transpose direction/passthrough enums and DSP vtable.
- **Important symbols/config:** `TransposeDir` (including half-turn/hflip/vflip), `PassthroughType`, `TransVtable` (`transpose_8x8`, `transpose_block`), x86 init.
- **Dependencies/integration:** Used by transpose-like filters for architecture-specific block transposition kernels.
- **Risks/study notes:** Direction enum extensions imply callers must handle more than classic 90° rotations.

### `sources/multimedia/ffmpeg/libavfilter/trim.c`
- **Purpose:** Implements `trim` (video) and `atrim` (audio) to pass one continuous segment and drop rest.
- **Important symbols/config:** `TrimContext` with start/end by time/pts/frame/sample and duration; per-media filter funcs `trim_filter_frame` / `atrim_filter_frame`; `activate` with status forwarding.
- **Dependencies/integration:** Uses link timebase/sample-rate rescaling; for audio performs sample slicing + new buffer allocation when start offset cuts frame.
- **Risks/study notes:** Interactions among `start_*`, `end_*`, and `duration` are nuanced; PTS-missing audio path uses synthetic `next_pts`, which can drift if upstream timestamps are irregular.

### `sources/multimedia/ffmpeg/libavfilter/v360.h`
- **Purpose:** Core context/enums/function-pointer interfaces for 360° projection conversion filter.
- **Important symbols/config:** projection/stereo/interp/rotation enums; `V360Context` with projection params, FOVs, flip/transpose, remap buffers (`SliceXYRemap`), transform and remap callbacks; init hooks `ff_v360_init*`.
- **Dependencies/integration:** Backend implementations fill function pointers and per-plane remap tables; used in threaded remap execution.
- **Risks/study notes:** Very state-dense structure; ordering/consistency of face order/rotation arrays and plane geometry is a major correctness risk.

### `sources/multimedia/ffmpeg/libavfilter/vaapi_vpp.c`
- **Purpose:** Shared VAAPI VPP pipeline framework for hardware video-processing filters.
- **Important symbols/config:** format negotiation (`AV_PIX_FMT_VAAPI`), pipeline lifecycle (`ff_vaapi_vpp_config_input/output`, `pipeline_uninit`), parameter setup/render (`ff_vaapi_vpp_init_params`, `ff_vaapi_vpp_render_*`), color-property mapping helpers.
- **Dependencies/integration:** Ties lavfi to libva (`vaCreateConfig/Context/Buffer`, `vaBegin/Render/EndPicture`) and hwframe contexts; called by VAAPI-based filter implementations via callbacks.
- **Risks/study notes:** Driver/version quirks (`VA_CHECK_VERSION`, quirk flags) materially affect behavior; color standard/range/chroma mapping is complex and easy to mismatch with metadata.

### `sources/multimedia/ffmpeg/libavfilter/vaapi_vpp.h`
- **Purpose:** Header for VAAPI VPP shared context and API.
- **Important symbols/config:** `VAAPIVPPContext` (device refs, VA IDs, in/out frame contexts, filter buffers, passthrough, callbacks), helper `ff_vaapi_vpp_get_surface_id`, API declarations.
- **Dependencies/integration:** Consumed by VAAPI filters for common setup and rendering.
- **Risks/study notes:** Lifetime rules around `valid_ids`, `pipeline_uninit`, and buffer refs are critical to avoid VA resource leaks.

### `sources/multimedia/ffmpeg/libavfilter/vaf_spectrumsynth.c`
- **Purpose:** `spectrumsynth` filter converting magnitude+phase spectrum video streams into audio via inverse FFT synthesis.
- **Important symbols/config:** `SpectrumSynthContext`; options for sample rate/channels/scale/slide/window/overlap/orientation; FFT setup (`av_tx_init`), read-bin paths (`read8/16_fft_bin`), synthesis (`synth_window`, overlap-add in `try_push_frame`), dual-input activation.
- **Dependencies/integration:** Inputs are video frames (magnitude/phase), output is planar float audio; uses window function LUT generator and AVTX backend.
- **Risks/study notes:** Sensitive to matching dimensions/timebase/framerate across two inputs; overlap/hop normalization factor influences amplitude correctness; memory cost scales with channels and window size.

### `sources/multimedia/ffmpeg/libavfilter/version.c`
- **Purpose:** Exposes libavfilter runtime version/config/license strings.
- **Important symbols/config:** `av_filter_ffversion`, `avfilter_version`, `avfilter_configuration`, `avfilter_license`; compile-time `static_assert` on micro version.
- **Dependencies/integration:** Uses build macros (`FFMPEG_VERSION`, `FFMPEG_CONFIGURATION`, `FFMPEG_LICENSE`).
- **Risks/study notes:** Simple, low risk; ensure macros stay coherent across build system.

### `sources/multimedia/ffmpeg/libavfilter/version.h`
- **Purpose:** Defines libavfilter version/build/ident macros.
- **Important symbols/config:** major/minor/micro (`11.17.100` in this snapshot), `LIBAVFILTER_VERSION_INT`, `LIBAVFILTER_IDENT`.
- **Dependencies/integration:** Includes `version_major.h` + libavutil version macros.
- **Risks/study notes:** Version macro updates must stay synchronized with ABI/API changes.

### `sources/multimedia/ffmpeg/libavfilter/version_major.h`
- **Purpose:** Separates major version and deprecation gates.
- **Important symbols/config:** `LIBAVFILTER_VERSION_MAJOR 11`; `FF_API_*` compatibility toggles keyed on `< 12`.
- **Dependencies/integration:** Included by `version.h` and used for conditional API exposure.
- **Risks/study notes:** Deprecation macros drive transition windows; bumping major requires auditing all `FF_API_*` uses.

### `sources/multimedia/ffmpeg/libavfilter/vf_addroi.c`
- **Purpose:** `addroi` metadata filter adding (or replacing) ROI side data on video frames.
- **Important symbols/config:** expression-driven region params `x/y/w/h` (parsed with `av_expr` using `iw/ih` vars), `qoffset`, `clear`; frame logic in `addroi_filter_frame`.
- **Dependencies/integration:** Uses `AV_FRAME_DATA_REGIONS_OF_INTEREST` side data and `AVRegionOfInterest` packing.
- **Risks/study notes:** Expression evaluation happens at config time (static for stream), not per-frame dynamic vars; ROI merging copies existing entries and rewrites side data buffer, so allocation failures drop frame.

### `sources/multimedia/ffmpeg/libavfilter/vf_alphamerge.c`
- **Purpose:** `alphamerge` filter copies grayscale luma from second input into first input’s alpha channel.
- **Important symbols/config:** `AlphaMergeContext` (`is_packed_rgb`, `rgba_map`, `FFFrameSync`); core merge in `do_alphamerge`; formats restricted to alpha-capable main + `GRAY8` alpha input.
- **Dependencies/integration:** Uses dual-input framesync, supports planar alpha planes and packed RGBA/BGRA/ARGB/ABGR paths.
- **Risks/study notes:** Input dimension mismatch is fatal; warning for MPEG-range alpha source indicates potential wrong alpha scaling; output forced to straight alpha mode.

