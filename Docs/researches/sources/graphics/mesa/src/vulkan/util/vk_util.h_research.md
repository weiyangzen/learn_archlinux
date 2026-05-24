# Research: sources/graphics/mesa/src/vulkan/util/vk_util.h

Source group: `group-021843-953cdd95d019`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/vulkan/util/vk_util.h`

### Purpose
Core shared Vulkan-driver utility header for Mesa. It centralizes common pNext-chain traversal, Vulkan “out array” writing patterns, shader-stage/index/descriptor helpers, string copy/format helpers, and small driver-facing declarations.

### Important symbols and configuration
- `vk_pnext_iterator` + `vk_foreach_struct` / `vk_foreach_struct_const`:
  - Iterates `pNext` chains.
  - Debug builds add loop detection via tortoise/hare (`half_pos`, `idx`) and `assert` on cycles.
- Out-array framework:
  - `struct __vk_outarray`, `__vk_outarray_init`, `__vk_outarray_next`, `__vk_outarray_status`.
  - Macros: `VK_OUTARRAY_MAKE_TYPED`, `vk_outarray_append_typed`, etc.
  - Implements standard Vulkan two-call enumerate pattern (`VK_SUCCESS` vs `VK_INCOMPLETE`).
- Structure helpers:
  - `vk_find_struct`, `vk_find_struct_const`, `__vk_append_struct`.
- Shader-stage and bind-point mapping:
  - `vk_to_mesa_shader_stage`, `mesa_to_vk_shader_stage`.
  - `MESA_VK_SHADER_STAGE_ALL`, `vk_shader_stages_from_bind_point`.
  - Beta-gated execution graph path under `#ifdef VK_ENABLE_BETA_EXTENSIONS` with `MESA_VK_SHADER_STAGE_WORKGRAPH_HACK_BIT_FIXME`.
- Draw iteration helpers:
  - `vk_foreach_multi_draw`, `vk_foreach_multi_draw_indexed` for `VK_EXT_multi_draw`.
- Type helpers:
  - `vk_index_type_to_bytes`, `vk_index_to_restart`, `vk_descriptor_type_is_dynamic`.
- String/statistic macros:
  - `VK_PRINT_STR`, `VK_COPY_STR`, `vk_add_exec_statistic_*`.
- Declared (not defined here):
  - `vk_get_driver_version`, `vk_get_version_override`, `vk_warn_non_conformant_implementation`,
    `vk_spec_info_to_nir_spirv`, `vk_topology_to_mesa`.

### Dependencies
- Mesa internals: `shader_enums.h`, `bitscan.h`, `macros.h`, `stack_array.h`, `c99_compat.h`, `vk_struct_type_cast.h`.
- Vulkan API types: `<vulkan/vulkan_core.h>`.
- C stdlib/string headers.
- Assumes Mesa macros/utilities like `UNREACHABLE`, `util_bitcount`, `ffs`, `assert`, `UNUSED`.

### Integration role
This is a foundational “glue” header used by multiple Vulkan drivers/util codepaths in Mesa to keep enumeration, pNext handling, stage conversion, and stats formatting consistent and less error-prone.

### Risks / sharp edges
- Heavy macro use: argument side effects and readability/debuggability concerns.
- `vk_pnext_iterator_next` dereferences `iter->pos`; callers must ensure non-null iteration state invariants.
- `assert`-only safety in some paths (cycle detection, string bounds assumptions). In release builds, bad input can bypass checks.
- `VK_COPY_STR` asserts `len > 0`; empty strings are invalid by contract here.
- `VK_COPY_STR`/`VK_PRINT_STR` rely on destination fixed-size arrays (`sizeof(field)` must be array, not pointer).
- `MESA_VK_SHADER_STAGE_WORKGRAPH_HACK_BIT_FIXME` signals temporary/spec-misaligned behavior.

### Study notes
- Trace callsites of `VK_OUTARRAY_MAKE_TYPED` and `vk_outarray_append_typed` to understand driver enumerate implementations.
- Inspect generated/related `vk_struct_type_cast.h` to see safe cast conventions used by `vk_find_struct*`.
- Review implementations of declared functions in companion `.c` files for runtime policy (version override, warnings, topology mapping).

