# Research: sources/gaming/wine/dlls/wined3d/shader_spirv.c

Source group: `group-019734-0223be83b9ef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/wined3d/shader_sm4.c`

- **Purpose**: Implements the SM4/SM5 shader frontend parser for WineD3D. It decodes DXBC token streams into `wined3d_shader_instruction` objects and extracts shader/signature chunks from DXBC containers.
- **Important symbols/config**:
  - Bitfield macros for opcode/register decoding (`WINED3D_SM4_*_MASK/SHIFT`, instruction length/flags/modifiers).
  - Large opcode/register enums (`enum wined3d_sm4_opcode`, `enum wined3d_sm4_register_type`) and translation tables (`opcode_table`, `register_type_table`, resource/data/primitive tables).
  - Core parser state: `struct wined3d_sm4_data`.
  - Frontend vtable: `sm4_shader_frontend` (`init/free/read_header/read_instruction/is_end`).
  - DXBC chunk tags and parsing path: `TAG_*`, `shader_parse_signature()`, `shader_dxbc_process_section()`, `wined3d_shader_extract_from_dxbc()`.
- **Dependencies**:
  - Internal WineD3D types/helpers from `wined3d_private.h` (instruction structures, lists, logging, shader enums).
  - `vkd3d_shader.h` for DXBC section parsing (`vkd3d_shader_parse_dxbc`, section descriptors).
- **Integration role**:
  - Bridge between raw SM4/SM5 bytecode and WineD3D’s normalized IR-like instruction stream.
  - Provides source selection for later backends (`VKD3D_SHADER_SOURCE_DXBC_TPF` vs D3D bytecode/Aon9).
- **Risks / limitations**:
  - Many `FIXME` paths for unhandled opcode variants/modifiers/types; unknown cases may degrade to NOP/error handlers.
  - Strict validation failures can mark instruction as invalid (`WINED3DSIH_TABLE_SIZE`), effectively aborting meaningful decode.
  - Uses direct token reinterpretation for float (`*(float *)tokens`) and extensive bit decoding; sensitive to malformed input.
- **Study notes**:
  - Main control flow: `shader_sm4_init()` -> iterative `shader_sm4_read_instruction()` -> `shader_sm4_is_end()`.
  - `dst_info/src_info` strings in `opcode_table` are central: they drive generic operand decoding with `map_data_type()`.
  - Separate opcode-specific readers handle declarations and complex metadata (resource/UAV/tessellation/interface chunks).

---

### FILE: `sources/gaming/wine/dlls/wined3d/shader_spirv.c`

- **Purpose**: Vulkan SPIR-V shader backend for WineD3D. Scans descriptors/signatures, builds resource bindings, compiles shaders via vkd3d-shader, creates Vulkan shader modules/pipelines, and wires backend/pipe ops.
- **Important symbols/config**:
  - Backend-private state: `struct shader_spirv_priv` (pipe hooks, shared bindings, compile options).
  - Binding model: `struct shader_spirv_resource_bindings` (vkd3d bindings, Vulkan layout bindings, UAV counters, per-stage base indices).
  - Program caches:
    - Graphics: `shader_spirv_graphics_program_vk` + per-variant `shader_spirv_graphics_program_variant_vk`.
    - Compute: `shader_spirv_compute_program_vk` (module + pipeline + layout).
  - Compile path: `shader_spirv_compile_shader()` + compile-arg construction (`shader_spirv_init_compile_args()`, `fill_vs_parameters()`, `fill_ps_parameters()`).
  - Exported ops tables: `spirv_shader_backend_vk`, `spirv_vertex_pipe_vk`, `spirv_fragment_pipe_vk`.
- **Dependencies**:
  - WineD3D Vulkan layer (`wined3d_vk.h`, context/pipeline layout helpers).
  - Vulkan API (`vkCreateShaderModule`, `vkCreateComputePipelines`, descriptor layout bindings).
  - vkd3d-shader scan/compile APIs (`vkd3d_shader_scan`, `vkd3d_shader_compile`, descriptor/signature scan structs).
- **Integration role**:
  - Runtime state application:
    - Draw: `shader_spirv_apply_draw_state()` updates bindings/layout and selects or compiles graphics variants.
    - Compute: `shader_spirv_apply_compute_state()` ensures compute module/pipeline are ready.
  - Precompile stage (`shader_spirv_precompile`) scans resource/signature metadata used later for binding layout synthesis.
- **Risks / limitations**:
  - Constant update hooks are stubs (`shader_spirv_update_float_*_constants` -> `Not implemented`).
  - Binding init rejects non-zero register spaces (`Unsupported register space`), which can hard-fail some shaders.
  - Heavy reliance on dynamic allocation and variant growth; failures return null and can invalidate pipeline setup.
  - Suspicious alpha-swizzle condition in PS setup (`if (rt_alpha_swizzle && (1u << i))`) likely behaves as “all-or-none” instead of per-RT bit test.
- **Study notes**:
  - Key lifecycle: precompile scan -> per-context binding init -> variant/pipeline lookup/build -> invalidate/destroy on shader teardown.
  - Understand descriptor mapping helpers first (`vk_descriptor_type_from_vkd3d`, binding add functions), then follow apply-state functions.
  - Graphics variant cache key includes compile args, SO descriptor, and stage binding base; this is the main recompilation gate.

