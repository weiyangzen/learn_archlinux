# Research: sources/graphics/mesa/src/microsoft/compiler/dxil_buffer_test.c

Source group: `group-021642-6d61a0b20cad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/microsoft/compiler/dxcapi.h`

- **Purpose:** Declares the DXC COM-style API surface (class IDs, interface IDs, function entry points, compiler/result/blob interfaces, flags, and constants) used by consumers to compile/inspect DXIL.
- **Important symbols/config:** `DxcCreateInstance`/`DxcCreateInstance2`; `DXC_CP_*`; `DXC_PART_*`; `DXC_ARG_*`; core interfaces (`IDxcUtils`, `IDxcCompiler3`, `IDxcResult`, `IDxcValidator`, `IDxcContainerBuilder`, etc.); cross-platform UUID emulation macros (`CROSS_PLATFORM_UUIDOF`, `__CRT_UUID_DECL`) for non-Windows builds.
- **Dependencies:** COM-style types (`IUnknown`, `GUID`, `HRESULT`, `REFIID` etc.) and SAL annotations; on non-Windows it defines fallback COM interface stubs and UUID behavior.
- **Integration role:** Serves as ABI/API contract between this Mesa-side DXIL pipeline and DXC-compatible tooling/runtime expectations.
- **Risks:** Very sensitive to binary compatibility; UUID or signature drift breaks interface creation/querying; mixed legacy/new interfaces can cause misuse if callers pick deprecated paths.
- **Study notes:** Treat this as reference schema; focus on `IDxcCompiler3 + IDxcUtils + IDxcResult` as preferred modern path.

## FILE: `sources/graphics/mesa/src/microsoft/compiler/dxil_buffer.c`

- **Purpose:** Implements low-level bitstream writer for DXIL/LLVM bitcode emission.
- **Important symbols/config:** `dxil_buffer_emit_bits`, `dxil_buffer_emit_vbr_bits`, `dxil_buffer_align`, internal `flush_dword`; `abbrev_width` state tracks current abbreviation ID width.
- **Dependencies:** `util/blob.h` blob allocator/writer.
- **Integration role:** Core primitive used by `dxil_module.c` to serialize blocks/records/abbreviations.
- **Risks:** Heavy reliance on `assert` for invariants (width/range/state); malformed calls in release builds could silently corrupt stream.
- **Study notes:** Bit packing is little-endian-at-dword-write boundary; VBR path mirrors LLVM bitcode varint chunking.

## FILE: `sources/graphics/mesa/src/microsoft/compiler/dxil_buffer.h`

- **Purpose:** Public interface and state struct for the DXIL bit buffer utility.
- **Important symbols/config:** `struct dxil_buffer { blob, buf, buf_bits, abbrev_width }`; inline `dxil_buffer_emit_abbrev_id`.
- **Dependencies:** `util/blob.h`.
- **Integration role:** Shared contract for all bitcode serialization layers.
- **Risks:** Callers must align/finish correctly; partial buffered bits are not auto-flushed unless aligned.
- **Study notes:** `abbrev_width` is semantic state, not just storage detail; block-entry/exit code must keep it synchronized.

## FILE: `sources/graphics/mesa/src/microsoft/compiler/dxil_buffer_test.c`

- **Purpose:** Unit-style validation of bit emission/alignment/VBR behavior.
- **Important symbols/config:** `assert_blob_data`, test cases `align`, `emit_bits`, `emit_vbr_bits`.
- **Dependencies:** `dxil_buffer.h`, libc asserts/stdout.
- **Integration role:** Guards against regressions in serialization primitives relied upon by full module/container emitters.
- **Risks:** Narrow coverage (mostly happy path; no OOM/error-path checks).
- **Study notes:** Expected bytes clarify exact packed output and confirm deterministic bit ordering.

## FILE: `sources/graphics/mesa/src/microsoft/compiler/dxil_container.c`

- **Purpose:** Builds DXIL container parts (`DXBC` wrapper + part table + part payloads).
- **Important symbols/config:** `dxil_container_add_features`, `dxil_container_add_io_signature`, `dxil_container_add_state_validation`, `dxil_container_add_module`, `dxil_container_write`; part header bookkeeping and offset table generation.
- **Dependencies:** `dxil_container.h`, `dxil_module.h`, Mesa string buffer, blob API.
- **Integration role:** Final packaging stage after module bitcode emission; emits validator-consumable parts (`DXIL`, `PSV0`, signatures, features).
- **Risks:** Validator-version conditional layout is fragile; geometry-shader pre-1.8 dependency-table compatibility workaround mutates tables and can mask data issues.
- **Study notes:** Pay attention to size calculations/padding and semantic-name dedup rules (`validator_7` behavior differs from older validators).

## FILE: `sources/graphics/mesa/src/microsoft/compiler/dxil_container.h`

- **Purpose:** Declares container structures, part/resource enums, and container assembly APIs.
- **Important symbols/config:** `DXIL_MAX_PARTS`, `enum dxil_part_fourcc`, `struct dxil_validation_state`, `DXIL_FOURCC`.
- **Dependencies:** `util/blob.h`, `dxil_signature.h`, forward use of `dxil_module`.
- **Integration role:** Shared interface between module generation and final binary container writer.
- **Risks:** Hard part cap (`DXIL_MAX_PARTS=8`) can become limiting if extra parts are added.
- **Study notes:** Enum values must stay aligned with DXIL spec fourcc constants.

## FILE: `sources/graphics/mesa/src/microsoft/compiler/dxil_dump.c`

- **Purpose:** Human-readable dumper for internal DXIL module IR/state.
- **Important symbols/config:** `dxil_dump_module`; many `dump_*` helpers for types/functions/instructions/metadata/signatures/PSV; opcode/predicate string maps.
- **Dependencies:** `dxil_internal.h`, `dxil_module.h`, `dxil_dump_decls.h`, Mesa list/string buffer.
- **Integration role:** Debug/inspection tooling for compiler development and validation.
- **Risks:** Diagnostic formatting bugs can mislead debugging; some field formatting appears error-prone (e.g., packed bitfield display logic).
- **Study notes:** Good map of internal IR model; reading this alongside emit code helps correlate in-memory objects to serialized output.

## FILE: `sources/graphics/mesa/src/microsoft/compiler/dxil_dump.h`

- **Purpose:** Public API for dumper lifecycle and module dump entrypoint.
- **Important symbols/config:** `dxil_dump_create`, `dxil_dump_free`, `dxil_dump_buf_to_file`, `dxil_dump_module`.
- **Dependencies:** `stdio.h`, forward declarations only.
- **Integration role:** Keeps dump facility optional and decoupled from core emit path.
- **Risks:** Minimal; caller must manage lifetime.
- **Study notes:** Interface is intentionally small; all formatting logic is private in `.c`.

## FILE: `sources/graphics/mesa/src/microsoft/compiler/dxil_dump_decls.h`

- **Purpose:** Private declaration table + static lookup arrays shared inside `dxil_dump.c`.
- **Important symbols/config:** `DIXL_DUMP_DECL` include guard enforcement; prototypes for all static dump helpers; string tables for binops/cmp/casts/component types.
- **Dependencies:** `dxil_module.h`.
- **Integration role:** Organizes otherwise large static function surface in dumper implementation.
- **Risks:** Misspelling in macro name (`DIXL` vs `DXIL`) is intentional here but easy to mishandle during refactors.
- **Study notes:** Opcode-to-string arrays encode presentation policy and are useful for reverse-mapping dumps.

## FILE: `sources/graphics/mesa/src/microsoft/compiler/dxil_enums.c`

- **Purpose:** Converts Mesa/GLSL/NIR type/topology concepts into DXIL enums.
- **Important symbols/config:** `dxil_get_prog_sig_comp_type`, `dxil_get_comp_type`, `dxil_get_resource_kind`, `dxil_get_input_primitive`, `dxil_get_primitive_topology`, `dxil_overload_suffix`.
- **Dependencies:** `glsl_types.h`, `nir.h`, `util/u_debug.h`.
- **Integration role:** Semantic bridge between frontend IR and DXIL encoding metadata.
- **Risks:** Several mappings intentionally coerce types (e.g., some 64-bit/bool signature mappings), so incorrect assumptions here can cause signature/type mismatches.
- **Study notes:** `UNREACHABLE` paths show unsupported IR cases; these are key when extending shader feature coverage.

## FILE: `sources/graphics/mesa/src/microsoft/compiler/dxil_enums.h`

- **Purpose:** Central DXIL enum catalog + mapper function declarations.
- **Important symbols/config:** Large enum sets for semantics, signature/component types, resources, attrs, atomics, topology, overloads.
- **Dependencies:** `shader_enums.h`, forward GLSL declarations.
- **Integration role:** Shared constants used by module builder, dumper, container assembly, and frontend translators.
- **Risks:** Header guard typo (`DIXL_ENUMS_H`) is consistent but nonstandard; enum numeric drift would break spec alignment.
- **Study notes:** Treat as authoritative local mirror of DXIL constants; comments note provenance from DXC headers.

## FILE: `sources/graphics/mesa/src/microsoft/compiler/dxil_function.c`

- **Purpose:** Resolves/creates DXIL intrinsic function declarations and typed signatures.
- **Important symbols/config:** `predefined_funcs[]` descriptor table; `dxil_get_function`; `dxil_alloc_func`/`dxil_alloc_func_with_rettype`; descriptor parser `get_type_from_string`; RB-tree cache keyed by `(name, overload)`.
- **Dependencies:** `dxil_function.h`, `dxil_module.h`, `util/rb_tree.h`.
- **Integration role:** Provides canonical intrinsic declarations used when emitting call instructions.
- **Risks:** String-based signature DSL is compact but brittle; bad descriptors can fail late via asserts/UNREACHABLE; function-name validity is hardcoded.
- **Study notes:** Understand descriptor chars first (`O`, `R`, `@`, `*`, etc.); this file is the intrinsic ABI gate for call emission.

## FILE: `sources/graphics/mesa/src/microsoft/compiler/dxil_function.h`

- **Purpose:** Declares intrinsic signature descriptor tokens and function allocation APIs.
- **Important symbols/config:** `DXIL_FUNC_PARAM_*` token defines; `dxil_get_function` and allocation helpers.
- **Dependencies:** `dxil_module.h`, `util/rb_tree.h`.
- **Integration role:** External contract for code that needs typed intrinsic declarations.
- **Risks:** API comments include typos and examples; misuse of descriptor strings can produce incorrect IR signatures.
- **Study notes:** Prefer `dxil_get_function` for known intrinsics; use raw alloc helpers only for custom/explicit declarations.

## FILE: `sources/graphics/mesa/src/microsoft/compiler/dxil_internal.h`

- **Purpose:** Internal IR data model for DXIL module construction (types, values, instructions, metadata, attrs).
- **Important symbols/config:** `struct dxil_type`, `dxil_value`, `dxil_instr*` variants, `dxil_const`, `dxil_mdnode`, `attrib_set`.
- **Dependencies:** `dxil_module.h`, Mesa list utilities, `<malloc.h>` consistency note for `alloca`.
- **Integration role:** Backbone shared by emitter, dumper, and helper builders.
- **Risks:** Tight coupling and many raw pointers/list links; structural invariants are mostly enforced by asserts.
- **Study notes:** This is the schema to understand before touching emit/dump logic.

## FILE: `sources/graphics/mesa/src/microsoft/compiler/dxil_module.c`

- **Purpose:** Main DXIL bitcode module builder: type interning, constant/metadata/function IR creation, instruction emission, and final LLVM-bitcode serialization.
- **Important symbols/config:** `dxil_module_init/release`, rich `dxil_module_get_*_type/const` APIs, instruction emitters (`dxil_emit_*`), serialization pipeline (`dxil_emit_module`) with block/record/abbrev definitions.
- **Dependencies:** `dxil_module.h`, `dxil_internal.h`, `dxil_buffer`, Mesa utils (`rb_tree`, `ralloc`, math/macros), NIR/GLSL-related helpers.
- **Integration role:** Central compiler backend component feeding `dxil_container` with serialized module bitcode.
- **Risks:** Complex stateful serializer with many implicit invariants (value ID assignment, relative ID deltas, block nesting, abbrev widths); assert-heavy safety means release-mode latent corruption risks if caller contracts break.
- **Study notes:** Best reading path is: init/type intern -> IR builders -> `assign_values` -> block emit order in `dxil_emit_module`; abbreviation tables are critical for bitstream compatibility/perf.

