# Research: sources/graphics/mesa/src/amd/vulkan/radv_shader_args.c

Source group: `group-020776-ac1ebd20acc4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/amd/vulkan/radv_shader.c`
- **Purpose:** Core RADV shader pipeline implementation: SPIR-V/NIR lowering, NIR optimization pipelines, NGG lowering/culling decisions, backend compile handoff (ACO/LLVM), binary postprocess/register setup, shader memory arena management, and shader upload (direct map or SDMA timeline-semaphore path).
- **Important symbols/configuration:** `radv_shader_spirv_to_nir`, `radv_optimize_nir*`, `radv_lower_ngg`, `radv_shader_nir_to_asm`, `radv_postprocess_binary_config`, `radv_precompute_registers*`, `radv_alloc_shader_memory`/`radv_free_shader_memory`, `radv_shader_dma_*`; key config comes from `radv_compiler_info.key`/`.debug`, `radv_shader_stage_key`, `radv_graphics_state_key`, per-GFX conditionals (`GFX6..GFX12`).
- **Dependencies:** Heavy NIR pass stack, SPIR-V frontend (`spirv_to_nir`), ACO/LLVM backends, AMD register/encoding helpers (`sid.h`, `ac_shader_util.h`), Vulkan debug/report/semaphore/sync helpers, winsys BO/CS submission APIs.
- **Integration role:** Central bridge between Vulkan pipeline state and executable GPU shader objects (`radv_shader`, `radv_shader_part`), including cacheable binaries, runtime upload, and precomputed register programming used later in command emission.
- **Risks/hotspots:** Extremely branchy per-generation logic; subtle correctness coupling between NIR pass order and later validation; allocator/list manipulations and replay-address paths are fragility points; async SDMA upload sequencing must stay consistent with lifetime/free paths.
- **Study notes:** Trace compilation flow first (`spirv->nir->opt->asm->postprocess->upload->regs`), then study memory/upload subsystem separately; pay extra attention to merged-stage and NGG paths, as they rewrite stage assumptions and VGPR/SGPR packing rules.

### `sources/graphics/mesa/src/amd/vulkan/radv_shader.h`
- **Purpose:** Primary public interface and data model for RADV shader compilation/runtime: stage keys, graphics state key fragments, shader/binary/arena/part structs, compiler info, and function contracts.
- **Important symbols/configuration:** `radv_shader_stage_key`, `radv_graphics_state_key`, `radv_shader_stage`, `radv_shader`, `radv_shader_part`, `radv_compiler_info`; binary variants (`RADV_BINARY_TYPE_LEGACY/RTLD`), arena types, helper inlines for SGPR/user-data queries and refcounting.
- **Dependencies:** Depends on AC interfaces (`ac_binary`, `ac_shader_util`, `ac_shader_args`), Vulkan pipeline cache objects, NIR/SPIR-V compiler options/capabilities, and RADV-specific shader info/constants headers.
- **Integration role:** Defines ABI between shader frontend/lowering (`radv_shader.c`), argument declaration (`radv_shader_args.c`), backend compilers, pipeline cache, and command emission setup.
- **Risks/hotspots:** Dense bitfields in keys and packed enums must remain stable for cache correctness; many structs are cross-module ABI-like contracts, so layout/semantic drift can cause silent breakage.
- **Study notes:** Treat `radv_compiler_info` as the top-level “compilation context contract”; map each field to where it is consumed in `radv_shader.c` and args generation to understand pipeline-key sensitivity.

### `sources/graphics/mesa/src/amd/vulkan/radv_shader_args.c`
- **Purpose:** Builds per-stage SGPR/VGPR argument layouts (`ac_shader_args`) and user-data mappings for RADV shaders, including merged-stage cases, NGG, mesh/task, RT-prolog specifics, and PS epilog argument sets.
- **Important symbols/configuration:** `radv_declare_shader_args`, `declare_shader_args`, `allocate_inline_push_consts`, `declare_*_input_*` helpers, `radv_declare_ps_epilog_args`; macros `RADV_ADD_*` and `add_ud_arg` are core for argument packing and debug naming.
- **Dependencies:** Uses `radv_shader_info`, `radv_graphics_state_key`, GFX-level capability checks, AC arg builder (`ac_add_arg`, preserved args), and optional memstream/ralloc debug dump path.
- **Integration role:** Defines the calling convention consumed by ACO/LLVM codegen and later by command buffer user-data programming; directly affects `num_user_sgprs`, descriptor addressing mode, inline push constants, and stage linkage behavior.
- **Risks/hotspots:** High complexity from stage remapping (NGG/merged shaders); SGPR budget logic (descriptor indirection vs inline constants) is easy to regress; preserved-arg ordering is critical for merged pipelines.
- **Study notes:** Verify in two passes: first logical feature gating (what args exist), then physical ordering/offsets; cross-check with `radv_postprocess_binary_config` VGPR/SGPR component count programming.

### `sources/graphics/mesa/src/amd/vulkan/radv_shader_args.h`
- **Purpose:** Declares shader argument/user-data index space and storage structures used by argument declaration code and shader consumers.
- **Important symbols/configuration:** `enum radv_ud_index` (global and per-stage user-data slots), `radv_userdata_info/locations`, `radv_shader_args` (wrapping `ac_shader_args` plus named arg handles), prototypes for `radv_declare_shader_args`, `radv_declare_ps_epilog_args`, RT arg declaration.
- **Dependencies:** AC shader-args API, shader-stage enums, RADV constants (`MAX_SETS`, `RADV_MAX_HEAPS`, `MAX_VERTEX_ATTRIBS`, `MAX_RTS`), and container macros.
- **Integration role:** Canonical mapping layer for user SGPR locations queried throughout shader setup and draw/dispatch binding logic.
- **Risks/hotspots:** `AC_UD_*` enum ordering/limits (`AC_UD_MAX_UD`) are contract-critical; accidental index changes can desynchronize producer/consumer code without immediate compile errors.
- **Study notes:** Keep a reference table of `AC_UD_*` -> semantic purpose -> where assigned in `.c`; this is the fastest way to debug user-data binding mismatches.

