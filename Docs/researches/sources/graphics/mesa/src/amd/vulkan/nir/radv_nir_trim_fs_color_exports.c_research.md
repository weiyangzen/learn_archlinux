# Research: sources/graphics/mesa/src/amd/vulkan/nir/radv_nir_trim_fs_color_exports.c

Source group: `group-020785-764a9bf633d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/amd/vulkan/nir/radv_nir_rt_stage_monolithic.c`
- **Purpose**
  - Lowers ray tracing NIR for **monolithic** pipeline mode: rewrites RT intrinsics, inlines closest-hit/miss shader bodies into caller flow, and materializes payload/hit-attribute storage in register-backed locals.
- **Important symbols / configuration**
  - `preprocess_shader_cb_monolithic`: lowers temp vars to explicit types and lowers ray payload derefs at a running `payload_offset`.
  - `radv_nir_lower_rt_abi_monolithic`: main ABI lowering entry; sets RT function params, handles `trace_ray`, scratch pointer rebasing, and final storage lowering.
  - `lower_rt_call_monolithic`: handles `nir_intrinsic_trace_ray` and removes unsupported `execute_callable`.
  - `setup_chit_miss_inlining` + `lower_rt_instruction_chit_miss`: remap and rewrite shader-side ray/query intrinsics during inlined closest-hit/miss execution.
  - `stack_ptr` + `stack_size`: explicit per-call scratch frame management; `shared_size` updated to traversal stack footprint.
  - Pipeline flags gate null-shader behavior:
    - `VK_PIPELINE_CREATE_2_RAY_TRACING_NO_NULL_CLOSEST_HIT_SHADERS_BIT_KHR`
    - `VK_PIPELINE_CREATE_2_RAY_TRACING_NO_NULL_MISS_SHADERS_BIT_KHR`
    - `VK_PIPELINE_CREATE_2_DESCRIPTOR_HEAP_BIT_EXT`
- **Dependencies**
  - RT traversal builder (`radv_build_traversal`), SBT loading (`radv_nir_load_sbt_entry`), shader visitation/inlining helpers (`radv_visit_inlined_shaders`), RT param initialization/storage lowering utilities.
  - Core NIR passes (`nir_lower_returns`, DCE, var lowering, SSA indexing).
- **Integration role**
  - Acts as the monolithic RT “glue” pass between frontend RT intrinsics and backend codegen: it embeds traversal and hit/miss dispatch directly into raygen-like shader control flow.
- **Risks / caveats**
  - `execute_callable` is dropped unconditionally; valid only under assumption callable shaders are not supported in this mode.
  - Correctness depends on precise payload offset accounting and var remap consistency when inlining nested shaders.
  - Scratch rebasing and stack pointer push/pop must stay balanced around traversal calls.
- **Study notes**
  - Compare this with callable/non-monolithic paths to understand feature gaps.
  - Trace sequence: `trace_ray` lowering → traversal result → hit/miss SBT lookup → conditional inlined dispatch.

---

### `sources/graphics/mesa/src/amd/vulkan/nir/radv_nir_rt_stage_monolithic.h`
- **Purpose**
  - Public interface for monolithic RT stage lowering.
- **Important symbols**
  - `radv_nir_lower_rt_abi_monolithic(...)`
  - `radv_nir_lower_rt_io_monolithic(...)`
- **Dependencies**
  - Includes `radv_pipeline_rt.h`; relies on NIR and RT compiler/pipeline structs.
- **Integration role**
  - Header boundary used by other RADV RT compilation units to invoke monolithic lowering passes.
- **Risks / caveats**
  - Minimal API surface; behavior contract is in `.c` implementation.
- **Study notes**
  - Use as entry map for where monolithic lowering is plugged into pipeline compilation.

---

### `sources/graphics/mesa/src/amd/vulkan/nir/radv_nir_rt_traversal_shader.c`
- **Purpose**
  - Implements RT traversal shader construction/lowering, including triangle/AABB candidate handling, any-hit/intersection integration (inlined or indirect-call mode), and optional RRA trace token emission.
- **Important symbols / configuration**
  - `radv_build_traversal(...)`: core traversal construction; sets traversal state vars, invokes BVH traversal (`radv_build_ray_traversal*`), returns committed hit result vars.
  - `handle_candidate_triangle` / `handle_candidate_aabb`: candidate evaluation and shader dispatch path for hit processing.
  - `lower_ahit_isec_intrinsics`: rewrites RT intrinsics inside inlined any-hit/intersection shaders.
  - `radv_nir_lower_intersection_shader`: inlines any-hit into intersection shader and normalizes control flow/scratch ABI.
  - `radv_build_traversal_shader(...)`: emits full traversal-stage shader with closest-hit/miss execution intrinsics.
  - Config gates:
    - `VK_PIPELINE_CREATE_2_DESCRIPTOR_HEAP_BIT_EXT`
    - `VK_PIPELINE_CREATE_2_RAY_TRACING_SKIP_AABBS_BIT_KHR`
    - `VK_PIPELINE_CREATE_2_RAY_TRACING_SKIP_TRIANGLES_BIT_KHR`
    - `NO_NULL_*` RT flags for null shader handling
    - `compiler_info->key.bvh8` selects gfx12 traversal variant
    - `rra_trace->ray_history_addr` enables tokenized ray history writes
- **Dependencies**
  - BVH/traversal helpers (`bvh.h`, `radv_build_ray_traversal*`), RT stage common helpers, SBT loaders, NIR builder/passes, RRA structs (`radv_rra.h`), metadata init (`radv_meta_nir.h`).
- **Integration role**
  - Central RT traversal implementation used by stage lowering and standalone traversal shader generation; bridges pipeline config + NIR ABI + hardware traversal model.
- **Risks / caveats**
  - Complex control flow with inlining + early returns (`ignore/terminate/report`) is sensitive to NIR CFG correctness.
  - Scratch offset rebasing between intersection and inlined any-hit is subtle; mismatch can corrupt call data.
  - RRA token writes rely on atomics/bounds checks; any struct layout drift is high risk.
  - Large reliance on packed bitfields (`cull_mask_and_flags`, geometry/hit-kind packing) can break silently if spec/layout assumptions change.
- **Study notes**
  - Read in layers: (1) traversal state structs, (2) candidate handlers, (3) inlining/indirect ABI paths, (4) final shader wrapper.
  - Validate understanding by following one triangle hit path in both preprocess (inlined) and non-preprocess (indirect call) modes.

---

### `sources/graphics/mesa/src/amd/vulkan/nir/radv_nir_rt_traversal_shader.h`
- **Purpose**
  - Public declarations for traversal shader building and intersection/any-hit lowering utility.
- **Important symbols**
  - `typedef radv_nir_traversal_preprocess_cb`
  - `radv_nir_lower_intersection_shader(...)`
  - `radv_build_traversal_shader(...)`
- **Dependencies**
  - `radv_pipeline_rt.h` for RT pipeline/stage structs.
- **Integration role**
  - External entry points for other RADV RT compilation stages to request traversal shader emission or shader-pair lowering.
- **Risks / caveats**
  - API correctness depends on caller-provided `payload_size`, `hit_attrib_size`, and preprocess callback semantics.
- **Study notes**
  - Treat as contract for the large `.c` implementation; useful when mapping call graph across RT compilation pipeline.

---

### `sources/graphics/mesa/src/amd/vulkan/nir/radv_nir_trim_fs_color_exports.c`
- **Purpose**
  - NIR pass that trims fragment shader color export writes to match PS epilog needs and propagates no-signed-zero metadata.
- **Important symbols / configuration**
  - `trim_fs_color_exports`: inspects `nir_intrinsic_store_output` color stores, computes required channels from `radv_ps_epilog_key.colors_needed`, removes dead writes or shrinks write mask.
  - Applies `sem.no_signed_zero` when `epilog_key->no_signed_zero` requests it per MRT index.
  - `radv_nir_trim_fs_color_exports(...)`: pass entry wrapper.
- **Dependencies**
  - NIR intrinsic/IO semantics APIs.
  - RADV epilog key (`radv_ps_epilog_key`) and color location helper (`mesa_frag_result_get_color_index`).
- **Integration role**
  - Late FS optimization aligning producer exports with hardware epilog consumption, reducing useless channel exports and enabling signed-zero-relaxed math semantics.
- **Risks / caveats**
  - Correctness tied to `colors_needed` nibble encoding (`4 bits per RT`) and component offsets.
  - Must not touch non-color outputs; guarded by `mesa_frag_result_get_color_index`.
- **Study notes**
  - Quick win pass: inspect before/after NIR to verify removed stores and masked channels for multi-render-target shaders.

