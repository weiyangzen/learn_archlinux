# Research: sources/gaming/wine/libs/vkd3d/libs/vkd3d-shader/vkd3d_shader_private.h

Source group: `group-020270-b65124b4b983`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/vkd3d/libs/vkd3d-shader/vkd3d_shader_main.c`

- **Purpose:** Main orchestration unit for vkd3d-shader runtime flow: preprocess, parse to VSIR, scan/validate/transform, compile to target backends, emit diagnostics, and expose public API helpers.
- **Key symbols and behavior:**
  - `vkd3d_shader_compile()`, `vkd3d_shader_scan()`, `vkd3d_shader_preprocess()` are top-level API entry points.
  - `vsir_parse()` dispatches by source type (`HLSL`, `D3D bytecode`, `DXBC TPF`, `DXIL`) and applies API-version/denormal options before validation/early transforms.
  - `vsir_program_compile()` dispatches by target (`SPIR-V`, `D3D asm/bytecode`, `DXBC`, `GLSL`, `MSL`) and runs scan metadata collection first.
  - Message system: `vkd3d_shader_message_context_*`, `vkd3d_shader_vwarning/verror/vnote` accumulates and optionally emits per-log-level text.
  - Utility infra: dynamic string buffer, bytecode buffer, source list helpers, signature conversion/free helpers.
  - Scan logic (`vkd3d_shader_scan_instruction`) tracks control-flow correctness, descriptors, combined resource-sampler usage, UAV read/counter/atomic flags, tessellation metadata.
  - Runtime config/dump knobs:
    - `VKD3D_SHADER_CONFIG` (`force_validation` currently parsed).
    - `VKD3D_SHADER_DUMP_PATH` for source/preproc/target/log dump files.
- **Dependencies:** Heavy internal coupling to parser/compiler modules (`preproc_lexer_parse`, `hlsl_parse`, `d3dbc_parse`, `tpf_parse`, `dxil_parse`, `spirv_compile`, `glsl_compile`, `msl_compile`, etc.), plus internal alloc/log/debug helpers and MD5.
- **Integration role:** Central bridge between public compile API and all format-specific frontends/backends; also normalizes metadata outputs (descriptor/signature/tessellation/thread-group/denormal info) for downstream consumers.
- **Risks / edge cases:**
  - `vkd3d_parse_integer()` does not validate digit against base (e.g., octal path still accepts `8`/`9`) and has no overflow checks.
  - OOM path risk in scan control-flow stack: `vkd3d_shader_scan_push_cf_info()` can fail, but some callers immediately dereference returned pointer.
  - Dump filename assembly uses incremental `snprintf` length accounting without explicit truncation guard; long paths/profiles can cause fragile behavior.
  - Several ownership-transfer APIs (“steal buffer pointer”) require strict caller discipline to avoid leaks/use-after-free patterns.
- **Study notes:**
  - Trace end-to-end path: `vkd3d_shader_compile()` -> `vsir_parse()` -> `vsir_program_compile()`.
  - Then study `vkd3d_shader_scan_instruction()` for semantic extraction and control-flow validation behavior.
  - Keep an eye on `compile_info->next` extension-chain usage; many features are opt-in via attached structs.

## `sources/gaming/wine/libs/vkd3d/libs/vkd3d-shader/vkd3d_shader_private.h`

- **Purpose:** Internal contract header for the full shader subsystem: core enums, VSIR IR structures, helper inlines, and cross-module function prototypes.
- **Key symbols and configuration surface:**
  - Large error/warning taxonomy (`enum vkd3d_shader_error`) across DXBC/TPF/SPIR-V/HLSL/DXIL/VSIR/MSL/FX domains.
  - Core IR definitions:
    - `vsir_operand`, `vsir_src_operand`, `vsir_dst_operand`
    - `vkd3d_shader_instruction`
    - `shader_signature` / `signature_element`
    - `vsir_program`
  - Opcode universe: `enum vkd3d_shader_opcode` (central to parsing/validation/lowering/backend emission).
  - Descriptor metadata: `vkd3d_shader_descriptor_info1`, scan-info structs, lookup/free APIs.
  - Utility/control helpers: writemask/swizzle conversion, version checks, iterator APIs (`vsir_program_iterator_*`), `vkd3d_find_struct()` extension-chain walker.
  - Prototypes for all major parse/compile backends and transforms/validation passes.
- **Dependencies:** Depends on common runtime/memory/public shader headers and Wine list utilities; serves as shared include for almost every shader module, so changes ripple widely.
- **Integration role:** Defines internal ABI and data model across parser, optimizer/transformer, validator, and target generators; effectively the “schema” for the VSIR pipeline.
- **Risks / maintenance pressure:**
  - High coupling and breadth: small structural changes can break many modules.
  - Multiple comments explicitly warn that struct changes must stay synchronized with comparator logic elsewhere; easy regression point.
  - Many inline fallback paths log `ERR/FIXME` and continue with defaults, which can hide hard failures.
  - Iterator insertion semantics invalidate pointers/iterators after mutation; misuse can cause subtle bugs.
- **Study notes:**
  - Start from `vsir_program` + operand/instruction structs to understand data flow.
  - Then map opcode families and descriptor/signature structures to backend requirements.
  - Track API-version and normalization flags (`vsir_normalisation_flags`, control-flow type/level) since they affect cross-module behavior.

