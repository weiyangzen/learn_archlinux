# Research: sources/gaming/wine/dlls/jscript/jsutils.c

Source group: `group-018936-ad02eb1300fe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/jscript/jsstr.c`
- **Purpose**: Implements JS engine string storage and operations with three representations: inline, heap, and rope (concat tree), including conversion to flat buffers/BSTR.
- **Important symbols/config**
  - `JSSTR_SHORT_STRING_LENGTH` (8): concat threshold for choosing rope vs eager copy.
  - `JSSTR_MAX_ROPE_DEPTH` (100): caps rope depth to avoid pathological access cost.
  - Core ops: `jsstr_alloc_buf`, `jsstr_alloc_len`, `jsstr_concat`, `jsstr_extract`, `jsstr_cmp`, `jsstr_rope_flatten`, `jsstr_to_bstr`.
  - Global intern-ish constants: `empty_str`, `nan_str`, `undefined_str`, `null_bstr_str` via `init_strings/free_strings`.
- **Dependencies**: `jsstr.h` layout/tag helpers; COM `BSTR` APIs; Wine debug helpers.
- **Integration role**: Central string backend used by value conversion, parser/compiler string literals, and object APIs needing property-name flattening.
- **Risks**
  - Rope compare/extract uses temp buffers (`TMP_BUF_SIZE`) and recursive traversal; performance can degrade with deep/fragmented ropes.
  - Manual refcount discipline required; leaks/UAF possible on misuse.
  - Typo-level maintenance hazard (`Trasform` comment) hints limited cleanup in this area.
- **Study notes**: Track when flattening is forced (`jsstr_flatten`, `jsstr_to_bstr`) because that determines rope payoff.

### `sources/gaming/wine/dlls/jscript/jsstr.h`
- **Purpose**: Defines `jsstr_t` ABI, tagged layout, refcounting, and inline helpers for allocation/access/flush/substring/equality.
- **Important symbols/config**
  - Bit packing: `length_flags`, `JSSTR_LENGTH_SHIFT`, `JSSTR_FLAG_*`, `jsstr_tag_t`.
  - Representations: `jsstr_inline_t`, `jsstr_heap_t`, `jsstr_rope_t`.
  - Key helpers: `jsstr_flatten`, `jsstr_flush`, `jsstr_substr`, `jsstr_release/addref`.
- **Dependencies**: relies on Windows/Wine macros/types (`CONTAINING_RECORD`, `WCHAR`, `BSTR`).
- **Integration role**: Contract consumed across lexer/parser/runtime conversion code.
- **Risks**: Mutating `length_flags` or tag bits incorrectly breaks type-punning across all string ops.
- **Study notes**: Understand tag semantics first; many runtime paths assume these helpers are exact and cheap.

### `sources/gaming/wine/dlls/jscript/jsutils.c`
- **Purpose**: Runtime utility layer for JS value lifecycle, JS↔VARIANT conversions, type coercions (ECMA-262 3rd ed sections 9.x), custom arena allocator, and `IServiceProvider` (`JSCaller`).
- **Important symbols/config**
  - Heap pool: `heap_pool_alloc/grow/clear/free`, `MIN_BLOCK_SIZE`, custom block list.
  - Value ownership: `jsval_release`, `jsval_copy`, `jsval_variant`.
  - Conversion core: `variant_to_jsval`, `jsval_to_variant`, `to_primitive`, `to_boolean`, `to_number`, `to_integer`, `to_int32`, `to_uint32`, `to_string`, `to_object`, `variant_change_type`.
  - Numeric parsing helper: local `str_to_number` (supports whitespace, sign, `Infinity`, hex, exponent).
  - COM service bridge: `create_jscaller`, `JSCaller_QueryService` handling `IID_IActiveScriptSite`, `SID_GetCaller`, `SID_VariantConversion`.
- **Dependencies**: COM (`IDispatch`, `IServiceProvider`), ActiveScript, engine internals (`script_ctx_t`, `jsdisp_*`), `jsstr`.
- **Integration role**: Glue between host COM world and JS runtime semantics; heavily on execution hot paths.
- **Risks**
  - Several `FIXME/E_NOTIMPL` paths for variants and host objects mean behavior gaps.
  - Coercion semantics differ by mode/version (`html_mode`, ES version checks), so regressions can be compatibility-sensitive.
  - Heap pool mark/reset correctness is critical for parser/compiler temps.
- **Study notes**: Map all call sites of `to_*` coercers; they encode many observable language edge cases.

### `sources/gaming/wine/dlls/jscript/jsval.h`
- **Purpose**: Defines dynamic JS value container `jsval_t` and constructors/accessors/type checks.
- **Important symbols/config**
  - Types: `JSV_UNDEFINED/NULL/OBJECT/STRING/NUMBER/BOOL/VARIANT`.
  - 32-bit optimization path (`JSVAL_DOUBLE_LAYOUT_PTR32`): NaN-boxing-like layout with `C_ASSERT(sizeof(jsval_t)==sizeof(double))`.
  - Constructors: `jsval_number/string/bool/disp/null/null_disp/undefined`.
  - Access and predicates: `jsval_type`, `is_number`, `is_object_instance`, `get_*`.
- **Dependencies**: `jsstr.h`, COM `IDispatch`, `VARIANT`, engine `jsdisp_t`.
- **Integration role**: Core value representation shared by parser outputs, evaluator, host interop.
- **Risks**
  - Architecture-conditional layout makes portability bugs likely if code bypasses macros.
  - NaN normalization logic in `jsval_number` is subtle and easy to break.
- **Study notes**: Treat macros (`__JSVAL_*`) as the only safe access path.

### `sources/gaming/wine/dlls/jscript/lex.c`
- **Purpose**: Lexer/tokenizer for JavaScript source plus conditional-compilation (`@cc_on`) handling and regexp literal pre-parse support.
- **Important symbols/config**
  - Keyword table includes `min_version` and `no_nl` (auto-semicolon sensitivity).
  - Character classification: `is_identifier_char`, `is_endline`, `hex_to_int`.
  - Core scanners: `skip_spaces/comments/html comments`, `parse_identifier`, `parse_string_literal`, `parse_numeric_literal`, `parse_decimal`.
  - Control flow: `next_token`, `parser_lex`.
  - CC subsystem: `init_cc`, `cc_token`, `skip_code`, `try_parse_ccval`, symbol table helpers.
  - RegExp pre-parser: `parse_regexp` (tracks char classes and escapes).
- **Dependencies**: parser context (`parser_ctx_t`), compiler string allocator, parser token enums (`parser.tab.h`), script version flags.
- **Integration role**: Front door of syntax pipeline; sets token stream semantics consumed by Bison parser.
- **Risks**
  - Multiple legacy/IE-specific behaviors (HTML comments, CC) increase branch complexity.
  - Some FIXME notes (`unescape` in identifiers, string leak comment) indicate known technical debt.
  - Numeric literal compatibility (octal/hex edge cases) can cause observable script differences.
- **Study notes**: For syntax bugs, inspect lexer state fields (`nl`, `implicit_nl_semicolon`, `cc_if_depth`) before grammar rules.

### `sources/gaming/wine/dlls/jscript/math.c`
- **Purpose**: Implements `Math` object methods/constants and registration.
- **Important symbols/config**
  - Methods: `Math_abs/acos/asin/atan/atan2/ceil/cos/exp/floor/log/max/min/pow/random/round/sin/sqrt/tan`.
  - Property table `Math_props` and `Math_info`.
  - Constructor setup `create_math` with constants (`E`, `PI`, etc.) via `jsdisp_define_data_property`.
  - `Math_random` uses `RtlGenRandom`.
- **Dependencies**: `to_number` coercion from utils, `jsdisp` builtin/property system, C math library.
- **Integration role**: Standard global built-in object initialization.
- **Risks**
  - Behavior is mostly straightforward, but edge-case NaN/Infinity semantics depend on host math functions and manual guards.
  - `Math_round` uses `floor(x+0.5)`, which may diverge on some negative tie cases vs modern specs.
- **Study notes**: Validate against target IE/ECMA version expectations, not modern JS engines.

### `sources/gaming/wine/dlls/jscript/number.c`
- **Purpose**: Implements `Number` constructor/prototype methods, numeric formatting, and locale-aware number string conversion.
- **Important symbols/config**
  - Instance type: `NumberInstance { jsdisp_t dispex; double value; }`.
  - Formatting internals: `number_to_str`, `number_to_fixed`, `number_to_exponential`, `localize_number`.
  - Prototype methods: `toString`, `toLocaleString`, `toFixed`, `toExponential`, `toPrecision`, `valueOf`.
  - Constructor behavior: `NumberConstr_value` supports function-call and `new`.
- **Dependencies**: coercion helpers (`to_number/to_string/to_int32`), Win locale APIs (`GetLocaleInfoW`, `GetNumberFormatW`), C locale formatting.
- **Integration role**: Numeric object semantics in runtime and host interop formatting.
- **Risks**
  - Comments acknowledge precision limitations and behavior mismatches vs native engines.
  - Locale formatting path is complex and OS-dependent; subtle compatibility issues likely.
  - Edge handling for exponents/radix conversion is custom and nontrivial.
- **Study notes**: Keep an eye on documented deviations in comments; they likely correspond to known test exceptions.

### `sources/gaming/wine/dlls/jscript/object.c`
- **Purpose**: Implements `Object` prototype methods and static constructor methods (ES3/ES5+), including property descriptor conversion/definition and object integrity operations.
- **Important symbols/config**
  - Prototype methods: `toString`, `toLocaleString`, `valueOf`, `hasOwnProperty`, `propertyIsEnumerable`, `isPrototypeOf`, legacy `__defineGetter__/__defineSetter__`, proto accessors.
  - Static methods: `create`, `defineProperty`, `defineProperties`, `getOwnPropertyDescriptor`, `getOwnPropertyNames`, `keys`, `preventExtensions`, `freeze`, `seal`, `isExtensible/isFrozen/isSealed`, `getPrototypeOf`.
  - Descriptor machinery: `to_property_descriptor`, `release_property_descriptor`, `jsdisp_define_properties`.
  - Builtin tables: `Object_props`, `ObjectConstr_props`, `Object_info`.
- **Dependencies**: deep coupling with `jsdisp` property engine, `jsval/jsstr` conversion helpers, COM dispatch interfaces.
- **Integration role**: Core object model behavior and ES5 descriptor semantics.
- **Risks**
  - Many host/non-JS object paths return `E_NOTIMPL` or `FIXME`; interoperability gaps remain.
  - Descriptor correctness is subtle (mutual exclusion getter/setter vs value/writable).
  - Version- and mode-dependent behavior in `Object_toString` / null handling affects compatibility.
- **Study notes**: For property bugs, trace through `to_property_descriptor` + `jsdisp_define_property` as a pair.

### `sources/gaming/wine/dlls/jscript/parser.h`
- **Purpose**: Shared parser interface/types for lexer, grammar, and compiler handoff.
- **Important symbols/config**
  - `parser_ctx_t`: source pointers, script/compiler refs, lexer flags, CC state, per-parse heap.
  - AST enums/types: `statement_type_t`, `expression_type_t`, `literal_t`, and node structs for all major grammar constructs.
  - Memory helpers: `parser_alloc`, `parser_alloc_tmp` (arena-backed).
  - Exposed lexer/parser helpers: `parser_lex`, `parse_regexp`, `parse_decimal`, `unescape`, CC APIs.
- **Dependencies**: `script_ctx_t`, `heap_pool_t`, `jsstr_t`, compiler context.
- **Integration role**: Contract layer connecting `lex.c`, `parser.y`, and downstream compiler stages.
- **Risks**: AST is manually managed with arena allocation; lifetime assumptions must match parser/compile lifecycle.
- **Study notes**: This header is the quickest map of language feature coverage and internal AST shape.

### `sources/gaming/wine/dlls/jscript/parser.y`
- **Purpose**: Bison grammar and semantic actions building AST for JS (primarily ES3 with selected ES5 additions and legacy IE behaviors).
- **Important symbols/config**
  - Parser setup: `%define api.pure`, custom location as `unsigned`, `parser_lex` integration.
  - Grammar coverage: statements, expressions, function expressions, object/array literals, switch/try, regex literal token handling.
  - ES/version gates in actions (e.g., `const`, reserved words as identifiers, trailing commas).
  - Auto-semicolon logic via `semicolon_opt` + `allow_auto_semicolon`.
  - AST constructors (`new_*`) allocate from parser heap; temporary list wrappers from `tmp_heap`.
  - Entrypoint: `script_parse` initializes context, runs parse, reports syntax errors with source line extraction.
- **Dependencies**: `parser.h` AST types, lexer token stream, compiler string allocator, heap pool API, runtime error reporting.
- **Integration role**: Converts token stream into typed AST consumed by compiler/execution pipeline.
- **Risks**
  - Grammar includes compatibility hacks (keyword labels, regex via `/` token reinterpretation) that are fragile.
  - Error-recovery paths are minimal; malformed input can hit edge-case diagnostics.
  - Comments indicate TODOs/legacy behavior compromises.
- **Study notes**: Read with `lex.c` together; several behaviors (newline-sensitive tokens, regexp disambiguation) are split across both files.

