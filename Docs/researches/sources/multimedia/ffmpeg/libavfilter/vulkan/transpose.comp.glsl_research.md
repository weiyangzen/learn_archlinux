# Research: sources/multimedia/ffmpeg/libavfilter/vulkan/transpose.comp.glsl

Source group: `group-023541-8fe69e847e63`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavfilter/vulkan/.gitignore`
- **Purpose:** Ignores generated C sources in this Vulkan shader directory (`*.c`), likely produced by shader embedding/compile steps.
- **Important config:** Single pattern `*.c`.
- **Dependencies:** Build tooling that emits generated C wrappers from GLSL/SPIR-V.
- **Integration role:** Keeps generated artifacts out of VCS while allowing reproducible rebuilds.
- **Risks:** Broad pattern can hide hand-written `.c` files if one is accidentally added here.
- **Study notes:** Check upstream shader toolchain to confirm which generated extensions are expected (`.c`, `.spv`, `.o`).

## `sources/multimedia/ffmpeg/libavfilter/vulkan/Makefile`
- **Purpose:** Registers Vulkan shader SPIR-V object files for FFmpeg filter build.
- **Important symbols/config:** `OBJS-$(CONFIG_*_VULKAN_FILTER)` gates per-filter shader objects; `clean::` removes generated suffix targets under `libavfilter/vulkan/`.
- **Dependencies:** FFmpeg configure flags, shader compile pipeline producing `*.comp.spv.o`.
- **Integration role:** Build-system bridge between filter config options and shader binary linkage.
- **Risks:** Missing/mismatched `CONFIG_` entries silently omit shaders; multi-shader filters (e.g., `NLMEANS`) require all listed kernels.
- **Study notes:** Cross-check with `libavfilter` filter registration so every Vulkan filter has matching object entries.

## `sources/multimedia/ffmpeg/libavfilter/vulkan/avgblur.comp.glsl`
- **Purpose:** Box/average blur compute shader with per-plane enable mask.
- **Important symbols/config:** Push constants `filter_norm`, `filter_len`, `planes`; plane index via `gl_LocalInvocationID.z`.
- **Dependencies:** `GL_EXT_shader_image_load_formatted`, `GL_EXT_scalar_block_layout`, `GL_EXT_nonuniform_qualifier`.
- **Integration role:** Backend kernel for `avgblur` Vulkan filter path.
- **Risks:** No explicit edge clamping in looped neighbor loads; correctness depends on dispatch region/border handling outside shader.
- **Study notes:** Verify host-side `filter_norm` normalization and workgroup Z dimension mapping to plane count.

## `sources/multimedia/ffmpeg/libavfilter/vulkan/blend.comp.glsl`
- **Purpose:** Implements many blend modes between top/bottom images with per-plane opacity and mode selection.
- **Important symbols/config:** Specialization `planes`; push constants `opacity` and `blend_mode`; large `switch` mapping mode IDs 0–39.
- **Dependencies:** Same Vulkan image/scalar/nonuniform extensions; bitwise float ops for `and/or/xor`.
- **Integration role:** Core compute kernel for Vulkan `blend` filter.
- **Risks:** Numerics are heavily branchy; mode-ID contract must exactly match CPU-side enum. Division-heavy modes rely on epsilon logic (`FLT_MIN`) and may still differ from CPU implementation.
- **Study notes:** Compare mode constants with non-Vulkan blend implementation to catch semantic drift.

## `sources/multimedia/ffmpeg/libavfilter/vulkan/bwdif.comp.glsl`
- **Purpose:** Motion-adaptive deinterlacing kernel (BWDIF-style) using prev/cur/next frames.
- **Important symbols/config:** Push constants `parity`, `tff`, `current_field`; coefficient tables `coef_lf/hf/sp`; `process_intra` vs `process_plane`.
- **Dependencies:** Formatted image load + nonuniform + scalar block layout.
- **Integration role:** GPU implementation of `bwdif` logic for Vulkan filter pipeline.
- **Risks:** Multiple neighborhood taps assume safe borders; parity/tff/current_field mismatch will produce combing artifacts.
- **Study notes:** Trace host-side field parity logic and edge extension policy first; shader behavior is tightly coupled to those inputs.

## `sources/multimedia/ffmpeg/libavfilter/vulkan/chromaber.comp.glsl`
- **Purpose:** Chromatic aberration/distortion effect, with separate behavior for single-plane RGBA vs planar paths.
- **Important symbols/config:** Push constants `dist`, `single_plane`; uses sampler reads and image writes.
- **Dependencies:** Same extension set; requires sampler descriptors for `input_img[]`.
- **Integration role:** Vulkan kernel for `chromaber` effect.
- **Risks:** `distort_rgba(pos, pos)` passes `pos` as size (likely unintended); could cause coordinate distortion errors. Planar path depends on `gl_WorkGroupID.z` plane routing.
- **Study notes:** Validate this against host wrapper and test vectors; this file likely warrants focused correctness review.

## `sources/multimedia/ffmpeg/libavfilter/vulkan/color.comp.glsl`
- **Purpose:** Fills output planes with constant color values.
- **Important symbols/config:** Push constant `mat4 color_data`; row indexed by `gl_WorkGroupID.z`.
- **Dependencies:** Image store + scalar layout + nonuniform extensions.
- **Integration role:** Generates constant-color frames for Vulkan `color` filter path.
- **Risks:** Assumes Z workgroup index matches plane index; mismatched dispatch dimensions can write wrong color rows.
- **Study notes:** Check how host packs per-plane constants into `mat4` for different pixel formats.

## `sources/multimedia/ffmpeg/libavfilter/vulkan/debayer.comp.glsl`
- **Purpose:** Converts Bayer raw mosaic to RGB using bilinear or HQ bilinear interpolation.
- **Important symbols/config:** Specialization `debayer_mode`; push constants include `yuv_matrix` and crop fields (currently unused in shader body).
- **Dependencies:** Only `GL_EXT_shader_image_load_formatted`.
- **Integration role:** Compute kernel for Vulkan-assisted debayering (`scale` path maps to this shader in Makefile).
- **Risks:** No boundary checks; reads at negative/positive offsets assume padded valid region. Unused push constants may indicate incomplete/legacy interface.
- **Study notes:** Confirm host dispatch excludes borders or pre-pads source, and audit whether `yuv_matrix/crop_*` should be removed or implemented.

## `sources/multimedia/ffmpeg/libavfilter/vulkan/flip.comp.glsl`
- **Purpose:** Performs vertical/horizontal/both flips.
- **Important symbols/config:** Push constant `flip` with `FLIP_VERTICAL/HORIZONTAL/BOTH`.
- **Dependencies:** Standard Vulkan image compute extensions.
- **Integration role:** Vulkan backend for `flip` filter.
- **Risks:** Destination coordinate uses `size - pos` instead of `size - 1 - pos`, suggesting potential off-by-one writes.
- **Study notes:** Validate against tiny-frame tests (e.g., 2x2, 3x3) to confirm index math.

## `sources/multimedia/ffmpeg/libavfilter/vulkan/gblur.comp.glsl`
- **Purpose:** 1D Gaussian blur pass using kernel buffer; direction inferred from workgroup shape.
- **Important symbols/config:** SSBO `kernel[]`; push constant bitmask `planes`; `P_IDX = gl_WorkGroupID.z`.
- **Dependencies:** Image extensions + scalar layout + nonuniform; buffer descriptor set 1 binding 0.
- **Integration role:** Building block for separable blur (horizontal/vertical passes).
- **Risks:** No explicit border handling for `pos ± offs`; depends on image/bounds policy. Direction coupling to workgroup dimensions is implicit and easy to misconfigure.
- **Study notes:** Confirm host dispatch sets `local_size_x/y` specialization appropriately for pass orientation.

## `sources/multimedia/ffmpeg/libavfilter/vulkan/interlace.comp.glsl`
- **Purpose:** Reconstructs interlaced frame from top/bottom fields with optional vertical low-pass filtering.
- **Important symbols/config:** Specialization constants `lowpass`, `planes`; modes `VLPF_OFF/LIN/CMP`.
- **Dependencies:** Formatted image load + nonuniform; sampler-based fetches.
- **Integration role:** Vulkan backend for interlace filter composition.
- **Risks:** Uses `texture()` with pixel-like coordinates; correctness depends on sampler coordinate convention chosen by host (normalized vs unnormalized).
- **Study notes:** Inspect descriptor/sampler creation path to verify coordinate expectations.

## `sources/multimedia/ffmpeg/libavfilter/vulkan/overlay.comp.glsl`
- **Purpose:** Overlays one image onto another with optional alpha compositing.
- **Important symbols/config:** Specialization `planes`, `has_alpha`; push constants `o_offset[4]`, `o_size[4]`.
- **Dependencies:** Standard Vulkan image compute extension set.
- **Integration role:** Vulkan `overlay` filter kernel handling per-plane offsets.
- **Risks:** `overlay_alpha_opaque` stores to output twice when inside overlay region (redundant write); minor perf waste.
- **Study notes:** Check plane count assumptions (`[4]` arrays) vs high-plane formats and host-side bounds checks.

## `sources/multimedia/ffmpeg/libavfilter/vulkan/scdet.comp.glsl`
- **Purpose:** Computes per-slice frame SAD (sum of absolute differences) for scene change detection.
- **Important symbols/config:** Specialization `planes`, `slices`; SSBO `frame_sad[]`; subgroup reduction + atomic accumulation.
- **Dependencies:** Adds `GL_KHR_shader_subgroup_arithmetic` and `GL_EXT_null_initializer`; uses `uimage2D`.
- **Integration role:** GPU metric kernel feeding scene-detection decisions.
- **Risks:** `shared uint wg_sum` is not explicitly reset per workgroup invocation path in `main`; correctness depends on zero-init semantics and dispatch lifetime. Atomic contention may hurt performance.
- **Study notes:** Verify initialization guarantees and whether host clears `frame_sad` each frame/slice.

## `sources/multimedia/ffmpeg/libavfilter/vulkan/transpose.comp.glsl`
- **Purpose:** Implements transpose/rotate variants.
- **Important symbols/config:** Push constant `dir`; constants include multiple transpose/flip modes.
- **Dependencies:** Standard image compute extension trio.
- **Integration role:** Vulkan backend for transpose-related filters.
- **Risks:** Only some `dir` modes are explicitly handled in switch; constants like `TRANSPOSE_REVERSAL/HFLIP/VFLIP` are defined but not distinctly processed here. Possible off-by-one coordinate math similar to `flip`.
- **Study notes:** Compare mode coverage with CPU filter API to ensure no silent behavior mismatch.

## `sources/multimedia/ffmpeg/libavfilter/vulkan/v360.comp.glsl`
- **Purpose:** Spherical/planar projection conversion (equirect, flat, dual-fisheye, stereographic, fisheye) with rotation.
- **Important symbols/config:** Specialization `out_transform`, `in_transform`, `m_pi`, `m_pi2`; push constants `rot_mat`, per-plane input sizes, range vectors.
- **Dependencies:** Standard Vulkan sampler/image compute extensions.
- **Integration role:** Core geometry remap kernel for Vulkan `v360`.
- **Risks:** Heavy trig/division with multiple singularity guards; edge behavior and out-of-domain mapping defaults to zero coordinates, which may create seam artifacts.
- **Study notes:** Good candidate for projection-by-projection validation against known mappings and seam test frames.

## `sources/multimedia/ffmpeg/libavfilter/vulkan/xfade.comp.glsl`
- **Purpose:** Implements multiple transition effects for crossfades between two inputs.
- **Important symbols/config:** Specialization `transition`, `planes`; push constant `progress`; effect-specific helper functions/macros.
- **Dependencies:** Standard sampler/image extension set.
- **Integration role:** Vulkan backend for `xfade` transitions.
- **Risks:** Uses `texture()` with integer-like coordinates in many paths; correctness depends on sampler coordinate mode. `vec2 ipos` is unused in `main` (cleanup candidate).
- **Study notes:** Prioritize coordinate-space verification and per-transition parity checks with CPU/OpenCL implementations.

