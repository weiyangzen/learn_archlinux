# Research: sources/graphics/mesa/src/gallium/drivers/r300/r300_render_stencilref.c

Source group: `group-021096-8d6eb6012fef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/drivers/r300/r300_reg.h`

- **Purpose**
  - Master register/bitfield map for r3xx/r4xx/r5xx Gallium driver programming: VAP/VS, RS, US/FS, texture units, GA/SU, RB/ZB, packet3 command encoding.
- **Important symbols/config**
  - Draw/primitive control: `R300_VAP_VF_CNTL__*`, `R300_PACKET3_3D_DRAW_*`, `R300_PACKET3_INDX_BUFFER`.
  - Vertex/VS upload and control: `R300_VAP_PVS_*`, PVS enums/macros (`PVS_OP_DST_OPERAND`, `PVS_SRC_OPERAND`).
  - FS/US programming: `R300_US_*` and extensive `R500_US_*` banked instruction field definitions.
  - Render backend/depth: `R300_RB3D_*`, `R300_ZB_*`, HyperZ and cache flush controls.
  - Texture state: `R300_TX_FILTER*`, `R300_TX_FORMAT*`, `R300_TX_OFFSET*`.
- **Dependencies**
  - Pure macro header; depends on shared Mesa helper macros in consumers (e.g., `MAX2` used by some register macros).
- **Integration role**
  - Central contract between emit code and hardware packets/register programming across the r300 driver.
- **Risks**
  - Many fields explicitly marked as guessed/uncertain; misuse can hang GPU.
  - Mixed-generation namespace (`R300` + `R500`) in one file increases chance of programming wrong generation path.
  - Several fields require strict ordering/flush semantics; easy regression source.
- **Study notes**
  - Read by functional blocks: VAP→RS→US→RB/ZB.
  - Track comments containing “GUESS”, “unknown”, “must be set”, “lockup”; these are critical tribal knowledge.

---

## `sources/graphics/mesa/src/gallium/drivers/r300/r300_render.c`

- **Purpose**
  - Main draw submission path: indexed/non-indexed, immediate vs VBO, HW TCL and SW TCL paths, instancing loop fallback, blitter rectangle draw.
- **Important symbols/config**
  - Primitive mapping/fixes: `r300_translate_primitive`, `r300_provoking_vertex_fixes`.
  - Render prep pipeline: `r300_reserve_cs_dwords` → `r300_emit_states` → `r300_prepare_for_rendering`.
  - Index handling: `r300_split_index_bias`, `r300_emit_draw_elements`, `r300_draw_elements_immediate`.
  - SW TCL renderer object: `struct r300_render` + `vbuf_render` callbacks.
  - Entrypoints: `r300_draw_vbo`, `r300_swtcl_draw_vbo`, `r300_init_render_functions`.
- **Dependencies**
  - Draw module (`draw_context`, `draw_vbuf`), Gallium util helpers, uploader, CS emit helpers, state/context/shader modules, register header.
- **Integration role**
  - Connects Gallium draw API to command stream packets/state emission; chooses fast paths and fallbacks per HW capability and draw shape.
- **Risks**
  - Large-vertex-count splitting explicitly unsafe for strips/fans/loops.
  - Misaligned 16-bit index fallback has mode-specific behavior; triangle special-case complexity.
  - Bias emulation on pre-r500 splits between VB offset and index rewrite, sensitive to stride/offset correctness.
  - State dirtiness/cacheing (`vertex_arrays_*`) can cause stale state if invalidated incorrectly.
- **Study notes**
  - Follow control flow from `r300_draw_vbo` first; then inspect helpers in call order.
  - Compare CS dword reservation comments with actual packet sizes during audits.

---

## `sources/graphics/mesa/src/gallium/drivers/r300/r300_render_stencilref.c`

- **Purpose**
  - Fallback for chips lacking two-sided stencil reference values: split one draw into front-face and back-face passes.
- **Important symbols/config**
  - Trigger logic: `r300_stencilref_needed`.
  - State transitions: `r300_stencilref_begin`, `r300_stencilref_switch_side`, `r300_stencilref_end`.
  - Hook wrapper: `r300_stencilref_draw_vbo`; installation via `r300_plug_in_stencil_ref_fallback`.
- **Dependencies**
  - `r300_context` state objects (`rs_state`, `dsa_state`, `stencil_ref`), cull/stencil register bit macros.
- **Integration role**
  - Runtime draw-vbo wrapper inserted during init for pre-r500; transparent to higher draw code.
- **Risks**
  - Must restore all mutated state even on unusual draw paths; otherwise persistent render corruption.
  - Doubles draw submission cost when active.
- **Study notes**
  - Verify no early returns between begin/switch/end in future edits.
  - Check interaction with multi-draw/indirect wrappers if those paths change.

---

## `sources/graphics/mesa/src/gallium/drivers/r300/r300_render_translate.c`

- **Purpose**
  - Normalize index buffers for hardware constraints: expand u8 indices to u16 and apply index offset by rebuilding index streams.
- **Important symbols/config**
  - `r300_translate_index_buffer` with per-size branches (1/2/4-byte).
  - Uses `u_upload_alloc_ref` and util index rebuild helpers.
- **Dependencies**
  - `u_index_modify` utilities, uploader manager, context/uploader ownership.
- **Integration role**
  - Pre-processing stage called by indexed draw path before packet emission.
- **Risks**
  - Upload allocation failures or incorrect start rebasing can break draws.
  - Implicitly mutates `index_size`, `start`, and output pointer/buffer; caller must respect rewritten values.
- **Study notes**
  - Track ownership: original buffer may be replaced; caller cleanup logic must mirror that.

---

## `sources/graphics/mesa/src/gallium/drivers/r300/r300_resource.c`

- **Purpose**
  - Resource creation routing (buffer vs texture) and context-level transfer/subdata hooks, with special 3D tiled upload handling.
- **Important symbols/config**
  - `r300_3d_subdata_needs_layered_upload`: tile-alignment check for 3D textures.
  - `r300_texture_subdata`: per-layer fallback for misaligned tiled 3D uploads.
  - Init hooks: `r300_init_resource_functions`, `r300_init_screen_resource_functions`.
- **Dependencies**
  - Texture/transfer/buffer modules and pixel-alignment helpers; chipset family checks for rs6xx variants.
- **Integration role**
  - Ensures correct API-facing upload behavior while preserving tiled layout constraints.
- **Risks**
  - Layered fallback is correctness-first but slower; can affect large-volume upload performance.
  - Alignment logic depends on format/sample/tile flags; mistakes can cause corruption.
- **Study notes**
  - Good entrypoint for understanding why some uploads bypass direct bulk copies on tiled 3D resources.

---

## `sources/graphics/mesa/src/gallium/drivers/r300/r300_screen.c`

- **Purpose**
  - Screen (device) bring-up: identify GPU, set NIR options, expose caps/format support, create disk cache, wire screen callbacks.
- **Important symbols/config**
  - Identification: `chip_families`, `r300_get_name`.
  - NIR compiler option tables (`r300/r400/r500` VS/FS + gallivm SWTCL).
  - Capability filters: `r300_is_format_supported`, `r300_init_shader_caps`, `r300_init_screen_caps`.
  - Lifecycle/system hooks: `r300_screen_create`, `r300_destroy_screen`, fences, memory query.
- **Dependencies**
  - Mesa util/format/NIR infrastructure, winsys query APIs, debug options parsing, disk cache.
- **Integration role**
  - Defines externally visible driver behavior/contracts for Gallium frontend and state tracker.
- **Risks**
  - Cap mismatches can cause frontend to generate unsupported shaders/formats.
  - Format support policy contains generation-specific exceptions (ATI1N/ATI2N, 2101010, MSAA restrictions) that are regression-prone.
- **Study notes**
  - Audit `is_format_supported` first when format/renderability bugs appear.
  - NIR option differences per generation are key for shader correctness/perf debugging.

---

## `sources/graphics/mesa/src/gallium/drivers/r300/r300_screen.h`

- **Purpose**
  - Core screen struct definition and shared screen-level helpers/debug flags.
- **Important symbols/config**
  - `struct r300_screen`: winsys, `radeon_info`, parsed caps, debug/options bitfields, disk cache, transfer slab pool, shared cmask resource+mutex.
  - Helpers: `r300_screen`, `radeon_winsys`, `r300_hyperz_pipe_count`.
  - Debug flag map `DBG_*` and `SCREEN_DBG_ON/SCREEN_DBG`.
- **Dependencies**
  - Chipset/caps headers, winsys, pipe screen API, disk cache/slab/thread util.
- **Integration role**
  - Shared state object used by most modules; centralizes per-screen options and caps.
- **Risks**
  - Bitfield options/debug flags must remain synchronized with parser/docs.
  - `cmask_resource` synchronization correctness depends on `cmask_mutex` discipline.
- **Study notes**
  - Useful map for locating global knobs (debug options and capability-derived behavior).

---

## `sources/graphics/mesa/src/gallium/drivers/r300/r300_screen_buffer.c`

- **Purpose**
  - Buffer resource implementation: creation/destruction, mapping/unmapping, index upload helper.
- **Important symbols/config**
  - `r300_upload_index_buffer`: uploader-backed staging copy with rebased `start`.
  - `r300_buffer_transfer_map`: slab transfer allocation, DISCARD_WHOLE_RESOURCE rename path, unsynchronized read mapping.
  - `r300_buffer_create`: RAM-backed allocations for const buffers/SWTCL, BO-backed otherwise.
  - `r300_resource_destroy`: buffer vs texture teardown and cmask shared resource cleanup.
- **Dependencies**
  - Uploader/util memory/math, winsys buffer/map/reference APIs, context transfer pool.
- **Integration role**
  - Provides robust buffer lifecycle and mapping semantics expected by draw/resource paths.
- **Risks**
  - Rename path must update dependent bindings (`vertex_arrays_dirty`) after BO swap.
  - Mixed RAM/BO storage paths increase edge-case surface for mapping and lifetime bugs.
- **Study notes**
  - Mapping behavior is optimized for read-heavy vertex/index usage; write paths are conservative around GPU hazards.

---

## `sources/graphics/mesa/src/gallium/drivers/r300/r300_screen_buffer.h`

- **Purpose**
  - Public declarations for buffer upload, create/destroy, and transfer map/unmap helpers.
- **Important symbols/config**
  - Function prototypes for `r300_upload_index_buffer`, `r300_resource_destroy`, `r300_buffer_create`, transfer map/unmap.
  - Inline cast helper `r300_buffer`.
- **Dependencies**
  - Pulls screen/context/resource types from corresponding headers.
- **Integration role**
  - Interface boundary used by render/resource modules for buffer operations.
- **Risks**
  - Minimal logic; primary risk is API drift if signatures/types change without synchronized updates.
- **Study notes**
  - Good quick index of buffer-related entrypoints in this driver.

---

## `sources/graphics/mesa/src/gallium/drivers/r300/r300_shader_semantics.h`

- **Purpose**
  - Compact semantic mapping struct for VS/FS linkage bookkeeping (position, colors, generics, fog, wpos, etc.).
- **Important symbols/config**
  - Constants: `ATTR_UNUSED`, `ATTR_COLOR_COUNT`, `ATTR_GENERIC_COUNT`.
  - `struct r300_shader_semantics` fields capture semantic-to-register index mapping.
  - `r300_shader_semantics_reset` initializes all fields to `ATTR_UNUSED` and clears counts.
- **Dependencies**
  - None beyond basic C; consumed by shader compile/link path.
- **Integration role**
  - Simplifies semantic handling versus raw TGSI info structures in r300 shader pipeline.
- **Risks**
  - Fixed generic limit (32) must align with shader/compiler expectations.
  - Incorrect reset/use can propagate stale semantic indices.
- **Study notes**
  - Small but foundational for varying assignment/debugging in shader translation paths.

