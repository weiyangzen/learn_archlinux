# Research: sources/gaming/wine/dlls/jscript/cc_parser.y

Source group: `group-018933-b79bf79ee439`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/jscript/Makefile.in`
- **Purpose**: Build definition for Wine’s `jscript.dll` module.
- **Important config/symbols**:
  - `MODULE = jscript.dll`
  - `IMPORTS = oleaut32 ole32 user32 advapi32` (core COM/OLE/Win32 dependencies)
  - Version metadata (`VER_PRODUCTVERSION = 5,8,7601,16982`) suggests IE-era JScript compatibility target.
  - `SOURCES` enumerates engine subsystems (parser, compiler, runtime objects, builtins, host glue).
- **Integration role**: Central compilation unit list; changing source membership or imports alters runtime capability surface.
- **Risks**:
  - Tight coupling to COM/OLE ABI; missing import updates can break runtime activation paths.
  - Version/resource fields may affect host compatibility checks.
- **Study notes**: Use this file as the high-level map of JScript subsystem boundaries and feature files.

---

## `sources/gaming/wine/dlls/jscript/activex.c`
- **Purpose**: Implements `ActiveXObject` constructor behavior and host security gating.
- **Important symbols**:
  - `get_sec_mgr()`: obtains/caches `IInternetHostSecurityManager` from script site.
  - `create_activex_object()`: `CLSIDFromProgID` → class factory → instance creation + policy checks.
  - `GUID_CUSTOM_CONFIRMOBJECTSAFETY`: custom safety policy GUID used in `QueryCustomPolicy`.
  - `ActiveXObject_value()`: enforces construct-only invocation and limited `safeopt` combinations.
  - `create_activex_constr()`: installs builtin constructor.
- **Dependencies**:
  - COM (`IClassFactory`, `IObjectWithSite`, `IDispatch`), Active Scripting site interfaces, URL security manager policies.
- **Integration role**: Bridge between JS runtime and native COM object instantiation in host-controlled security context.
- **Risks**:
  - Multiple `FIXME`/`E_NOTIMPL` paths: unsupported flags/safeopt/objects without `IDispatch`.
  - Security behavior depends on host-provided manager; missing manager can hard-fail object creation.
  - `IClassFactoryEx` detected but not used.
- **Study notes**: Trace `ctx->safeopt`, site provisioning, and `create_ax_site()` path to understand embedding-host policy effects.

---

## `sources/gaming/wine/dlls/jscript/array.c`
- **Purpose**: Core `Array` type implementation (ECMA-262 Ed3 + ES5 additions).
- **Important symbols**:
  - `ArrayInstance { jsdisp_t dispex; DWORD length; }`
  - Length semantics helpers: `get_length`, `set_length`, `Array_set_length`, `Array_on_put`.
  - Major methods: `concat`, `join`, `pop/push/shift/unshift`, `slice/splice/sort/reverse`.
  - ES5 methods: `every/filter/forEach/indexOf/lastIndexOf/map/reduce/some`, `Array.isArray`.
  - Constructors/factories: `create_array_constr`, `create_array`.
- **Dependencies**:
  - Internal dispatch/value conversion APIs (`jsdisp_*`, `to_*`, `jsval_*`).
  - Script version gates (`ctx->version`) for ES5 behavior changes.
- **Integration role**: Foundational collection semantics used by parser/runtime-produced JS code and host interop.
- **Risks**:
  - Sparse array behavior relies on `DISP_E_UNKNOWNNAME`; correctness depends on dispatch backend.
  - `sort_cmp` has subtle comparator logic (notably custom comparator zero handling looks fragile).
  - Several callable checks marked `FIXME` (uses object-instance checks, not full callable validation).
  - Potential large allocations (`join`, `sort`) and edge-case overflow handling complexity.
- **Study notes**: Focus on version-conditioned branches and property/index dispatch to understand observable spec compliance.

---

## `sources/gaming/wine/dlls/jscript/arraybuf.c`
- **Purpose**: Implements ES5.1+ binary data stack: `ArrayBuffer`, `DataView`, TypedArrays, plus random fill helper.
- **Important symbols**:
  - `ArrayBufferInstance`, `DataViewInstance`, `TypedArrayInstance`.
  - `typed_array_descs[]`: per-type element size and get/set conversion logic.
  - `get_data` / `set_data`: DataView bounds/endian access core.
  - `TypedArrayConstr_value`, `TypedArray_set`, `TypedArray_subarray`, typed index override hooks (`lookup_prop`, `prop_get`, `prop_put`).
  - `init_arraybuf_constructors()`: installs globals (`ArrayBuffer`, `DataView`, typed arrays).
  - `typed_array_get_random_values()`: enforces non-float + 65536-byte cap, uses `RtlGenRandom`.
- **Dependencies**:
  - Win32/NT APIs (`RtlGenRandom`, `GetLastError`), internal object model (`jsdisp` hooks, GC traversal).
  - Script version gates (`ES5_1`, `ES6` for `Uint8ClampedArray`).
- **Integration role**: Binary-memory substrate for modern JS APIs and crypto-style random byte filling.
- **Risks**:
  - Many spec gaps noted (`FIXME` comments for exceptions/rounding/TypeMismatch style).
  - Constructor/offset/length validation is strict but complex; overflow paths are sensitive.
  - TypedArray `set` overlap handling depends on temporary copy branch correctness.
- **Study notes**: Verify class ordering invariants (`FIRST_TYPEDARRAY_JSCLASS`) since descriptor indexing depends on it.

---

## `sources/gaming/wine/dlls/jscript/bool.c`
- **Purpose**: `Boolean` primitive/wrapper behavior.
- **Important symbols**:
  - `BoolInstance { jsdisp_t dispex; BOOL val; }`
  - `boolval_this()`: accepts primitive bool or `Boolean` object wrapper.
  - Methods: `Bool_toString`, `Bool_valueOf`.
  - Constructor/function dual behavior: `BoolConstr_value` (`new Boolean(x)` vs `Boolean(x)`).
- **Dependencies**:
  - Core conversion/util APIs (`to_boolean`, `jsval_*`, object/class checks).
- **Integration role**: Implements spec baseline for boolean boxing/unboxing and prototype methods.
- **Risks**:
  - `Bool_value` only handles `INVOKE_FUNC` as error path in prototype call context; other flags are `E_NOTIMPL`.
- **Study notes**: Simple file; useful as template for primitive-wrapper pattern (`Number`, `String`, etc.).

---

## `sources/gaming/wine/dlls/jscript/cc_parser.y`
- **Purpose**: Bison grammar for conditional compilation expression parsing (`@cc_on`-style values).
- **Important symbols**:
  - Parser entry: `parse_cc_expr(parser_ctx_t *ctx)`.
  - Lexer bridge: `cc_parser_lex()` using `try_parse_ccval()` + manual operator tokenization.
  - Grammar nonterminals: unary/logical/bitwise/equality/relational/shift/additive/multiplicative.
  - Output sink: `ctx->ccval`; error sink: `ctx->hres`.
- **Dependencies**:
  - `parser_ctx_t`, `ccval_t` helpers (`get_ccbool`, `get_ccnum`, constructors) from parser/engine headers.
- **Integration role**: Evaluates compile-time conditional expressions during script parsing.
- **Risks**:
  - Large feature gap: many operators explicitly `E_NOTIMPL` (`||`, bitwise ops, shifts, unary +/-/~, `%`, strict eq).
  - Unknown token path returns parse failure quickly.
- **Study notes**: Behavior is intentionally partial; treat as constrained evaluator, not full JS expression engine.

---

## `sources/gaming/wine/dlls/jscript/compile.c`
- **Purpose**: AST-to-bytecode compiler for JScript engine, including scope/local analysis and control-flow lowering.
- **Important symbols**:
  - Core contexts: `compiler_ctx_t`, `statement_ctx_t`, `function_local_t`.
  - Instruction emission helpers: `push_instr*`, `set_arg_uint`, `resolve_labels`, `dump_code`.
  - Two-pass style:
    - `visit_*` pass collects locals/scopes/function expressions.
    - `compile_*` pass emits bytecode ops (`OP_*`).
  - Scope/local machinery: RB-tree locals per scope, `alloc_local_scope/remove_local_scope`, `bind_local`.
  - Entry points: `compile_script()`, `compile_function()`, `release_bytecode()`.
- **Dependencies**:
  - Parser output types (`expression_t`, `statement_t`, etc.), engine opcodes (`OP_LIST`), Wine RB tree + heap pools.
- **Integration role**: Central execution pipeline stage between parser and VM interpreter.
- **Risks**:
  - Complexity is high around control flow (`try/catch/finally`, labels, break/continue unwinding, scope popping).
  - Numerous manual allocations and resizing paths; error handling consistency is critical.
  - Some semantic deviations noted in comments (e.g., labelled break behavior, const support missing).
- **Study notes**:
  - Start with `compile_script` → `compile_function` → `visit_*`/`compile_*` flow.
  - Track `ctx->from_eval`, `scope_index`, and emitted `OP_push_block_scope`/`OP_pop_scope` for scoping semantics.

---

## `sources/gaming/wine/dlls/jscript/date.c`
- **Purpose**: `Date` object implementation, including time math, parsing, formatting, getters/setters, and constructor statics.
- **Important symbols**:
  - `DateInstance`: stores JS time value plus timezone/DST rule snapshot (`bias`, `standard/daylight` fields).
  - ECMA math helpers: `day`, `year_from_time`, `make_day`, `make_time`, `time_clip`, etc.
  - Local/UTC conversions: `local_time`, `utc`, `daylight_saving_ta`.
  - Parsing/formatting:
    - `date_parse()` (custom parser with locale/month/day names and timezone handling).
    - `Date_toString`/`toISOString`/locale variants.
  - Static constructor methods: `Date.parse`, `Date.UTC`, `Date.now`.
- **Dependencies**:
  - Win32 time/locale APIs (`GetSystemTimeAsFileTime`, `GetTimeZoneInformation`, `GetLocaleInfoW`, `GetDateFormatW`, `GetTimeFormatW`).
  - OLE date interop (`VarUdateFromDate`, `TzSpecificLocalTimeToSystemTime`).
- **Integration role**: Provides spec-visible temporal behavior and host locale/timezone integration.
- **Risks**:
  - Timezone/DST snapshot is captured at object creation; behavior may diverge from dynamic timezone changes.
  - `date_parse()` is heuristic and complex; ambiguous formats and edge cases likely.
  - Some `FIXME` and fallback/error paths (`toISOString` year-range exception behavior).
- **Study notes**: Validate against DST boundary tests and parsing compatibility cases; this file is spec-heavy and regression-prone.

