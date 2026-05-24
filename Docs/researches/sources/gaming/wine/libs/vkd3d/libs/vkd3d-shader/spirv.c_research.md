# Research: sources/gaming/wine/libs/vkd3d/libs/vkd3d-shader/spirv.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/libs/vkd3d/libs/vkd3d-shader/spirv.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/libs/vkd3d/libs/vkd3d-shader/spirv.c/chunk-54d1a1485c5a-00001-of-00002_research.md` |
| 2 | 262144-443903 | `Docs/researches/chunks/sources/gaming/wine/libs/vkd3d/libs/vkd3d-shader/spirv.c/chunk-54d1a1485c5a-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-54d1a1485c5a-00001-of-00002`

## CHUNK Notes: `sources/gaming/wine/libs/vkd3d/libs/vkd3d-shader/spirv.c` (bytes `0-262144`)

### Purpose
This chunk contains the core SPIR-V backend scaffolding: SPIR-V text conversion/validation, a fallback binary parser/disassembler, low-level SPIR-V instruction builders, and a large part of VSIR-to-SPIR-V compilation setup (types, constants, symbols, I/O, descriptors, capabilities, and execution modes).

### Important symbols and configuration
- `HAVE_SPIRV_TOOLS` gates use of official SPIRV-Tools for disassembly/validation; fallback parser is behind `VKD3D_SHADER_UNSUPPORTED_SPIRV_PARSER`.
- `struct spirv_parser` + `spirv_parser_*` implement manual SPIR-V parsing and pretty-printing (header checks, opcode/operand decoding, formatting colours/offsets).
- `struct vkd3d_spirv_stream` and `vkd3d_spirv_stream_*` manage word streams and deferred insertion chunks.
- `struct vkd3d_spirv_builder` centralizes module assembly state: ID allocator, capability tracking, declaration dedup (`rb_tree`), interface vars, and segmented streams (`debug`, `annotation`, `global`, `function`, `execution_mode`).
- `vkd3d_spirv_build_op*` helpers encode opcodes and operands, including typed/result forms and variable-operand forms.
- `struct spirv_compiler` + `spirv_compiler_create/destroy` hold translation state from `vsir_program`, compile options, shader interface metadata, symbol tables, and per-shader-stage behavior.
- Builtin mapping tables:
  - `vkd3d_system_value_builtins`
  - `vkd3d_register_builtins`
  map D3D sysvals/registers to SPIR-V built-ins, including fixup callbacks.
- Descriptor and resource plumbing:
  - symbol types for register/resource/sampler/combined/descriptor arrays
  - descriptor binding lookup via shader interface + optional dynamic offsets.

### Dependencies
- Internal headers/utilities: `vkd3d_shader_private.h`, `spirv_grammar.h`, `wine/rbtree.h`, list utilities, string buffer/cache, allocator/array helpers.
- External SPIR-V headers: unified1 or Vulkan fallback includes for `spirv.h` and `GLSL.std.450.h`.
- Optional SPIRV-Tools (`spirv-tools/libspirv.h`) for validation and disassembly.
- Tight coupling to VSIR IR types (`vsir_program`, operands, signatures, shader parameters, global flags).

### Integration role
This is the translation core between VKD3D’s VSIR representation and emitted SPIR-V modules. It decides capabilities/extensions, emits module structure and declarations, maps DX semantics/resources to SPIR-V constructs, and prepares stage-specific entry-point behavior used by the rest of the shader pipeline.

### Risks and limitations observed in this chunk
- Fallback parser is explicitly marked unsupported; parser can degrade unknown ops/operands to raw-word output.
- Many `FIXME`/`WARN` paths indicate partial feature coverage (operand types, interpolation/builtins edge cases, image operands, alignment, relative addressing, etc.).
- Capability/extension correctness is critical; missing target extension support produces compile errors for features like descriptor indexing, stencil export, float controls, viewport/layer.
- Several low-level stream build functions return `void` and rely on allocation helpers; allocation failures may propagate indirectly and be hard to localize.
- Behavior depends heavily on compile options and chained metadata structs (`target_info`, interface bindings, offsets); bad metadata can fall back to auto bindings or error.

### Study notes
- Read this file in layers:
  1. parser/disassembly (`spirv_parser_*`),
  2. stream/builder primitives (`vkd3d_spirv_stream_*`, `vkd3d_spirv_build_op*`),
  3. compiler state/options (`spirv_compiler_create`),
  4. symbol/descriptor mapping,
  5. I/O/builtin emission and stage fixups.
- The declaration dedup (`rb_tree` keyed by opcode+params) is a key optimization pattern reused across type/constant creation.
- This chunk ends mid-function (`image_format_for_image_read`), so resource format handling and later instruction lowering are incomplete in this view.

### Chunk 2: `chunk-54d1a1485c5a-00002-of-00002`

## `sources/gaming/wine/libs/vkd3d/libs/vkd3d-shader/spirv.c` (chunk `54d1a1485c5a-00002-of-00002`)

### Purpose
This chunk is the core VSIR-to-SPIR-V lowering path for:
- Resource/image declaration and access (SRV/UAV, raw/structured, typed, combined sampler).
- Arithmetic, conversion, comparison, derivative, control-flow, and wave/quad intrinsics.
- Shader-phase handling (notably hull shader phases), IO declaration emission, and final SPIR-V module generation/validation.

### Important Symbols / Configuration
- Resource/type plumbing:
  - `spirv_compiler_get_image_type_id()`
  - `spirv_compiler_emit_resource_declaration()`
  - `spirv_compiler_emit_combined_sampler_declarations()`
  - `struct vkd3d_shader_image`, `spirv_compiler_prepare_image()`
- Instruction lowering:
  - Dispatcher: `spirv_compiler_handle_instruction()`
  - Arithmetic/maps: `spirv_compiler_map_alu_instruction()`, `spirv_compiler_emit_alu_instruction()`, `spirv_compiler_emit_ext_glsl_instruction()`
  - Texture/image ops: `spirv_compiler_emit_ld()`, `spirv_compiler_emit_sample*()`, `spirv_compiler_emit_gather4()`
  - Memory/atomic: `spirv_compiler_emit_sync()`, `spirv_compiler_emit_atomic_instruction()`, `spirv_compiler_emit_uav_counter_instruction()`
  - Control flow: `spirv_compiler_emit_branch()`, `spirv_compiler_emit_switch()`, `spirv_compiler_emit_return()/emit_retc()`
  - Wave/quad intrinsics: `spirv_compiler_emit_wave_*()`, `spirv_compiler_emit_quad_*()`
- Final pipeline:
  - `spirv_compiler_generate_spirv()`
  - `spirv_compile()` entrypoint (after `vsir_program_transform()` and normalization asserts)

### Dependencies and External Contracts
- Heavy reliance on SPIR-V builder helpers (`vkd3d_spirv_build_op_*`, type/capability getters).
- VSIR model and opcode semantics (`vsir_*`, `vkd3d_shader_instruction`, register types/swizzles/write masks).
- Descriptor metadata (`vkd3d_shader_descriptor_info1`, `shader_interface.combined_samplers`, descriptor arrays).
- Target environment/extensions drive behavior (`spirv_compiler_is_opengl_target`, extension checks, capability enables).

### Integration Role
This is the backend translation engine between normalized VSIR and output SPIR-V binary/text:
- Consumes declarations/instructions from `vsir_program`.
- Builds global declarations, per-instruction SPIR-V ops, phase functions, entry/main wrappers.
- Performs optional validation/dump and emits final shader blob for runtime consumption.

### Risks / Edge Cases Seen in Chunk
- Multiple explicit `FIXME`/error paths: unsupported stream-out multi-stream, unsupported op variants/types, some non-kernel SPIR-V gaps emulated manually.
- Driver workarounds are embedded (e.g., mask shift counts to 5 bits, signed component for gather on Nvidia, vector texel requirement for Mesa).
- Feature gating is strict; unsupported extension/capability paths can hard-fail compilation.
- Raw/structured/UAV counter logic is complex and split across storage image vs SSBO vs atomic-counter backends, increasing regression risk.
- Some behaviors are approximation-based (e.g., sample positions comment notes correctness only for standard sample locations).

### Study Notes
- Read this chunk as layered architecture:
  1. Descriptor/resource declaration.
  2. Per-op lowering helpers grouped by semantic domain.
  3. Central opcode dispatcher.
  4. Module assembly + validation.
- For debugging wrong shader behavior, start at `spirv_compiler_handle_instruction()` and follow the specific opcode emitter.
- For resource bugs, trace symbol table lookup paths:
  - `spirv_compiler_find_resource()`
  - `spirv_compiler_find_combined_sampler()`
  - `spirv_compiler_prepare_image()`
- For target-specific failures, inspect capability/extension enable points and OpenGL/Vulkan branch paths.
