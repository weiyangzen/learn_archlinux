# Research: sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_compute_transforms.cpp

Source group: `group-021014-88acea1521b7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/gallium/drivers/d3d12/.clang-format`
- **Purpose:** Local style policy for the D3D12 Gallium driver subtree.
- **Important config:** `ColumnLimit: 120`, `SortIncludes: Never`, custom brace wrapping, mostly non-binpacked args/params, explicit spacing rules, `AlwaysBreakAfterReturnType: TopLevel`.
- **Dependencies/integration:** Inherits parent style (`BasedOnStyle: InheritParentConfig`) then overrides for this folder.
- **Risks:** Mixed formatting expectations across parent/child configs can cause churn in diffs if tooling runs from different roots.
- **Study notes:** If touching many files, run clang-format from repo root and confirm this child config is picked up.

### FILE: `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_batch.cpp`
- **Purpose:** Batch lifecycle and submission path for D3D12 command recording/execution, including per-batch resource/object/query tracking.
- **Important symbols/config:** `d3d12_init_batch`, `d3d12_start_batch`, `d3d12_end_batch`, `d3d12_reset_batch`; BO tracking via `_mesa_hash_table`/`util_dynarray`; pending frees via `d3d12_pending_free_entry`; graphics-only paths guarded by `HAVE_GALLIUM_D3D12_GRAPHICS` and FL11 checks.
- **Dependencies:** `d3d12_context`, `d3d12_fence`, `d3d12_query`, descriptor heaps, residency/state management, Mesa util hash/set/dynarray.
- **Integration role:** Core bridge between higher-level draw/dispatch code and command queue execution; coordinates fence creation, delayed BO destruction, and query suspend/resume.
- **Risks:** Complex ownership paths (local vs shared BO refs) and partial allocation failure handling (`entry` can be null in pending arrays) are error-prone; fence/value ordering bugs could leak or early-free GPU resources.
- **Study notes:** Trace `d3d12_batch_acquire_reference` + `d3d12_end_batch` together; they define BO lifetime semantics.

### FILE: `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_batch.h`
- **Purpose:** Batch data model and public APIs.
- **Important symbols/config:** `struct d3d12_batch` (fence, BO/object/query/sampler tracking, descriptor heaps, error flags, context IDs), `d3d12_sampler_desc_table_key`.
- **Dependencies:** `u_dynarray`, `hash_table`, `pipe/p_state.h`, `d3d12_common.h`.
- **Integration role:** Shared contract used by context, resource, query, and blit paths.
- **Risks:** Struct fields are conditionally used by feature-level/build flags; consumers must respect FL11 and graphics guards.
- **Study notes:** Keep header and `d3d12_batch.cpp` cleanup/reset symmetry in sync.

### FILE: `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_blit.cpp`
- **Purpose:** Implements blit/resolve/copy policy and execution fallback chain.
- **Important symbols/config:** Decision helpers `is_resolve`, `resolve_supported`, `direct_copy_supported`, `resolve_stencil_supported`, `replicate_stencil_supported`; execution paths `blit_resolve`, `util_blit`, `d3d12_direct_copy`, stencil custom NIR shaders.
- **Dependencies:** `util_blitter`, format helpers, resource state transitions, batch reference tracking, NIR builder + `nir_to_dxil` infrastructure.
- **Integration role:** Chooses fastest valid path per blit request while preserving API semantics (predication handling, depth/stencil corner cases).
- **Risks:** Many format/sample/scissor/predication constraints; subtle regressions likely in depth/stencil resolve and y-flip behavior.
- **Study notes:** Read `d3d12_blit` bottom-up by fallback order; that is the behavioral contract.

### FILE: `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_blit.h`
- **Purpose:** Public declarations for blit/copy helpers.
- **Important symbols/config:** `d3d12_context_blit_init`, `d3d12_context_copy_init`, `d3d12_direct_copy`, `create_staging_resource`.
- **Dependencies:** Forward declarations for context/resource/pipe types.
- **Integration role:** Connects context init and implementation files (`blit`, copy/staging logic).
- **Risks:** Minimal; correctness depends on corresponding implementation staying signature-compatible.
- **Study notes:** Useful entry point map for where blit and copy functions are wired.

### FILE: `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_bufmgr.cpp`
- **Purpose:** BO/buffer allocation, mapping, lifetime, residency-linked reclamation, and pb_manager integration.
- **Important symbols/config:** `d3d12_bo_new`, `d3d12_bo_wrap_res`, `d3d12_bo_unreference`; reclaimers `d3d12_screen_reclaim_completed/one`; `pb_vtbl` implementation and `d3d12_bufmgr_create`.
- **Dependencies:** D3D12 resource creation APIs, fence completion values, Mesa pipebuffer manager interfaces, context list for per-context state cleanup.
- **Integration role:** Memory backbone for resources and suballocated buffers; ties GPU completion fences to deferred BO destruction.
- **Risks:** Concurrency around pending-free/residency lists; mapping range math for suballocations; OOM retry loop behavior depends on reclaim progress.
- **Study notes:** Follow `d3d12_pending_free_entry` flow from batch submission to reclaim for memory pressure behavior.

### FILE: `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_bufmgr.h`
- **Purpose:** BO/buffer structs, inline helpers, residency/reference state enums, and bufmgr API.
- **Important symbols/config:** `struct d3d12_bo` (global/local state, masks, tracking metadata), `batch_bo_reference_state`, `d3d12_bo_get_base/get_size/is_suballocated`.
- **Dependencies:** pipebuffer types, atomics/lists, D3D12 common/state headers.
- **Integration role:** Shared low-level resource handle used across batching, state tracking, and buffer APIs.
- **Risks:** Header declaration `d3d12_bo_new(..., uint64_t alignment)` appears inconsistent with `.cpp` definition using `const pb_desc *`; verify repo-wide declarations/call sites.
- **Study notes:** Local context state tables (`local_context_states`, masks) are central to lock-avoidant state tracking.

### FILE: `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_cmd_signature.cpp`
- **Purpose:** Cache and create D3D12 indirect command signatures keyed by draw/dispatch layout.
- **Important symbols/config:** `d3d12_cmd_signature_key`, `create_cmd_signature`, `d3d12_get_cmd_signature`, hash/equality helpers, cache init/destroy.
- **Dependencies:** D3D12 command signature API, Mesa hash table, context/screen device access.
- **Integration role:** Reused by indirect draw/dispatch paths to avoid recreating `ID3D12CommandSignature`.
- **Risks:** Key packing/bitfields must remain stable; wrong key fields can cause invalid indirect argument interpretation.
- **Study notes:** Validate byte stride and root constant setup against argument buffer layout.

### FILE: `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_cmd_signature.h`
- **Purpose:** Key schema and public cache API for command signatures.
- **Important symbols/config:** `struct d3d12_cmd_signature_key` with bitfields, root-constant indices, stride, optional `root_sig`.
- **Dependencies:** Includes `d3d12_context.h`.
- **Integration role:** Contract between indirect execution code and signature cache.
- **Risks:** Struct padding/bitfield layout affects hashing/comparison (memcmp in `.cpp`); avoid ABI-sensitive changes.
- **Study notes:** Any key extension requires coordinated hash/equality behavior update.

### FILE: `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_common.h`
- **Purpose:** Cross-platform D3D12 compatibility layer (Win32/Xbox/C++ ABI differences).
- **Important symbols/config:** Include routing for Xbox vs non-Xbox headers, `IID_PPV_ARGS` remap, `D3D12_HEAP_FLAG_CREATE_NOT_RESIDENT`, helper wrappers (`GetDesc`, `GetCustomHeapProperties`, etc.).
- **Dependencies:** WSL winadapter, DirectX headers, compile-time platform macros.
- **Integration role:** Normalizes API-call style differences so other driver code can stay portable.
- **Risks:** Platform macro misconfiguration can silently change ABI call conventions.
- **Study notes:** This header is foundational; include-order or macro changes have wide blast radius.

### FILE: `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_compiler.cpp`
- **Purpose:** NIR-to-DXIL compilation pipeline plus runtime shader variant selection/caching for graphics and compute.
- **Important symbols/config:** `compile_nir`, `d3d12_fill_shader_key`, `select_shader_variant`, `d3d12_select_shader_variants`, varying cache helpers, many NIR lowering passes, DXIL validation/disassembly debug paths.
- **Dependencies:** NIR core/passes, DXIL backend (`nir_to_dxil`, `dxil_nir_*`), context pipeline state, screen capabilities, Mesa hash/set utilities.
- **Integration role:** Central shader backend logic translating Gallium/NIR state into executable DXIL variants keyed by pipeline/render state.
- **Risks:** Very high complexity; key mismatches or missing lowering conditions can produce subtle rendering or pipeline validation failures; cache key comparisons rely on pointer+content assumptions.
- **Study notes:** Start from `d3d12_select_shader_variants` call graph; then inspect key construction vs NIR transforms stage-by-stage.

### FILE: `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_compiler.h`
- **Purpose:** Declares shader keys, selector/variant structs, varying metadata, and compiler entrypoints.
- **Important symbols/config:** `d3d12_shader_key`, `d3d12_shader`, `d3d12_shader_selector`, GS/TCS variant keys, state-var enums.
- **Dependencies:** D3D12 common, NIR, Gallium pipe/shader info, DXIL sampler lowering types.
- **Integration role:** Shared data contracts between compiler, context state management, and pipeline creation.
- **Risks:** Dense bitfields and fixed-size arrays can drift from implementation assumptions; changes are high-risk for hash/compare logic.
- **Study notes:** Treat this as the schema for variant identity and binding metadata.

### FILE: `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_compute_transforms.cpp`
- **Purpose:** Builds/caches internal compute shaders that transform buffers for indirect draws, stream-output emulation, draw-auto, and query resolve.
- **Important symbols/config:** Builders `get_indirect_draw_base_vertex_transform`, `get_fake_so_buffer_copy_back`, `get_fake_so_buffer_vertex_count`, `get_draw_auto`, `get_query_resolve`; cache via `d3d12_get_compute_transform`; save/restore compute state helpers.
- **Dependencies:** NIR builder, compiler selector creation, query types, state vars from `d3d12_nir_passes`.
- **Integration role:** Supplies utility compute pipelines used internally to emulate/bridge API features that D3D12 doesn’t expose directly.
- **Risks:** Query-resolve path has many type/format/subquery combinations and special cases; easy to break correctness for predicates/timestamps/in-place resolves.
- **Study notes:** Validate transform key fields against each shader’s assumed buffer layout and state var usage.

### FILE: `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_compute_transforms.h`
- **Purpose:** Declares compute-transform types, key union schema, cache API, and state save/restore struct.
- **Important symbols/config:** `enum class d3d12_compute_transform_type`, `d3d12_compute_transform_key`, `d3d12_compute_transform_save_restore`.
- **Dependencies:** `d3d12_context.h`, `d3d12_compiler.h`.
- **Integration role:** Stable interface used by query/indirect/SO emulation code to request internal transform shaders.
- **Risks:** Union packing and bitfields must match hashing/memcpy usage in cache code.
- **Study notes:** Key is treated as raw bytes for hash/equality; zero-init discipline is important.

### FILE: `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_context.h`
- **Purpose:** Primary context definition and API surface for D3D12 Gallium backend.
- **Important symbols/config:** Dirty-flag enums (`D3D12_DIRTY_*`, `D3D12_SHADER_DIRTY_*`), `struct d3d12_context` (batches, cmdlists, caches, bindings, shader stages, predication, uploaders, etc.), transition flags/API.
- **Dependencies:** Almost all D3D12 driver subsystems (batch, descriptor pool, pipeline state, buffers/resources, threading, util containers).
- **Integration role:** Shared state hub across drawing, dispatch, barriers, compilation, resource transitions, and video/priority extensions.
- **Risks:** Large mutable state surface; ordering bugs across dirty flags, resource transitions, and batch switching can be hard to diagnose.
- **Study notes:** For behavior tracing, pair this header with `d3d12_context_common.cpp` lifecycle and with draw/compute submission paths.

### FILE: `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_context_common.cpp`
- **Purpose:** Context lifecycle, flushing/sync, barriers, queue-priority hooks, and context creation wiring.
- **Important symbols/config:** `d3d12_context_create/destroy`, `d3d12_flush_cmdlist`, `d3d12_flush`, `d3d12_memory_barrier`, `d3d12_texture_barrier`, queue priority manager functions, conditional graphics/video initialization.
- **Dependencies:** Batch module, compiler/caches, query/resource/root signature subsystems, util blitter/upload/primconvert/threaded context, screen/device/fence.
- **Integration role:** Central orchestrator that initializes all per-context subsystems and defines teardown order; also maps Gallium flush/barrier semantics to D3D12 commands.
- **Risks:** Early-return error paths in create/destroy can leak partially initialized resources; barrier semantics (especially pending memory barrier/UAV barriers) are subtle and easy to regress.
- **Study notes:** Destruction order comments are meaningful (`blitter` before batch teardown, batch before state objects); preserve ordering when modifying init/teardown.

