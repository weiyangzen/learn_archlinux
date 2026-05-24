# Research: sources/graphics/mesa/src/gallium/frontends/lavapipe/nir/lvp_nir_lower_cooperative_matrix.c

Source group: `group-021186-9f6c90daf9e4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/frontends/lavapipe/nir/lvp_nir.h`
- **Purpose:** Central NIR-facing API header for Lavapipe frontend lowering/optimization passes, plus shared ray traversal interfaces.
- **Important symbols/configuration:** `lvp_build_ray_traversal`, traversal structs (`lvp_ray_traversal_args`, `lvp_ray_traversal_vars`, `lvp_ray_flags`), intersection callback typedefs, pass entry points (`lvp_lower_exec_graph`, `lvp_nir_lower_ray_queries`, `lvp_nir_lower_cooperative_matrix`, etc.).
- **Dependencies:** NIR core (`nir.h`, `nir_builder.h`), Lavapipe pipeline/device/layout types, Vulkan robustness state type.
- **Integration role:** Defines contracts between multiple lowering passes and shared ray-tracing helper implementation (`lvp_nir_ray_tracing.c`).
- **Risks:** Callback/data contracts are pointer-heavy and loosely typed (`void *data`), so pass consumers must keep struct layouts and lifetime assumptions consistent.
- **Study notes:** Read this first to map cross-file responsibilities and which passes can mutate shader IR.

## `sources/graphics/mesa/src/gallium/frontends/lavapipe/nir/lvp_nir_lower_cooperative_matrix.c`
- **Purpose:** Lowers cooperative matrix NIR intrinsics/calls into Lavapipe-friendly vector/scalar operations.
- **Important symbols/configuration:** `CMAT_LEN = lp_native_vector_width / 32`, `MAX_CMAT_LEN`, `remap_matrix_type`, many `lower_cmat_*` handlers, entry `lvp_nir_lower_cooperative_matrix`.
- **Dependencies:** NIR intrinsic/cmat-call infrastructure, GLSL cmat type metadata (`glsl_cmat_description`), subgroup ops (`nir_shuffle`, `nir_read_invocation`, reductions).
- **Integration role:** Runs only when `shader->info.cs.has_cooperative_matrix`; rewrites types and instructions so backend sees standard vector operations.
- **Risks:** Assumes hardware vector width mapping is valid; many lane/subgroup-sensitive transforms can regress if subgroup size semantics differ. Integer signedness paths in `lower_cmat_muladd` are subtle.
- **Study notes:** Trace in order: type remap -> per-intrinsic lowering -> per-call lowering -> cleanup/progress propagation.

## `sources/graphics/mesa/src/gallium/frontends/lavapipe/nir/lvp_nir_lower_exec_graph.c`
- **Purpose:** Lowers execution graph/node payload abstractions to concrete global-memory + SSBO protocol.
- **Important symbols/configuration:** Macros `lvp_load_internal_field`/`lvp_store_internal_field`, `lvp_lower_node_payload_deref`, `lvp_build_initialize_node_payloads`, entry `lvp_lower_exec_graph`.
- **Dependencies:** `lvp_exec_graph_internal_data` / `lvp_exec_graph_shader_output` layout offsets, NIR variable mode rewriting, explicit IO lowering.
- **Integration role:** Converts node payload variable modes/intrinsics so shaders interact with Lavapipe runtime-managed payload buffers.
- **Risks:** Strong dependence on C struct offsets/shared ABI; mismatches break payload addressing. Some intrinsics are hardcoded (`finalize_incoming... -> true`, coalesced count -> `1`), so semantic drift is possible if spec/runtime evolves.
- **Study notes:** Verify payload address derivation for `SCOPE_INVOCATION` vs `SCOPE_WORKGROUP`.

## `sources/graphics/mesa/src/gallium/frontends/lavapipe/nir/lvp_nir_lower_input_attachments.c`
- **Purpose:** Rewrites subpass input image loads into coordinate-based arrayed image accesses.
- **Important symbols/configuration:** `load_frag_coord`, `try_lower_input_load`, `use_fragcoord_sysval`, enforced `origin_upper_left`.
- **Dependencies:** Fragment-stage NIR image intrinsics, `VARYING_SLOT_POS`, view index system value.
- **Integration role:** Bridges Vulkan input-attachment semantics to image load coordinates expected by Lavapipe.
- **Risks:** Depends on frag coord conventions and integer conversion; incorrect origin/layer assumptions cause shifted reads.
- **Study notes:** Focus on coord assembly: `pos = ivec2(fragCoord) + offset`, then `vec4(x,y,layer,0)` with image marked arrayed.

## `sources/graphics/mesa/src/gallium/frontends/lavapipe/nir/lvp_nir_lower_pipeline_layout.c`
- **Purpose:** Lowers Vulkan resource-indexing/deref-based access into concrete descriptor addresses/handles.
- **Important symbols/configuration:** `lower_vri_intrin_*`, `vulkan_resource_from_deref`, `lower_buffer`, `lower_accel_struct`, `lower_image_intrinsic`, `lower_push_constant`, entry `lvp_lower_pipeline_layout`.
- **Dependencies:** Lavapipe descriptor layout (`lvp_pipeline_layout`, `lvp_descriptor_set_binding_layout`, `lp_descriptor`), NIR vulkan-resource intrinsics, descriptor base-address loaders.
- **Integration role:** Core descriptor plumbing pass connecting high-level NIR resource references to runtime descriptor memory model.
- **Risks:** Inline uniform block handling relies on `nir_chase_binding` success; variable-pointer cases are intentionally unsupported. Plane indexing and array index flattening must stay consistent with descriptor stride rules.
- **Study notes:** Examine two-phase pass usage: pre-pass for inline uniform UBO rewriting, then broad instruction pass for all resource forms.

## `sources/graphics/mesa/src/gallium/frontends/lavapipe/nir/lvp_nir_lower_ray_queries.c`
- **Purpose:** Lowers NIR ray query intrinsics into explicit state variables plus calls into generic traversal builder.
- **Important symbols/configuration:** `rq_variable` abstraction, `ray_query_vars` state packs (`closest`, `candidate`, traversal vars), handlers `lower_rq_*`, traversal callbacks (`handle_candidate_aabb/triangle`), entry `lvp_nir_lower_ray_queries`.
- **Dependencies:** Shared ray-tracing helpers (`lvp_build_ray_traversal`, `lvp_load_wto_matrix`, `lvp_load_vertex_position`), SPIR-V ray flags, BVH node structs/constants.
- **Integration role:** Implements Vulkan ray query behavior in software by materializing query object state in shader temps and driving iterative traversal.
- **Risks:** High state complexity; correctness depends on consistent committed/candidate transitions, terminate-on-first-hit handling, and array-indexed query variable logic.
- **Study notes:** Follow lifecycle: `rq_initialize` -> repeated `rq_proceed`/candidate updates -> confirm/generate/terminate -> load queries.

## `sources/graphics/mesa/src/gallium/frontends/lavapipe/nir/lvp_nir_lower_sparse_residency.c`
- **Purpose:** Replaces sparse residency helper intrinsics with simple boolean/bitwise expressions.
- **Important symbols/configuration:** `pass` handler for `nir_intrinsic_sparse_residency_code_and` and `nir_intrinsic_is_sparse_texels_resident`, entry `lvp_nir_lower_sparse_residency`.
- **Dependencies:** NIR intrinsic rewrite pass.
- **Integration role:** Simplifies sparse residency operations early, reducing backend special cases.
- **Risks:** Minimal; semantic correctness hinges on expected “nonzero means resident” convention.
- **Study notes:** Small and self-contained; good first pass to validate NIR pass plumbing patterns.

## `sources/graphics/mesa/src/gallium/frontends/lavapipe/nir/lvp_nir_opt_robustness.c`
- **Purpose:** Sets `ACCESS_IN_BOUNDS` on buffer intrinsics when robustness behavior is disabled and null descriptors are unsupported.
- **Important symbols/configuration:** `struct state { device, robustness }`, intrinsic switch over UBO/SSBO ops, entry `lvp_nir_opt_robustness`.
- **Dependencies:** Vulkan robustness feature/state (`vk_pipeline_robustness_state`, `nullDescriptor` feature), NIR access flags.
- **Integration role:** Optimization hint pass informing later stages that bounds checks are unnecessary for selected resources.
- **Risks:** Must match Vulkan feature/pipeline robustness configuration exactly; incorrect flagging can hide required bounds handling.
- **Study notes:** This pass mutates metadata, not values; inspect where backend consumes `ACCESS_IN_BOUNDS`.

## `sources/graphics/mesa/src/gallium/frontends/lavapipe/nir/lvp_nir_ray_tracing.c`
- **Purpose:** Shared software BVH traversal and intersection-building logic used by ray-query lowering (and potentially other ray workflows).
- **Important symbols/configuration:** Math/load helpers (`lvp_mul_vec3_mat`, `lvp_load_wto_matrix`, `lvp_load_vertex_position`), box/triangle intersection builders, culling/opacity logic, stack push/pop, entry `lvp_build_ray_traversal`.
- **Dependencies:** Lavapipe BVH node/layout structs and constants, SPIR-V ray flags, NIR control-flow and memory ops.
- **Integration role:** Central engine for traversing TLAS/BLAS, transforming rays through instances, and invoking user-provided callbacks on AABB/triangle hits.
- **Risks:** Numerically sensitive code (watertight triangle intersection, NaN handling, inverse direction behavior). Traversal stack/state transitions across instance entry/exit are correctness-critical.
- **Study notes:** Read in layers: node data access/prefetch -> primitive intersection kernels -> traversal loop and callback dispatch/culling gates.

