# Research: sources/multimedia/ffmpeg/libavfilter/vf_convolution_opencl.c

Source group: `group-023510-2b1bbc877348`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavfilter/vf_colormatrix.c`
- Purpose: Legacy-style YUV matrix conversion filter (`colormatrix`) for 8-bit YUV formats, converting among BT.709/FCC/BT.601/SMPTE240M/BT.2020.
- Important symbols/config: `ColorMatrixContext`, `yuv_coeff_luma`, `calc_coefficients()`, `process_slice_*()` per format, options `src`/`dst` with aliases (`bt470bg`, `smpte170m`, etc.).
- Dependencies: FFmpeg filter core (`avfilter.h`, `filters.h`, `video.h`), pixel descriptors (`pixdesc.h`), AVOptions.
- Integration role: Simple matrix-only color-space conversion in filter graphs; supports `YUV444P/YUV422P/YUV420P/UYVY422`; uses slice threading (`ff_filter_execute`).
- Risks/limitations: 8-bit only path; no transfer/primaries adaptation; assumes limited-range math constants; rejects identical src/dst; relies on frame `colorspace` metadata if `src` unspecified.
- Study notes: Good contrast with `vf_colorspace.c` (full pipeline). Here conversion is fixed-point and direct YUV-domain, optimized for compatibility and speed.

## `sources/multimedia/ffmpeg/libavfilter/vf_colorspace.c`
- Purpose: Full software colorspace conversion (`colorspace`) handling matrix, range, primaries, transfer characteristics, optional whitepoint adaptation and dithering.
- Important symbols/config: `ColorSpaceContext`; enums `Colorspace`, `DitherMode`, `WhitepointAdaptation`, `ClipGamutMode`; `create_filtergraph()` builds conversion coefficients/LUTs; options `all/space/range/primaries/trc/format/fast/dither/wpadapt/clipgamut` and input overrides (`iall`, `ispace`, etc.).
- Dependencies: `libavutil/csp.h` and `colorspace.h` math helpers, `colorspacedsp.h` SIMD/DSP kernels, filter format negotiation APIs.
- Integration role: Main CPU reference filter for standards-compliant conversion across 8/10/12-bit planar YUV formats; negotiates output metadata and format constraints.
- Risks/limitations: Rejects odd frame sizes; limited supported subsampling/depth combinations; LUT and scratch allocation overhead; warnings/default assumptions when input range is unspecified.
- Study notes: Core pipeline is `yuv->rgb` (integer) -> optional linearization/primaries transform -> delinearization -> `rgb->yuv`; has fast-path `yuv2yuv` when transforms collapse.

## `sources/multimedia/ffmpeg/libavfilter/vf_colorspace_cuda.c`
- Purpose: CUDA-accelerated `colorspace_cuda` focused on color range conversion (mpeg↔jpeg style) on GPU frames.
- Important symbols/config: `CUDAColorspaceContext`, `cudacolorspace_load_functions()`, `conv_cuda_convert()`, kernels selected by `range` option and `cu_convert[]`.
- Dependencies: CUDA hwcontext internals, FFmpeg CUDA loader helper (`cuda/load_helper.h`), PTX blob symbols from companion `.cu`.
- Integration role: Hardware-frame-aware filter (`AV_PIX_FMT_CUDA` only), operating on NV12/YUV420P/YUV444P CUDA surfaces.
- Risks/limitations: Narrow scope versus CPU `colorspace` (no primaries/TRC/matrix conversion); limited pixel formats and range modes; per-plane loop has copy path inside plane iteration.
- Study notes: This file is orchestration/interop code; actual pixel math is in `vf_colorspace_cuda.cu`.

## `sources/multimedia/ffmpeg/libavfilter/vf_colorspace_cuda.cu`
- Purpose: CUDA kernel implementation for 8-bit range remapping kernels `to_jpeg_cuda` and `to_mpeg_cuda`.
- Important symbols/config: device min/max arrays (`mpeg_*`, `jpeg_*`), `clamp()`, fixed-point-ish arithmetic and small dithering offset (`+64` before shift).
- Dependencies: Built as PTX and loaded by `vf_colorspace_cuda.c`.
- Integration role: Per-plane kernel execution for luma/chroma conversion with `comp_id` selecting coefficients/ranges.
- Risks/limitations: 8-bit assumptions hardcoded; formulas and clamps are range-only, not full colorspace conversion; no explicit bounds checks in kernel code.
- Study notes: Arithmetic constants encode conversion scaling; useful to verify output equivalence against CPU range transforms.

## `sources/multimedia/ffmpeg/libavfilter/vf_colortemperature.c`
- Purpose: RGB-domain color temperature adjustment (`colortemperature`) with mix and optional lightness preservation.
- Important symbols/config: `kelvin2rgb()`, macro `PROCESS()`, per-depth slicers (`temperature_slice8/16/32`, packed-planar variants), runtime options `temperature`, `mix`, `pl`.
- Dependencies: pixel format descriptors, RGBA mapping helper (`ff_fill_rgba_map`), slice threading.
- Integration role: In-place writable RGB/GBR filter for many integer/float RGB formats.
- Risks/limitations: Operates channel-wise using heuristic Kelvin approximation; can clip heavily at extremes; no YUV support; macro-heavy implementation may be harder to maintain.
- Study notes: `mix` blends original with tinted result, then `preserve` blends back toward luminance-preserved variant.

## `sources/multimedia/ffmpeg/libavfilter/vf_convolution.c`
- Purpose: Generic spatial convolution plus edge detectors (`convolution`, `prewitt`, `roberts`, `sobel`, `kirsch`, `scharr`) on software frames.
- Important symbols/config: `ConvolutionContext` usage via `convolution.h`; per-plane matrix options (`0m..3m`, `rdiv`, `bias`, `mode`); `param_init()` selects setup/filter function pointers and optimized identities.
- Dependencies: FFmpeg pixel utilities, optional x86 asm init (`ff_convolution_init_x86`), sobel helper (`ff_sobel_init`) when enabled.
- Integration role: CPU multi-format image processing primitive with slice threading and runtime reconfiguration (`process_command`).
- Risks/limitations: Matrix parsing is permissive but size-limited (odd, up to 49); boundary handling via mirrored sampling; large kernels can be expensive; behavior differs by mode (`square/row/column`).
- Study notes: Clear design pattern: parse once into function pointers, then hot path in `filter_slice()`.

## `sources/multimedia/ffmpeg/libavfilter/vf_convolution_opencl.c`
- Purpose: OpenCL variants of convolution/sobel/prewitt/roberts operating on `AV_PIX_FMT_OPENCL` frames.
- Important symbols/config: `ConvolutionOpenCLContext`, lazy `convolution_opencl_init()`, kernel selection by filter name, matrix parsing/upload (`convolution_opencl_make_filter_params`), per-plane kernel enqueue.
- Dependencies: FFmpeg OpenCL framework (`opencl.h`, `opencl_source.h`), `ff_source_convolution_cl` program source, OpenCL runtime.
- Integration role: Hardware-device filter path with GPU execution and copy-through for unselected planes in edge-detector modes.
- Risks/limitations: OpenCL-only format; runtime kernel/buffer creation failures are common failure modes; matrix parsing uses space delimiter only; range normalization assumptions (`bias/255`, `delta/255`).
- Study notes: Mirrors CPU filter family naming and options, easing graph portability between CPU and OpenCL.

## `sources/multimedia/ffmpeg/libavfilter/vf_convolve.c`
- Purpose: Frequency-domain dual-input filters: `convolve`, `deconvolve`, `xcorrelate`.
- Important symbols/config: `ConvolveContext` with per-plane FFT buffers and per-thread AVTX plans; framesync dual-input flow; selectable complex op (`complex_multiply`, `complex_divide`, `complex_xcorrelate`).
- Dependencies: `libavutil/tx.h` AVTX FFT API, `framesync.h`, many large temporary allocations.
- Integration role: High-cost analytical/advanced filtering where kernel/secondary stream is provided as another video input.
- Risks/limitations: Very high memory footprint (`fft_len^2` complex buffers per plane); fixed `MAX_THREADS` contexts; input size constraints differ for xcorrelate; numerical stability controlled by `noise`.
- Study notes: Pipeline is 2D FFT via horizontal+vertical passes, frequency-domain op, inverse FFT, then spatial remap/output extraction.

## `sources/multimedia/ffmpeg/libavfilter/vf_copy.c`
- Purpose: Trivial software video copy filter (`copy`) producing identical frame data/properties.
- Important symbols/config: `filter_frame()` allocates output, `av_frame_copy_props`, `av_frame_copy`; query rejects HW accel pixel formats.
- Dependencies: basic avfilter/video/frame copy utilities.
- Integration role: Metadata-only semantic filter useful for graph structure/testing; explicit copy rather than pass-through.
- Risks/limitations: Extra memory bandwidth/alloc per frame; not suitable for HW frames.
- Study notes: Minimal reference for simple single-input/single-output filter implementation.

## `sources/multimedia/ffmpeg/libavfilter/vf_coreimage.m`
- Purpose: macOS CoreImage integration: `coreimage` filter and `coreimagesrc` generator source.
- Important symbols/config: `CoreImageContext`; parsing `filter_string` into CIFilter chain; `list_filters`/`list_generators`; output drawing via CIContext -> CGImage -> CGBitmapContext into ARGB frame.
- Dependencies: Objective-C frameworks (`CoreImage`, `AppKit`, OpenGL context objects), FFmpeg option/dict infrastructure.
- Integration role: Bridge FFmpeg frames to Apple CIFilter ecosystem; also source mode for generator filters.
- Risks/limitations: Platform-specific (Apple only), single pixfmt `ARGB`; many runtime failure points in Objective-C key/value operations; manual CF ownership and context recreation per frame.
- Study notes: Useful example of foreign framework embedding and user-defined filter pipeline parsing.

## `sources/multimedia/ffmpeg/libavfilter/vf_corr.c`
- Purpose: Computes per-frame Pearson correlation between two synchronized video streams and writes results to frame metadata.
- Important symbols/config: `CorrContext`, two-pass threaded stats (`sum_slice*` then `corr_slice*`), framesync callback `do_corr()`, metadata keys `lavfi.corr.*`.
- Dependencies: framesync, pixel format descriptors, drawutils RGBA mapping helper.
- Integration role: Analysis/QA filter (`AVFILTER_FLAG_METADATA_ONLY`) that forwards main video while annotating scores.
- Risks/limitations: Requires equal dimensions; timebase mismatch warning indicates possible inaccurate pairing; no user options to alter metric behavior.
- Study notes: Accumulates min/max/average and component averages, logs summary at uninit.

## `sources/multimedia/ffmpeg/libavfilter/vf_cover_rect.c`
- Purpose: Covers or blurs a rectangle specified by frame metadata (`lavfi.rect.{x,y,w,h}`), typically downstream of detection filters.
- Important symbols/config: options `mode` (`cover`/`blur`) and `cover` image filename; `cover_rect()` copies YUV420 overlay; `blur()` synthesizes fill from border samples.
- Dependencies: `ff_load_image()` helper (`lavfutils.h`), YUV420-only pixel formats.
- Integration role: Post-detection redaction utility in software YUV420 pipelines.
- Risks/limitations: Not dual-input (TODO noted); strict YUV420 cover image requirement; invalid metadata parsing silently bypasses processing; blur heuristic is simple and may artifact.
- Study notes: Metadata-driven region operation pattern is reusable for other localized filters.

## `sources/multimedia/ffmpeg/libavfilter/vf_crop.c`
- Purpose: Expression-driven crop filter with optional aspect preservation and runtime command updates.
- Important symbols/config: `CropContext`, expressions `w/h/x/y` parsed via `av_expr`; vars include frame index/time (`n`,`t`); options `keep_aspect`, `exact`; `process_command()` supports live reconfiguration.
- Dependencies: eval API, pixdesc/imgutils, format negotiation; handles HW and SW frames differently.
- Integration role: Core geometric transform primitive; updates pointers for SW frames and crop metadata fields for HW-accelerated frames.
- Risks/limitations: Expression errors/self-reference can break config; subsampled formats round unless `exact=1`; cropping constrained to input bounds each frame.
- Study notes: Good example of per-frame dynamic geometry evaluation and commandable filter behavior.

