# Research: sources/graphics/mesa/src/gallium/drivers/iris/iris_state.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/gallium/drivers/iris/iris_state.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/gallium/drivers/iris/iris_state.c/chunk-fa1740a39690-00001-of-00002_research.md` |
| 2 | 262144-403364 | `Docs/researches/chunks/sources/graphics/mesa/src/gallium/drivers/iris/iris_state.c/chunk-fa1740a39690-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-fa1740a39690-00001-of-00002`

## Research Notes — `iris_state.c` (chunk `0-262144`)

### Purpose
This chunk is the core of Iris render/compute state orchestration in Gallium: it translates Gallium API state into Intel command packets, tracks dirty state, uploads GPU state blocks, and prepares per-draw/per-dispatch bindings.

### Important symbols and configuration
- `pipe_asserts()`: compile-time enum compatibility checks between Gallium and HW packet enums.
- Translation helpers: `translate_*` functions for primitive, compare, cull/fill, wrap/filter modes.
- State upload helpers: `upload_state`, `stream_state`, `emit_state`.
- Cache/flush control around SBA and pipeline changes:
  - `flush_before_state_base_change`, `flush_after_state_base_change`
  - `emit_pipeline_select`, `init_state_base_address`
- MMIO/MI helpers: `iris_load_register_*`, `iris_store_register_*`, `iris_copy_mem_mem`.
- Context init paths:
  - `iris_init_render_context`
  - `iris_init_compute_context`
  - `iris_init_copy_context`
  - plus `iris_init_common_context`, `iris_emit_l3_config`, `emit_urb_config`.
- CSO structs and hooks implemented here:
  - Blend (`iris_blend_state`, `iris_create/bind_blend_state`)
  - ZSA (`iris_depth_stencil_alpha_state`, `iris_create/bind_zsa_state`)
  - Rasterizer (`iris_rasterizer_state`, `iris_create/bind_rasterizer_state`)
  - Sampler/sampler-view/image/surface/buffer bindings
  - Vertex buffers/elements
  - Stream output targets
  - Framebuffer state
  - Constant buffers, SSBOs, global bindings, tess/clip/stipple/scissor/sample-mask/stencil-ref/viewport.
- Shader-derived command encoding:
  - `iris_store_{vs,tcs,tes,gs,fs,cs}_state`
  - `iris_store_derived_program_state`
- Binding table/pinning path:
  - `iris_populate_binding_table`, `use_surface`, `use_sampler_view`, `use_image`, `use_ubo_ssbo`
  - restore paths for saved BOs across batches.
- Conditional HW config is extensive via `#if GFX_VER...` and many workaround IDs (`Wa_*`).

### Dependencies
- Gallium/pipe APIs (`pipe_context` hooks, resources/views/state objects).
- Intel ISL + device info (`isl_*`, aux usage, surface layout/fill).
- Iris internals (`iris_batch`, `iris_context`, `iris_resource`, binder/memzones).
- Intel compiler metadata (`brw/elk` shader prog data, VUE maps, FS setup).
- Uploader and BO residency/pinning infrastructure.

### Integration role
- Acts as the main state bridge between frontend Gallium state changes and backend command emission.
- Uses a CSO create/bind model plus dirty-bit tracking to minimize draw-time overhead.
- Integrates with shader variants/keys and binding-table layout to ensure matching surface/sampler/UBO/SSBO/image wiring.
- Handles cross-batch context restore requirements by re-pinning BOs even when state packets are not re-emitted.

### Risks and sharp edges
- Heavy generation/workaround branching increases regression risk when touching shared paths.
- Flush/invalidate sequencing is critical; ordering mistakes can cause hangs or stale state use.
- Aux/clear-color synchronization is subtle (generation-specific handling, dynamic updates).
- Surface-state address patching assumes fixed layout/alignment invariants.
- Binding-table population depends on shader BT metadata consistency; mismatch can break resource indexing.
- Many non-pipelined commands are intentionally minimized; accidental extra emissions can hurt performance or violate WA assumptions.

### Study notes
- Follow lifecycle: `create_*_state` → `bind_*_state` dirty flags → `iris_upload_dirty_render_state` emission.
- Track how `stage_dirty` vs `dirty` propagate to packet emission and BO pinning.
- Focus on binder/SBA interplay (`iris_update_binder_address`) and aux-map invalidation for Gen12+.
- This chunk ends mid-function (`iris_upload_dirty_render_state`), so final draw-state emission logic and remaining hooks are in the next chunk.

### Chunk 2: `chunk-fa1740a39690-00002-of-00002`

### `sources/graphics/mesa/src/gallium/drivers/iris/iris_state.c` (chunk `fa1740a39690-00002-of-00002`)

**Purpose (this chunk’s role)**  
This chunk is the core command-stream emission path for Iris render/compute on Intel GPUs, plus teardown/init plumbing. It handles:
- Late dynamic state programming for draws (blend/depth/stencil/scissor/VF/VFG/streamout/etc.)
- Direct draw, indirect draw, and shader-generated indirect draw submission
- Compute dispatch emission (`COMPUTE_WALKER` / `GPGPU_WALKER` / `EXECUTE_INDIRECT_DISPATCH`)
- PIPE_CONTROL emission with extensive platform workarounds and coherency bookkeeping
- Context/screen vtable wiring and state lifetime management

**Important symbols / configuration**
- Dirty tracking:
  - `ice->state.dirty` (`IRIS_DIRTY_*`) for fixed-function/render state
  - `ice->state.stage_dirty` (`IRIS_STAGE_DIRTY_*`) for shader-stage state
- Platform gates:
  - `GFX_VER`, `GFX_VERx10` conditionals split behavior across generations
  - Many `intel_needs_workaround(..., <WA_ID>)` paths
- Key emission helpers:
  - `iris_emit_cmd`, `iris_pack_command`, `iris_emit_merge`, `iris_batch_emit`
  - `iris_emit_raw_pipe_control()` for low-level synchronization packet generation
- Draw/dispatch entrypoints:
  - `iris_upload_render_state()`
  - `iris_upload_indirect_render_state()` (gfx12.5+ execute-indirect path)
  - `iris_upload_indirect_shader_render_state()` (ring-buffer generation path)
  - `iris_upload_compute_state()`
- Initialization hooks:
  - `genX(init_screen_state)` fills `screen->vtbl`
  - `genX(init_state)` fills Gallium `pipe_context` callbacks

**Dependencies visible in this chunk**
- Gallium interfaces: `pipe_context`, `pipe_draw_info`, `pipe_grid_info`, `pipe_framebuffer_state`
- Intel/Mesa internals:
  - Shader metadata (`brw_fs_prog_data`, `iris_cs_data`, `intel_cs_dispatch_info`)
  - MI builder (`mi_builder_*`) for register/memory programming
  - Resource/BO tracking (`iris_use_pinned_bo`, `iris_emit_buffer_barrier_for`)
  - Utrace/trace instrumentation (`trace_intel_*`, `iris_measure_snapshot`)
- GenXML command packets (`3DSTATE_*`, `PIPE_CONTROL`, `MI_*`, walker commands)

**Integration role in driver flow**
- This code sits between high-level draw/dispatch calls and hardware command buffers.
- It converts API state changes into minimal command updates via dirty-bit filtering.
- It ensures required cache/barrier semantics before/after draws/dispatches.
- It binds platform-specific behavior behind vtables so per-gen compiled variants can plug into common Iris logic.

**Key risks / fragility points**
- **Workaround density:** Large number of WA conditionals increases regression risk when changing ordering or flags.
- **Synchronization correctness:** `iris_emit_raw_pipe_control()` mutates/augments flags; subtle ordering mistakes can create data hazards or hangs.
- **State merge correctness:** Dynamic packet merge (`iris_emit_merge`) can accidentally preserve stale fields if base packets or masks drift.
- **Address rebinding path:** `iris_rebind_buffer()` updates cached surface/VB/SO addresses in-place; missed dirty propagation can produce use-after-move GPU faults.
- **Indirect draw predicate logic:** Multiple predicate modes and draw-count handling paths are easy to desynchronize with API expectations.
- **Generation split:** Compute/render paths diverge significantly for `>=125` vs older gens; bug fixes may need dual implementation.

**Study notes**
- Start by tracing call chains:
  1. `iris_draw_vbo` -> `iris_upload_render_state` (or indirect variants)
  2. `iris_launch_grid` -> `iris_upload_compute_state`
- Build a map of `IRIS_DIRTY_*` / `IRIS_STAGE_DIRTY_*` to emitted packets.
- Read `iris_emit_raw_pipe_control()` with a “flag transformation timeline” (input flags -> WA-added flags -> emitted flags).
- Track where `contains_draw`, `contains_draw_with_next_seqno`, and binder pinning influence batch lifetime behavior.
- For correctness reviews, focus first on: streamout WA blocks, VF cache invalidate logic, and indirect generation/jump loop logic.
