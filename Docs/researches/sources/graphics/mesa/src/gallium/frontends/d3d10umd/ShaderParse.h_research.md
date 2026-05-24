# Research: sources/graphics/mesa/src/gallium/frontends/d3d10umd/ShaderParse.h

Source group: `group-021177-558b14c4171b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/frontends/d3d10umd/ShaderDump.h`

**Purpose**
- Declares debug/dump helpers for D3D10 shader bytecode: raw binary and tokenized views.

**Important symbols/config**
- `dx10_shader_dump_binary(const unsigned *code)`
- `dx10_shader_dump_tokens(const unsigned *code)`
- C linkage guards for C++ consumers.

**Dependencies**
- No direct includes here; relies on consumers to provide compatible shader token data layout.

**Integration role**
- Used by translation/debug paths (notably TGSI translation) to emit readable diagnostics when `st_debug` flags request dumps or unsupported ops appear.

**Risks**
- Header-only API contract; misuse risk is mostly passing invalid `code` pointers.

**Study notes**
- Pair with `ShaderDump.cpp` and call sites in `ShaderTGSI.c` to understand actual dump format and when it triggers.


## `sources/graphics/mesa/src/gallium/frontends/d3d10umd/ShaderParse.c`

**Purpose**
- Parses D3D10 tokenized shader bytecode into structured `Shader_opcode` records for later translation.

**Important symbols/config**
- `Shader_parse_init`: decodes program header (`type`, `major/minor`, `size`).
- `Shader_parse_opcode`: core instruction parser; handles:
  - opcode table-driven operand counts/flags (`opcode_info[]`),
  - custom-data immediate constant buffers,
  - opcode-specific controls (saturate/test/resinfo/declarations),
  - destination/source operands, swizzles/modifiers, immediates,
  - trailing declaration payloads.
- `Shader_opcode_free`: frees `CUSTOMDATA` constant-buffer allocation.
- Flags: `OP_NOT_DONE`, `OP_SATURATE`, `OP_TEST_BOOLEAN`, `OP_DCL`, `OP_RESINFO_RET_TYPE`.

**Dependencies**
- `ShaderParse.h` types.
- D3D10 decode macros/enums (from `DriverIncludes.h` transitively).
- `Debug.h` (`debug_printf`, unsupported logging macros).
- Mesa alloc helpers (`MALLOC`, `FREE`) and `memcpy/memset/assert`.

**Integration role**
- Front-end parser stage feeding `Shader_tgsi_translate` in `ShaderTGSI.c`.
- Defines what opcode metadata/operands downstream translation receives.

**Risks**
- Heavy `assert`-based validation: malformed/unexpected bytecode likely aborts in debug builds.
- Explicitly unsupported index representations/opcodes (`OP_NOT_DONE`) are skipped with limited semantic handling.
- Customdata assumes class `DCL_IMMEDIATE_CONSTANT_BUFFER`.
- Relies on instruction `length` consistency; corruption can break parser invariants.

**Study notes**
- `opcode_info[]` is a key capability map; compare with TGSI mapping table for coverage gaps.
- Check all `assert(0)` branches for potential robustness hardening in release/error paths.


## `sources/graphics/mesa/src/gallium/frontends/d3d10umd/ShaderParse.h`

**Purpose**
- Public parser/IR definitions shared between parser and TGSI translator.

**Important symbols/config**
- Core structs:
  - `Shader_header`, `Shader_parser`
  - operand/index model: `Shader_operand`, `Shader_index`, `Shader_relative_operand`, dst/src wrappers
  - `Shader_opcode` with opcode-specific union fields
  - customdata structs (`dx10_customdata`, immediate const buffer)
- Limits:
  - `SHADER_MAX_DST_OPERANDS = 2`
  - `SHADER_MAX_SRC_OPERANDS = 5`
- APIs:
  - `Shader_parse_init`, `Shader_parse_opcode`, `Shader_opcode_free`
  - `Shader_tgsi_translate`

**Dependencies**
- `DriverIncludes.h` for D3D10 token enums and TGSI types (`tgsi_token` forward usage context).

**Integration role**
- Contract between bytecode parsing (`ShaderParse.c`) and emission (`ShaderTGSI.c`), including all decoded metadata used for translation decisions.

**Risks**
- Fixed operand-array sizes rely on parser table correctness; new opcodes with larger arity would require updates.
- Bitfield and enum usage assumes stable D3D token definitions.

**Study notes**
- Read alongside parser implementations to map which fields are always initialized vs opcode-conditional.


## `sources/graphics/mesa/src/gallium/frontends/d3d10umd/ShaderTGSI.c`

**Purpose**
- Converts parsed D3D10 shader opcodes into TGSI tokens via `tgsi_ureg` builder.

**Important symbols/config**
- `opcode_xlate[]`: D3D opcode -> `{format, tgsi opcode}` mapping.
  - Uses sentinels: `TGSI_LOG_UNSUPPORTED`, `TGSI_EXPAND`.
- Translation state: `struct Shader_xlate` tracks temps, IO declarations, resources/samplers, call/label fixups, clip/cull mapping, etc.
- Key helpers:
  - semantic/interpolation translation (`translate_system_name`, `translate_interpolation`)
  - operand translation (`translate_*operand`, indexable/relative support)
  - declaration helpers (`dcl_*`)
  - texture sample emission (`sample_ureg_emit`)
  - scalar-expansion helper (`expand_unary_to_scalarf`)
- Main entry: `Shader_tgsi_translate(const unsigned *code, unsigned *output_mapping)`:
  1. parse header/opcodes,
  2. emit TGSI declarations/instructions,
  3. resolve call-label fixups,
  4. return TGSI token stream.

**Dependencies**
- Parser (`ShaderParse.h`) and dump API (`ShaderDump.h`).
- Gallium/TGSI APIs: `pipe/p_state.h`, `tgsi_ureg.h`, `tgsi_dump.h`.
- Debug/config macros (`st_debug`, `ST_DEBUG_*`, `LOG_UNSUPPORTED`).

**Integration role**
- Central shader lowering path in this D3D10 UMD frontend: turns D3D bytecode into Gallium-consumable TGSI program state.

**Risks**
- Large reliance on `assert` and many `LOG_UNSUPPORTED` fallbacks; functional coverage is incomplete for some D3D10/10.1 features.
- Fixed-size arrays (temps/inputs/outputs/resources/samplers/calls/labels) can overflow if assumptions break.
- Clip/cull distance handling explicitly marked “quite broken” due model mismatch.
- Behavior differences patched manually (FTOI/FTOU clamping, face/position conventions); correctness depends on nuanced assumptions.
- Some old/new texture op paths depend on debug flags (`ST_DEBUG_OLD_TEX_OPS`) and diverge semantically.

**Study notes**
- Start from `opcode_xlate[]` and switch cases to identify “direct”, “expanded”, and unsupported opcodes.
- Track declaration opcodes (`DCL_*`) first; many later operand translations assume prior declaration state.
- Inspect call/label fixup logic for subroutine correctness under complex control flow.


## `sources/graphics/mesa/src/gallium/frontends/d3d10umd/State.h`

**Purpose**
- Defines core UMD-side state objects and handle-casting utilities bridging D3D10 DDI handles and Gallium objects.

**Important symbols/config**
- Feature toggles:
  - `SUPPORT_MSAA 0`, `SUPPORT_D3D10_1 0`, `SUPPORT_D3D11 0`.
- Major structs:
  - `Adapter`, `Device`, `Resource`, `Shader`, view/state wrappers (`RenderTargetView`, `DepthStencilView`, `BlendState`, etc.), `Query`, `ElementLayout`.
- Extensive inline cast helpers:
  - `Cast*` from D3D/DDI handles to internal structs and to `pipe_*` pointers.
- `SetError` helper routes HRESULT failures via UM callbacks.
- `Device` aggregates pipeline state caches, bound resources/samplers, callbacks, query/predicate state, vertex/index state, SO targets.

**Dependencies**
- `DriverIncludes.h` (DDI types), Gallium headers (`pipe_context`, `pipe_resource`, etc. through includes), `cso_context`, hash table utility.

**Integration role**
- Shared type hub across frontend modules (`Device.cpp`, `Shader.cpp`, draw/input/output paths) for object lifetime/state binding and callback plumbing.

**Risks**
- Numerous raw pointers/handles require strict lifetime discipline.
- Dual `CastDevice` overloads for different handle types can hide misuse if wrong handle kind is passed.
- Feature macros set to 0 indicate explicit capability gaps that higher layers must tolerate.
- Minimal runtime validation in cast helpers; invalid `pDrvPrivate` yields UB.

**Study notes**
- Map each struct to its create/destroy/bind functions in corresponding `.cpp` files.
- Verify where `output_mapping`/`output_resolved` in `Shader` are consumed for linkage semantics.


## `sources/graphics/mesa/src/gallium/frontends/d3d10umd/meson.build`

**Purpose**
- Build definition for the `d3d10umd` static library in Mesa Gallium frontend.

**Important symbols/config**
- `libd3d10umd = static_library('d3d10umd', ...)`
- Sources include parser/translator files: `ShaderParse.c`, `ShaderTGSI.c`, `ShaderDump.cpp`, plus device/state pipeline files.
- Compiler arg tweak for GCC syntax: `-Wno-unknown-pragmas`.
- Include dirs: `inc_include`, `inc_src`, `inc_gallium`, `inc_gallium_aux`, `inc_winddk`.
- Dependency: `idep_mesautilformat`.

**Dependencies**
- Meson environment variables (`cc`, include dir objects, dependency objects) provided by parent build scripts.

**Integration role**
- Registers this frontend as a static component consumed by higher-level Mesa build targets.

**Risks**
- Static linking means ABI boundaries are internal; but missing/extra source entries can silently skew feature availability.
- Warning suppression may hide pragma-related portability issues.

**Study notes**
- Cross-check with parent Gallium meson files to see when `libd3d10umd` is selected and linked into final drivers/components.

