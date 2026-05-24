# Research: sources/gaming/wine/dlls/wined3d/shader_sm1.c

Source group: `group-019733-93339ff7350a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/wined3d/shader.c`

### Purpose
Core shader lifecycle and analysis module for wined3d. It:
- maps shader metadata (opcodes, semantics, visibility),
- parses shader bytecode through a selected frontend,
- computes register/resource usage (`reg_maps`),
- builds signatures and compile arguments for backend compilation,
- owns shader object creation/destruction and refcounting across all shader stages.

### Important symbols and configuration
- `shader_opcode_names[]`, `semantic_names[]`: canonical string tables used for debug/logging and semantic matching.
- `vkd3d_shader_visibility_from_wined3d()`: maps Wine shader stage enum to VKD3D visibility enum.
- `shader_select_frontend()`: chooses parser frontend (`sm1_shader_frontend` for D3D bytecode, `sm4_shader_frontend` for DXBC TPF).
- String buffer utilities: `string_buffer_init/free/resize`, `shader_addline()`, pooled temp buffers via `wined3d_string_buffer_list`.
- Limits table logic in `shader_set_limits()`: per-stage/per-version sampler/constant/packed IO limits.
- Major analysis pass: `shader_get_registers_used()`.
- Register tracking helpers: `shader_record_register_usage()`, `shader_record_sample()`, `shader_reg_maps_add_tgsm()`.
- Signature handling: `shader_signature_from_semantic()`, `shader_scan_output_signature()`, `shader_find_signature_element()`.
- Shader generation dispatch: `shader_generate_code()` calls `device->shader_backend->shader_handle_instruction`.
- Backend null implementation: `none_shader_backend` + `shader_none_*` functions.
- Compile-arg builders: `find_vs_compile_args()`, `find_ds_compile_args()`, `find_gs_compile_args()`, `find_ps_compile_args()`.
- Object constructors: `wined3d_shader_create_vs/ps/gs/hs/ds/cs()` plus FFP creators.

### Dependencies
- Internal headers/types: `wined3d_private.h`, many `wined3d_*` structs/enums/macros.
- Frontends: `sm1_shader_frontend` (from `shader_sm1.c`), `sm4_shader_frontend` (elsewhere).
- VKD3D shader tools: `vkd3d_shader_compile()`, `vkd3d_shader_*` for disassembly in `shader_trace()`.
- Device/backend interface: `device->shader_backend` vtable for compile/precompile/instruction emission.
- Wine utility infra: lists, rb-tree (`wine_rb_*`), atomics (`Interlocked*`), CS object init/destroy.

### Integration role
- Central “bridge” between frontend parsing and backend codegen.
- Normal path:
  1. `wined3d_shader_create_*` allocates object.
  2. `shader_set_function()` selects source/frontend, extracts DXBC if needed, runs parsing + register/signature analysis.
  3. `wined3d_cs_init_object(...wined3d_shader_init_object...)` finalizes and backend precompiles.
- Provides runtime metadata used by pipeline linking and shader variant keying (resource types, interpolation, fog, texcoord init, flat shading, SRGB write behavior, shadow sampling, etc.).
- Geometry stream-output validation/canonicalization (`geometry_shader_init_stream_output()`) ties output signature to SO descriptors.

### Risks and edge cases
- Many stage/version mismatches are downgraded to `FIXME/WARN`; behavior may continue with partial correctness.
- Bitmask operations rely on register indices fitting word widths; several checks exist, but some paths can still degrade to warnings.
- Relative addressing forces conservative assumptions (e.g., pixel input usage set to `~0u`), increasing variant pressure and potential capability failures.
- Legacy shader model compatibility hacks (PS1.x implicit samplers, constant clamping, tex type remapping) are correctness-sensitive.
- `shader_set_limits()` fallback to nearest prior limits on unexpected versions may hide malformed bytecode.
- Stream-output validation depends on accurate signatures; missing/ambiguous semantics return `E_INVALIDARG`.
- Predicate handling during generation logs `FIXME("Predicates not implemented.")`, indicating incomplete backend behavior in some paths.

### Study notes
- This file is the best entry point for understanding Wine shader object lifecycle and metadata extraction.
- Follow next:
  - `shader_sm1.c` / `shader_sm4.c` for token parsing differences.
  - backend implementations (GL/ARB/GLSL/Vulkan-related files) for how `reg_maps` and compile args are consumed.
  - DXBC extraction path `wined3d_shader_extract_from_dxbc()` for modern bytecode handling.
- Watch `FIXME` sites as likely technical debt markers and compatibility hotspots.

---

## FILE: `sources/gaming/wine/dlls/wined3d/shader_sm1.c`

### Purpose
Frontend parser for Shader Model 1–3 bytecode tokens (VS/PS). It decodes legacy D3D shader token streams into normalized `wined3d_shader_instruction` records consumed by shared analysis/codegen logic in `shader.c`.

### Important symbols and configuration
- Token bitfield macros:
  - opcode/flags/length/comment (`WINED3D_SM1_OPCODE_MASK`, `...INSTRUCTION_LENGTH...`, `...COMMENT_SIZE...`),
  - register type/number,
  - addressing mode,
  - swizzle/write-mask/modifiers.
- Opcode enums `wined3d_sm1_opcode` and per-stage opcode tables:
  - `vs_opcode_table[]`,
  - `ps_opcode_table[]`.
- `wined3d_sm1_opcode_info`: maps opcode -> dst/src arity, handler enum, valid version range.
- `wined3d_sm1_data`: parser state with cached param structs and selected opcode table.
- Parsing helpers:
  - `shader_get_param()` handles optional relative address token.
  - `shader_get_opcode()` performs opcode+version lookup.
  - `shader_skip_opcode()` uses explicit length for SM2+.
  - `shader_parse_src_param()` / `shader_parse_dst_param()` decode tokens to typed params.
  - `shader_sm1_read_semantic()`, `shader_sm1_read_immconst()`, `shader_sm1_read_comment()`.
- Main frontend API implementation:
  - `shader_sm1_init/free/read_header/read_instruction/is_end`.
  - Exported as `sm1_shader_frontend`.

### Dependencies
- Consumes shared enums and instruction structs from `wined3d_private.h`.
- Handler enums (`WINED3DSIH_*`) must stay aligned with shared opcode handling in `shader.c` and backend emitters.
- Used by `shader_select_frontend()` in `shader.c` for `VKD3D_SHADER_SOURCE_D3D_BYTECODE`.

### Integration role
- Acts as normalization layer for old tokenized shaders:
  - strips SM1/2/3 encoding quirks,
  - exposes consistent instruction stream and parameters,
  - preserves predication/coissue/flags where representable.
- Enables common downstream passes (`shader_get_registers_used`, backend instruction handlers) to be frontend-agnostic.

### Risks and edge cases
- Unknown opcode path is tolerant but lossy: marks handler as `TABLE_SIZE`, skips guessed params (`shader_skip_unrecognized()`), may desync on exotic token layouts.
- SM1 relative addressing emulation injects synthetic addr token behavior; correctness depends on legacy assumptions.
- Some opcodes have version-specific overloads (e.g., `SINCOS`, `SGN`, `TEX` variants); incorrect table entries would silently misparse parameters.
- `shader_sm1_validate_instruction()` drops unexpected flags for `BREAKP`/`IF` with `FIXME`, potentially masking malformed input.
- Comment parsing handles `TEXT` blocks specially; malformed comment sizes can affect pointer walk if upstream bounds are wrong.

### Study notes
- Use this file to understand legacy D3D token grammar and arity/version rules.
- Compare with `shader_sm4.c` to see evolution from token stream parsing to DXBC-style declarations.
- If debugging “unsupported opcode” issues, start with `shader_get_opcode()` and the per-stage opcode tables.

