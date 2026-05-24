# Research: sources/graphics/mesa/src/gallium/auxiliary/tgsi/tgsi_info_opcodes.h

Source group: `group-020997-987d9d1dddbf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/auxiliary/tgsi/tgsi_exec.c`
- **Purpose:** Core TGSI interpreter/VM executing shader tokens over 4-lane quads, including ALU, texture, flow control, interpolation, memory/image ops, atomics, and 64-bit paths.
- **Important symbols/configuration:** `tgsi_exec_machine_bind_shader`, `tgsi_exec_machine_run`, `exec_instruction`, `UPDATE_EXEC_MASK`, `ExecMask/CondMask/LoopMask/ContMask/FuncMask`, many `micro_*` lane-wise ops, `fetch_source`/`store_dest`, geometry emit helpers, barrier handling (`BARRIER`/`MEMBAR` returns for compute).
- **Dependencies:** TGSI token parser (`tgsi_parse_*`), TGSI util helpers, Mesa math/util (`u_math`, `rounding`, half-float), and external callback interfaces (`tgsi_sampler`, `tgsi_image`, `tgsi_buffer`).
- **Integration role:** Runtime execution backend for TGSI in software/fallback paths; consumes parsed instructions/declarations and interacts with driver-provided sampling/image/buffer implementations.
- **Risks:** Very large opcode switch and duplicated micro-op logic are maintenance-heavy; control-flow mask semantics are subtle and error-prone; behavior for edge numeric cases varies by op (division-by-zero fallback patterns differ by type); asserts guard many bounds/shape assumptions mostly in debug.
- **Study notes:** Trace lifecycle as `create -> bind_shader(parse/expand) -> run(setup masks/declarations) -> instruction loop`; understand lane masking first, then source fetch/indexing (including indirect/dimension), then destination writeback/saturate.

## `sources/graphics/mesa/src/gallium/auxiliary/tgsi/tgsi_exec.h`
- **Purpose:** Public VM API and state definitions for TGSI execution.
- **Important symbols/configuration:** `union tgsi_exec_channel`, `struct tgsi_exec_machine`, sampler/image/buffer callback vtables, stack limits (`TGSI_EXEC_MAX_*`), temp/const/input limits, `tgsi_exec_init_shader_caps`.
- **Dependencies:** `p_shader_tokens.h`, `p_state.h`, Mesa compiler/format enums.
- **Integration role:** Contract between TGSI executor core and callers/drivers providing shader tokens plus resource callbacks.
- **Risks:** Large fixed-size arrays (`Temps`, stacks) and hard limits must match upstream expectations; callback contracts are implicit and easy to misuse.
- **Study notes:** Read alongside `tgsi_exec.c` to map fields to execution phases (interpolation, flow stacks, geometry emit bookkeeping, compute local memory).

## `sources/graphics/mesa/src/gallium/auxiliary/tgsi/tgsi_from_mesa.c`
- **Purpose:** Maps Mesa shader enums/slots to TGSI semantics and interpolation modes.
- **Important symbols/configuration:** `tgsi_get_gl_varying_semantic`, `tgsi_get_generic_gl_varying_index`, `tgsi_get_gl_frag_result_semantic`, `tgsi_get_sysval_semantic`, `tgsi_get_interp_mode`.
- **Dependencies:** Mesa shader enums (`gl_varying_slot`, `gl_frag_result`, system values) and TGSI semantic enums.
- **Integration role:** Translation glue during TGSI generation/lowering from Mesa IR-facing representations.
- **Risks:** Heavy reliance on asserts for “should be lowered already” cases; enum drift on either Mesa or TGSI side can silently break mappings.
- **Study notes:** Verify special-case paths (`needs_texcoord_semantic`, patch varyings, cull primitive) before touching generic mapping math.

## `sources/graphics/mesa/src/gallium/auxiliary/tgsi/tgsi_from_mesa.h`
- **Purpose:** Declarations for Mesa-to-TGSI semantic/interpolation mapping helpers.
- **Important symbols/configuration:** Function prototypes above; includes shader/token enum dependencies.
- **Dependencies:** `shader_enums.h`, `p_shader_tokens.h`.
- **Integration role:** Shared API used by TGSI emit/translation code.
- **Risks:** Header/API stability tied to enum evolution.
- **Study notes:** Minimal; pair with `.c` for mapping rules.

## `sources/graphics/mesa/src/gallium/auxiliary/tgsi/tgsi_info.c`
- **Purpose:** Opcode metadata access (name/info) and type inference for TGSI ops.
- **Important symbols/configuration:** `opcode_info[]`/`opcode_names[]` generated via `tgsi_info_opcodes.h`, `tgsi_get_opcode_info`, `tgsi_get_opcode_name`, `tgsi_opcode_infer_src_type`, `tgsi_opcode_infer_dst_type`.
- **Dependencies:** `tgsi_info_opcodes.h`, TGSI opcode enums, util assertions.
- **Integration role:** Central introspection used by validators, printers, translators, and analyses.
- **Risks:** Manual inference switch statements can drift from actual opcode semantics/executor behavior.
- **Study notes:** Compare inferred type rules against executor fetch/store datatype usage for consistency checks.

## `sources/graphics/mesa/src/gallium/auxiliary/tgsi/tgsi_info.h`
- **Purpose:** Public opcode metadata/type API definitions.
- **Important symbols/configuration:** `enum tgsi_output_mode`, `struct tgsi_opcode_info` bitfields, `enum tgsi_opcode_type`, `tgsi_type_is_64bit`.
- **Dependencies:** TGSI token enums and shader enums.
- **Integration role:** Shared interface for opcode property queries and typing.
- **Risks:** Bitfield widths must stay aligned with enum ranges (`ASSERT_BITFIELD_SIZE` checks in `.c`).
- **Study notes:** Useful schema reference before editing opcode tables.

## `sources/graphics/mesa/src/gallium/auxiliary/tgsi/tgsi_info_opcodes.h`
- **Purpose:** Single macro table of TGSI opcode signatures/properties used to generate metadata arrays.
- **Important symbols/configuration:** `OPCODE(...)`, `OPCODE_GAP(...)` entries with arity/output mode and flags (`is_tex`, `is_store`, branch indent hints).
- **Dependencies:** Included by `tgsi_info.c` with different macro definitions.
- **Integration role:** Canonical opcode list for metadata generation.
- **Risks:** Ordering/index must exactly match `enum tgsi_opcode`; gaps and flags are easy to mis-specify.
- **Study notes:** Treat as source-of-truth table; validate with runtime assertion in `tgsi_get_opcode_info`.

## `sources/graphics/mesa/src/gallium/auxiliary/tgsi/tgsi_iterate.c`
- **Purpose:** Generic callback-based TGSI token iterator.
- **Important symbols/configuration:** `tgsi_iterate_shader`, callback dispatch for instruction/declaration/immediate/property plus prolog/epilog.
- **Dependencies:** TGSI parser (`tgsi_parse_*`).
- **Integration role:** Reusable traversal utility for analyses/transforms without duplicating parse loops.
- **Risks:** Early callback failure aborts iteration; callers must handle partial state.
- **Study notes:** Simple control skeleton; good starting point for adding new TGSI analyses.

## `sources/graphics/mesa/src/gallium/auxiliary/tgsi/tgsi_iterate.h`
- **Purpose:** Iterator context/callback interface definition.
- **Important symbols/configuration:** `struct tgsi_iterate_context` function pointers and `processor` field.
- **Dependencies:** TGSI parse/full-token structs.
- **Integration role:** Public contract for custom iteration passes.
- **Risks:** Callback signatures expose mutable full-token structs; misuse can corrupt traversal expectations.
- **Study notes:** Keep callbacks side-effect disciplined unless intentionally transforming.

## `sources/graphics/mesa/src/gallium/auxiliary/tgsi/tgsi_opcode_tmp.h`
- **Purpose:** Macro-driven opcode enumeration/template list used by code generation patterns elsewhere.
- **Important symbols/configuration:** `OP00/OP11/OP12/...` invocations, optional remaps like `OP12_TEX`, label-specific forms, final macro undef cleanup.
- **Dependencies:** Requires includer to define opcode macros.
- **Integration role:** DRY mechanism for constructing opcode-related code artifacts.
- **Risks:** Implicit contract with includer macros is brittle; missing macro definitions cause opaque compile errors.
- **Study notes:** Read only in expansion context (where included) to understand concrete output.

## `sources/graphics/mesa/src/gallium/auxiliary/tgsi/tgsi_parse.c`
- **Purpose:** TGSI token stream parser from compact token array to expanded `tgsi_full_*` structs.
- **Important symbols/configuration:** `tgsi_parse_init`, `tgsi_parse_token`, `tgsi_parse_end_of_tokens`, `copy_token` helper, token allocation helpers (`tgsi_dup_tokens`, `tgsi_alloc_tokens`, `tgsi_free_tokens`), `tgsi_get_processor_type`.
- **Dependencies:** `p_shader_tokens.h`, util memory/debug.
- **Integration role:** Foundational decoder consumed by executor, iterator, and other TGSI tooling.
- **Risks:** Parsing depends on token bitfields/ordering correctness; malformed token streams can trip asserts.
- **Study notes:** `NrTokens`-driven loops for immediates/properties and instruction subrecords are key for safe extension.

## `sources/graphics/mesa/src/gallium/auxiliary/tgsi/tgsi_parse.h`
- **Purpose:** Full parsed-token struct definitions and parser API.
- **Important symbols/configuration:** `tgsi_full_*` structures, max register/offset constants, `tgsi_parse_context`, parse status codes, `tgsi_num_tokens`.
- **Dependencies:** TGSI token definitions.
- **Integration role:** Shared schema/API for all TGSI consumers needing expanded token views.
- **Risks:** Max constants (e.g., `TGSI_FULL_MAX_SRC_REGISTERS`) must match real opcode requirements.
- **Study notes:** `tgsi_num_tokens` is a lightweight utility frequently used for duplication/allocation sizing.

