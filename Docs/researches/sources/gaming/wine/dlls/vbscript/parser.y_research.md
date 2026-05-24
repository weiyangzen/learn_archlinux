# Research: sources/gaming/wine/dlls/vbscript/parser.y

Source group: `group-019571-03e61a7772b0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/vbscript/interp.c`
- **Purpose:** Core VBScript bytecode interpreter/execution engine for Wine (`exec_script` loop + `interp_*` opcode handlers), including scope lookup, COM dispatch invocation, arithmetic/logic semantics, arrays, control flow, and runtime error propagation.
- **Important symbols/config:** `exec_ctx_t` (per-call frame), `ref_t` (identifier binding result), `variant_val_t` (owned/byref value wrapper), `max_call_depth=1024` recursion guard, `op_funcs[]/op_move[]` opcode dispatch tables, `resume_next` handling for `On Error Resume Next`.
- **Dependencies:** Heavy OLE Automation usage (`VARIANT`, `DISPPARAMS`, `Var*` ops, `SafeArray*`), COM (`IDispatch`, `IDispatchEx`, `IEnumVARIANT`, `IObjectIdentity`), and vbscript-internal helpers (`disp_call`, `disp_get_id`, `get_disp_value`, `script_disp_find_var/func`, `lookup_named_item`, `map_vbs_exception`).
- **Integration role:** Runtime backend for AST/bytecode produced elsewhere; bridges script symbols to script object/class/named-item/global members and host COM objects, and reports errors through script site (`report_script_error`, `IActiveScriptSite_OnEnterScript/OnLeaveScript`).
- **Risk areas:** Complex ownership/lifetime of byref/byval `VARIANT`s and COM refs; many type-special-case branches (string/number compare semantics, `Empty` coercions, `Imp` UI1+Null behavior); partial `FIXME/E_NOTIMPL` paths (`REF_OBJ` assign, some array/type cases) can diverge from native VBScript.
- **Study notes:** Follow `lookup_identifier` resolution order first, then `do_icall`/`assign_ident`, then `variant_call`/`variant_propput`; finally trace `exec_script` error-unwind path (`OP_catch` stack normalization) and local-vs-global dynamic var creation.

### `sources/gaming/wine/dlls/vbscript/lex.c`
- **Purpose:** Lexer/tokenizer for VBScript source, producing parser tokens with VBScript-specific lexical behavior and error codes.
- **Important symbols/config:** `keywords[]` with binary-search matching, `MAX_IDENTIFIER_LENGTH=255`, ASCII-only identifier rule (`is_identifier_char`), line continuation via `_`, special handling of `.` as member-access vs dot-expression vs numeric literal start.
- **Dependencies:** `parser_ctx_t` state from `parse.h`, parser token defs (`parser.tab.h`), locale/number conversion APIs (`_create_locale`, `_wcstod_l`, `VarDateFromStr`), Windows-style VBScript error codes via `MAKE_VBSERROR(...)`.
- **Integration role:** Front-end stage feeding `parser_lex`; maintains token context (`last_token`, `after_continuation`, `last_nl`) to disambiguate grammar-sensitive lexemes before `parser.y` reductions.
- **Risk areas:** Numeric literal edge handling (overflow, exponent syntax, locale-invariant float parsing), HTML comment compatibility mode (`is_html`), bracket identifiers and doubled-quote string escaping, and subtle continuation/newline interactions.
- **Study notes:** Most useful paths: `parse_next_token` dispatcher, `parse_numeric_literal` (int vs double decision + C-locale parse), `check_keywords` behavior around member access (`last_token != '.'/tDOT`), and continuation handling in `parser_lex`.

### `sources/gaming/wine/dlls/vbscript/parse.h`
- **Purpose:** Shared parser AST/type definitions and parser context contract between lexer, grammar (`parser.y`), and downstream compilation/execution phases.
- **Important symbols/config:** `expression_type_t`/`statement_type_t` enums, AST node structs (`*_expression_t`, `*_statement_t`, class/function/arg/decl nodes), `parser_ctx_t` (source pointers, options, lex/parser state, AST roots, heap pool).
- **Dependencies:** Relies on vbscript runtime types (`function_type_t`, `heap_pool_t`, `LCID`, `VARIANT_BOOL`, `DATE`), and exported parser entry points (`parse_script`, `parser_lex`, `parser_alloc`).
- **Integration role:** Structural schema for syntax tree construction in `parser.y` and lexical state tracking in `lex.c`; also carries parse result roots (`stats`, `class_decls`) for later codegen.
- **Risk areas:** Large discriminated-struct surface with manual casting in grammar actions; correctness depends on consistent enum↔struct pairing and linked-list wiring.
- **Study notes:** Keep this file open while reading `parser.y`; it is the authoritative map of node payloads and parser state fields used in semantic actions.

### `sources/gaming/wine/dlls/vbscript/parser.y`
- **Purpose:** Bison grammar + semantic actions building VBScript AST, enforcing VBScript syntax/semantic constraints, and mapping parse failures to VBScript-compatible errors.
- **Important symbols/config:** `%expect 8` conflict declaration, precedence for dangling-else resolution, `Program` dual mode (`source` vs `SCRIPTTEXT_ISEXPRESSION`), rich statement/expr productions (functions, classes, properties, loops, `With`, `Select Case`, `On Error`, `ReDim`, `Set`), and helper constructors (`new_*`, `add_class_function`, `is_const_expression`).
- **Dependencies:** Consumes lexer tokens from `lex.c`; allocates all nodes via `parser_alloc`/`heap_pool`; uses runtime enums/types from `vbscript.h` and AST declarations from `parse.h`.
- **Integration role:** Mid-front-end bridge from token stream to linked AST (`ctx->stats`, `ctx->class_decls`) used by later compilation/execution; also encodes many native-compat policy checks early (property arg rules, default-member rules, const-literal-only, class/member redefinition rules).
- **Risk areas:** Grammar complexity and many targeted error branches increase maintenance cost; subtle call-expression rewrites (`make_call_expression`) and property overload linking (`next_prop_func`) are easy regression points.
- **Study notes:** Start with high-level nonterminals (`Program`, `SimpleStatement`, `Expression` ladder), then inspect semantic helper functions at file end; `add_class_function` and `make_call_expression` contain key nontrivial compatibility logic.

