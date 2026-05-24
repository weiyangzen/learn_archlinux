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
