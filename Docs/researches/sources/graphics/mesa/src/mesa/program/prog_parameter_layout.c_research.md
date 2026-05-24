# Research: sources/graphics/mesa/src/mesa/program/prog_parameter_layout.c

Source group: `group-021628-3b70dd2bf3f6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/mesa/program/arbprogparse.c`
- **Purpose:** Entry points for parsing ARB assembly vertex/fragment program strings into `gl_program`.
- **Important symbols/config:** `_mesa_parse_arb_fragment_program`, `_mesa_parse_arb_vertex_program`; temporary `struct gl_program prog` + `asm_parser_state`; target assertions (`GL_*_PROGRAM_ARB`).
- **Dependencies:** `_mesa_parse_arb_program` (parser core), `prog_parameter` list management, instruction arrays, context error reporting.
- **Integration role:** Commits parse result into existing `program` only on success; copies counts/flags, textures/samplers, fragment options (`OriginUpperLeft`, `PixelCenterInteger`, `Fog`, discard usage), and replaces instruction/parameter storage.
- **Risks:** Manual field-by-field copy can drift when `gl_program` grows; ownership transfer relies on correct `ralloc_free`/free-parameter sequencing.
- **Study notes:** This is the transactional “apply parsed program” boundary between parser state and runtime `gl_program`.

### FILE: `sources/graphics/mesa/src/mesa/program/arbprogparse.h`
- **Purpose:** Public declarations for ARB vertex/fragment parser entry points.
- **Important symbols/config:** `_mesa_parse_arb_vertex_program`, `_mesa_parse_arb_fragment_program`.
- **Dependencies:** Forward declarations of `gl_context` / `gl_program`; `glheader` types.
- **Integration role:** Thin ABI surface used by higher GL API paths that feed program strings.
- **Risks:** Minimal; signature changes ripple widely.
- **Study notes:** Good anchor header for call-site tracing of ARB assembly ingestion.

### FILE: `sources/graphics/mesa/src/mesa/program/dummy_errors.c`
- **Purpose:** Fallback implementation for out-of-memory reporting.
- **Important symbols/config:** `_mesa_error_no_memory(const char *caller)`.
- **Dependencies:** `main/errors.h`, `fprintf(stderr, ...)`.
- **Integration role:** Ensures linkability when full error subsystem path isn’t present.
- **Risks:** No newline in message; very limited diagnostics.
- **Study notes:** Utility stub, not core program logic.

### FILE: `sources/graphics/mesa/src/mesa/program/meson.build`
- **Purpose:** Build-generation rules for lexer/parser sources.
- **Important symbols/config:** `mesa_lex` (`program_lexer.l` -> `lex.yy.c`), `program_parse_tab` (`program_parse.y` -> `program_parse.tab.[ch]`), bison flag split for bison/non-bison yacc.
- **Dependencies:** `prog_flex`, `prog_bison`, `yacc_is_bison`.
- **Integration role:** Produces C sources consumed by ARB/NV program parser pipeline.
- **Risks:** Toolchain flag mismatch can break generated headers.
- **Study notes:** Parser behavior changes often require rebuild of generated outputs via these targets.

### FILE: `sources/graphics/mesa/src/mesa/program/prog_cache.c`
- **Purpose:** Hash-table cache mapping opaque state keys to compiled/selected `gl_program`.
- **Important symbols/config:** `gl_program_cache`, `cache_item`, `hash_key`, `rehash`, `_mesa_search_program_cache`, `_mesa_program_cache_insert`.
- **Dependencies:** GL program ref helpers, `malloc/free`, key `memcmp`.
- **Integration role:** Speeds state-based program reuse in fixed-function / assembly paths.
- **Risks:** Stores raw program pointer with “no refcount change”; caller lifetime guarantees are critical. Table growth policy may clear cache aggressively at large sizes.
- **Study notes:** Includes one-entry fast path (`cache->last`) and separate cleanup paths for shader-vs-program reference types.

### FILE: `sources/graphics/mesa/src/mesa/program/prog_cache.h`
- **Purpose:** Opaque cache API for program lookup/insert/lifecycle.
- **Important symbols/config:** `struct gl_program_cache` opaque type; create/delete/search/insert APIs.
- **Dependencies:** `gl_context`, `gl_program`, `glheader`.
- **Integration role:** Encapsulates cache internals from consumers.
- **Risks:** API doesn’t encode ownership semantics; users must know insert doesn’t incref.
- **Study notes:** Pair with `program.c` context init/free usage.

### FILE: `sources/graphics/mesa/src/mesa/program/prog_instruction.c`
- **Purpose:** Instruction metadata and utility helpers for Mesa program IR.
- **Important symbols/config:** `_mesa_init_instructions`, `InstInfo[]`, `_mesa_num_inst_src_regs`, `_mesa_num_inst_dst_regs`, `_mesa_opcode_string`.
- **Dependencies:** `prog_instruction.h` opcode enum contract.
- **Integration role:** Central opcode arity/name table used by parser, printer, and translators.
- **Risks:** `InstInfo` index must stay exactly aligned with `enum prog_opcode`; asserts catch divergence only in debug.
- **Study notes:** `MAX_OPCODE`/table sync is a critical maintenance invariant.

### FILE: `sources/graphics/mesa/src/mesa/program/prog_instruction.h`
- **Purpose:** Defines Mesa assembly-like IR: opcodes, swizzles, source/dest register bitfields, instruction struct.
- **Important symbols/config:** `enum prog_opcode`, swizzle/negate macros, `INST_INDEX_BITS=12`, `prog_src_register`, `prog_dst_register`, `prog_instruction`.
- **Dependencies:** `glheader`; consumed across parser, optimizer, print, NIR lowering.
- **Integration role:** Core ABI for ARB_vp/fp and related legacy paths.
- **Risks:** Bitfield widths constrain uniform/temp/address limits; changing enum/order impacts many tables.
- **Study notes:** Read alongside parser lexer/grammar and translator (`prog_to_nir.c`) for end-to-end semantics.

### FILE: `sources/graphics/mesa/src/mesa/program/prog_parameter.c`
- **Purpose:** Creation/storage/deduplication of program parameter lists (constants, uniforms, state vars).
- **Important symbols/config:** `_mesa_add_parameter`, `_mesa_add_typed_unnamed_constant`, `_mesa_add_state_reference`, `_mesa_reserve_parameter_storage`, `_mesa_disallow_parameter_storage_realloc`, `_mesa_recompute_parameter_bounds`.
- **Dependencies:** `prog_statevars` (state tokens/flags/string), aligned allocation helpers.
- **Integration role:** Canonical backing store for program constants/state references used during execution and uploading.
- **Risks:** Complex offset/alignment/padding logic (vec4 + 64-bit alignment) is error-prone; reallocation disallow path aborts hard on overflow.
- **Study notes:** Constant dedup with optional swizzle is an important optimization for ARB assembly immediates.

### FILE: `sources/graphics/mesa/src/mesa/program/prog_parameter.h`
- **Purpose:** Parameter-file/type definitions and parameter-list API.
- **Important symbols/config:** `gl_register_file` enum, `gl_constant_value` union, `gl_program_parameter`, `gl_program_parameter_list`, datatype helper `_mesa_gl_datatype_is_64bit`.
- **Dependencies:** `prog_statevars.h`; GL enum types.
- **Integration role:** Shared contract for parser, state upload, backend translation, debug printing.
- **Risks:** Assumptions about sorted groups (`UniformBytes`, first/last state var indices) must be maintained by mutating code.
- **Study notes:** `PROGRAM_STATE_VAR`, `PROGRAM_CONSTANT`, `PROGRAM_UNIFORM` are unified in one list but semantically distinct at update time.

### FILE: `sources/graphics/mesa/src/mesa/program/prog_parameter_layout.c`
- **Purpose:** Rebuilds parser-produced parameter list into execution-friendly order and fixes instruction indices.
- **Important symbols/config:** `_mesa_layout_parameters` 4-pass algorithm; `_mesa_combine_swizzles`; indirect array copier; state-var sorting.
- **Dependencies:** parser state (`asm_parser_state`), instruction symbols/bindings, parameter APIs.
- **Integration role:** Bridges parse-time symbolic bindings to finalized compact parameter indexing.
- **Risks:** Multi-pass index rewrites are delicate; duplicate indirect state detection fails layout (`GL_FALSE`).
- **Study notes:** Pass ordering is key: indirect first, constants dedup, state vars sorted, then state-var index fixup.

### FILE: `sources/graphics/mesa/src/mesa/program/prog_parameter_layout.h`
- **Purpose:** Declarations for swizzle composition and parameter layout finalization.
- **Important symbols/config:** `_mesa_combine_swizzles`, `_mesa_layout_parameters`.
- **Dependencies:** `asm_parser_state` forward declaration.
- **Integration role:** Small interface between parser core and layout implementation.
- **Risks:** None beyond caller expectations.
- **Study notes:** Useful seam for debugging parser-to-runtime parameter mapping issues.

### FILE: `sources/graphics/mesa/src/mesa/program/prog_print.c`
- **Purpose:** Debug/diagnostic pretty-printers for instructions, programs, inputs/outputs, parameter lists, shader dumps.
- **Important symbols/config:** register/input/output string mappers, `_mesa_fprint_instruction_opt`, `_mesa_fprint_program_opt`, `_mesa_print_program_parameters`, `_mesa_write_shader_to_file`.
- **Dependencies:** opcode metadata, state-string conversion, context for live state parameter load.
- **Integration role:** Human-readable introspection for legacy program IR and state-derived constants.
- **Risks:** Static internal buffers (`reg_string`, swizzle/writemask helpers, `binary`) are non-reentrant/thread-unsafe.
- **Study notes:** ARB print mode reveals how internal indices map back to spec-style names.

### FILE: `sources/graphics/mesa/src/mesa/program/prog_print.h`
- **Purpose:** Public debug-print API for program IR and parameters.
- **Important symbols/config:** `gl_prog_print_mode` (`ARB` vs `DEBUG`) and function declarations.
- **Dependencies:** `prog_parameter.h`, stdio, GL types.
- **Integration role:** Called by parser debug blocks and external diagnostics.
- **Risks:** Declares `_mesa_condcode_string` not shown in this file set; implemented elsewhere.
- **Study notes:** Good entrypoint for adding targeted logging without touching core execution paths.

### FILE: `sources/graphics/mesa/src/mesa/program/prog_statevars.c`
- **Purpose:** Resolves symbolic state tokens (`STATE_*`) into runtime constant values; computes dirtiness flags; stringifies state references; merges state params.
- **Important symbols/config:** `fetch_state`, `_mesa_program_state_flags`, `_mesa_program_state_string`, `_mesa_load_state_parameters`, `_mesa_upload_state_parameters`, `_mesa_optimize_state_parameters`.
- **Dependencies:** Broad `gl_context` subsystems (lighting, matrices, fog, framebuffer, tessellation, blending, etc.), parameter list metadata.
- **Integration role:** Core dynamic-uniform update path for ARB assembly/fixed-function style state tracking.
- **Risks:** Huge switch with many memory-layout assumptions (`STATIC_ASSERT`-guarded but brittle); merge optimization mutates list shape and names.
- **Study notes:** Distinguish `load` (writes list storage) vs `upload` (writes external dst buffer); optimization pass reduces update overhead by combining adjacent compatible state vars.

### FILE: `sources/graphics/mesa/src/mesa/program/prog_statevars.h`
- **Purpose:** Defines `gl_state_index` token space and state-parameter API.
- **Important symbols/config:** extensive `STATE_*` enum (including array/internal variants), load/upload/optimize/flags/string functions.
- **Dependencies:** shader enums, GL types, parameter list forward declaration.
- **Integration role:** Contract between parser-generated state references and runtime state fetch/update code.
- **Risks:** Enum ordering constraints are semantically important for some packed-layout tricks.
- **Study notes:** Comments mark which enums may appear in `state[0]` and which are sub-tokens.

### FILE: `sources/graphics/mesa/src/mesa/program/prog_to_nir.c`
- **Purpose:** Translates Mesa legacy `prog_instruction` IR to NIR for backend compilation.
- **Important symbols/config:** `ptn_compile` context, `ptn_get_src`, opcode lowering in `ptn_emit_instruction`, texture lowering `ptn_tex`, `prog_to_nir`, `_mesa_texture_index_to_sampler_dim`.
- **Dependencies:** NIR builder/intrinsics, program metadata/parameters, state_tracker lowering passes (`st_nir_lower_position_invariant`, `st_nir_lower_fog`).
- **Integration role:** Execution bridge letting ARB_vp/fp and fixed-function-generated programs run through modern NIR-based drivers.
- **Risks:** Some legacy semantics are subtle (SWZ extended swizzles, KIL NaN behavior, scalar address register quirks, frag depth channel conventions); abort-on-unknown opcode/file is hard failure.
- **Study notes:** Outputs are first staged in temporary “output regs,” then emitted to IO at end to preserve writemask semantics.

### FILE: `sources/graphics/mesa/src/mesa/program/prog_to_nir.h`
- **Purpose:** Interface for IR-to-NIR translation and texture-target dimensional mapping helper.
- **Important symbols/config:** `prog_to_nir`, `_mesa_texture_index_to_sampler_dim`.
- **Dependencies:** NIR headers and `gl_texture_index`.
- **Integration role:** Called from compilation pipeline when handling `gl_program` legacy IR.
- **Risks:** None beyond ABI drift with implementation.
- **Study notes:** Helper exposure suggests texture-target mapping is reused outside this translation unit.

### FILE: `sources/graphics/mesa/src/mesa/program/program.c`
- **Purpose:** Lifecycle/state management for `gl_program` objects and per-context program subsystem.
- **Important symbols/config:** `_mesa_init_program`, `_mesa_free_program_data`, `_mesa_new_program`, `_mesa_delete_program`, `_mesa_reference_program_`, `_mesa_set_program_error`, `_mesa_get_min_invocations_per_fragment`, `_mesa_add_separate_state_parameters`.
- **Dependencies:** context shared defaults, hash table lookup, atomic refcounting, state tracker variant release, parameter/instruction helpers.
- **Integration role:** Central ownership and context binding layer tying API objects, caches, compiler artifacts, and default programs together.
- **Risks:** Mixed memory APIs (`malloc/free`, `ralloc`, refcounted subobjects) require strict ownership discipline; assertion-based limits tied to `INST_INDEX_BITS`.
- **Study notes:** `_mesa_add_separate_state_parameters` sorts/remaps state params and patches instruction indices, similar concerns to parser layout logic.

### FILE: `sources/graphics/mesa/src/mesa/program/program.h`
- **Purpose:** Public API/inline helpers for program subsystem.
- **Important symbols/config:** init/free/reference/lookups; stage conversion helpers `_mesa_program_enum_to_shader_stage` and `_mesa_shader_stage_to_program`.
- **Dependencies:** `prog_parameter.h`, GL enums/stage enums.
- **Integration role:** Used by API entrypoints and internal subsystems to interact with program objects consistently.
- **Risks:** Conversion helpers assert on unexpected enums; caller must validate inputs.
- **Study notes:** Inline reference wrapper avoids unnecessary atomic churn when pointer unchanged.

### FILE: `sources/graphics/mesa/src/mesa/program/program_lexer.l`
- **Purpose:** Flex lexer for ARB vertex/fragment program assembly grammar.
- **Important symbols/config:** mode-gated token rules (`require_ARB_vp/fp`, shadow/rect/array options), opcode tokenization with suffix parse (`_SAT`), swizzle/writemask lexing, identifier handling against symbol table.
- **Dependencies:** parser state (`asm_parser_state`), symbol table, generated Bison header `program_parse.tab.h`, helper `_mesa_parse_instruction_suffix`.
- **Integration role:** First-stage frontend transforming source text into parser tokens with extension/option enforcement.
- **Risks:** Rule ordering is critical; subtle token fallback (`return_token_or_IDENTIFIER`/`DOT`) can change parse meaning; allocates identifier strings (`strdup`) that parser must free.
- **Study notes:** Includes location tracking (`YY_USER_ACTION`) and explicit constructor/destructor wrappers for scanner lifecycle.

