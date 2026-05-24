# Research: sources/graphics/wlroots/render/vulkan/shaders/texture.frag

Source group: `group-022307-e1159dc92982`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/wlroots/render/vulkan/shaders/common.vert`
- **Purpose:** Shared fullscreen/rect vertex shader that generates per-vertex position/UV from `gl_VertexIndex` and an instance rectangle (`inst_rect`), then applies projection.
- **Important symbols/config:** `UBO` push constants (`proj`, `uv_offset`, `uv_size`), `inst_rect` input at location 0, `uv` output at location 0, `#version 450`, `row_major` push-constant layout.
- **Dependencies:** Vulkan GLSL semantics (`gl_VertexIndex`, push constants), host-side pipeline/descriptor setup that feeds matching push-constant memory.
- **Integration role:** Feeds UVs to fragment shaders (`texture.frag`/`output.frag`) and transforms rectangle geometry into clip space for compositor passes.
- **Risks:** Bitwise vertex-index pattern assumes a specific primitive topology/order; push-constant layout must exactly match C structs; UV math depends on consistent `inst_rect` coordinate convention.
- **Study notes:** Verify host-side struct packing/alignment for `proj + uv_offset + uv_size`, and confirm draw call uses the expected 4-vertex pattern.

## `sources/graphics/wlroots/render/vulkan/shaders/meson.build`
- **Purpose:** Build-time shader compilation rule: converts GLSL files into SPIR-V headers embedded as C arrays.
- **Important symbols/config:** `vulkan_shaders_src`, `custom_target`, `glslang -V ... --vn <name>`, optional `--quiet` for `glslang >= 11.0.0`, outputs `<shader>.h`.
- **Dependencies:** Meson, `glslang` executable/version object, wlroots build variable `wlr_files`.
- **Integration role:** Ensures shader binaries are generated and included in wlroots compilation without runtime shader-file loading.
- **Risks:** Toolchain/version mismatch can break builds; SPIR-V generation flags are centralized here, so mistakes affect all Vulkan shaders.
- **Study notes:** Confirm where generated `_data` symbols are consumed in Vulkan pipeline creation code.

## `sources/graphics/wlroots/render/vulkan/shaders/output.frag`
- **Purpose:** Final output transform shader: reads subpass color input, applies color matrix + selected transfer function/LUT, writes premultiplied output.
- **Important symbols/config:** `subpassInput in_color` (set 0/binding 0), `sampler3D lut_3d` (set 1/binding 0), push constants (`matrix`, `lut_3d_offset`, `lut_3d_scale`), specialization constant `OUTPUT_TRANSFORM`.
- **Dependencies:** Vulkan render pass with input attachment, optional 3D LUT resource, host enum `wlr_vk_output_transform` matching shader defines.
- **Integration role:** Post-processing/output stage for color management (identity, inverse sRGB, inverse PQ, LUT-3D, gamma 2.2, BT.1886).
- **Risks:** Exact `alpha == 0` branch and divide-by-alpha path are fragile for near-zero alpha; matrix cast to `mat3` drops translation (intentional but must match design); transfer math assumes normalized ranges.
- **Study notes:** Cross-check enum values and specialization constant wiring; verify LUT coordinate scaling (`offset/scale`) and clamping expectations in host code.

## `sources/graphics/wlroots/render/vulkan/shaders/quad.frag`
- **Purpose:** Solid-color fragment shader for simple quad fills.
- **Important symbols/config:** Push constant `color` at offset 80, single output `out_color`.
- **Dependencies:** Vulkan push-constant layout compatibility with host struct (`wlr_vk_*` path implied by offset usage).
- **Integration role:** Likely used for clear/fill/compositor solid-rect operations where texture sampling is unnecessary.
- **Risks:** Offset 80 is non-obvious and easy to break if shared struct changes; no color-space conversion here, so pipeline assumptions matter.
- **Study notes:** Identify shared push-constant struct layout across fragment shaders to explain why `color` starts at 80.

## `sources/graphics/wlroots/render/vulkan/shaders/texture.frag`
- **Purpose:** Texture sampling/compositing shader with optional input transfer decoding, luminance scaling, color matrix, and global alpha.
- **Important symbols/config:** `sampler2D tex` (set 0/binding 0), push constants (`matrix`, `alpha`, `luminance_multiplier`), specialization constant `TEXTURE_TRANSFORM`, transform modes matching `wlr_vk_texture_transform`.
- **Dependencies:** Host-side specialization constant selection, push-constant struct compatibility, texture bound with expected format/range.
- **Integration role:** Main textured draw path in Vulkan renderer; converts sampled content into linear-ish working space, applies per-draw adjustments, outputs premultiplied color.
- **Risks:** Similar alpha divide/recombine edge cases; transform formulas assume valid domain (negative values clamped only when transform active); ordering (decode -> luminance -> matrix -> alpha) is behavior-critical.
- **Study notes:** Validate intended transform direction with pipeline docs (names like `*_to_linear` suggest decode path); check whether `textureLod(..., 0)` is chosen to bypass implicit derivatives intentionally.

