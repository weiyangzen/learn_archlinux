# Research: sources/graphics/mesa/src/gallium/auxiliary/tgsi/tgsi_dynamic_indexing.c

Source group: `group-020996-63e642e7df35`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/auxiliary/tgsi/tgsi_aa_point.c`
- **Purpose**: TGSI shader transformer that injects fragment-shader logic for antialiased point sprites by computing circular coverage and modulating output alpha.
- **Important symbols/configuration**:
  - `struct aa_transform_context`: tracks temp/immediate/input counts, output color register, semantic choice.
  - Callbacks: `aa_decl`, `aa_immediate`, `aa_prolog`, `aa_inst`, `aa_epilog`.
  - Public entry: `tgsi_add_aa_point(tokens_in, aa_point_coord_index, need_texcoord_semantic)`.
  - Uses fixed immediate `(0.5, 0.5, 0.45, 1.0)` where `0.45` is smoothing threshold.
- **Dependencies**: `tgsi_transform.h` helpers for declaration/instruction emission, `tgsi_info.h` token counting, `u_math` (`MAX2`), debug/assert support.
- **Integration role**: Plugs into Gallium TGSI transform pipeline; wraps existing FS program by redirecting COLOR[0] writes to temp, then writes final color with alpha multiplied by computed coverage.
- **Risks**:
  - Assumes COLOR semantic index 0 exists (`assert` in epilog).
  - Fixed `num_new_tokens = 200` heuristic could be insufficient for edge cases.
  - Coverage math assumes point coord payload format and threshold semantics from caller.
- **Study notes**: Good reference for “prolog + instruction rewrite + epilog” transform pattern and safe register allocation via discovered counts.

## `sources/graphics/mesa/src/gallium/auxiliary/tgsi/tgsi_aa_point.h`
- **Purpose**: Public API declaration for AA point TGSI transform.
- **Important symbols/configuration**: `tgsi_add_aa_point(...)` with semantic index and semantic-kind toggle (`TEXCOORD` vs `GENERIC`).
- **Dependencies**: forward-declared `struct tgsi_token`; requires `bool` availability from including translation units.
- **Integration role**: Lightweight interface used by drivers/passes that need FS AA point emulation.
- **Risks**: No explicit include for `<stdbool.h>` here; relies on include order/project headers.
- **Study notes**: Minimal façade; all behavior is in `.c`.

## `sources/graphics/mesa/src/gallium/auxiliary/tgsi/tgsi_build.c`
- **Purpose**: Low-level TGSI token constructor library for headers, declarations, immediates, instructions, and properties.
- **Important symbols/configuration**:
  - Header growth accounting: `header_headersize_grow`, `header_bodysize_grow`.
  - Default+build pairs for each token structure (`tgsi_default_*`, `tgsi_build_*`).
  - High-level emitters: `tgsi_build_full_declaration`, `tgsi_build_full_immediate`, `tgsi_build_full_instruction`, `tgsi_build_full_property`.
  - Defensive checks: asserts for enum/range validity and `maxsize` guards returning `0`.
- **Dependencies**: TGSI token structs/enums (`p_shader_tokens.h`, `tgsi_parse.h`), format utilities for related types.
- **Integration role**: Core serializer used by TGSI-producing codepaths and transforms to build binary token streams correctly while keeping header/body sizes coherent.
- **Risks**:
  - Heavy reliance on caller-populated `full_*` correctness (counts/flags must match embedded fields).
  - `return 0` on overflow is silent unless caller checks robustly.
  - Assertions catch many invariants only in debug builds.
- **Study notes**: This is foundational for understanding TGSI binary layout; `NrTokens` growth logic mirrors optional subrecords exactly.

## `sources/graphics/mesa/src/gallium/auxiliary/tgsi/tgsi_build.h`
- **Purpose**: Public prototypes for TGSI token-building helpers.
- **Important symbols/configuration**: Exposes default initializers and full-build functions; C++ guards.
- **Dependencies**: `tgsi/tgsi_parse.h` for TGSI full-struct types.
- **Integration role**: Stable API boundary for any component assembling TGSI tokens programmatically.
- **Risks**: Contract is mostly implicit (caller must honor counts/flags/maxsize checks).
- **Study notes**: Read together with `tgsi_build.c` to understand required field population order.

## `sources/graphics/mesa/src/gallium/auxiliary/tgsi/tgsi_dump.c`
- **Purpose**: Textual disassembler/printer for TGSI shaders/instructions, including declarations, immediates, properties, and control-flow formatting.
- **Important symbols/configuration**:
  - Contexts: `dump_ctx` (FILE/debug output), `str_dump_ctx` (bounded string output).
  - Iteration callbacks: `iter_declaration`, `iter_property`, `iter_immediate`, `iter_instruction`, `prolog`.
  - Formatting controls: `TGSI_DUMP_FLOAT_AS_HEX`, opcode-derived indent (`pre_dedent`, `post_indent`).
  - APIs: `tgsi_dump`, `tgsi_dump_to_file`, `tgsi_dump_str`, instruction-specific dump functions.
- **Dependencies**: `tgsi_iterate.h` traversal engine, `tgsi_info.h` opcode metadata, `tgsi_strings.h` enum names, util format/string/debug helpers.
- **Integration role**: Debug/diagnostic tool used throughout Gallium for shader inspection and regression analysis.
- **Risks**:
  - Output buffer truncation in `tgsi_dump_str` is signaled only by boolean return; callers must check it.
  - Formatting state (`indent`/`indentation`) is subtle; maintenance errors can break readable control-flow dumps.
  - Contains duplicated include of `u_math.h` (harmless but cleanup candidate).
- **Study notes**: Key file for mapping raw TGSI tokens to human-readable semantics; useful when validating transform passes.

## `sources/graphics/mesa/src/gallium/auxiliary/tgsi/tgsi_dump.h`
- **Purpose**: Public dump/disassembly interface declarations.
- **Important symbols/configuration**: `TGSI_DUMP_FLOAT_AS_HEX` flag; dump-to-string/file/stdout and per-instruction dump APIs.
- **Dependencies**: TGSI token definitions and standard `FILE`.
- **Integration role**: Entry points for driver/util debugging code without exposing internal iterator machinery.
- **Risks**: Caller-managed output buffers (`tgsi_dump_str`, `tgsi_dump_instruction_str`) require correct sizing and return-value handling.
- **Study notes**: Keep this header paired with `tgsi_dump.c` for behavior details not visible in prototypes.

## `sources/graphics/mesa/src/gallium/auxiliary/tgsi/tgsi_dynamic_indexing.c`
- **Purpose**: TGSI transform that removes dynamic indexing for constant buffers/samplers by unrolling index comparisons and emitting conditionally executed static-index ops.
- **Important symbols/configuration**:
  - `struct dIndexing_transform_context`: tracks original temps/immediates, declared resource counts, per-const-buffer ranges.
  - Callbacks: `dIndexing_decl`, `dIndexing_prolog`, `dIndexing_inst`.
  - Core rewrite routine: `remove_dynamic_indexes(...)`.
  - Public API: `tgsi_remove_dynamic_indexing(tokens_in, const_buffers_declared_bitmask, samplers_declared_bitmask, imm_count)`.
  - Prolog injects two immediate int vectors `[0..3]`, `[4..7]` used for index arithmetic.
- **Dependencies**: TGSI transform/build helpers, `pipe/p_state.h` (`PIPE_MAX_CONSTANT_BUFFERS`), math/log2 utilities, debug/assert.
- **Integration role**: Compatibility/lowering pass for hardware/backends with limited dynamic indexing support.
- **Risks**:
  - `num_const_bufs`/`num_samplers` computed via `log2(bitmask + 1)` assumes contiguous low-bit declarations; sparse bitmasks can undercount/overcount.
  - `num_new_tokens = 1000` is heuristic; heavy unrolling may exceed estimate.
  - `assert("More than one src has dynamic indexing")` is ineffective as a runtime failure (string literal is always truthy), so multi-dynamic-source case may silently proceed incorrectly.
  - Adds control-flow and duplicated ops; can increase shader size/perf cost.
- **Study notes**: Illustrates a classic “dynamic-to-static indexing lowering” strategy in TGSI with explicit `UIF/ENDIF` guarded clones.

## `sources/graphics/mesa/src/gallium/auxiliary/tgsi/tgsi_dynamic_indexing.h`
- **Purpose**: Public API for dynamic-indexing removal transform.
- **Important symbols/configuration**: `tgsi_remove_dynamic_indexing(...)` parameters include declared resource bitmasks and existing immediate count.
- **Dependencies**: forward declarations (`tgsi_token`, `tgsi_shader_info`).
- **Integration role**: External pass entry point for drivers/pipelines needing this lowering.
- **Risks**: Header parameter names are generic (`const_buffers_declared`, `samplers_declared`); callers must know these are bitmasks consistent with `.c` assumptions.
- **Study notes**: API is simple, but correctness depends strongly on caller-supplied bitmask/imm metadata.

