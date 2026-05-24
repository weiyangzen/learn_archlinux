# Research: sources/gaming/wine/libs/vkd3d/libs/vkd3d-shader/fx.c

Source group: `group-020265-04049ce357f4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/libs/vkd3d/libs/vkd3d-shader/fx.c`

- **Purpose**: Implements both directions of Direct3D Effects handling in vkd3d-shader:
  - HLSL IR/context -> FX binary emitters (`fx_2_0`, `fx_4_0/4_1`, `fx_5_0`).
  - FX/TX binary -> readable textual reconstruction (`fx_parse()`, `tx_parse()`).

- **Core architecture**: `fx_write_context` + `fx_write_context_ops` provide a profile-specific writer backend (FX2 vs FX4/5) while sharing traversal and bookkeeping (strings, types, counters, status, buffers).

- **Key emit entrypoints**:
  - `hlsl_emit_effect_binary()` dispatches by `ctx->profile->major_version`.
  - `hlsl_fx_2_write()`, `hlsl_fx_4_write()`, `hlsl_fx_5_write()` build final binary headers + structured/unstructured sections.

- **Important symbol groups**:
  - **State/function metadata**: `function_info[]`, `fx_2_pass_states[]`, `fx_2_sampler_states[]`, `fx_4_states[]`, `fx_5_blend_states[]`, plus many enum-name maps (`rhs_named_value` tables).
  - **Type serialization**: `type_entry`, `write_fx_4_type()`, `get_fx_4_type_name()`, `get_fx_4_numeric_type_description()`.
  - **State assignment lowering**: `resolve_fx_state_block_values()`, `decompose_fx_4_state_block*()`, `write_fx_4_state_assignment()`.
  - **Shader embedding**: `write_shader_blob()`, `write_fx_shader()` for inline/declared shader objects.
  - **Parsing**: `fx_parser` helpers + `fx_2_parse()/fx_4_parse()/fx_5_parse()` and FXLVM decoding (`fx_parse_fxlvm_expression()`).

- **Configuration/version behavior**:
  - Version gates are hard-coded via profile major/minor (`2`, `4`, `5`; `4.1` blend behavior special-case).
  - `child_effect` and `include_empty_buffers` alter emitted shared buffers/objects and empty-buffer handling.
  - Technique filtering uses `min_technique_version`/`max_technique_version` derived from profile.

- **Dependencies**:
  - Internal HLSL compiler IR/types/passes from `hlsl.h` (`hlsl_transform_ir`, `hlsl_run_const_passes`, type helpers, stateblock cloning).
  - vkd3d bytecode/container utilities (`vkd3d_bytecode_buffer`, shader compile/disasm APIs, DXBC parsing, message context).
  - Utility containers (`rb_tree`, `list`) for string/type dedup.

- **Integration role in pipeline**:
  - Sits at the boundary between semantic HLSL representation and D3D effect-binary ABI.
  - Also provides diagnostics/debug tooling path by converting opaque FX/TX binaries back to readable effect-like text and shader asm snippets.

- **Behavioral details worth noting**:
  - Last assignment wins within a state block (`state_block_contains_state()` skip logic).
  - Function-call style pass state ops (e.g., `OMSetRenderTargets`) are decomposed into canonical assignments.
  - Geometry shader object encoding depends on stream-output usage/profile (`FX4_SHADER`, `FX4_SHADER_SO`, `FX5_SHADER`).

- **Known gaps / risks**:
  - Many `hlsl_fixme()`/`TODO` paths: FX2 pass assignments, some initializer classes, complex RHS/index expressions, some object/annotation cases, FX5 interface variables.
  - Parser/writer are heavily table-driven; wrong IDs or table drift can silently mis-map states.
  - Binary parsing uses raw pointer reinterpretation and offset math; malformed inputs can trigger parse failure paths frequently.
  - Partial feature support differs strongly by profile, so cross-profile behavior can diverge unexpectedly.

- **Study notes**:
  - Best reading order: `hlsl_emit_effect_binary()` -> `hlsl_fx_*_write()` -> shared helpers (`write_state_block`, type/state resolution) -> parser side (`fx_parse` switch + `fx_*_parse`).
  - Track `structured` vs `unstructured` buffer usage; most offsets in structured records point into unstructured payloads.
  - Keep a quick reference of assignment type enums (`FX_4_ASSIGNMENT_*`, `FX_2_ASSIGNMENT_*`) when debugging decoded output.

