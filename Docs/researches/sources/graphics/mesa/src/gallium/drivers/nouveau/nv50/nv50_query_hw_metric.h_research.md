# Research: sources/graphics/mesa/src/gallium/drivers/nouveau/nv50/nv50_query_hw_metric.h

Source group: `group-021084-640f403ec71c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/drivers/nouveau/nv50/nv50_miptree.c`
**Purpose:** NV50 texture resource (miptree) allocation/layout, import/export handles, and surface offset computation.  
**Important symbols/config:** `nv50_tex_choose_tile_dims*`, `nv50_mt_choose_storage_type`, `nv50_miptree_init_layout_{linear,video,tiled}`, `nv50_miptree_create/from_handle/get_handle`, `nv50_mt_zslice_offset`, `nv50_miptree_surface_new`. Key flags: `NOUVEAU_RESOURCE_FLAG_LINEAR`, `NV50_RESOURCE_FLAG_VIDEO/NOALLOC`, `PIPE_BIND_*`.  
**Dependencies:** Gallium `pipe_resource/surface`, util format/block helpers, Nouveau BO/fence APIs, tile macros from `nv50_resource.h`.  
**Integration role:** Central backing-store policy for NV50 textures; feeds framebuffer binding, sampler views, sharing/memobj paths, and BO allocation domains.  
**Risks:** Hardcoded memtype/tile constants; limited import support (2D, non-mipped); subtle multisample/array/3D layout interactions; cursor/scanout linear constraints easy to regress.  
**Study notes:** Trace `templ -> memtype -> layout -> bo_config`; verify 3D z-slice math and layer stride usage in render-target setup.

## `sources/graphics/mesa/src/gallium/drivers/nouveau/nv50/nv50_program.c`
**Purpose:** Shader translation metadata wiring, varying slot assignment, stream-output map creation, code upload/relocation/fixups, and teardown.  
**Important symbols/config:** `nv50_{vert,frag}prog_assign_slots`, `nv50_program_translate`, `nv50_program_upload_code`, `nv50_program_destroy`, `nv50_program_create_strmout_state`. Uses NV50 AUX CB offsets and per-stage code heaps.  
**Dependencies:** NIR clone, `nv50_ir_generate_code`, Nouveau heap allocator, TLS reallocator (`nv50_tls_realloc`), push upload helper (`nv50_sifc_linear_u8`).  
**Integration role:** Bridge between Gallium/NIR shader objects and GPU-executable code/state registers.  
**Risks:** Heap-evict-all fallback on code-space pressure can cause churn; slot mapping correctness is fragile (semantics/order assumptions); compute uses FP code segment special case.  
**Study notes:** Follow `translate -> info_out -> program fields -> validate paths`; inspect how `fp.fixups` depend on runtime rasterizer/alpha-test bits.

## `sources/graphics/mesa/src/gallium/drivers/nouveau/nv50/nv50_program.h`
**Purpose:** Core program/varying/state structures shared across compile/upload/validation.  
**Important symbols/config:** `struct nv50_program` (VP/FP/GP/CP substate, code metadata, relocs/fixups, SO state), `nv50_varying`, `nv50_gmem_state`.  
**Dependencies:** Gallium shader/SO types, screen constant `NV50_MAX_GLOBALS`.  
**Integration role:** Contract between state creation (`nv50_state.c`), compiler output (`nv50_program.c`), and bind-time validation (`nv50_shader_state.c`).  
**Risks:** Fixed-size varying arrays (`in/out[16]`) and bitfields rely on compiler-side limits remaining compatible.  
**Study notes:** Keep field-level map of which function writes each sub-struct (`vp/fp/gp/cp`).

## `sources/graphics/mesa/src/gallium/drivers/nouveau/nv50/nv50_push.c`
**Purpose:** CPU-side fallback/immediate vertex emission path via pushbuf (`VERTEX_DATA`) for indexed/non-indexed draws.  
**Important symbols/config:** `push_context`, `emit_vertices_{seq,i08,i16,i32}`, primitive-restart scanners, `nv50_push_vbo`. `ctx.need_vertex_id` logic for NV84+ with small attrib count.  
**Dependencies:** `translate` module for vertex format conversion, mapped VB/IB resources, NV50/NV84 draw methods.  
**Integration role:** Draw submission helper when using push path rather than pure hardware indexed draws.  
**Risks:** Primitive-restart chunking and `VERTEX_ID_BASE` updates are correctness-sensitive; per-vertex packets when vertex ID needed may hurt performance.  
**Study notes:** Compare behavior with regular draw path; verify index-bias application and restart marker emission.

## `sources/graphics/mesa/src/gallium/drivers/nouveau/nv50/nv50_query.c`
**Purpose:** Pipe query frontend dispatch and render-condition programming.  
**Important symbols/config:** `nv50_create/destroy/begin/end/get_query_result`, `nv50_render_condition`, query group info functions.  
**Dependencies:** Generic `nv50_query` vtable and `nv50_hw_query` implementation; pushbuf condition registers on 3D/2D subchannels.  
**Integration role:** Exposes Gallium query API and conditional rendering control to upper layers.  
**Risks:** Predicate behavior depends on wait-mode and query state; non-predicate types in render_condition assert path.  
**Study notes:** Read with `nv50_query_hw.c` to understand READY/WAIT transitions.

## `sources/graphics/mesa/src/gallium/drivers/nouveau/nv50/nv50_query.h`
**Purpose:** Base query interface types and function table.  
**Important symbols/config:** `struct nv50_query_funcs`, `struct nv50_query`, group IDs (`NV50_HW_SM_QUERY_GROUP`, `NV50_HW_METRIC_QUERY_GROUP`).  
**Dependencies:** Pipe query types and nouveau context types.  
**Integration role:** Polymorphic base for HW, SM-counter, and metric query implementations.  
**Risks:** Minimal; correctness depends on implementations honoring function contract.  
**Study notes:** Good entry point before reading `*_hw*` files.

## `sources/graphics/mesa/src/gallium/drivers/nouveau/nv50/nv50_query_hw.c`
**Purpose:** Main hardware query backend (allocation, begin/end/get-result, driver-query enumeration, pushbuf submission helpers).  
**Important symbols/config:** `nv50_hw_query_allocate`, `nv50_hw_{begin,end,get}_query`, `nv50_hw_create_query`, `nv84_hw_query_fifo_wait`; states `READY/ACTIVE/ENDED/FLUSHED`; rotate logic for occlusion predicates.  
**Dependencies:** Nouveau MM/BO/fence APIs, query method constants, optional delegation to SM/metric query funcs.  
**Integration role:** Implements standard Gallium query types and utilities consumed by stream-output resume path.  
**Risks:** Shared-channel caveat noted in file; manual result layout offsets per query type are brittle; mixed 32/64-bit completion handling.  
**Study notes:** Build a per-query-type table of start/end writes and result decode offsets.

## `sources/graphics/mesa/src/gallium/drivers/nouveau/nv50/nv50_query_hw.h`
**Purpose:** HW-query structs/constants/prototypes.  
**Important symbols/config:** `struct nv50_hw_query` fields (`data`, `sequence`, `bo`, `mm`, `fence`, `rotate`, `is64bit`), custom query ID `NVA0_HW_QUERY_STREAM_OUTPUT_BUFFER_OFFSET`.  
**Dependencies:** Nouveau fence/MM and base query header.  
**Integration role:** Shared ABI between core HW query and specialized SM/metric query code.  
**Risks:** State/sequence semantics are implicit; misuse can deadlock or return stale results.  
**Study notes:** Track who owns `hq->funcs` and who calls base vs specialized hooks.

## `sources/graphics/mesa/src/gallium/drivers/nouveau/nv50/nv50_query_hw_metric.c`
**Purpose:** Derived performance metrics built from multiple SM counter queries.  
**Important symbols/config:** Metric list currently only `"metric-branch_efficiency"`; cfg maps metric to two SM queries; result formula in `sm11_hw_metric_calc_result`.  
**Dependencies:** SM query creator/result paths.  
**Integration role:** Higher-level developer-facing metrics under driver-specific query group.  
**Risks:** Very limited metric coverage; integer cast of percentage can lose precision; relies on underlying SM query availability.  
**Study notes:** Extend by adding cfg entries + formula + name; keep group IDs consistent.

## `sources/graphics/mesa/src/gallium/drivers/nouveau/nv50/nv50_query_hw_metric.h`
**Purpose:** Metric-query IDs/structs/prototypes.  
**Important symbols/config:** ID base `PIPE_QUERY_DRIVER_SPECIFIC + 1024`, `NV50_HW_METRIC_QUERY_*` enum/count.  
**Dependencies:** `nv50_query_hw.h`.  
**Integration role:** Public contract for metric query creation/enumeration.  
**Risks:** Query ID spacing must avoid collisions with other driver-specific ranges.  
**Study notes:** Check all callers use `NV50_HW_METRIC_QUERY(i)` helpers, not raw numbers.

## `sources/graphics/mesa/src/gallium/drivers/nouveau/nv50/nv50_query_hw_sm.c`
**Purpose:** Low-level NV84+ MP/SM performance counter queries and readback via helper compute program.  
**Important symbols/config:** Counter names/config tables (`sm11_hw_sm_queries`), embedded code blob `nv50_read_hw_sm_counters_code`, begin/end/get-result funcs, slot allocator (`screen->pm.mp_counter[4]`).  
**Dependencies:** Compute engine setup, CP push methods, per-screen PM state, BO mapping.  
**Integration role:** Foundation for raw SM counters and metric queries.  
**Risks:** Counter-slot contention (`max 4`), approximate scaling across TPs (explicitly inaccurate), hardcoded microcode blob and register encodings.  
**Study notes:** Understand end-query flow: disable counters -> dispatch compute reader -> restore active counters.

## `sources/graphics/mesa/src/gallium/drivers/nouveau/nv50/nv50_query_hw_sm.h`
**Purpose:** SM query IDs and struct wrapper for counter-slot bookkeeping.  
**Important symbols/config:** `NV50_HW_SM_QUERY(i)` range, enum list (`BRANCH`, `DIVERGENT_BRANCH`, etc.).  
**Dependencies:** Base HW query header.  
**Integration role:** Shared definitions for creation and driver-query enumeration.  
**Risks:** Enum/order tied to name/config tables in `.c`.  
**Study notes:** Keep enum and `nv50_hw_sm_query_names` synchronized.

## `sources/graphics/mesa/src/gallium/drivers/nouveau/nv50/nv50_resource.c`
**Purpose:** Resource/surface/memobj entry points wiring for screen/context APIs.  
**Important symbols/config:** `nv50_resource_create/destroy/from_handle`, `nv50_framebuffer_init`, `nv50_memobj_*`, `nv50_resource_from_memobj`, `nv50_init_resource_functions`.  
**Dependencies:** nouveau buffer helpers, miptree functions, Gallium framebuffer/memobj interfaces.  
**Integration role:** Connects generic Gallium resource operations to NV50-specific miptree path.  
**Risks:** memobj destroy uses `free` on handle/bo fields directly; import-from-memobj path limited and does not set all metadata (e.g., pitch) in this file.  
**Study notes:** Cross-check ownership/lifetime assumptions with winsys memobj APIs.

## `sources/graphics/mesa/src/gallium/drivers/nouveau/nv50/nv50_resource.h`
**Purpose:** NV50 resource/tile macros, miptree/surface structs, and API declarations.  
**Important symbols/config:** Tile geometry macros (`NV50_TILE_SHIFT/SIZE*`), `NV50_RESOURCE_FLAG_VIDEO/NOALLOC`, `struct nv50_miptree`, `struct nv50_surface`, memobj struct.  
**Dependencies:** Nouveau winsys/buffer headers and Gallium transfer types.  
**Integration role:** Shared resource ABI across allocation, transfers, framebuffer, texture view logic.  
**Risks:** Tile macro semantics are foundational; incorrect use propagates into offsets/strides everywhere.  
**Study notes:** Treat this as reference for any tile-mode arithmetic in NV50 code.

## `sources/graphics/mesa/src/gallium/drivers/nouveau/nv50/nv50_screen.c`
**Purpose:** Screen/device initialization, capability reporting, global HW context setup, code/TLS/stack BO management, teardown.  
**Important symbols/config:** `nv50_screen_create/destroy`, `nv50_screen_init_hwctx`, `nv50_tls_alloc/realloc`, format support function, caps init functions. Class selection by chipset (`NV50/NV84/NVA*`).  
**Dependencies:** DRM/Nouveau object creation, heaps/BOs, shader compiler options, blitter, video setup, compute setup.  
**Integration role:** Root bring-up for NV50 Gallium driver; supplies all `pipe_screen` hooks and resident GPU objects.  
**Risks:** Many hardcoded limits and method sequences; failure-path cleanup is complex; TLS sizing tied to heuristics and VRAM fraction.  
**Study notes:** Map initialization phases (objects -> BOs -> HWctx push -> caps) for debugging startup failures.

## `sources/graphics/mesa/src/gallium/drivers/nouveau/nv50/nv50_screen.h`
**Purpose:** Screen-level state/layout definitions and shared constants.  
**Important symbols/config:** `struct nv50_screen` (code heaps, PM state, TIC/TSC pools, locks, BOs), limits (`NV50_MAX_GLOBALS`, viewports, constbuf count), `nv50_graph_state`.  
**Dependencies:** nouveau core structs, stateobj headers.  
**Integration role:** Global state container referenced by context, query, shader, and resource modules.  
**Risks:** Cross-module mutable state (e.g., `cur_ctx`, PM slots) needs strict lock discipline.  
**Study notes:** Use this as index of what is per-screen vs per-context.

## `sources/graphics/mesa/src/gallium/drivers/nouveau/nv50/nv50_shader_state.c`
**Purpose:** Shader/constbuf validation and inter-stage linkage programming at draw/dispatch time.  
**Important symbols/config:** `nv50_constbufs_validate`, `nv50_{vert,frag,gmty,comp}prog_validate`, `nv50_fp_linkage_validate`, `nv50_gp_linkage_validate`, `nv50_stream_output_validate`, sprite coord validation.  
**Dependencies:** Program upload/translate, query helpers for SO resume, pushbuf methods, rasterizer/zsa state.  
**Integration role:** Converts compiled program metadata into concrete NV50 register programming and resource bindings each validation cycle.  
**Risks:** Linkage map generation is intricate (semantic matching, masks, two-sided colors, clip/cull); alpha-test recompilation/reupload behavior can thrash.  
**Study notes:** Trace one pipeline bind sequence to see order dependency: program validate -> linkage -> derived RS -> stream output.

## `sources/graphics/mesa/src/gallium/drivers/nouveau/nv50/nv50_state.c`
**Purpose:** Creation/bind/update of Gallium CSOs and dynamic pipeline state; shader state object creation; texture/sampler/image/buffer/global bindings.  
**Important symbols/config:** CSO creators (`blend/rasterizer/zsa`), sampler/TIC/TSC handling, `nv50_sp_state_create`, `nv50_set_constant_buffer`, SO target management, compute image/buffer/global binding paths.  
**Dependencies:** TGSI->NIR conversion, format tables, buffer contexts, query hooks (SO offset on NVA0+), many NV50 register enums.  
**Integration role:** Main state-management front-end for `pipe_context`; sets dirty bits consumed by validate atoms.  
**Risks:** Many feature caveats documented at top; coherent-resource tracking bitmasks and bufctx resets are easy regression points; compute-only paths silently ignore non-CP shader stages for images/buffers.  
**Study notes:** Pair this file with `nv50_state_validate.c` to connect “set/bind” calls to actual hardware emission.

## `sources/graphics/mesa/src/gallium/drivers/nouveau/nv50/nv50_state_validate.c`
**Purpose:** Dirty-bit driven validation/emission engine for 3D state atoms.  
**Important symbols/config:** `validate_list_3d`, `nv50_state_validate`, `nv50_state_validate_3d`, per-atom validators (`fb`, `scissor`, `viewport`, `clip`, etc.), context-switch restore logic.  
**Dependencies:** All state/shader/resource modules; pushbuf/bufctx fencing.  
**Integration role:** Central scheduler that orders state emission and synchronization before draws.  
**Risks:** Atom ordering is correctness-critical (e.g., framebuffer before derived alpha-test fix); context switch copies cached state between contexts and can hide stale assumptions.  
**Study notes:** Study `validate_list_3d` ordering as the authoritative pipeline state dependency graph.

## `sources/graphics/mesa/src/gallium/drivers/nouveau/nv50/nv50_stateobj.h`
**Purpose:** Definitions for NV50 state object payloads and helper macros for prebuilt command streams.  
**Important symbols/config:** `SB_BEGIN_3D/SB_DATA`, CSO structs with fixed `state[]` arrays, vertex/SO target structs, compile-time `NV50_SCISSORS_CLIPPING`.  
**Dependencies:** Gallium state structs, texture stateobj header, `translate`.  
**Integration role:** Memory layout used by state creation code to store command packets for fast bind-time replay.  
**Risks:** Fixed array capacities require creators to stay within bounds (`assert(so->size <= ARRAY_SIZE)` safeguards but runtime abort in debug).  
**Study notes:** Useful for understanding command-buffer precomputation strategy.

## `sources/graphics/mesa/src/gallium/drivers/nouveau/nv50/nv50_stateobj_tex.h`
**Purpose:** Texture sampler/view state object wrappers (TSC/TIC entries).  
**Important symbols/config:** `struct nv50_tsc_entry`, `struct nv50_tic_entry`, inline cast helpers.  
**Dependencies:** Gallium sampler view/state definitions.  
**Integration role:** Shared object format between sampler/view creation and TIC/TSC allocation/validation code.  
**Risks:** `id` lifecycle and lock/unlock behavior must match screen allocator logic to avoid leaks/stale slots.  
**Study notes:** Minimal header; read with sampler creation/validation in `nv50_state.c` and texture validate code elsewhere.

