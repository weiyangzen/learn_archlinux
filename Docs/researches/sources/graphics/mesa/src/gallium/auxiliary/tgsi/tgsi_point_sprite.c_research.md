# Research: sources/graphics/mesa/src/gallium/auxiliary/tgsi/tgsi_point_sprite.c

Source group: `group-020998-034cf791f9f8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/auxiliary/tgsi/tgsi_point_sprite.c`
- **Purpose:** Rewrites a geometry shader that emits points into one that emits a 4-vertex triangle strip quad, emulating point sprites; optionally preserves original point position for stream output.
- **Key symbols/config:** `psprite_transform_context`, callbacks (`psprite_decl`, `psprite_prolog`, `psprite_inst`, `psprite_property`), `tgsi_add_point_sprite(...)`; uses `point_coord_enable`, `sprite_origin_lower_left`, `need_texcoord_semantic`, `aa_point_coord_index`.
- **Dependencies:** TGSI transform helpers (`tgsi_transform_*`), opcode metadata (`tgsi_info.h`), Gallium enums/prims (`pipe/p_state.h`).
- **Integration role:** Built on generic `tgsi_transform_shader`; drivers call it when needing sprite expansion in TGSI path, and must provide an extra constant (`inverseViewport`, point size/max) at expected slot.
- **Risks:** Hard assumptions (`assert` on POSITION output), 32-bit coord mask semantics, strict driver contract for added constant layout, AA coord semantic allocation may collide if upstream assumptions change.
- **Study notes:** Follow dataflow around output-to-temp remap, then `EMIT` interception (`psprite_emit_vertex_inst`) where quad vertices/coords are synthesized.

### `sources/graphics/mesa/src/gallium/auxiliary/tgsi/tgsi_point_sprite.h`
- **Purpose:** Public declaration for point-sprite TGSI transform API.
- **Key symbols/config:** `tgsi_add_point_sprite(...)` parameters encode coord mask, origin mode, stream-out behavior, semantic mode, optional AA coord return index.
- **Dependencies:** Opaque `struct tgsi_token`.
- **Integration role:** Entry point consumed by TGSI users needing point-sprite emulation without duplicating transform logic.
- **Risks:** Contract-heavy API; caller must pass coherent semantic/constant assumptions matching `.c` implementation.

### `sources/graphics/mesa/src/gallium/auxiliary/tgsi/tgsi_sanity.c`
- **Purpose:** Iterative validator for TGSI token streams: declaration/use checks, opcode arity checks, END presence, and unused-register warnings.
- **Key symbols/config:** `sanity_check_ctx`, register-keying via `scan_register`, iteration callbacks (`iter_instruction`, `iter_declaration`, etc.), env control `TGSI_PRINT_SANITY`.
- **Dependencies:** `tgsi_iterate_shader`, opcode info (`tgsi_info.h`), hash tables (`cso_hash`), Mesa primitive utility for implied GS/TES/TCS array sizing.
- **Integration role:** Debug/validation gate used by tools and debug builds (also invoked by text translator and ureg debug path).
- **Risks:** Error/warning counters increment only when `print` is enabled (behavior is effectively “diagnose when opted-in”); indirect/dimension handling is intentionally limited and relies on declared-shape assumptions.
- **Study notes:** Inspect `check_register_usage` and `epilog` for the core policy; implied input/output array declaration logic is important for geometry/tessellation shaders.

### `sources/graphics/mesa/src/gallium/auxiliary/tgsi/tgsi_sanity.h`
- **Purpose:** Declares TGSI sanity-check API.
- **Key symbols/config:** `bool tgsi_sanity_check(const struct tgsi_token *tokens);`
- **Dependencies:** `util/compiler.h` for `bool`, C++ guards.
- **Integration role:** Small boundary header used by TGSI producers/parsers to optionally validate generated streams.
- **Risks:** Caller may assume strict validation always occurs; behavior depends on runtime debug option in implementation.

### `sources/graphics/mesa/src/gallium/auxiliary/tgsi/tgsi_scan.c`
- **Purpose:** Scans TGSI shader tokens to populate `tgsi_shader_info` (resource usage, semantics, opcode histogram, side effects, flags).
- **Key symbols/config:** `scan_src_operand`, `scan_instruction`, `scan_declaration`, `scan_property`, `tgsi_scan_shader`.
- **Dependencies:** TGSI parser (`tgsi_parse`), opcode/util helpers (`tgsi_info`, `tgsi_util`), Gallium/Mesa enums.
- **Integration role:** Foundational analysis step for drivers/compilers to decide lowering paths, resource bindings, FS/GS/TES/TCS behavior flags, memory effects.
- **Risks:** Bitmasks are width-limited in some fields; relies on asserts for consistency (sampler target matching, opcode bounds); control-depth tracking exists but is not used for validation.
- **Study notes:** Track how declarations seed semantic tables, then how instruction scanning sets derived flags (`writes_memory`, `uses_kill`, `reads_z`, etc.).

### `sources/graphics/mesa/src/gallium/auxiliary/tgsi/tgsi_scan.h`
- **Purpose:** Defines `tgsi_shader_info` schema and scan entrypoint.
- **Key symbols/config:** Large `struct tgsi_shader_info` with semantics, masks, counts, feature booleans, properties; `tgsi_scan_shader(...)`; helper `tgsi_is_bindless_image_file(...)`.
- **Dependencies:** `pipe/p_state.h`, `pipe/p_shader_tokens.h`, compiler bool types.
- **Integration role:** Shared contract between scanner and all TGSI consumers needing summarized shader metadata.
- **Risks:** Many fields are fixed-size arrays/bitmasks; consumers must respect bounds and semantics per stage.

### `sources/graphics/mesa/src/gallium/auxiliary/tgsi/tgsi_strings.c`
- **Purpose:** Central string tables for TGSI enums (processors, files, semantics, textures, properties, interpolation, immediates, memory qualifiers).
- **Key symbols/config:** Arrays like `tgsi_semantic_names`, `tgsi_texture_names`, and `tgsi_file_name(unsigned)`.
- **Dependencies:** TGSI enum headers, format/compiler helpers.
- **Integration role:** Used by assembler/disassembler/debug paths (`tgsi_text`, dumps, diagnostics).
- **Risks:** Table/enumerant drift would break parsing/printing; guarded partly by `STATIC_ASSERT`s in `tgsi_strings_check`.

### `sources/graphics/mesa/src/gallium/auxiliary/tgsi/tgsi_strings.h`
- **Purpose:** Exposes TGSI string tables and `tgsi_file_name`.
- **Key symbols/config:** `extern const char *...` declarations for all name arrays.
- **Dependencies:** TGSI token/state headers, C++ guards.
- **Integration role:** Public lookup interface for textual tooling and diagnostics.
- **Risks:** Callers may index arrays directly; must ensure enum value bounds.

### `sources/graphics/mesa/src/gallium/auxiliary/tgsi/tgsi_text.c`
- **Purpose:** Text-to-TGSI assembler parser/translator with syntax parsing for headers, declarations, instructions, immediates, properties, modifiers, swizzles, indirect addressing.
- **Key symbols/config:** `translate_ctx`, `translate()`, `parse_*` family, `tgsi_text_translate(...)`; final `tgsi_sanity_check` pass.
- **Dependencies:** TGSI build/parse/info/strings/util/dump/sanity modules; utility parsing helpers (`_mesa_strtof`, `_mesa_strtod`, format descriptions).
- **Integration role:** Developer/debug pipeline input path for assembling TGSI from textual shader form.
- **Risks:** Strict grammar and many failure points; no integer overflow checks in numeric parsing; output capacity must be large enough (builder returns 0 on overflow); behavior varies by stage-specific implied arrays.
- **Study notes:** Read in order: header parse -> declaration/immediate/property parse -> instruction parse (including texture/memory suffixes) -> final sanity check.

### `sources/graphics/mesa/src/gallium/auxiliary/tgsi/tgsi_text.h`
- **Purpose:** Public API for TGSI text translation.
- **Key symbols/config:** `bool tgsi_text_translate(const char *text, struct tgsi_token *tokens, unsigned num_tokens);`
- **Dependencies:** compiler bool/C++ guards.
- **Integration role:** Entry point used by tests/debug/helpers that assemble TGSI from strings.
- **Risks:** Caller-managed token buffer sizing; function returns failure on parse/build/sanity errors.

### `sources/graphics/mesa/src/gallium/auxiliary/tgsi/tgsi_transform.c`
- **Purpose:** Generic TGSI token-stream transformer framework with callback-driven rewrite pipeline and automatic output token buffer growth.
- **Key symbols/config:** `tgsi_transform_shader(...)`, internal emitters, `need_re_emit` resize logic, prolog/epilog handling, control-flow stack tracking.
- **Dependencies:** TGSI parse/build/token allocation helpers; logging/debug.
- **Integration role:** Core infrastructure used by specialized transforms (`point_sprite`, `two_side`, and others).
- **Risks:** Transform limitations around `RET` in complex control flow are explicitly documented; relies on callback correctness and asserts for stack integrity.
- **Study notes:** Important to understand when prolog/epilog fire and how `END/RET` paths are intercepted.

### `sources/graphics/mesa/src/gallium/auxiliary/tgsi/tgsi_transform.h`
- **Purpose:** Defines transform context API and inline helper emitters for declarations, immediates, and common instruction patterns.
- **Key symbols/config:** `struct tgsi_transform_context` callback/emit contract; helpers like `tgsi_transform_output_decl`, `tgsi_transform_op*_inst`, `tgsi_transform_tex_inst`.
- **Dependencies:** TGSI parse/build/token headers, pipe defines.
- **Integration role:** Convenience and consistency layer for implementing TGSI rewrites with minimal boilerplate.
- **Risks:** Helper abstractions assume specific writemask/swizzle usage patterns; misuse can silently generate wrong token semantics.

### `sources/graphics/mesa/src/gallium/auxiliary/tgsi/tgsi_two_side.c`
- **Purpose:** Fragment-shader transform for two-sided color selection: adds BCOLOR inputs, ensures FACE input, computes selected color temps via `CMP`, rewrites COLOR reads.
- **Key symbols/config:** `two_side_transform_context`, callbacks `xform_decl`, `emit_prolog`, `xform_inst`, API `tgsi_add_two_side`.
- **Dependencies:** Generic transform framework + TGSI opcode info.
- **Integration role:** Driver utility to implement two-sided lighting linkage without requiring frontend shader source rewrite.
- **Risks:** Handles only `TGSI_SEMANTIC_COLOR` indices 0/1 (`assert`-based assumption); correctness depends on driver linking front/back color semantics appropriately.
- **Study notes:** The transform is source-read rewrite only; outputs are not modified directly, so inspect source operand replacement logic.

### `sources/graphics/mesa/src/gallium/auxiliary/tgsi/tgsi_two_side.h`
- **Purpose:** Public declaration of two-sided TGSI transform entrypoint.
- **Key symbols/config:** `tgsi_add_two_side(const struct tgsi_token *tokens_in)`.
- **Dependencies:** Opaque TGSI token type.
- **Integration role:** Minimal API surface for invoking the two-sided FS rewrite.

### `sources/graphics/mesa/src/gallium/auxiliary/tgsi/tgsi_ureg.c`
- **Purpose:** Programmatic TGSI shader builder (“ureg”): tracks declarations/resources/temporaries/immediates/instructions, emits final token stream, optionally creates Gallium shader states.
- **Key symbols/config:** `struct ureg_program`, declaration APIs (`ureg_DECL_*`), emit APIs (`ureg_emit_*`, `ureg_insn`, `ureg_tex_insn`, `ureg_memory_insn`), finalization (`ureg_finalize`, `ureg_get_tokens`, `ureg_create_shader`), shader-info setup helpers.
- **Dependencies:** Gallium pipe interfaces, TGSI build/info/dump/sanity/from_mesa, util bitmask/memory/math/prim helpers, shader_info.
- **Integration role:** Central TGSI construction path for frontends/translators/drivers still targeting TGSI; bridges high-level shader metadata to low-level token stream + pipe state objects.
- **Risks:** Numerous fixed maxima (`UREG_MAX_*`) and bitmask widths; overflow paths mark builder bad (`set_bad`) and can later assert/fail; caller lifecycle management required (`ureg_destroy`, token freeing); ordering constraints exist for some consumers (explicit sorting for virglrenderer/r600 compatibility).
- **Study notes:** Best entry flow to study: `ureg_create*` -> `ureg_DECL_*`/`ureg_insn*` -> `ureg_finalize`; declaration emission order and temp allocation/release behavior are key for correctness/perf.

