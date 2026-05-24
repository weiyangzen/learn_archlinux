# Research: sources/multimedia/ffmpeg/libavfilter/vf_extractplanes.c

Source group: `group-023514-5d50aafcd435`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavfilter/vf_estdif.c`
- **Purpose:** Edge Slope Tracing Deinterlace filter (`estdif`) that reconstructs missing field lines and can output per-frame or per-field.
- **Important symbols/config:** `ESTDIFContext`; options `mode`, `parity`, `deint`, `rslope`, `redge`, `ecost/mcost/dcost`, `interp` (`2p/4p/6p`); core path `interpolate_*` + `deinterlace_slice`.
- **Dependencies:** `libavutil` image/pixdesc helpers, FFmpeg filter threading (`ff_filter_execute`), frame flags (`AV_FRAME_FLAG_INTERLACED`, `TOP_FIELD_FIRST`).
- **Integration role:** Sits in video pipelines that need deinterlacing; adjusts `time_base`/`frame_rate`; manages 1-frame history (`s->prev`) and EOF flush logic in `request_frame`.
- **Risks:** Quality is sensitive to parity and cost/radius tuning; computationally heavy per-pixel search; very short frames (`h < 3`) are rejected.
- **Study notes:** Good reference for temporal+spatial reconstruction and EOF handling in stateful video filters.

## `sources/multimedia/ffmpeg/libavfilter/vf_exposure.c`
- **Purpose:** Linear exposure adjustment for float RGB planar input.
- **Important symbols/config:** `ExposureContext` options `exposure`, `black`; per-frame `scale = 1 / max(|2^-exposure - black|, 1/1024)`.
- **Dependencies:** Slice threading (`ff_filter_execute`), float planar formats only (`GBRPF32`, `GBRAPF32`).
- **Integration role:** Color correction stage for linear float pipelines; preserves alpha by copy.
- **Risks:** No explicit clamp; output can exceed nominal ranges by design; only float GBR formats supported.
- **Study notes:** Minimal, clean example of writable-inplace vs allocate-copy behavior.

## `sources/multimedia/ffmpeg/libavfilter/vf_extractplanes.c`
- **Purpose:** Splits selected planes into separate grayscale outputs (dynamic number of outputs).
- **Important symbols/config:** `requested_planes` bitmask (`y/u/v/r/g/b/a`), dynamic `init()` output pad creation, `extract_from_packed()` vs planar copy.
- **Dependencies:** Pixel format negotiation logic in `query_formats`; alpha-mode constrained to straight alpha.
- **Integration role:** Utility filter for analysis/compositing; `alphaextract` variant reuses same core.
- **Risks:** Input format negotiation is strict on depth/endianness consistency; invalid plane requests fail at config.
- **Study notes:** Strong example of dynamic outputs and packed-vs-planar extraction.

## `sources/multimedia/ffmpeg/libavfilter/vf_fade.c`
- **Purpose:** Fade in/out video by frames or timestamps, for luma/chroma/RGB/alpha paths.
- **Important symbols/config:** `FadeContext` options `type`, `start_frame`, `nb_frames`, `start_time`, `duration`, `alpha`, `color`; state machine `WAITING/FADING/DONE`.
- **Dependencies:** Pixel-format gating via `query_formats`; per-slice workers for RGB/luma/chroma/alpha at 8/16-bit.
- **Integration role:** Common transition filter; handles both timing and frame-count based fades.
- **Risks:** Behavior depends on `pts` and frame counter consistency; wrong assumptions in VFR pipelines can shift fade timing.
- **Study notes:** Good pattern for dual frame/time parameterization with internal state transitions.

## `sources/multimedia/ffmpeg/libavfilter/vf_feedback.c`
- **Purpose:** Two-input/two-output feedback loop helper: crops region (`feedout`), accepts processed region (`feedin`), composites back onto stored base frame.
- **Important symbols/config:** ROI params `x/y/w/h`; `AVFifo` frame queue; `activate()` orchestrates cross-stream pairing.
- **Dependencies:** `libavutil/fifo`, pixel-step helpers, generic non-hw formats.
- **Integration role:** Enables iterative/feedback effects by wiring `feedout -> processing chain -> feedin`.
- **Risks:** Pipeline synchronization complexity; mismatched feed cadence can stall/lag.
- **Study notes:** Useful advanced `activate()` scheduling example with dual input/output coordination.

## `sources/multimedia/ffmpeg/libavfilter/vf_fftdnoiz.c`
- **Purpose:** Block-based 2D/3D FFT denoiser with optional temporal neighbors.
- **Important symbols/config:** Options `sigma`, `amount`, `block`, `overlap`, `method` (`wiener/hard`), `prev/next`, `planes`, `window`; core `import_block/filter_block*/export_block`.
- **Dependencies:** `libavutil/tx` FFT API, `window_func.h`, slice threading, per-thread transform contexts.
- **Integration role:** Denoising stage for planar YUV/GBR/gray formats up to 16-bit.
- **Risks:** High memory/CPU cost (block buffers × threads × planes); temporal mode adds latency/state complexity.
- **Study notes:** Rich reference for overlap-add FFT filtering and per-thread transform resource management.

## `sources/multimedia/ffmpeg/libavfilter/vf_fftfilt.c`
- **Purpose:** Arbitrary frequency-domain filtering via expressions over spectral coordinates.
- **Important symbols/config:** `weight_Y/U/V` expressions, `dc_Y/U/V`, `eval=init|frame`; two-pass RDFT (horizontal + vertical), multiply spectrum, inverse.
- **Dependencies:** `libavutil/tx` RDFT, `av_expr` evaluator, aligned large float buffers.
- **Integration role:** Flexible frequency shaping filter (sharpen/blur/custom masks) in YUV/gray domains.
- **Risks:** Per-frame expression eval can be expensive; memory footprint scales with padded transform sizes and threads.
- **Study notes:** Good example of expression-driven DSP integrated into FFmpeg’s frame pipeline.

## `sources/multimedia/ffmpeg/libavfilter/vf_field.c`
- **Purpose:** Extracts either top or bottom field from interlaced frames.
- **Important symbols/config:** Option `type=top|bottom`; output height halved; adjusts data pointers/linesizes instead of copying.
- **Dependencies:** Pixel plane counting via pixdesc.
- **Integration role:** Simple field extraction primitive for interlace workflows.
- **Risks:** In-place pointer/stride reinterpretation may surprise downstream code expecting full-frame layout.
- **Study notes:** Compact example of zero-copy field selection.

## `sources/multimedia/ffmpeg/libavfilter/vf_fieldhint.c`
- **Purpose:** Field matching controlled by external hint file.
- **Important symbols/config:** Modes `absolute|relative|pattern`; parsed tuples `(tf,bf[,hint[,field]])`; 3-frame window `frame[3]`.
- **Dependencies:** UTF-8 file open (`avpriv_fopen_utf8`), frame weaving with `av_image_copy_plane`.
- **Integration role:** Deterministic/manual field assembly for difficult sources.
- **Risks:** Strict input-file validation; malformed/out-of-range hints hard-fail processing.
- **Study notes:** Demonstrates external control data driving frame synthesis.

## `sources/multimedia/ffmpeg/libavfilter/vf_fieldmatch.c`
- **Purpose:** Inverse-telecine field matcher (VFM-style), optionally with separate clean-source stream.
- **Important symbols/config:** Options for parity/matching strategy (`mode`), comb detection (`cthresh`, `blockx/y`, `combpel`), scene-change logic, `ppsrc`.
- **Dependencies:** Dynamic inputs, large temp maps/masks, custom comb scoring and field comparison heuristics.
- **Integration role:** Core IVTC stage before decimation/deinterlacing fallback.
- **Risks:** Parameter-sensitive; CPU-intensive; format constraints differ depending on `ppsrc`.
- **Study notes:** One of the most complex `activate()` + multi-frame-window filters in `libavfilter`.

## `sources/multimedia/ffmpeg/libavfilter/vf_fieldorder.c`
- **Purpose:** Converts field order (TFF/BFF) by shifting fields one line.
- **Important symbols/config:** Option `order=bff|tff`; if conversion needed, moves each field up/down and duplicates boundary line.
- **Dependencies:** Rejects hw/pal/bitstream and vertically subsampled chroma formats in `query_formats`.
- **Integration role:** Interlace metadata/pixel alignment correction stage.
- **Risks:** Inevitably discards one original line per field and synthesizes a replacement line.
- **Study notes:** Clear example of practical field-order correction tradeoff.

## `sources/multimedia/ffmpeg/libavfilter/vf_fillborders.c`
- **Purpose:** Fills frame borders using several strategies (`smear/mirror/fixed/reflect/wrap/fade/margins`).
- **Important symbols/config:** Border sizes `left/right/top/bottom`, `mode`, `color`; per-depth (`8/16`) implementations; runtime reconfig via `process_command`.
- **Dependencies:** Pixdesc + colorspace conversions (`RGB_TO_Y/U/V_CCIR`), writable frames.
- **Integration role:** Cleanup/stylization utility before scaling/encoding/compositing.
- **Risks:** Border constraints strict; mis-sized borders error out; mode-specific artifacts (e.g., repeated edges) can be visible.
- **Study notes:** Useful catalog of border synthesis techniques in one file.

## `sources/multimedia/ffmpeg/libavfilter/vf_find_rect.c`
- **Purpose:** Finds a grayscale template image inside each frame and emits location metadata.
- **Important symbols/config:** Options `object`, `threshold`, `mipmaps`, bounds `xmin/xmax/ymin/ymax`, `discard`; uses normalized correlation-like score (`compare`).
- **Dependencies:** Loads object with `ff_load_image`; uses pyramid downscaling for search acceleration.
- **Integration role:** Metadata-only detection stage (`lavfi.rect.{x,y,w,h,score}`) for downstream logic.
- **Risks:** Search can be expensive over large ROIs; threshold semantics are inverse (lower score is better).
- **Study notes:** Lightweight template-matching implementation with coarse-to-fine search.

## `sources/multimedia/ffmpeg/libavfilter/vf_flip_vulkan.c`
- **Purpose:** GPU Vulkan filters for horizontal, vertical, or both-axis flipping.
- **Important symbols/config:** `FlipVulkanContext`; compute shader setup (`ff_flip_comp_spv_data`), push-constant flip type enum, descriptor sets for storage images.
- **Dependencies:** `vulkan_filter.h` infrastructure, compute queue availability, Vulkan pixel format only.
- **Integration role:** HW-accelerated spatial transform in Vulkan pipelines.
- **Risks:** Fails on devices lacking suitable compute queues; no CPU fallback in this unit.
- **Study notes:** Good reference for minimal FFmpeg Vulkan compute filter wiring.

## `sources/multimedia/ffmpeg/libavfilter/vf_floodfill.c`
- **Purpose:** Flood-fills connected region from seed pixel, replacing exact-matching source color with destination color.
- **Important symbols/config:** Options `x/y`, source comps `s0..s3` (or autodetect when `-1`), destination `d0..d3`; per-format function pointers for 8/16-bit and 1/3/4 planes.
- **Dependencies:** Frame writability upgrade (`ff_inlink_make_frame_writable`), planar pixel access helpers.
- **Integration role:** Region-edit primitive for masks/graphics preprocessing.
- **Risks:** Exact-value match only (no tolerance); queue growth is data-dependent and memory-heavy on large regions.
- **Study notes:** Illustrates configurable per-pixel ops via runtime-selected function tables.

## `sources/multimedia/ffmpeg/libavfilter/vf_format.c`
- **Purpose:** Negotiation-only filters `format` / `noformat` to constrain or exclude pixel formats/colorspace/range/alpha-mode.
- **Important symbols/config:** String options `pix_fmts`, `color_spaces`, `color_ranges`, `alpha_modes`; `noformat` uses `invert_formats`.
- **Dependencies:** FFmpeg format negotiation APIs (`ff_set_common_*`, `ff_all_*`, parser helpers).
- **Integration role:** Graph-construction control point, not pixel processing (`AVFILTER_FLAG_METADATA_ONLY`).
- **Risks:** Misconfigured lists can overconstrain graph and cause negotiation failure; empty list means “no restriction”.
- **Study notes:** Canonical example of format negotiation filters and list inversion logic.

