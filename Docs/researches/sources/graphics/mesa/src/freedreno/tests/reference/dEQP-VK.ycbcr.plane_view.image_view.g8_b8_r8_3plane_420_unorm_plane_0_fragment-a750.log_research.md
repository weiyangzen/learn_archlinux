# Research: sources/graphics/mesa/src/freedreno/tests/reference/dEQP-VK.ycbcr.plane_view.image_view.g8_b8_r8_3plane_420_unorm_plane_0_fragment-a750.log

Source group: `group-020948-47bde185f425`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/freedreno/tests/reference/compute-a540.log`

- **Purpose:** Reference trace for a Freedreno OpenGL ES compute test on **GPU ID 540**: EGL setup, compute shader compile/link, binary dump, dispatch, and final cmdstream decode.
- **Important symbols/config:**
  - Compute local size: `local_size_x=5`, `local_size_y=6`, `local_size_z=7`.
  - Dispatch: `glDispatchCompute(1,2,3)`; derived global sizes appear as `5 x 12 x 21` in `HLSQ_CS_NDRANGE_*`.
  - SSBO binding: `layout(binding = 1) buffer buffer_Out { uint Out; }`.
  - Key CS registers: `SP_CS_OBJ_START`, `HLSQ_CS_CONFIG`, `HLSQ_CS_CNTL`, `SP_CS_CTRL_REG0`.
- **Dependencies:** Android EGL 1.4 + GLES 3.1 path, `glGetProgramBinaryOES`, Freedreno a5xx command submission/decode.
- **Integration role:** Golden reference for compiler/codegen and CS state programming on a540; also validates command emission around `CP_EXEC_CS` and cache/flush/event sequencing.
- **Risks/quirks:** Shader has shared-memory race semantics (`a[0]` written by multiple invocations, no barrier), so output can be nondeterministic if used for value checks; better for pipeline/cmdstream validation than strict functional output.
- **Study notes:** Repeated `CP_SET_RENDER_MODE`/checkpoint blocks and duplicated shader-state programming are useful for understanding how Freedreno brackets compute work with synchronization and cache maintenance.

## `sources/graphics/mesa/src/freedreno/tests/reference/dEQP-VK.draw.indirect_draw.indexed.indirect_draw_count.triangle_list.log`

- **Purpose:** Vulkan dEQP reference trace for **indexed indirect draw with indirect count** on **GPU ID 640**.
- **Important symbols/config:**
  - Core draw opcode: `CP_DRAW_INDIRECT_MULTI` with `INDIRECT_OP_INDIRECT_COUNT_INDEXED`.
  - `DRAW_COUNT=3` cap, but runtime **indirect count = 2** from `INDIRECT_COUNT` buffer.
  - Indexed draw setup includes index buffer address, stride `40`, and indirect argument buffer.
  - Full graphics state programming via multiple `CP_SET_DRAW_STATE` groups plus VS/FS shader binaries/disassembly.
- **Dependencies:** Vulkan pipeline state setup, Freedreno A6xx binning/GMEM/resolve flow, CP conditional execution (`GMEM`/`SYSMEM` paths), CCU flush/resolve events.
- **Integration role:** Regression anchor for correct handling of `vkCmdDrawIndexedIndirectCount`-style behavior, including count clamping and render-mode transitions.
- **Risks/quirks:** Many registers/fields are unknown or sentinel-like (`d0d0d0d0`, unusual blend constants), so automated diffing should focus on semantically relevant registers/opcodes rather than all raw values.
- **Study notes:** The trace clearly shows pre-pass clear/blit, bin render start, indirect multi-draw, and resolve/store phases; this is a good specimen for studying A6xx draw-state group choreography.

## `sources/graphics/mesa/src/freedreno/tests/reference/dEQP-VK.ycbcr.plane_view.image_view.g8_b8_r8_3plane_420_unorm_plane_0-a840.log`

- **Purpose:** Reference for Vulkan YCbCr plane-view test (`g8_b8_r8_3plane_420_unorm`, plane 0 path) on an A8xx-class trace.
- **Important symbols/config:**
  - Fragment stage uses bindless descriptors (`SP_GFX_BINDLESS_BASE`) and outputs to **2 MRTs**.
  - Descriptor set includes both:
    - single-plane `FMT6_8_UNORM`,
    - multi-plane `FMT6_R8_G8_B8_3PLANE_420_UNORM` with explicit U/V bases and UV offsets.
  - Draw: `CP_DRAW_INDX_OFFSET`, point list, auto-indexed, `NUM_INDICES=500`.
  - Viewport/scissor tuned to small target (`127x3` bounds).
- **Dependencies:** Vulkan YCbCr image view/plane-view semantics, bindless texture/sampler plumbing, Freedreno render-state groups and MRT setup.
- **Integration role:** Golden trace to validate descriptor programming and shader IO when sampling plane-view and multi-plane YCbCr in one pass.
- **Risks/quirks:** Subtle failures can come from chroma plane base/offset interpretation, swizzle mapping, and coordinate rounding modes (`TPL1_MODE_CNTL`); these are high-sensitivity fields for regressions.
- **Study notes:** The PS disassembly shows multiple `sam.base1` operations and two color outputs, making this file useful for mapping descriptor slots to sampled outputs.

## `sources/graphics/mesa/src/freedreno/tests/reference/dEQP-VK.ycbcr.plane_view.image_view.g8_b8_r8_3plane_420_unorm_plane_0_fragment-a750.log`

- **Purpose:** Companion YCbCr plane-view fragment trace (A7xx variant) showing similar workload with different register packing/details.
- **Important symbols/config:**
  - Stereo view masks explicitly set (`PC_STEREO_RENDERING_VIEWMASK=1`, `VPC_STEREO_RENDERING_VIEWMASK=1`).
  - Two MRT float targets (`FMT6_32_32_32_32_FLOAT`) with per-RT base/flag-buffer programming.
  - Bindless descriptors include single-plane `R8` and multi-plane `R8_G8_B8_3PLANE_420_UNORM` layouts.
  - PS shader disassembly includes texture samples + `gat.f32f32` combine before MRT writes.
- **Dependencies:** Same Vulkan YCbCr + bindless stack, plus A7xx-specific register model and state grouping.
- **Integration role:** Cross-generation reference to verify that plane-view fragment behavior is preserved across GPU families and command encodings.
- **Risks/quirks:** Some varying replace entries show nonzero filler-like values (`0x99999999`) in unused lanes; naive strict diffing may over-report noise unless masked to active fields.
- **Study notes:** Good file for comparing A7xx vs A8xx descriptor encoding conventions and for checking whether shader input interpolation setup (`VPC_VARYING_*`) matches expected plane-view sampling paths.

