# Research: sources/multimedia/ffmpeg/libavfilter/vf_photosensitivity.c

Source group: `group-023521-c5a2d444ef17`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavfilter/vf_overlay_vaapi.c`
- Purpose: VAAPI hardware overlay filter (`overlay_vaapi`) that composites a secondary VAAPI video over a main VAAPI video via VPP.
- Key symbols/config: `OverlayVAAPIContext`, expression vars (`main_w`, `overlay_iw`, `x/y/w/h`), `alpha`, framesync options (`eof_action`, `shortest`, `repeatlast`).
- Dependencies: VAAPI VPP helpers (`vaapi_vpp.h`), `FFFrameSync`, `av_expr_*`, VA blend caps (`vaQueryVideoProcPipelineCaps`).
- Integration role: Dual-input hardware-aware filter; evaluates geometry once at overlay input config; renders main+overlay surfaces in one VAAPI VPP call path.
- Risks/notes: Requires `VA_BLEND_GLOBAL_ALPHA` capability even when alpha is default; geometry expressions are re-evaluated multiple times for dependency ordering; out-of-bounds overlay only warns/crops by driver behavior.

## `sources/multimedia/ffmpeg/libavfilter/vf_overlay_vulkan.c`
- Purpose: Vulkan compute overlay filter (`overlay_vulkan`) for compositing two Vulkan frames.
- Key symbols/config: `OverlayVulkanContext`, push constants `opts.o_offset/o_size`, options `x/y`, lazy `initialized` path.
- Dependencies: FFmpeg Vulkan filter framework (`vulkan_filter.h`), framesync, embedded SPIR-V (`ff_overlay_comp_spv_*`).
- Integration role: Uses dual-input framesync; first frame pair initializes shader/exec pool and overlay dimensions; per-frame dispatch via `ff_vk_filter_process_Nin`.
- Risks/notes: Only exposes offsets, not explicit overlay size options; rejects mismatched `sw_format`; initialization deferred to first frame can delay failure detection.

## `sources/multimedia/ffmpeg/libavfilter/vf_owdenoise.c`
- Purpose: Wavelet-domain denoiser (`owdenoise`) for planar YUV/YUVA (8-16 bit).
- Key symbols/config: `depth`, `luma_strength`/`chroma_strength`, recursive `decompose2D2/compose2D2`, soft-thresholding in subbands.
- Dependencies: pixel format descriptors, aligned temp plane allocations (`plane[depth+1][4]`), mirror-edge helper `avpriv_mirror`.
- Integration role: Single-input CPU filter; processes luma/chroma planes separately; supports in-place when frame writable.
- Risks/notes: Compute-heavy and memory-heavy (`(depth+1)*4` float planes); depth is auto-reduced for small frames; check chroma copy paths carefully when strength is zero.

## `sources/multimedia/ffmpeg/libavfilter/vf_pad.c`
- Purpose: Software padding filter (`pad`) with expression-driven output size/offset/color.
- Key symbols/config: expressions `w/h/x/y`, `aspect`, `eval=init|frame`, draw context (`FFDrawContext`) and fill/copy helpers.
- Dependencies: expression evaluator, drawutils, pixel format subsampling alignment helpers.
- Integration role: Core CPU implementation; can avoid full copy by rebasing data pointers when buffer margins permit.
- Risks/notes: Per-frame `eval` can trigger dynamic reconfiguration; pointer-rebase path is efficient but correctness depends on careful bounds checks (`buffer_needs_copy`).

## `sources/multimedia/ffmpeg/libavfilter/vf_pad_cuda.c`
- Purpose: CUDA hardware padding filter (`pad_cuda`) with expression options similar to CPU `pad`.
- Key symbols/config: `CUDAPadContext`, PTX module loading, kernels `pad_uchar`/`pad_uchar2`, `eval=init|frame`, `aspect`.
- Dependencies: CUDA hwcontext, dynamic CUDA loader, FFmpeg hwframe context management.
- Integration role: Accepts `AV_PIX_FMT_CUDA` input, allocates CUDA output frame context, launches per-plane kernels on device stream.
- Risks/notes: Format support is explicitly limited; per-frame size changes recreate hwframes context; color conversion to YUV is fixed BT.709 mapping.

## `sources/multimedia/ffmpeg/libavfilter/vf_pad_cuda.cu`
- Purpose: CUDA kernel implementation for `pad_cuda`.
- Key symbols/config: templated `pad_impl<T>`, exported kernels `pad_uchar` and `pad_uchar2`.
- Dependencies: CUDA runtime/kernel ABI expected by `vf_pad_cuda.c`.
- Integration role: Copies source ROI into destination and fills borders with constant value in one pass.
- Risks/notes: Kernel is straightforward; correctness depends on host-side pitch/ROI calculations and component-step selection.

## `sources/multimedia/ffmpeg/libavfilter/vf_pad_opencl.c`
- Purpose: OpenCL hardware padding filter (`pad_opencl`) with expression sizing/positioning.
- Key symbols/config: `PadOpenCLContext`, `w/h/x/y/aspect`, pad color preprocessing (`pad_color_float`), OpenCL kernel `pad`.
- Dependencies: FFmpeg OpenCL filter framework, OpenCL source bundle (`ff_source_pad_cl`), colorspace conversions.
- Integration role: Computes pad geometry at config; lazy OpenCL init on first frame; dispatches per-plane kernels.
- Risks/notes: Uses explicit command queue and `clFinish`; planar/packed color handling and chroma coordinate shifts are key correctness points.

## `sources/multimedia/ffmpeg/libavfilter/vf_pad_vaapi.c`
- Purpose: VAAPI hardware padding filter (`pad_vaapi`) using VPP output region/background color.
- Key symbols/config: `PadVAAPIContext`, expression options (`w/h/x/y/aspect`), `pad_rgba`, `VARectangle rect`.
- Dependencies: VAAPI VPP helpers, expression evaluator, FFmpeg hw filter plumbing.
- Integration role: Configures output dimensions via VPP context; each frame renders input into output at `(x,y)` with background fill.
- Risks/notes: Relies on VAAPI VPP behavior for fill/render; expression logic mirrors CPU pad but with hardware constraints.

## `sources/multimedia/ffmpeg/libavfilter/vf_palettegen.c`
- Purpose: Palette extraction filter (`palettegen`) producing a 16x16 RGB32 palette frame.
- Key symbols/config: histogram hash (`HIST_SIZE`), `max_colors`, `reserve_transparent`, `stats_mode` (`full/diff/single`), median-cut boxes in OkLab.
- Dependencies: `palette.h` color conversions (`srgb <-> oklab`), dynamic arrays, frame request model.
- Integration role: Consumes RGB32 input frames, accumulates color stats, emits palette at EOF (or per-frame in `single` mode).
- Risks/notes: Memory grows with unique colors; `diff` mode depends on previous frame retention; warns about non-sRGB transfer characteristics.

## `sources/multimedia/ffmpeg/libavfilter/vf_paletteuse.c`
- Purpose: Palette application filter (`paletteuse`) converting RGB32 stream to PAL8 using supplied palette stream.
- Key symbols/config: framesync dual-input, dithering modes, KD-tree colormap (`map[256]`), lookup cache (`CACHE_SIZE`), transparency threshold.
- Dependencies: `palette.h` conversions, framesync, optional processing window optimization (`diff_mode=rectangle`).
- Integration role: Loads palette frame, builds nearest-color search structure, maps each pixel with optional dithering/error diffusion.
- Risks/notes: Error-diffusion modifies working source frame (requires writable path); cache can grow with color diversity; palette stream must be exactly 256 pixels.

## `sources/multimedia/ffmpeg/libavfilter/vf_perspective.c`
- Purpose: Perspective warp/correction filter (`perspective`) with linear or cubic resampling.
- Key symbols/config: corner expressions (`x0..y3`), `sense` (`source|destination`), `eval=init|frame`, precomputed coordinate LUT `pv`.
- Dependencies: expression evaluator, pixel-format subsampling metadata, threaded slice execution.
- Integration role: Computes homography-derived per-pixel source coords, then resamples each plane using selected interpolation.
- Risks/notes: Per-frame eval can be expensive (full LUT recompute); edge handling/clamping is manual and critical for artifact behavior.

## `sources/multimedia/ffmpeg/libavfilter/vf_phase.c`
- Purpose: Field phase-shift/interlace helper (`phase`) choosing/correcting top/bottom field alignment.
- Key symbols/config: `mode` enum (`p/t/b/T/B/u/U/a/A`), previous-frame buffer, per-depth analyzers from `phase_template.c`.
- Dependencies: depth-specialized template implementations (8/9/10/12/14/16), broad planar YUV/GBR format support.
- Integration role: Uses previous frame plus analysis mode to decide whether each output line comes from current or previous frame.
- Risks/notes: One-frame history dependency; behavior when dynamically enabling/disabling is intentionally stateful.

## `sources/multimedia/ffmpeg/libavfilter/vf_photosensitivity.c`
- Purpose: Flash mitigation filter (`photosensitivity`) that measures frame-to-frame “badness” and blends to reduce spikes.
- Key symbols/config: grid sampling (`8x8`), history window (`frames`), `threshold`, `skip`, `bypass`, metadata outputs (`lavfi.photosensitivity.*`).
- Dependencies: RGB24/BGR24 packed input assumption, multithreaded grid conversion and blending.
- Integration role: Tracks weighted temporal badness; if threshold exceeded, blends current with last accepted frame by computed factor.
- Risks/notes: Operates on coarse sampled averages, so sensitivity depends heavily on `skip/frames/threshold`; blending can introduce motion ghosting.

## `sources/multimedia/ffmpeg/libavfilter/vf_pixdesctest.c`
- Purpose: Diagnostic filter (`pixdesctest`) validating pixel format read/write helpers by roundtripping components.
- Key symbols/config: `pix_desc`, temporary `line` buffer, `av_read_image_line2`/`av_write_image_line2`.
- Dependencies: libavutil pixel descriptor APIs, palette copy logic for paletted formats.
- Integration role: Test utility in filter graph; outputs reconstructed frame from component reads/writes.
- Risks/notes: Primarily for validation/debug, not a production transform.

## `sources/multimedia/ffmpeg/libavfilter/vf_pixelize.c`
- Purpose: Pixelation effect filter (`pixelize`) using block aggregation (`avg|min|max`) per selected planes.
- Key symbols/config: `width/height`, `mode`, `planes` mask, depth-aware function pointers (`8/16-bit` paths).
- Dependencies: planar format metadata, slice threading, per-plane chroma block scaling.
- Integration role: For each block, computes aggregate value and fills block; supports runtime parameter updates.
- Risks/notes: Large block sizes can magnify chroma alignment effects; plane mask and subsampled geometry interactions are important.

## `sources/multimedia/ffmpeg/libavfilter/vf_pp7.c`
- Purpose: Postprocessing denoise/sharpen-like filter (`pp7`) based on 4x4 DCT thresholding and optional QP-guided strength.
- Key symbols/config: `qp`, threshold mode (`hard/soft/medium`), threshold table `thres2`, requantize function pointer.
- Dependencies: `vf_pp7dsp.h` (`dctB`), QP table extraction (`qp_table.h`), encoder params normalization.
- Integration role: Processes luma/chroma planes using local DCT-domain thresholding; can use frame QP map or forced constant QP.
- Risks/notes: Uses temporary padded buffers and edge mirroring; behavior depends strongly on QP availability/interpretation.

## `sources/multimedia/ffmpeg/libavfilter/vf_pp7dsp.h`
- Purpose: DSP abstraction/header for PP7 transform primitive.
- Key symbols/config: `PP7DSPContext` with `dctB` function pointer, default C impl `dctB_c`, optional x86 override init.
- Dependencies: architecture config (`ARCH_X86`, `HAVE_X86ASM`).
- Integration role: Allows `vf_pp7.c` to call optimized DCT routine per platform.
- Risks/notes: Small but performance-critical interface; correctness of optimized overrides must match `dctB_c`.

## `sources/multimedia/ffmpeg/libavfilter/vf_premultiply.c`
- Purpose: Alpha premultiplication/unpremultiplication filters (`premultiply`, `unpremultiply`, `premultiply_dynamic`), optionally in-place.
- Key symbols/config: `planes`, `inplace`, `inverse`, `dynamic`, per-format function-pointer tables for 8/16/f32 and YUV/RGB/gray variants.
- Dependencies: alpha-mode negotiation (`AVALPHA_MODE_*`), framesync for dual-input mode, slice threading.
- Integration role: Multiplies or divides color planes by alpha (from second input or in-place alpha plane), preserving metadata/timing.
- Risks/notes: Unpremultiply can amplify noise/banding where alpha is small; format/range-specific offset math is complex and needs careful validation across color ranges.

