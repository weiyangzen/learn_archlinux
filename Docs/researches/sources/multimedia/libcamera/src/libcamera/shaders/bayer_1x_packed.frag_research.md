# Research: sources/multimedia/libcamera/src/libcamera/shaders/bayer_1x_packed.frag

Source group: `group-025457-8ce7a10af9a2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/libcamera/src/libcamera/shaders/RGB.frag`
- **Purpose**: Minimal fragment shader for RGB-family inputs; samples one texture and forwards channels to output.
- **Important symbols/config**:
  - `textureOut` (varying UV from vertex shader)
  - `tex_y` (`sampler2D`, source texture)
  - `RGB_PATTERN` macro placeholder on sampled texel (`.RGB_PATTERN`) to select channel order (e.g., `rgb`, `bgr`, etc., injected at compile time).
- **Dependencies**: Requires a vertex shader providing `textureOut` (likely `identity.vert`) and host-side macro substitution for `RGB_PATTERN`.
- **Integration role**: Fast path when no colorspace conversion is needed, only channel mapping/reordering.
- **Risks**:
  - Build/runtime failure if `RGB_PATTERN` is not defined.
  - Assumes normalized texture data already in display-ready range.
- **Study notes**: This shader is a template-like source; real behavior is determined primarily by preprocessor defines supplied by libcamera’s GL pipeline.

### `sources/multimedia/libcamera/src/libcamera/shaders/YUV_2_planes.frag`
- **Purpose**: Converts 2-plane YUV formats (NV12/NV16/NV24 variants) to RGB.
- **Important symbols/config**:
  - Samplers: `tex_y` (luma), `tex_u` (interleaved chroma plane).
  - `YUV2RGB_MATRIX` and `YUV2RGB_Y_OFFSET` macros define conversion matrix/range handling.
  - `YUV_PATTERN_UV` vs `YUV_PATTERN_VU` determines chroma ordering from `r/a` channels.
- **Dependencies**: Preprocessor macros for matrix, offset, and chroma layout; UV coordinate passthrough from vertex stage.
- **Integration role**: Generic YUV->RGB conversion for semi-planar camera buffers.
- **Risks**:
  - Wrong macro selection swaps U/V, causing severe color cast.
  - Precision/range assumptions (studio/full range) depend on correct matrix/offset injection.
- **Study notes**: Chroma is unpacked from one RG/RA-like texture fetch pattern; alpha channel use is intentional for packed UV storage.

### `sources/multimedia/libcamera/src/libcamera/shaders/YUV_3_planes.frag`
- **Purpose**: Converts 3-plane YUV (e.g., YUV420 planar) to RGB.
- **Important symbols/config**:
  - `tex_y`, `tex_u`, `tex_v` sampled independently.
  - Same `YUV2RGB_MATRIX` and `YUV2RGB_Y_OFFSET` macro-driven conversion path as 2-plane shader.
- **Dependencies**: Correct plane bindings/sampling setup by host; matrix/range macros.
- **Integration role**: Planar YUV conversion path where U and V are separate textures.
- **Risks**:
  - Plane binding mismatch (U/V swapped or wrong resolution sampling) produces tint artifacts.
- **Study notes**: Logic is intentionally simple; most variability is externalized to compile-time constants and texture setup.

### `sources/multimedia/libcamera/src/libcamera/shaders/YUV_packed.frag`
- **Purpose**: Converts packed YUV 4:2:2 byte layouts (YUYV/UYVY/VYUY/YVYU) to RGB with manual horizontal interpolation.
- **Important symbols/config**:
  - `tex_step` is crucial for converting normalized UV to adjacent packed texel positions.
  - Pattern macros: `YUV_PATTERN_UYVY`, `YUV_PATTERN_VYUY`, `YUV_PATTERN_YUYV`, `YUV_PATTERN_YVYU`.
  - Manual Y interpolation around half-pixel boundaries using `fract`, `mix`, `step`.
- **Dependencies**: Correct `tex_step`, format macro, and YUV->RGB matrix macros from host pipeline.
- **Integration role**: Handles formats that hardware filtering can’t interpret directly because one RGBA texel stores two output pixels.
- **Risks**:
  - Off-by-one/precision issues at pixel boundaries if `tex_step` or coordinates are off.
  - Wrong pattern macro breaks both luma/chroma extraction.
- **Study notes**: Comment block documents the sampling math; this is a key reference for debugging packed-format artifacts.

### `sources/multimedia/libcamera/src/libcamera/shaders/bayer_1x_packed.frag`
- **Purpose**: Demosaic packed RAW10P/RAW12P Bayer directly from packed byte-oriented texture layout; then apply black level, CCM, contrast, gamma.
- **Important symbols/config**:
  - Format defines: `RAW10P`/`RAW12P` set `BPP`, `THRESHOLD_L/H` for skipping LS-bit packing bytes.
  - Geometry uniforms: `tex_size`, `tex_step`, `tex_bayer_first_red`.
  - Color pipeline uniforms: `ccm`, `blacklevel`, `gamma`, `contrastExp`.
  - Optional `SWAP_BLUE` output channel swap.
- **Dependencies**: Accurate texture packing interpretation and Bayer phase from host; matrix/levels from camera tuning.
- **Integration role**: GPU debayer path for packed raw buffers where no native GL pixel format matches source packing.
- **Risks**:
  - Fragile byte-alignment logic (`+0.02`, thresholds) may be sensitive to precision/driver behavior.
  - Incorrect `tex_bayer_first_red` yields wrong color reconstruction.
  - No explicit edge handling beyond neighbor fetch assumptions.
- **Study notes**: Simpler interpolation than full McGuire filter; packed-byte alignment handling is the distinctive complexity here.

### `sources/multimedia/libcamera/src/libcamera/shaders/bayer_unpacked.frag`
- **Purpose**: Higher-quality Bayer demosaic fragment shader (McGuire-derived) for unpacked Bayer-like textures; includes color correction/tone steps.
- **Important symbols/config**:
  - Inputs from vertex shader: `center`, `xCoord`, `yCoord`.
  - Optional packed reinterpretation blocks for `RAW10P`/`RAW12P` via two-channel decode macros.
  - Filter constants `kA/kB/kC/kD` and swizzled pattern assembly implement multiple interpolation kernels.
  - Postprocess: `blacklevel`, `ccm`, `contrastExp`, `gamma`, optional `SWAP_BLUE`.
- **Dependencies**: Requires matching `bayer_unpacked.vert` varyings and consistent `tex_bayer_first_red` logic in vertex stage.
- **Integration role**: Main debayer quality path for unpacked or pre-expanded Bayer data.
- **Risks**:
  - Compile-time mode mismatch (`RAW10P`/`RAW12P` vs actual texture encoding) corrupts values.
  - Numerous hardcoded coefficients increase maintenance burden if tuning changes.
- **Study notes**: Separation of neighborhood coordinate prep (vertex) vs filter math (fragment) is intentional for performance/readability.

### `sources/multimedia/libcamera/src/libcamera/shaders/bayer_unpacked.vert`
- **Purpose**: Precomputes sampling coordinates for Bayer demosaic fragment shader.
- **Important symbols/config**:
  - Attributes: `vertexIn`, `textureIn`.
  - Uniforms: `proj_matrix`, `tex_size`, `tex_step`, `tex_bayer_first_red`, `stride_factor`.
  - Varyings: `center`, `xCoord`, `yCoord` (include ±1/±2 offsets used by fragment filter).
- **Dependencies**: Coupled tightly to `bayer_unpacked.frag` varying semantics.
- **Integration role**: Offloads repeated coordinate arithmetic from fragment stage, reducing per-fragment overhead.
- **Risks**:
  - Incorrect `stride_factor` causes x-axis sampling drift (common with padded strides).
- **Study notes**: `center.zw` carries pixel-space parity context for Bayer phase selection.

### `sources/multimedia/libcamera/src/libcamera/shaders/identity.vert`
- **Purpose**: Generic passthrough vertex shader for conversion fragment shaders.
- **Important symbols/config**:
  - Computes `gl_Position = proj_matrix * vertexIn`.
  - Emits `textureOut` with `stride_factor` applied to x coordinate.
- **Dependencies**: Used by fragment shaders expecting only `textureOut` (RGB/YUV paths).
- **Integration role**: Shared vertex stage for format-conversion shaders that don’t need custom neighborhood varyings.
- **Risks**:
  - Wrong `stride_factor` maps UVs to padded bytes incorrectly.
- **Study notes**: Small but critical bridge between normalized quad geometry and buffer-stride-aware sampling.

### `sources/multimedia/libcamera/src/libcamera/shaders/meson.build`
- **Purpose**: Build-system manifest of shader sources converted to embedded header hex for OpenGL debayering.
- **Important symbols/config**:
  - `shader_files` currently includes:
    - `bayer_1x_packed.frag`
    - `bayer_unpacked.frag`
    - `bayer_unpacked.vert`
    - `identity.vert`
- **Dependencies**: Meson conversion/generation step elsewhere in project (not shown here).
- **Integration role**: Controls which shader sources are embedded/generated at build time.
- **Risks**:
  - Listed set excludes YUV/RGB fragment shaders in this directory, implying they may be handled differently; if not, missing entries could cause runtime shader availability gaps.
- **Study notes**: Good checkpoint file to verify when adding new shader source files; inclusion here may be required for deployment.

