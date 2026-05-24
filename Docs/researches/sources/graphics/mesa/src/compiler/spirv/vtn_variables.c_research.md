# Research: sources/graphics/mesa/src/compiler/spirv/vtn_variables.c

Source group: `group-020885-3318f6155594`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/compiler/spirv/vtn_variables.c`

**Purpose**
- Core SPIR-V→NIR lowering logic for variable/pointer semantics in Mesa’s `vtn` frontend.
- Handles pointer decoration/alignment, access-chain dereference construction, variable creation/decoration, memory access semantics, and a large set of variable-related SPIR-V opcodes (`OpVariable`, `OpLoad`, `OpStore`, `OpAccessChain`, pointer casts/conversions, copy ops, etc.).
- Bridges SPIR-V storage classes and decorations to NIR variable modes, resource types, deref/address formats, and intrinsics.

**Important symbols and configuration**
- Pointer shaping and metadata:
  - `vtn_align_pointer`, `vtn_decorate_pointer`, `vtn_pointer_dereference`, `vtn_pointer_to_deref`, `vtn_pointer_to_ssa`, `vtn_pointer_from_ssa`, `vtn_cast_pointer`.
- Descriptor/index path for Vulkan external blocks:
  - `vtn_variable_resource_index`, `vtn_resource_reindex`, `vtn_descriptor_load`, `nir_desc_type_for_mode`.
- Variable load/store/copy recursion:
  - `_vtn_local_load_store`, `vtn_local_load`, `vtn_local_store`, `_vtn_variable_load_store`, `vtn_variable_load`, `vtn_variable_store`, `_vtn_variable_copy`.
- Decoration and builtin lowering:
  - `apply_var_decoration`, `var_decoration_cb`, `ptr_decoration_cb`, `access_align_cb`, `vtn_get_builtin_location`.
- Storage/memory model translation:
  - `vtn_storage_class_to_mode`, `vtn_mode_to_address_format`, `vtn_mode_to_memory_semantics`, barrier emitters.
- Central dispatcher:
  - `vtn_handle_variables` handles many SPIR-V opcodes including untyped KHR variants.
- Runtime/config gates heavily used via `vtn_builder`:
  - `b->options->environment` (Vulkan/OpenGL/OpenCL), stage checks, address format options, alignment minima, memory model, feature/capability flags, and workaround flags.

**Dependencies**
- Internal vtn/NIR/SPIR-V infrastructure (`vtn_private.h`, `spirv_info.h`, `nir_deref.h`) and Vulkan enums/types.
- Strong use of NIR builder/intrinsics (`nir_intrinsic_vulkan_resource_index`, `nir_intrinsic_load_vulkan_descriptor`, deref builders, memcpy/load/store intrinsics).
- GLSL type inspection helpers (`glsl_*`) for structural recursion, matrix/vector handling, location slot accounting.

**Integration role**
- This file is the control point where parsed SPIR-V IDs for variables/pointers become concrete NIR variables/derefs/SSA values with correct mode, access qualifiers, builtin semantics, and memory ordering behavior.
- Interacts with shader-stage interfaces, descriptor systems, and backend-sensitive metadata (resource type, interpolation, per-primitive/per-view flags, patch handling, explicit layouts).

**Risks and edge cases**
- High semantic density: correctness depends on many cross-products of stage, storage class, environment, and capability bits.
- Fallback behavior for malformed SPIR-V (`vtn_warn` plus “best effort” coercions) can preserve compatibility but may hide producer bugs.
- Alignment normalization (non-power-of-two adjusted downward) can alter intended behavior if producer metadata is wrong.
- External block vs descriptor-array boundary detection is subtle; errors here can mis-lower descriptor indexing vs buffer offseting.
- Recursive element-wise load/store/copy paths are robust but expensive and complex; comments note race hazards for cross-invocation vector component emulation, with special-case mitigation.
- Builtin mapping table is extensive; maintenance risk when new SPIR-V builtins/decorations land.

**Study notes**
- Read in this order for comprehension:
  1. Mode/address foundations: `vtn_storage_class_to_mode`, `vtn_mode_to_address_format`.
  2. Pointer forms and conversions: `vtn_pointer_*`, especially `vtn_pointer_dereference`.
  3. Variable creation + decorations: `vtn_create_variable`, `var_decoration_cb`, `apply_var_decoration`, `vtn_get_builtin_location`.
  4. Data movement semantics: `vtn_variable_load/store/copy`, memory access/barrier helpers.
  5. Opcode dispatch in `vtn_handle_variables` to see end-to-end lowering flow.

