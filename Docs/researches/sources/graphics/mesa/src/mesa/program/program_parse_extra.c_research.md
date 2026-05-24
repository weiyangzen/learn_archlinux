# Research: sources/graphics/mesa/src/mesa/program/program_parse_extra.c

Source group: `group-021629-1f3a2a7ec93d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/mesa/program/program_parse.y`

**Purpose**
- Bison grammar and semantic actions for parsing ARB vertex/fragment assembly programs (`ARBvp1.0` / `ARBfp1.0`) into Mesa internal `gl_program` structures.
- Builds instruction list, symbol bindings, parameter/state references, and parser errors with source locations.

**Important symbols/configuration**
- Parser mode/state: `asm_parser_state.mode` (`ARB_vertex`, `ARB_fragment`), `option.*`, `fragment.UsesKill`.
- Instruction builders: `asm_instruction_ctor`, `asm_instruction_copy_ctor`, `asm_instruction_set_operands`.
- Register helpers: `init/set_dst_reg`, `init/set_src_reg`, `set_src_reg_swz`.
- Variable system: `declare_variable`, symbol lookup via `_mesa_symbol_table_*`.
- PARAM/state init: `initialize_symbol_from_state`, `initialize_symbol_from_param`, `initialize_symbol_from_const`, `add_state_reference`.
- Validation/error path: `validate_inputs`, `yyerror`, `make_error_string`.
- Entry point: `_mesa_parse_arb_program`.

**Dependencies**
- Lexer coupling: `_mesa_program_lexer_lex`, `_mesa_program_lexer_ctor/dtor`.
- Program/IR types: `prog_instruction.h`, `prog_parameter*.h`, `prog_statevars.h`, `program.h`.
- Context limits/extensions from `gl_context` / `gl_constants`.
- Symbol table module (`symbol_table.h`), bitfield/math helpers (`util_*`).

**Integration role**
- Central front-end for ARB assembly text: token stream -> validated semantic model -> `prog->arb.Instructions` (+ appended `OPCODE_END`) and parameter list layout.
- Populates capability-sensitive metadata (`inputs_read`, `outputs_written`, texture target usage, indirect register files, kill usage).

**Risks / edge cases**
- Strict texture-unit consistency checks (target/shadow mismatch on same unit) can reject mixed legacy shaders.
- Attribute aliasing rules in `validate_inputs` are subtle; easy regression point when changing attrib enums.
- Array PARAM indirect handling depends on later `_mesa_layout_parameters`; failures surface as late `"invalid PARAM usage"`.
- Multiple TODO/FIXME markers (address register limitations, SWZ behavior question) indicate known incomplete areas.
- In provided text, `progLocalParams` appears to flow directly into `progLocalParamNums` without a visible terminating `;`; verify full source generation path.

**Study notes**
- Read grammar top-down: `program -> statementSequence`, then instruction families and naming statements.
- Track side effects in actions (many semantic checks mutate `state->prog` counters/bitmasks immediately).
- Focus on `PARAM` forms and `STATE` matrix row expansion for understanding parameter-list shape.

---

### `sources/graphics/mesa/src/mesa/program/program_parse_extra.c`

**Purpose**
- Supplemental parser utilities not embedded in grammar: instruction suffix parsing and `OPTION` string handling for ARB vp/fp.

**Important symbols/configuration**
- `_mesa_parse_instruction_suffix`: currently only accepts `_SAT` (fragment mode) and sets `inst->Saturate`.
- `_mesa_ARBvp_parse_option`: supports `ARB_position_invariant`.
- `_mesa_ARBfp_parse_option`: handles fog modes, precision hints, draw buffers (`ARB_`/`ATI_`), shadow, fragment coord conventions.

**Dependencies**
- `asm_parser_state` option flags from `program_parser.h`.
- GL extension availability flags in `state->ctx->Extensions`.
- `prog_instruction` for saturation flag mutation.

**Integration role**
- Called by grammar actions (`OPTION string`) and lexer/parsing flow to validate option strings and map them to parser-state feature toggles.

**Risks / edge cases**
- Option semantics include nuanced duplicate handling (same fog option repeated allowed, conflicting fog options rejected).
- Behavior is extension-gated for some options; mismatch between advertised extensions and parser behavior would break compatibility.
- Suffix parser is intentionally narrow; unknown suffix fragments fail parse.

**Study notes**
- Good file for spec-policy decisions (comments document conflict resolution choices and why).

---

### `sources/graphics/mesa/src/mesa/program/program_parser.h`

**Purpose**
- Shared parser ABI/types for lexer, parser grammar, and helper modules.

**Important symbols/configuration**
- Core structs: `asm_symbol`, `asm_src_register`, `asm_instruction`, `asm_parser_state`, `asm_vector`, `asm_swizzle_mask`.
- Symbol metadata for PARAM arrays/constants: `param_binding_*`, `param_is_array`, `param_accessed_indirectly`, `pass1_done`.
- Parser option bits: position invariant, fog, precision hint, draw buffers, shadow, tex rect/array, fragment coord conventions.
- Public APIs: `_mesa_parse_arb_program`, lexer ctor/dtor, option/suffix parsers.
- Location type: `YYLTYPE` with byte-position + line/column.

**Dependencies**
- Mesa core types (`main/config.h`, `prog_instruction.h`, `prog_parameter.h`).
- Forward refs to `gl_context`, symbol table type.

**Integration role**
- Contract layer tying together generated parser (`program_parse.y`), lexer, and option helpers.

**Risks / edge cases**
- Bitfield-packed option/state flags are compact but easy to misuse if enum/value assumptions drift.
- `asm_symbol` meaning varies by `type`; callers must honor invariant combinations.

**Study notes**
- Treat this as the canonical map of parser state and ownership/lifetime expectations.

---

### `sources/graphics/mesa/src/mesa/program/symbol_table.c`

**Purpose**
- Generic scoped symbol table used by parser and likely other Mesa front-ends.

**Important symbols/configuration**
- Internal `symbol` nodes track same-name chain (shadowing) and same-scope chain (scope cleanup).
- `_mesa_symbol_table_push_scope` / `_mesa_symbol_table_pop_scope` maintain lexical scope stack.
- Lookup/mutation APIs: `find_symbol`, `_find_symbol`, `_add_symbol`, `_replace_symbol`, `_symbol_scope`.
- Memory strategy: linear allocator (`linear_context`/`linear_zalloc_child`) + hash table for name lookup.

**Dependencies**
- Mesa hash table and string hash utilities.
- `main/errors.h` for OOM reporting.
- `ralloc` for allocator context lifecycle.

**Integration role**
- Supports parser symbol declarations and aliases with scope-aware shadowing semantics.

**Risks / edge cases**
- Add-symbol rejects same-depth redefinition only; outer-scope shadowing is allowed by design.
- Pop-scope correctness depends on hash entry rewrite to `next_with_same_name`; subtle if refactored.
- Destructor intentionally skips incremental hash maintenance and tears everything down wholesale.

**Study notes**
- Understand two linked lists per symbol node; this is key to both fast lookup and O(scope symbols) pop.

---

### `sources/graphics/mesa/src/mesa/program/symbol_table.h`

**Purpose**
- C API declaration for scoped symbol table module.

**Important symbols/configuration**
- Opaque `struct _mesa_symbol_table`.
- Lifecycle: `_ctor`, `_dtor`.
- Scope ops: `_push_scope`, `_pop_scope`.
- Symbol ops: `_add_symbol`, `_replace_symbol`, `_find_symbol`, `_symbol_scope`.

**Dependencies**
- None beyond C/C++ linkage guards.

**Integration role**
- Stable interface consumed by parser (`program_parse.y`) and any components needing scoped name resolution.

**Risks / edge cases**
- API is untyped at declaration payload level (`void *declaration` / `void *find`), so caller-side type discipline is required.

**Study notes**
- Pair with `symbol_table.c` to see expected scope usage patterns and shadowing behavior.

