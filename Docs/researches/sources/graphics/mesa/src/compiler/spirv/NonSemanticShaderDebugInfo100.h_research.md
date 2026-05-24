# Research: sources/graphics/mesa/src/compiler/spirv/NonSemanticShaderDebugInfo100.h

Source group: `group-020883-a91f6cac4ce3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/compiler/spirv/GLSL.ext.AMD.h`
- **Purpose:** Khronos-style header defining SPIR-V AMD extension names and extended-instruction enum values used by Mesa’s SPIR-V frontend.
- **Important symbols/config:** `GLSLextAMDVersion/Revision`; extension name strings (`E_SPV_AMD_*`); enums `ShaderBallotAMD`, `ShaderTrinaryMinMaxAMD`, `ShaderExplicitVertexParameterAMD`, `GcnShaderAMD`.
- **Dependencies:** Consumed by AMD extension lowering code (notably `vtn_amd.c`) and any ExtInst import dispatch logic.
- **Integration role:** Provides stable numeric contracts for decoding AMD ExtInst opcodes from SPIR-V modules.
- **Risks:** Enum/value drift from upstream Khronos registry breaks decode correctness; “Bad/Count” sentinels must never be emitted by producer logic.
- **Study notes:** Cross-check enum values against AMD handler switches in `vtn_amd.c`.

### `sources/graphics/mesa/src/compiler/spirv/GLSL.std.450.h`
- **Purpose:** Defines the GLSL.std.450 extended instruction set opcode enum.
- **Important symbols/config:** `GLSLstd450Version/Revision`; `enum GLSLstd450` (math, pack/unpack, interpolation, NaN-aware ops).
- **Dependencies:** Used by `vtn_glsl450.c` to map ExtInst opcodes to NIR operations.
- **Integration role:** Numeric lookup table between SPIR-V ExtInst stream and Mesa lowering behavior.
- **Risks:** Missing handling in `vtn_glsl450.c` for any enum can cause compile failure; reserved/deprecated entries still need robust handling.
- **Study notes:** Compare each enum case with `vtn_nir_alu_op_for_spirv_glsl_opcode` + special-case handlers.

### `sources/graphics/mesa/src/compiler/spirv/NonSemanticShaderDebugInfo100.h`
- **Purpose:** Frozen snapshot of `NonSemantic.Shader.DebugInfo` v100 instruction/flag enums.
- **Important symbols/config:** `NonSemanticShaderDebugInfo100Version/Revision`; instruction enum; debug flags; encoding/type qualifier/operation enums.
- **Dependencies:** Used when parsing non-semantic debug instructions for tooling/debug paths.
- **Integration role:** Backward-compatible constant definitions for modules using old debug-info set.
- **Risks:** Snapshot is intentionally not updated; code expecting newer debug opcodes must include the newer header.
- **Study notes:** Verify parser paths distinguish this frozen header vs non-frozen unified debug info header.

### `sources/graphics/mesa/src/compiler/spirv/OpenCL.std.h`
- **Purpose:** Defines OpenCL extended instruction opcodes, with C++ namespace and C enum variants.
- **Important symbols/config:** `OpenCLLIB::Entrypoints` and `enum OpenCLstd_Entrypoints`; explicit numeric opcode assignments.
- **Dependencies:** OpenCL ExtInst lowering (`vtn_opencl.c`, not shown) depends on these IDs.
- **Integration role:** ABI-style opcode mapping for OpenCL standard library extended instructions.
- **Risks:** Sparse/non-contiguous opcode values mean accidental renumbering is catastrophic; C/C++ variants must stay aligned.
- **Study notes:** Confirm opcode parity between namespaced and prefixed enums.

### `sources/graphics/mesa/src/compiler/spirv/gl_spirv.c`
- **Purpose:** Lightweight SPIR-V pre-validation for OpenGL specialization (`glSpecializeShader`-style checks) without full translation.
- **Important symbols/config:** `spirv_verify_gl_specialization_constants`; `vtn_validate_preamble_instruction`; `spec_constant_decoration_cb`; `SPIRV_VERIFY_*` returns.
- **Dependencies:** Uses VTN parser/builder internals (`vtn_private.h`) and public specialization structs (`nir_spirv.h`).
- **Integration role:** Early validation path: confirms entry point exists and specialization IDs referenced by app exist in module.
- **Risks:** Only partial parse by design; may miss other module issues until full `spirv_to_nir`; kernel-only ops in constant section trigger failure paths.
- **Study notes:** Follow control flow around `vtn_foreach_instruction` boundaries to understand where preamble/constant scanning stops.

### `sources/graphics/mesa/src/compiler/spirv/meson.build`
- **Purpose:** Build orchestration for SPIR-V frontend library, generators, tools, and tests.
- **Important symbols/config:** custom targets `vtn_gather_types.c`, `spirv_info.{h,c}`, `vtn_generator_ids.h`; `libvtn`; `spirv2nir`; conditional `vtn_bindgen2`; `spirv_tests`.
- **Dependencies:** Python + Mako generators; SPIR-V tools; NIR; mesautil/gtest/thread deps.
- **Integration role:** Ensures generated metadata and translator sources compile into static `libvtn` and optional utilities.
- **Risks:** Generator inputs (`spirv.core.grammar.json`, `spir-v.xml`) are source-of-truth; stale generated outputs or missing deps break build reproducibility.
- **Study notes:** Track feature guards (`with_tests`, `mesa-clc`, `with_tools.contains('nir')`) when reproducing build behavior.

### `sources/graphics/mesa/src/compiler/spirv/nir_spirv.h`
- **Purpose:** Public API and option surface for SPIR-V-to-NIR translation and specialization handling.
- **Important symbols/config:** `spirv_to_nir_options` (environment, capabilities, pointer formats, mediump behavior, debug callback, workarounds); specialization structs; verify API/result enum; helper alloc/free APIs.
- **Dependencies:** NIR core headers, shader info, address format types.
- **Integration role:** Contract between drivers/tools and SPIR-V frontend translator.
- **Risks:** Large option struct is easy to misconfigure; defaults matter (e.g., address formats, capability flags) and can silently alter IR semantics.
- **Study notes:** Map option fields to where they are consumed (`vtn_alu.c`, `vtn_cfg.c`, OpenCL/bindgen paths).

### `sources/graphics/mesa/src/compiler/spirv/spir-v.xml`
- **Purpose:** Upstream-style SPIR-V registry snapshot (tool IDs, opcode/enumerant reservation ranges, bitfield reservations).
- **Important symbols/config:** `<ids type="vendor">` tool IDs; opcode/enumerant reservation blocks by vendor.
- **Dependencies:** Parsed by generator scripts (notably `vtn_generator_ids_h.py`).
- **Integration role:** Metadata source for generated constants and identification mapping.
- **Risks:** Sync lag with upstream SPIRV-Headers can leave Mesa with outdated generator/tool ID mappings.
- **Study notes:** Inspect only relevant XML slices for generators to avoid conflating registry metadata with opcode grammar (which comes from JSON grammar file).

### `sources/graphics/mesa/src/compiler/spirv/spirv2nir.c`
- **Purpose:** CLI utility to load SPIR-V binary, choose entry point/stage, translate to NIR, optionally run simple optimization loop, print result.
- **Important symbols/config:** stage alias tables; `select_entry_point`; `--stage/--entry/--opengl/--optimize`; basic pass loop.
- **Dependencies:** `spirv_to_nir`, VTN helper for string decoding, NIR optimization passes.
- **Integration role:** Developer/test tool for frontend behavior and IR inspection.
- **Risks:** Minimal validation and error recovery; assumes well-formed instruction stream when iterating entry points.
- **Study notes:** Useful as repro harness for translator bugs before integrating with full driver stack.

### `sources/graphics/mesa/src/compiler/spirv/spirv_info_gen.py`
- **Purpose:** Code generator producing `spirv_info.h/.c` from SPIR-V grammar JSON.
- **Important symbols/config:** `collect_data`, `collect_opcodes`; Mako templates for capability struct, enum-to-string helpers, capability get/set switches.
- **Dependencies:** `spirv.core.grammar.json`, Python `mako`, JSON parser.
- **Integration role:** Keeps capability reflection/stringification synchronized with grammar.
- **Risks:** Template references script name typo in comment (`spirv_info_c.py`), but functional output still valid; alias handling relies on JSON schema stability.
- **Study notes:** Verify generated `spirv_capabilities` union aliasing strategy matches consumers expecting canonical field names.

### `sources/graphics/mesa/src/compiler/spirv/spirv_internal_exts.h`
- **Purpose:** Internal Mesa-only extension opcode placeholders.
- **Important symbols/config:** `SpvOpFConvertRUMesa`, `SpvOpFConvertRDMesa`.
- **Dependencies:** Internal translator/lowering paths that interpret these pseudo-op values.
- **Integration role:** Encodes internal-only behavior not from standard SPIR-V opcode space.
- **Risks:** Values `0/1` are not global SPIR-V opcodes; must remain confined to internal dispatch contexts.
- **Study notes:** Track where these defines are consumed to ensure no collision with real opcode handling.

### `sources/graphics/mesa/src/compiler/spirv/vtn_alu.c`
- **Purpose:** Core lowering of SPIR-V ALU and conversion ops (scalar/vector/matrix/cooperative handoff) to NIR.
- **Important symbols/config:** matrix helpers (`matrix_multiply`, transpose handling), mediump down/up-conversion paths, opcode→NIR mapping (`vtn_nir_alu_op_for_spirv_opcode`), fp-math control propagation, conversion decoration handling, derivative behavior, integer dot support, bitcast handling.
- **Dependencies:** `vtn_private.h`, `spirv_info.h`, heavy NIR builder/intrinsic API, SPIR-V enums/decoration semantics.
- **Integration role:** Central semantic translation layer from SPIR-V arithmetic/control decorations into NIR instructions/flags.
- **Risks:** High complexity and many spec corner cases (NaN/Inf/order, saturate/rounding, mixed bit widths, packed dot formats); regressions likely if changing fp-math control or mediump pathways.
- **Study notes:** Start with `vtn_handle_alu` dispatch skeleton, then deep-dive conversions and unordered/ordered compare implementations.

### `sources/graphics/mesa/src/compiler/spirv/vtn_amd.c`
- **Purpose:** Handles AMD-specific SPIR-V extended instruction sets and lowers them to NIR intrinsics/ops.
- **Important symbols/config:** handlers for `SPV_AMD_gcn_shader`, `shader_ballot`, `shader_trinary_minmax`, `shader_explicit_vertex_parameter`; mask packing for swizzles.
- **Dependencies:** `GLSL.ext.AMD.h` enums, NIR AMD intrinsics, VTN value/constant fetch helpers.
- **Integration role:** Vendor extension bridge from `OpExtInst` IDs to concrete NIR operations.
- **Risks:** Assumes constant operand layout for swizzle masks; malformed modules can hit `UNREACHABLE`; extension availability must be guarded elsewhere.
- **Study notes:** Validate operand indexing (`w[5+]`) against SPIR-V ExtInst operand conventions.

### `sources/graphics/mesa/src/compiler/spirv/vtn_bindgen2.c`
- **Purpose:** Converts OpenCL SPIR-V library modules into generated C/H wrappers containing serialized NIR callable functions.
- **Important symbols/config:** fixed `spirv_options` for OpenCL library mode; aggressive lowering/optimization pipeline; `lower_to_bindgen_return`; serialization + `nir_call_serialized`; printf blob embedding.
- **Dependencies:** `spirv_to_nir`, many NIR lowering passes, `nir_precompiled` helpers, `u_printf` singleton.
- **Integration role:** Tooling pipeline for producing bindgen-style runtime-callable NIR implementations from SPIR-V libs.
- **Risks:** Long pass pipeline is brittle to pass-order changes; assumes specific ABI convention (first param as return deref before rewrite).
- **Study notes:** Focus on ABI transformation (`load_param` rewrite) and late explicit-IO lowering choices for address formats.

### `sources/graphics/mesa/src/compiler/spirv/vtn_cfg.c`
- **Purpose:** Builds function/block CFG from SPIR-V and emits corresponding NIR control flow (structured or unstructured), including phi handling.
- **Important symbols/config:** function prepass (`vtn_cfg_handle_prepass_instruction`), parameter flattening helpers, call emission, switch parsing, phi two-pass variable strategy, structured vs unstructured mode (`MESA_SPIRV_FORCE_UNSTRUCTURED`).
- **Dependencies:** VTN IR structures, NIR CFG/call APIs, decoration/execution mode handling.
- **Integration role:** Converts SPIR-V CFG + function signatures into executable NIR function implementations.
- **Risks:** Phi emulation via temporaries can be subtle around unreachable blocks/early termination; mixed structured/unstructured paths can diverge semantically if modified carelessly.
- **Study notes:** Read `vtn_function_emit` end-to-end to understand post-CFG repair (`nir_repair_ssa_impl`, deref rematerialization).

### `sources/graphics/mesa/src/compiler/spirv/vtn_cmat.c`
- **Purpose:** Cooperative matrix type and instruction lowering (KHR/NV variants) into NIR cooperative-matrix intrinsics/calls.
- **Important symbols/config:** type setup for `OpTypeCooperativeMatrixKHR`; load/store/length/muladd/convert/transpose/reduce/per-element handlers; layout/use enum mapping; temporary cmat deref helpers.
- **Dependencies:** GLSL cooperative matrix type APIs, NIR cmat intrinsics, VTN pointer/memory operand utilities.
- **Integration role:** Specialized translation path for cooperative-matrix-capable shaders/kernels.
- **Risks:** Untyped pointer handling via byte-pointer cast is delicate; operand flags (signed/saturate/layout) must align exactly with NIR expectations.
- **Study notes:** Track where `vtn_handle_alu` defers to `vtn_handle_cooperative_alu` for cmat destinations.

### `sources/graphics/mesa/src/compiler/spirv/vtn_debug.c`
- **Purpose:** Optional SPIR-V binary disassembler helper for debugging.
- **Important symbols/config:** `spirv_print_asm`; SPIRV-Tools guarded by `HAVE_SPIRV_TOOLS`; debug options for color/offsets.
- **Dependencies:** SPIRV-Tools C API when available; Mesa debug flags.
- **Integration role:** Diagnostics utility for human-readable SPIR-V dumps in error/debug flows.
- **Risks:** Silent feature gap when built without SPIRV-Tools (prints fallback message only).
- **Study notes:** Useful to correlate parser failures with raw assembly offsets when `MESA_SPIRV_DEBUG(OFFSETS)` is enabled.

### `sources/graphics/mesa/src/compiler/spirv/vtn_gather_types_c.py`
- **Purpose:** Generates `vtn_gather_types.c` mapping each opcode to result/result-type operand indices.
- **Important symbols/config:** `find_result_types` scans grammar instructions; asserts typed/untyped opcode assumptions; template emits `vtn_set_instruction_result_type`.
- **Dependencies:** `spirv.core.grammar.json`, Mako.
- **Integration role:** Automates early typing association during instruction scanning.
- **Risks:** Hardcoded `untyped_insts` list can go stale as grammar evolves; strict asserts can fail generation on schema/spec changes.
- **Study notes:** If new opcodes fail generation, update untyped opcode allowlist and assumptions first.

### `sources/graphics/mesa/src/compiler/spirv/vtn_generator_ids_h.py`
- **Purpose:** Generates enum of SPIR-V generator tool IDs from `spir-v.xml`.
- **Important symbols/config:** name normalization (`tool` attribute lower/replace); emitted `enum vtn_generator`.
- **Dependencies:** XML registry and Mako template.
- **Integration role:** Enables identifying producer generator IDs in SPIR-V module metadata.
- **Risks:** Only entries with `tool` attribute are emitted; vendor IDs lacking tool names are skipped by design.
- **Study notes:** Sanitization may collapse distinct names if normalization collisions occur; worth checking when adding new tools.

### `sources/graphics/mesa/src/compiler/spirv/vtn_glsl450.c`
- **Purpose:** Lowers GLSL.std.450 ExtInst operations to NIR, including complex math and interpolation behavior.
- **Important symbols/config:** determinant/inverse builders; opcode mapping `vtn_nir_alu_op_for_spirv_glsl_opcode`; special handling for `Modf/Frexp`, NaN/Inf-sensitive ops (`Step`, `NMin/NMax/NClamp`, unordered behavior), mediump conversion path, interpolation intrinsics.
- **Dependencies:** `GLSL.std.450.h`, VTN helpers, NIR math/builtin builders.
- **Integration role:** Main implementation of GLSL extended instruction semantics within SPIR-V frontend.
- **Risks:** Numerical corner cases are explicitly handled; refactors can easily break spec/driver compatibility (notably NaN/Inf and precision behavior).
- **Study notes:** Compare “default ALU mapping” vs explicit per-op custom cases to understand where strict semantics diverge from direct NIR ops.

