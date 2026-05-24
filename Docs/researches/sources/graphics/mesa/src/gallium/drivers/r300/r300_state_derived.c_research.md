# Research: sources/graphics/mesa/src/gallium/drivers/r300/r300_state_derived.c

Source group: `group-021097-3cb071e70e03`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/drivers/r300/r300_state.c`
- **Purpose:** Core Gallium CSO-to-hardware state translation layer for r300/r400/r500; creates/binds/deletes blend, DSA, rasterizer, sampler, shader, framebuffer, viewport/scissor, constants, and barrier state.
- **Important symbols/config:** `UPDATE_STATE`, `r300_update_guardband_state`, `r300_set_clip_discard_distance`, blend optimizers (`blend_read_enable`, `blend_discard_conditionally`), `r300_set_framebuffer_state`, shader lifecycle (`r300_create_fs_state`, `r300_create_vs_state`), and `r300_init_state_functions` dispatch table wiring.
- **Dependencies:** Heavy use of Gallium pipe types, util helpers, draw module (SWTCL path), r300 register macros, shader translators (`nir_to_rc`, TGSI duplication), texture helpers (`r300_create_surface`, `r300_texture_setup_format_state`).
- **Integration role:** Main entrypoint for runtime state changes; marks atoms dirty so emit path can push register updates; coordinates interactions between AA, blend, shader recompilation, HyperZ/CMASK, and framebuffer formats.
- **Risks:** Many hardware workarounds and lockup-avoidance paths (dummy VB, varyings limits, blend/read/discard corner cases, compressed blit width overrides); wrong dirty-marking or format swizzle selection can cause rendering corruption or hangs.
- **Study notes:** Trace state-change chains (`bind_*` -> dirty atoms -> derived update/emission), especially framebuffer change side effects (blend color re-swizzle, HyperZ, multiwrite, polygon offset bpp coupling).

### `sources/graphics/mesa/src/gallium/drivers/r300/r300_state_derived.c`
- **Purpose:** Computes derived state that depends on combinations of currently-bound CSOs, especially RS block linkage and merged texture/sampler hardware descriptors.
- **Important symbols/config:** `r300_update_rs_block`, `r300_merge_textures_and_samplers`, `r300_validate_fragment_shader`, `r300_pick_vertex_shader`, SWTCL PSC helpers (`r300_draw_emit_all_attribs`, `r300_swtcl_vertex_psc`), border packing (`r300_get_border_color`).
- **Dependencies:** `r300_fs`, `r300_vs`, shader semantic tables, util format packing/unswizzle, draw module, texture format state and swizzle helpers.
- **Integration role:** Glue between shader I/O semantics and rasterizer interpolation units; dynamically selects shader variants and texture register programming before emission.
- **Risks:** Tight hardware slot limits (colors/texcoords/generics <= HW capacity) and lockup-sensitive RS programming; fallback behaviors intentionally leave some FS inputs uninitialized when unavoidable.
- **Study notes:** Read with `r300_shader_semantics` and RS register definitions open; this is where most “why this odd varying mapping exists” behavior is encoded.

### `sources/graphics/mesa/src/gallium/drivers/r300/r300_state_inlines.h`
- **Purpose:** Inline translation helpers from Gallium enums/formats to r300/r500 register bitfields for blend/DSA/rasterizer/sampler/vertex fetch.
- **Important symbols/config:** `r300_translate_blend_*`, `r300_translate_depth_stencil_function`, `r300_translate_wrap`, `r300_translate_tex_filters`, `r300_translate_vertex_data_type/swizzle`, anisotropy helpers.
- **Dependencies:** Gallium `PIPE_*` enums, util format descriptors, `r300_reg.h` constants.
- **Integration role:** Shared low-level conversion layer used by state creation and derived-state code; centralizes hardware encoding assumptions.
- **Risks:** Most functions `assert` on unsupported enums; bad caller inputs can crash debug builds or silently misprogram in release if assumptions drift.
- **Study notes:** Good first reference when debugging register values emitted by state objects.

### `sources/graphics/mesa/src/gallium/drivers/r300/r300_texture.c`
- **Purpose:** Texture/surface format translation and resource object creation/import/export logic for sampling and render-target usage.
- **Important symbols/config:** `r300_translate_texformat`, `r300_get_swizzle_combined`, color/z/out-format translators, `r300_texture_setup_format_state`, `r300_texture_create_object`, `r300_create_surface_custom`.
- **Dependencies:** util format metadata, winsys buffer APIs, texture descriptor code, register format constants, resource/domain policies.
- **Integration role:** Bridges generic pipe formats/resources to exact sampler/fb register programming and BO tiling metadata.
- **Risks:** Unsupported format paths return `~0`; endian/dxtc swizzle/NPOT/stride logic is intricate; mistakes propagate into both sampling and render output corruption.
- **Study notes:** Pair with `r300_texture_desc.c`; this file handles encoding, descriptor file handles layout/allocation geometry.

### `sources/graphics/mesa/src/gallium/drivers/r300/r300_texture.h`
- **Purpose:** Public texture API surface for r300 driver internals.
- **Important symbols/config:** Declarations for format support checks, format translation, texture setup, resource creation/import, and surface creation/destruction.
- **Dependencies:** Pipe screen/context/resource types and r300-specific resource/screen structs.
- **Integration role:** Contract used by state setup, transfer paths, and screen/resource backends.
- **Risks:** Header is thin; mismatch between declared behavior and implementation detail changes can ripple widely.
- **Study notes:** Use as index for texture-related call graph entrypoints.

### `sources/graphics/mesa/src/gallium/drivers/r300/r300_texture_desc.c`
- **Purpose:** Computes texture memory layout descriptors: tiling, stride, mip offsets/sizes, CBZB eligibility, HyperZ/HIZ/CMASK properties.
- **Important symbols/config:** `r300_get_pixel_alignment`, `r300_setup_miptree`, `r300_setup_tiling`, `r300_setup_hyperz_properties`, `r300_setup_cmask_properties`, `r300_texture_desc_init`.
- **Dependencies:** util format/block math, chipset capability flags (`screen->caps`/family), resource flags/binds/samples.
- **Integration role:** Authoritative layout planner feeding texture creation and framebuffer/sampler setup.
- **Risks:** Multiple hardware limits/workarounds (MSAA width caps, tiling edge cases, scanout constraints, preallocated buffer size mismatch warning path); layout bugs are high-impact.
- **Study notes:** Critical for diagnosing GPU hangs or wrong rendering tied to specific dimensions/levels/samples.

### `sources/graphics/mesa/src/gallium/drivers/r300/r300_texture_desc.h`
- **Purpose:** Declarations for descriptor/layout helpers.
- **Important symbols/config:** `enum r300_dim`, `r300_get_pixel_alignment`, `r300_texture_desc_init`, `r300_texture_get_offset`, `r300_stride_to_width`.
- **Dependencies:** r300 context/type headers and util formats.
- **Integration role:** Shared interface between texture allocation, transfer, and state setup code.
- **Risks:** Small but foundational; offset/stride API misuse can break mapping/copies.
- **Study notes:** Keep handy when following stride/offset arithmetic across files.

### `sources/graphics/mesa/src/gallium/drivers/r300/r300_tgsi_to_rc.c`
- **Purpose:** TGSI-to-radeon-compiler IR translator for shader compilation pipeline.
- **Important symbols/config:** opcode/register translators, `transform_instruction`, immediate handling, `r300_tgsi_to_rc`.
- **Dependencies:** TGSI parser/scan/util APIs and Radeon compiler IR APIs.
- **Integration role:** Front-end normalization before VS/FS backend compile; also enforces some hardware limitations (e.g., branch/loop restrictions on non-r500).
- **Risks:** Unsupported opcodes/files or high indices set `error`; relative destination addressing unsupported; translation gaps lead to shader compile failure or dummy fallback behavior upstream.
- **Study notes:** Useful to inspect when specific TGSI opcodes fail on r3xx/r4xx.

### `sources/graphics/mesa/src/gallium/drivers/r300/r300_tgsi_to_rc.h`
- **Purpose:** Interface and translation context struct for TGSI->RC conversion.
- **Important symbols/config:** `struct tgsi_to_rc` (`compiler`, `info`, `immediate_offset`, `error`) and `r300_tgsi_to_rc`.
- **Dependencies:** compiler forward declarations and TGSI info/token types.
- **Integration role:** Lightweight contract consumed by VS/FS translation paths.
- **Risks:** Minimal; correctness relies on producer/consumer honoring `error` and constant indexing assumptions.
- **Study notes:** Context fields explain how immediate constants are appended after externals.

### `sources/graphics/mesa/src/gallium/drivers/r300/r300_transfer.c`
- **Purpose:** CPU map/unmap path for textures, including tiled<->linear staging transfers and MSAA resolve-on-read behavior.
- **Important symbols/config:** `r300_texture_transfer_map/unmap`, `r300_copy_from_tiled_texture`, `r300_copy_into_tiled_texture`, `struct r300_transfer` with `linear_texture`.
- **Dependencies:** context blit/copy hooks, winsys buffer map/wait, texture offset/stride helpers, format block math.
- **Integration role:** Ensures apps can map resources despite GPU tiling/layout constraints and command-stream hazards.
- **Risks:** Sync behavior depends on CS references and usage flags; staging path allocation failures and explicit flushes affect performance/stall behavior.
- **Study notes:** Map performance problems often stem from this file’s “pipelined write via temp texture” conditions.

### `sources/graphics/mesa/src/gallium/drivers/r300/r300_transfer.h`
- **Purpose:** Transfer API declarations for map/unmap implementation.
- **Important symbols/config:** `r300_texture_transfer_map`, `r300_texture_transfer_unmap`.
- **Dependencies:** pipe context/resource/box/transfer types.
- **Integration role:** Hook target for pipe context transfer callbacks.
- **Risks:** Low; behavior complexity lives in `.c`.
- **Study notes:** Entrypoint names align directly with Gallium transfer hooks.

### `sources/graphics/mesa/src/gallium/drivers/r300/r300_vs.c`
- **Purpose:** Hardware TCL vertex shader translation/compilation path (TGSI/NIR-derived tokens to r300 VS machine code).
- **Important symbols/config:** semantic extraction (`r300_shader_read_vs_outputs`), IO mapping (`set_vertex_inputs_outputs`), compiler setup in `r300_translate_vertex_shader`, constant accounting (`externals_count`, `immediates_count`).
- **Dependencies:** TGSI scan/dump, TGSI->RC translator, Radeon compiler backend, screen caps/options (`ieeemath`, `ffmath`, optimization toggles).
- **Integration role:** Produces VS code variants and metadata consumed by RS block setup and constant upload logic.
- **Risks:** Missing `gl_Position` forces dummy shader; compile errors can skip draws; output slot packing must stay consistent with RS linkage.
- **Study notes:** Pair with `r300_state_derived.c` RS mapping logic to understand full VS->FS varying flow.

### `sources/graphics/mesa/src/gallium/drivers/r300/r300_vs.h`
- **Purpose:** VS data structures and API for r300 driver.
- **Important symbols/config:** `r300_vertex_shader_code` (outputs/info/code/error/variant link), `r300_vertex_shader` (pipe state + current/variant list + SWTCL draw shader), init/translate/draw-init declarations.
- **Dependencies:** pipe shader state, TGSI info, Radeon code structs, shader semantics.
- **Integration role:** Shared type contract across state creation, derived state, and compile/delete paths.
- **Risks:** Variant list management correctness is important (wpos and external-state-dependent permutations).
- **Study notes:** Struct fields mirror lifecycle phases: source tokens -> compiled code -> active variant selection.

### `sources/graphics/mesa/src/gallium/drivers/r300/r300_vs_draw.c`
- **Purpose:** SW TCL vertex shader TGSI transform pass to satisfy r300 rasterizer constraints (color outputs completeness, WPOS injection).
- **Important symbols/config:** `vs_transform_context`, declaration/instruction transforms (`transform_decl`, `transform_inst`), output insertion helpers, `r300_draw_init_vertex_shader`.
- **Dependencies:** TGSI transform utilities, draw module shader creation, VS semantic init function.
- **Integration role:** Generates draw-compatible VS when hardware TCL is unavailable, while preserving rasterizer-required output layout invariants.
- **Risks:** Output index remapping and label shifting are fragile; incorrect transformation can break control flow or varyings, causing silent misrender.
- **Study notes:** This is a workaround-heavy file; read comments plus transform logic together to understand each inserted semantic/output.

