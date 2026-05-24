# Research: sources/gaming/dxvk/src/d3d9/shaders/d3d9_fixed_function_frag_sample.frag

Source group: `group-017808-a6c2878f1241`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/dxvk/src/d3d9/shaders/d3d9_convert_a2w10v10u10.comp`
- **Purpose:** Compute shader converting packed `A2W10V10U10` buffer data into normalized RGBA pixels.
- **Important symbols/config:** `local_size 8x8x1`; `dst` (`image2D`, binding 0); `src` (`usamplerBuffer`, binding 1); push constant `u_info.extent`; `bitfieldExtract`; `snormalize`/`unormalize`.
- **Dependencies:** Includes `d3d9_convert_common.h` for normalization helpers.
- **Integration role:** One format-specific leg of DXVK’s D3D9 texture conversion path, writing float color values for later sampling/rendering.
- **Risks:** Correctness depends on signed extraction semantics (`int(value)` + `bitfieldExtract`); extent must match source layout exactly.
- **Study notes:** Linear offset is row-major (`x + y*width`); alpha is 2-bit UNORM, color channels are signed normalized.

## `sources/gaming/dxvk/src/d3d9/shaders/d3d9_convert_common.h`
- **Purpose:** Shared conversion utilities for D3D9 format conversion shaders.
- **Important symbols/config:** `unormalize`, `snormalize`, `unpackUnorm`, `unpackUnorm2x8`; matrices `g_yuv_to_rgb`, `g_bt709_to_rgb`; `convertYUV`, `convertBT_709`.
- **Dependencies:** Used by multiple `.comp` shaders through include directive.
- **Integration role:** Centralizes numeric decoding and YUV→RGB transforms to keep format shaders small and consistent.
- **Risks:** Color-space assumptions are hardcoded; changing matrices affects all consumers.
- **Study notes:** `snormalize` clamps negative overflow to `-1.0`, matching packed signed edge behavior.

## `sources/gaming/dxvk/src/d3d9/shaders/d3d9_convert_l6v5u5.comp`
- **Purpose:** Converts packed `L6V5U5` texel data to RGBA.
- **Important symbols/config:** Signed `u5/v5`, unsigned `l6`; outputs `(U,V,L,1.0)`.
- **Dependencies:** `d3d9_convert_common.h`.
- **Integration role:** Handles a legacy packed luminance/vector format in D3D9 upload/convert path.
- **Risks:** Assumes exact bit packing order and signed interpretation for 5-bit components.
- **Study notes:** Per-dispatch thread maps 1:1 to one packed source element and one output pixel.

## `sources/gaming/dxvk/src/d3d9/shaders/d3d9_convert_nv12.comp`
- **Purpose:** Converts NV12 planar YUV (4:2:0) into RGBA.
- **Important symbols/config:** Reads 2 luma samples per invocation (`unpackUnorm2x8`), one shared UV sample; writes two output pixels (`[2,1]` macropixel).
- **Dependencies:** `d3d9_convert_common.h`, especially `convertBT_709`.
- **Integration role:** Video/overlay format conversion path for D3D9 surfaces.
- **Risks:** `extent` semantics must be macropixel-oriented; odd widths/heights or mismatched pitch assumptions can cause edge issues; helper `fetchUnorm2x8` ignores its `source` parameter and always reads global `src`.
- **Study notes:** Explicitly offsets Y by `16/255` and UV by `128/255`, matching studio-range YUV decoding.

## `sources/gaming/dxvk/src/d3d9/shaders/d3d9_convert_w11v11u10.comp`
- **Purpose:** Converts packed signed `W11V11U10` data to RGB(A).
- **Important symbols/config:** Extracts `u10`, `v11`, `w11`; writes alpha `1.0`.
- **Dependencies:** `d3d9_convert_common.h`.
- **Integration role:** Another packed-vector conversion shader in the D3D9 conversion set.
- **Risks:** `v11`/`w11` are normalized with `snormalize(..., 10)` despite 11-bit extraction, which looks suspicious and may compress range incorrectly.
- **Study notes:** Same dispatch/offset pattern as other packed converters, so host-side binding contract is shared.

## `sources/gaming/dxvk/src/d3d9/shaders/d3d9_convert_x8l8v8u8.comp`
- **Purpose:** Converts `X8L8V8U8` packed texels to normalized float output.
- **Important symbols/config:** Extracts signed `u8/v8`, unsigned `l8`; alpha forced to `1.0`.
- **Dependencies:** `d3d9_convert_common.h`.
- **Integration role:** Legacy D3D9 format decode path feeding generalized RGBA image output.
- **Risks:** Signed 8-bit interpretation must match producer-side packing.
- **Study notes:** X8 is ignored intentionally; shader outputs UVL channels plus opaque alpha.

## `sources/gaming/dxvk/src/d3d9/shaders/d3d9_convert_yuy2_uyvy.comp`
- **Purpose:** Converts packed YUY2/UYVY 4:2:2 data to RGBA.
- **Important symbols/config:** Specialization constant `s_is_uyvy` toggles swizzle (`data.yxwz`); uses `unpackUnorm4x8`; outputs two pixels per invocation.
- **Dependencies:** `d3d9_convert_common.h`, `convertYUV`.
- **Integration role:** Shared shader binary supports both byte orders via specialization, reducing duplicate code.
- **Risks:** Correctness depends on specialization setup and macropixel extent contract.
- **Study notes:** Applies studio-range offsets (`Y-16`, `UV-128`) before matrix conversion.

## `sources/gaming/dxvk/src/d3d9/shaders/d3d9_convert_yv12.comp`
- **Purpose:** Converts YV12 planar YUV420 (Y + V + U planes) to RGBA.
- **Important symbols/config:** Plane address math for quarter-resolution chroma; `convertBT_709`; TODO notes uncertainty about color space.
- **Dependencies:** `d3d9_convert_common.h`.
- **Integration role:** Handles another common video surface format in D3D9 interop.
- **Risks:** Color-space choice may be wrong for some content; helper `fetchUnorm` ignores its `source` argument and always reads `src`; assumes even dimensions/chroma alignment.
- **Study notes:** Chroma planes are addressed with `/2` coordinates and sequential plane offset.

## `sources/gaming/dxvk/src/d3d9/shaders/d3d9_fixed_function_common.glsl`
- **Purpose:** Shared fixed-function shader infrastructure, mainly spec-constant plumbing and render-state structs.
- **Important symbols/config:** `D3D9RenderStateInfo`; `SpecConst*` enum (0..89); `SpecConstLayout` bitfield map; dynamic buffer `dynamicSpecConstDword[20]`; optimized constants `SpecConstDword0..20`; helpers `specUint/specBool/specDword`.
- **Dependencies:** Must stay synchronized with C++ headers (`d3d9_shader.h`, `d3d9_spec_constants.h`).
- **Integration role:** Enables both dynamic and compile-time-specialized fixed-function permutations without duplicating shader logic.
- **Risks:** Any host/shader bitfield mismatch breaks many features silently; sentinel mechanism (`SpecConstDword20`) is a hard contract.
- **Study notes:** Uses `GL_EXT_spirv_intrinsics` for NaN-safe min/clamp intrinsics via `spirv_instruction`.

## `sources/gaming/dxvk/src/d3d9/shaders/d3d9_fixed_function_frag.frag`
- **Purpose:** Thin fragment entrypoint wrapper.
- **Important symbols/config:** GLSL version/extensions, then include `d3d9_fixed_function_frag.glsl`.
- **Dependencies:** Entire behavior lives in included `.glsl`.
- **Integration role:** Separate translation unit for non-sample interpolation variant.
- **Risks:** Minimal by itself; include-path/build-system issues are main failure mode.
- **Study notes:** Pair file with `d3d9_fixed_function_frag_sample.frag` for interpolation variant selection.

## `sources/gaming/dxvk/src/d3d9/shaders/d3d9_fixed_function_frag.glsl`
- **Purpose:** Full D3D9 fixed-function pixel pipeline emulation (texture stages, fog, alpha test, sampling modes).
- **Important symbols/config:** Stage ops (`D3DTOP_*`), args (`D3DTA_*`), resource types, Vulkan compare ops, push constants (`D3D9RenderStateInfo` + packed sampler indices), CBVs (`ShaderData`, `SharedData`), descriptor arrays (`t2d/tcube/t3d`, `sampler_heap`), `runTextureStage`, `sampleTexture`, `alphaTest`, `calculateFog`.
- **Dependencies:** Includes `d3d9_fixed_function_common.glsl`; tightly coupled to D3D9 shader resource mapping and spec-constant packing in host code.
- **Integration role:** Core fragment implementation for fixed-function rendering fallback/emulation in D3D9-on-Vulkan.
- **Risks:** High complexity and branching; multiple TODOs/quirk paths; correctness depends on exact stage packing and per-stage spec constants; potential maintainability hazards from function/variable name shadowing patterns.
- **Study notes:** Explicit unrolled stage execution (0..7) is intentional for Nvidia driver performance; supports optimized and dynamic spec-constant modes.

## `sources/gaming/dxvk/src/d3d9/shaders/d3d9_fixed_function_frag_sample.frag`
- **Purpose:** Fragment wrapper enabling sample-frequency interpolation.
- **Important symbols/config:** Defines `INTERP_MODE sample` before including shared fragment implementation.
- **Dependencies:** `d3d9_fixed_function_frag.glsl`.
- **Integration role:** Alternate variant used when per-sample interpolation is required by pipeline state.
- **Risks:** Behavior divergence from non-sample variant is intentional but should be tested on MSAA-heavy cases.
- **Study notes:** Keeps logic unified by compile-time macro rather than duplicate shader code.

## `sources/gaming/dxvk/src/d3d9/shaders/d3d9_fixed_function_vert.vert`
- **Purpose:** D3D9 fixed-function vertex pipeline emulation: transforms, vertex blending, lighting, fog, texcoord generation/transform, point size, clip distances.
- **Important symbols/config:** Large `D3D9FixedFunctionVS` uniform block; `WorldViewArray` for indexed blending; packed key decode helpers (`KeyPrimitives` bitfields); lighting structs/constants; texcoord TCI modes; `calculateFog`, `calculatePointSize`, `emitVsClipping`, `pickMaterialSource`.
- **Dependencies:** Includes `d3d9_fixed_function_common.glsl`; hard-coupled to host-side binding layout and key packing definitions.
- **Integration role:** Produces all interpolants consumed by fixed-function fragment shaders, including color/fog/texcoords and clip distances.
- **Risks:** Many behavior quirks and TODOs (projection handling, SM3 color1 default); subtle D3D9 compatibility edge cases in texcoord transforms, FVF defaults, and vertex blending weights.
- **Study notes:** Handles both transformed (`POSITIONT`) and untransformed vertices; uses shader-side feature decoding instead of separate shader binaries for every state combo.

