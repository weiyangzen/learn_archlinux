# Research: sources/multimedia/ffmpeg/libavfilter/opencl/colorspace_common.cl

Source group: `group-023538-ede74a53589c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavfilter/opencl/.gitignore`
- **Purpose:** Ignores generated `*.c` files in this OpenCL kernel directory.
- **Important config:** Single pattern `*.c`.
- **Dependencies/Integration:** Supports FFmpeg build/tooling workflows that may auto-generate C wrappers or embedded kernel sources.
- **Risks:** Broad pattern may hide intentionally committed `.c` helpers if ever added here.
- **Study notes:** Check whether kernel-to-C generation exists in adjacent build scripts before changing ignore scope.

### `sources/multimedia/ffmpeg/libavfilter/opencl/avgblur.cl`
- **Purpose:** Separable average blur (horizontal + vertical passes).
- **Important symbols/config:** `avgblur_horiz`, `avgblur_vert`; radius args `rad`, `radv`; nearest sampling, non-normalized coords.
- **Dependencies:** OpenCL image2d API (`read_imagef`, `write_imagef`), two-pass scheduling by host code.
- **Integration role:** GPU implementation for FFmpeg avgblur-like filtering; likely invoked as pass-1/pass-2 chain.
- **Risks:** O(radius) per pixel cost; edge behavior uses truncated window and variable normalization (`count`) which changes blur near borders.
- **Study notes:** Confirm host sets global size exactly to image size; no explicit bounds guard.

### `sources/multimedia/ffmpeg/libavfilter/opencl/colorkey.cl`
- **Purpose:** Color keying with hard matte and blended matte variants.
- **Important symbols/config:** `colorkey_blend`, `colorkey`; params `colorkey_rgba`, `similarity`, optional `blend`; alpha written to `pixel.s3`.
- **Dependencies:** Uses Euclidean RGB distance (`distance(pixel.xyz, colorkey_rgba.xyz)`).
- **Integration role:** OpenCL backend for chroma-key style filtering in libavfilter.
- **Risks:** `blend` can cause divide-by-zero if set to 0 in `colorkey_blend`; assumes source colorspace is appropriate for RGB distance keying.
- **Study notes:** Verify host-side parameter validation for `blend > 0`.

### `sources/multimedia/ffmpeg/libavfilter/opencl/colorspace_common.cl`
- **Purpose:** Shared colorspace/transfer-function utilities used by multiple OpenCL filters (notably tonemap/colorspace transforms).
- **Important symbols/config:**  
  - HDR constants/functions: ST2084 (`eotf_st2084`), HLG (`oetf_hlg`, `inverse_oetf_hlg`, `ootf_hlg`, `inverse_ootf_hlg`), BT.709/BT.1886 helpers.  
  - Matrix conversions: `yuv2rgb`, `rgb2yuv`, `lrgb2yuv`, `yuv2lrgb`, `lrgb2lrgb`.  
  - Compile-time macros: `FULL_RANGE_IN/OUT`, `linearize`, `delinearize`, `RGB2RGB_PASSTHROUGH`, `ootf_impl`, `inverse_ootf_impl`, `chroma_loc`.
- **Dependencies:** Expects externally provided constants/macros (`luma_src`, `luma_dst`, `rgb_matrix`, `yuv_matrix`, `rgb2rgb`, function-like macros for transfer ops).
- **Integration role:** Reusable kernel-side math layer to avoid duplicating colorspace logic across filters.
- **Risks:** Heavy compile-time configurability means wrong macro/matrix binding can silently produce incorrect colorimetry.
- **Study notes:** Track where compile options inject `linearize/delinearize` and matrix constants in host C code.

### `sources/multimedia/ffmpeg/libavfilter/opencl/convolution.cl`
- **Purpose:** Generic convolution + fixed edge detectors (Sobel, Prewitt, Roberts).
- **Important symbols/config:** `convolution_global`, `sobel_global`, `prewitt_global`, `roberts_global`; params include `div`, `bias`, matrix pointer/dimension.
- **Dependencies:** Clamp-to-edge nearest sampler; per-pixel neighborhood reads.
- **Integration role:** Backend for convolution and edge detection filters in OpenCL path.
- **Risks:** Generic kernel does O(k²) reads per pixel; no explicit dst bounds guard (depends on exact NDRange sizing).
- **Study notes:** `div` acts as post-scale; verify host computes it safely for user-provided kernels.

### `sources/multimedia/ffmpeg/libavfilter/opencl/deshake.cl`
- **Purpose:** Full GPU feature-tracking pipeline for video stabilization/deshake.
- **Important symbols/config:**  
  - Constants: `HARRIS_THRESHOLD`, `HARRIS_RADIUS`, `DISTANCE_THRESHOLD`, refinement/nonmax window sizes.  
  - Data structs: `PointPair`, `SmoothedPointPair`, `MotionVector`.  
  - Pipeline kernels: `grayscale` → `harris_response` → `refine_features` (optional subpixel) → `brief_descriptors` → `match_descriptors` → `transform`/`crop_upscale`/`draw_debug_info`.  
  - Helpers include local-memory convolution, subpixel refinement (`corner_sub_pix`), affine point transform.
- **Dependencies:** OpenCL local/global memory, atomics/popcount-like bit ops, host-side orchestration across many buffers and passes.
- **Integration role:** Computational core for FFmpeg deshake OpenCL filter, with optional debug visualization.
- **Risks:**  
  - Complex assumptions on workgroup sizes/local array dimensions (e.g., hardcoded 14x14 tile in Harris stage).  
  - Descriptor indexing `brief_pattern[j * (i + 1)]` is nonstandard-looking; worth validating against expected BRIEF pattern layout.  
  - Multiple kernels assume compacted grid geometry (32x32 blocks).
- **Study notes:** Reconstruct host dispatch sizes and buffer layouts first; correctness depends heavily on launch configuration.

### `sources/multimedia/ffmpeg/libavfilter/opencl/neighbor.cl`
- **Purpose:** Morphological erosion/dilation with optional threshold clamp.
- **Important symbols/config:** `erosion_global`, `dilation_global`; 3x3 structuring element via `__constant int *coord`; `threshold` limits output drift.
- **Dependencies:** Clamp-to-edge nearest sampling.
- **Integration role:** OpenCL morphology primitives for neighbor-based filters.
- **Risks:** Operates effectively on `.x` channel for extrema decisions; behavior on multi-channel content depends on format conventions.
- **Study notes:** Confirm how `coord` is populated host-side for custom kernel shapes.

### `sources/multimedia/ffmpeg/libavfilter/opencl/nlmeans.cl`
- **Purpose:** Non-local means denoising implementation using integral images for patch-distance acceleration.
- **Important symbols/config:** Kernels `horiz_sum`, `vert_sum`, `weight_accum`, `average`; vectorized 4-offset processing via `int4 dx/dy`; overflow detection buffer.
- **Dependencies:** Multiple passes with shared global buffers (`integral_img`, `sum`, `weight`, `overflow`), atomic operations.
- **Integration role:** GPU NLM denoise path in libavfilter OpenCL.
- **Risks:**  
  - Integral accumulation can overflow (`overflow` counter tracks this).  
  - Memory bandwidth heavy due multi-pass full-frame scans.  
  - Border handling uses out-of-bounds shortcut (`oobb`) which changes weighting near edges.
- **Study notes:** Examine host fallback/response when `overflow` increments.

### `sources/multimedia/ffmpeg/libavfilter/opencl/overlay.cl`
- **Purpose:** Image overlay compositing variants: no alpha, embedded alpha, separate alpha plane.
- **Important symbols/config:** `overlay_no_alpha`, `overlay_internal_alpha`, `overlay_external_alpha`; position params and alpha scaling (`alpha_adj_x/y`).
- **Dependencies:** Requires main/overlay (and optional alpha) image planes aligned with host-provided coordinates.
- **Integration role:** OpenCL overlay filter backend.
- **Risks:** External alpha coordinate mapping (`loc.x * alpha_adj_x`, `loc.y * alpha_adj_y`) can misalign if scaling assumptions are wrong.
- **Study notes:** Validate alpha plane resolution conventions in host filter setup.

### `sources/multimedia/ffmpeg/libavfilter/opencl/pad.cl`
- **Purpose:** Pads input frame onto larger destination with solid color fill.
- **Important symbols/config:** Kernel `pad`; params `color`, offset `xy`; copies source where inside translated bounds.
- **Dependencies:** One-pass read/write image kernel.
- **Integration role:** OpenCL implementation of pad operation.
- **Risks:** None major; correctness depends on host ensuring destination dimensions match requested padded geometry.
- **Study notes:** Edge tests should include negative/large offsets if allowed by caller.

### `sources/multimedia/ffmpeg/libavfilter/opencl/remap.cl`
- **Purpose:** Geometric remap/warp with nearest or linear interpolation.
- **Important symbols/config:** `remap_near`, `remap_linear`; map inputs `xmapi`, `ymapi`; `fill_color` for invalid coords; map values scaled by `65535.f`.
- **Dependencies:** Requires precomputed map images with expected normalization/encoding.
- **Integration role:** OpenCL backend for remap filter modes.
- **Risks:** Boundary predicate includes `(p <= dimi)` check, which is unusual for destination bounds and may be redundant/fragile; map scaling convention must match producer exactly.
- **Study notes:** Verify map format from host side (why 16-bit-like scaling in float textures).

### `sources/multimedia/ffmpeg/libavfilter/opencl/tonemap.cl`
- **Purpose:** HDR-to-target tone mapping on YUV planes with adaptive scene peak/average detection.
- **Important symbols/config:**  
  - Tone operators: `direct`, `linear`, `gamma`, `clip`, `reinhard`, `hable`, `mobius` via `TONE_FUNC`.  
  - Adaptive stats: `detect_peak_avg` with rolling buffers in `util_buf` (`DETECTION_FRAMES`, scene change logic).  
  - Main kernel `tonemap` processes 2x2 luma block + shared chroma sample.
- **Dependencies:** Strongly tied to `colorspace_common.cl` externs (`yuv2lrgb`, `lrgb2yuv`, OOTF, luma funcs, chroma sampling), plus compile-time params (`tone_param`, `target_peak`, `sdr_avg`, `desat_param`, `scene_threshold`).
- **Integration role:** Core OpenCL tone-mapping path in FFmpeg for HDR workflows.
- **Risks:**  
  - Many compile-time/runtime knobs; misconfiguration can create severe color/brightness artifacts.  
  - Shared global `util_buf` updated with atomics; synchronization assumptions are delicate.
- **Study notes:** Document exact `util_buf` allocation/layout and reset lifecycle in host code before modifying.

### `sources/multimedia/ffmpeg/libavfilter/opencl/transpose.cl`
- **Purpose:** Transpose/rotate-like pixel remap controlled by direction bitmask.
- **Important symbols/config:** Kernel `transpose`; `dir` bits choose axis inversions (`dir & 1`, `dir & 2`).
- **Dependencies:** Clamp-to-edge nearest sampler.
- **Integration role:** OpenCL accelerate transpose/rotation transform in video filter graph.
- **Risks:** Interpretation of `dir` is compact but opaque; host and kernel must agree on bit semantics.
- **Study notes:** Cross-check `dir` mapping against user-facing filter modes.

### `sources/multimedia/ffmpeg/libavfilter/opencl/unsharp.cl`
- **Purpose:** Unsharp masking, with global convolution and optimized separable local-memory variant.
- **Important symbols/config:** `unsharp_global` (full 2D kernel), `unsharp_local` (separable `coef_x`/`coef_y`, 16x16 tile with 32x32 local cache), `amount`.
- **Dependencies:** Requires host to pick appropriate kernel path and coefficient buffers.
- **Integration role:** OpenCL sharpening backend with quality/perf tradeoff options.
- **Risks:** `unsharp_local` has strong assumptions about tile size and halo (`-8/+8` style offsets); mismatched launch sizes can break correctness/perf.
- **Study notes:** Confirm host enforces local size 16x16 when using local variant.

### `sources/multimedia/ffmpeg/libavfilter/opencl/xfade.cl`
- **Purpose:** Crossfade transition effects between two frames.
- **Important symbols/config:** Kernels `fade`, `wipeleft/right/up/down`, `slide*`; shared helper `slide`; progress parameter `[0,1]`.
- **Dependencies:** Same-dimension source images, nearest sampling.
- **Integration role:** OpenCL backend for xfade transition presets.
- **Risks:** Progress-to-pixel conversion uses integer truncation, so transitions may show step edges at low resolutions.
- **Study notes:** `slide` uses modular wrap for source fetch plus mask-based blend; validate behavior at boundaries and negative offsets.

