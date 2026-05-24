# Research: sources/gaming/wine/libs/vkd3d/libs/vkd3d-shader/tpf.c

Source group: `group-020269-dcecbcf21127`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/libs/vkd3d/libs/vkd3d-shader/tpf.c`

**Purpose**
- Implements bidirectional support for TPF bytecode (DXBC Shader Model 4/5) in vkd3d-shader:
  - `tpf_parse()` decodes DXBC shader tokens into internal `vsir_program`.
  - `tpf_compile()` emits DXBC sections (`SHDR`, signatures, `STAT`, `SFI0`, `RDEF`) from `vsir_program`.
- Acts as the core SM4/SM5 translation layer between binary shader blobs and VSIR IR.

**Important symbols / configuration**
- Massive token/layout definitions (`VKD3D_SM4_*`, `VKD3D_SM5_*`) encode opcode fields, operand fields, register dimensions, modifiers, flags, resource/sampler/tessellation metadata.
- Central mapping tables:
  - `opcode_table[]`: SM4/5 opcode ↔ VSIR opcode, dst/src type signatures, and custom decoder hooks.
  - `register_type_table[]`: SM register type ↔ vkd3d register type + default swizzle semantics.
  - `stat_field_table[]`: opcode ↔ shader stats counters.
- Core parser/compiler state:
  - `struct vkd3d_shader_sm4_parser` (input stream, signatures, range/mask validation state).
  - `struct tpf_compiler` (output DXBC writer, stats, error tracking).
- Version-sensitive behavior:
  - `shader_is_sm_5_1()` and many paths handling SM5.1 register space/range layout vs pre-5.1 normalization (`rewrite_descriptor_register`, descriptor idx shifting).

**Dependencies**
- Internal vkd3d shader infrastructure via `vkd3d_shader_private.h`:
  - VSIR types/program builder (`vsir_program_*`, operand alloc/init, instruction iteration, optimizer/register allocation passes).
  - DXBC container helpers (`shader_extract_from_dxbc`, `dxbc_writer_*`, section tags).
  - Signature helpers (`vsir_signature_find_element_for_reg`, sysval utilities).
  - Diagnostics (`vkd3d_shader_parser_error/warning`, `FIXME/WARN/ERR`).

**Integration role**
- Sits between front-end DXBC ingestion and back-end consumers that operate on VSIR.
- Normalizes shader metadata/signatures/global flags and validates IO declarations/index ranges early.
- During compilation, serializes normalized VSIR back into valid DXBC bytecode with section ordering and stat/feature metadata expected by D3D tooling.

**Risks / edge cases**
- Many `FIXME`/“Unhandled …” paths degrade fidelity but continue (unknown resource/data/register features, extra operand bits, function table/interface subsets).
- Parser failure classification is coarse in places (e.g., invalid instruction path in `tpf_parse()` returns `VKD3D_ERROR_OUT_OF_MEMORY`), which can obscure root cause.
- Index-range and signature validation is strict; malformed or odd FXC outputs may hard-fail.
- SM5.1 descriptor index normalization/rewrite is subtle and high-risk for off-by-one/index-slot regressions across resource classes.
- Some metadata/features explicitly noted as incomplete (`SFI0` FIXME for additional required flags).

**Study notes**
- Best reading path:
  1. `init_sm4_lookup_tables()` (semantic map of whole file),
  2. operand decode/encode (`shader_sm4_read_param`, `tpf_read_src_operand`, `tpf_read_dst_operand`, `sm4_encode_register`),
  3. high-level flows (`tpf_parse`, `tpf_compile`, `tpf_write_shdr`).
- Treat this file as two mirrored pipelines:
  - decode tokens → VSIR instruction/declaration objects,
  - encode VSIR objects → tokens + DXBC sections.
- Hull/domain/geometry special-casing (control-point phases, tess factors, primitive topology) is a concentrated complexity hotspot.

