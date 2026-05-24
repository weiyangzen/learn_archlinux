# Research: sources/gaming/wine/dlls/jscript/resource.h

Source group: `group-018937-ac0750bb0d9e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/jscript/regexp.c`

- **Purpose**: Implements JScript RegExp end-to-end: parse pattern text into AST (`RENode`), emit custom bytecode, execute with explicit backtracking/capture stacks.
- **Important symbols/config**:
  - Opcode VM: `REOp` (`REOP_*`), `reop_names`, `REOP_IS_SIMPLE`.
  - Compile state: `CompilerState`, `ParseRegExp`, `ParseTerm`, `ParseQuantifier`, `ProcessOp`, `EmitREBytecode`.
  - Runtime state: `REGlobalData`, `REProgState`, `REBackTrackData`, `ExecuteREBytecode`, `SimpleMatch`, `MatchRegExp`.
  - Character classes: `RECharSet`, `CalculateBitmapSize`, `ProcessCharSet`, `CLASS_CACHE_SIZE`.
  - Limits/safety knobs: `TREE_DEPTH_MAX`, `CLASS_BITMAPS_MEM_LIMIT`, 16-bit jump offsets (`OFFSET_MAX`), `backTrackLimit` (default `0`, effectively unlimited).
- **Dependencies**:
  - Internal engine headers: `jscript.h`, `regexp.h`; memory pools via `heap_pool_*`.
  - CRT/wchar helpers (`towupper`, `iswspace`, etc.).
  - Wine diagnostics (`TRACE`, `WARN`) and COM-style `HRESULT`.
- **Integration role**:
  - Public API here: `regexp_new`, `regexp_execute`, `regexp_destroy`.
  - Consumed by String methods (e.g., `match`, `replace`, `split`, `search`) and RegExp object plumbing elsewhere.
- **Risks / notable behavior**:
  - Backtracking engine can still hit catastrophic cases; complexity control exists but is not strongly enforced by default (`backTrackLimit = 0`).
  - Error mapping is coarse (`ReportRegExpError*` macros currently throw generic `E_FAIL`).
  - Compatibility-driven deviations are explicit (e.g., forward backref fallback to octal/literal behavior).
  - Complex jump patching for alternation near `OFFSET_MAX` is delicate and high-risk for regressions.
  - Case folding uses `towupper/towlower`; Unicode semantics are locale/C-runtime dependent.
- **Study notes**:
  - Trace compile/execute pipeline on one pattern (`ParseRegExp` → `EmitREBytecode` → `ExecuteREBytecode`).
  - Focus on `REOP_ALT`/`REOP_REPEAT` and backtrack push/pop correctness when debugging match anomalies.
  - Verify spec alignment for edge escapes and quantifier errors across ES versions.

## `sources/gaming/wine/dlls/jscript/regexp.h`

- **Purpose**: Declares RegExp runtime ABI shared across jscript files.
- **Important symbols/config**:
  - Flags: `REG_FOLD`, `REG_GLOB`, `REG_MULTILINE`, `REG_STICKY`.
  - Capture/result structures: `RECapture`, `match_state_t`.
  - Compiled regex container: `regexp_t` (flags, capture/class counts, source, bytecode program).
  - API: `regexp_new`, `regexp_destroy`, `regexp_execute`.
  - Helper allocator: `alloc_match_state` sized by `parenCount`.
- **Dependencies**:
  - `heap_pool_t`, `WCHAR`, `HRESULT` types from broader jscript/Wine headers.
- **Integration role**:
  - Contract between regex engine (`regexp.c`) and consumers (`string.c`, RegExp object code).
- **Risks**:
  - `match_state_t` uses trailing-array layout (`parens[1]`); callers must allocate via helper/compatible sizing.
  - `source_len` is `DWORD` while many internal sizes are `size_t`; mixed-width care required.
- **Study notes**:
  - Treat this as canonical shape for match/capture memory and regex lifecycle management.

## `sources/gaming/wine/dlls/jscript/resource.h`

- **Purpose**: Central numeric resource IDs and version constants for JScript errors/messages.
- **Important symbols/config**:
  - Engine version constants: `JSCRIPT_MAJOR_VERSION`, `JSCRIPT_MINOR_VERSION`, `JSCRIPT_BUILD_VERSION`.
  - Error/message IDs used by throw paths (syntax/runtime/type errors), including RegExp-related IDs like `IDS_REGEXP_SYNTAX_ERROR`, `IDS_UNEXPECTED_QUANTIFIER`.
- **Dependencies**:
  - `windef.h` for Windows basic types.
- **Integration role**:
  - Shared enum-like constants used across parser/runtime to map failures to user-visible script errors.
- **Risks**:
  - ID compatibility matters for host behavior; one explicit compatibility workaround is documented (`IDS_PROP_DESC_MISMATCH`).
- **Study notes**:
  - When adding/changing error surfaces, verify mapping to these IDs and native IE/WScript behavior.

## `sources/gaming/wine/dlls/jscript/set.c`

- **Purpose**: Implements ES6-style `Map`, `Set`, and `WeakMap` objects for Wine JScript runtime.
- **Important symbols/config**:
  - `MapInstance` backs both `Map` and `Set` (`wine_rb_tree` + insertion-order `list` + `size`).
  - `jsval_map_compare`: key ordering/equality by type/value, with explicit NaN and signed-zero handling.
  - Mutation/lookup core: `get_map_entry`, `set_map_entry`, `delete_map_entry`, `iterate_map`.
  - WeakMap: `WeakMapInstance`, `weakmap_entry`, integration with per-thread weak-ref registry and GC hooks.
  - Builtin wiring: `*_prototype_props`, `*_info`, constructors, `init_set_constructor`.
- **Dependencies**:
  - JScript object system (`jsdisp`, class tags, `throw_error`, conversions/calls).
  - Wine red-black trees (`wine/rbtree.h`, plus another `rb_tree` API for WeakMap paths).
  - GC traversal callbacks (`gc_process_linked_val`).
- **Integration role**:
  - Registers global constructors `Set`, `Map`, `WeakMap` for ES6+ contexts; ties into GC and property dispatch.
- **Risks / notable behavior**:
  - Spec edge cases may differ (notably numeric key semantics around `-0` vs `0`, based on comment/bitwise compare choice).
  - Several callable hooks are placeholders (`Map_value`, `Set_value`, `WeakMap_value` => `E_NOTIMPL`).
  - Iteration safety depends on ref-count + deleted-flag protocol; subtle lifetime bugs would surface under mutation during `forEach`.
- **Study notes**:
  - Validate against Test262 for SameValueZero and iteration order/mutation semantics.
  - Review dual tree APIs (`wine_rb_*` vs `rb_*`) for consistency and maintenance burden.

## `sources/gaming/wine/dlls/jscript/string.c`

- **Purpose**: Implements `String` constructor/prototype methods, boxed string object behavior, and regex-coupled string ops.
- **Important symbols/config**:
  - Object model: `StringInstance`, `String_info` / `StringInst_info`, indexed-property hooks.
  - Conversion helpers: `get_string_val`, `get_string_flat_val`.
  - Core methods: `charAt`, `charCodeAt`, `concat`, `indexOf`, `lastIndexOf`, `slice`, `substring`, `substr`, casing, `trim`.
  - Legacy HTML wrapper methods: `anchor`, `bold`, `fontcolor`, etc.
  - Regex integration-heavy methods: `String_match`, `String_replace`, `String_search`, `String_split`.
  - Replacement buffer utilities: `strbuf_t`, `rep_call`.
- **Dependencies**:
  - `regexp.h` APIs (`regexp_match_next`, `regexp_string_match`, constructor helpers elsewhere).
  - String runtime (`jsstr_*`), JS value conversions/calls, array creation/property set.
- **Integration role**:
  - Major consumer-facing API surface; bridges primitive strings, boxed objects, and RegExp behavior.
- **Risks / notable behavior**:
  - Behavior gated by `ctx->version` (ES3/ES5 differences), especially null/undefined handling and split/indexed props.
  - `replace`/`split` have many edge paths (empty matches, `$` substitutions, global regex state) and are regression-prone.
  - Some methods unimplemented (`localeCompare`).
  - Heavy flatten/copy operations can be costly on large strings.
- **Study notes**:
  - Prioritize tests around `replace` substitution grammar and zero-length regex matches.
  - Compare version-dependent branches against target IE/JScript compatibility profile.

## `sources/gaming/wine/dlls/jscript/vbarray.c`

- **Purpose**: Implements legacy JScript `VBArray` wrapper over COM `SAFEARRAY`.
- **Important symbols/config**:
  - `VBArrayInstance` stores `SAFEARRAY*`.
  - Methods: `dimensions`, `getItem`, `lbound`, `ubound`, `toArray`.
  - Constructor behavior: `VBArrayConstr_value` supports call/construct with `VT_ARRAY|VT_VARIANT`.
  - Lifecycle: `VBArray_destructor` destroys copied safearray.
- **Dependencies**:
  - COM/OLE Automation SafeArray API (`SafeArrayGet*`, `SafeArrayCopy`, `SafeArrayAccessData`).
  - Variant/JS interop (`variant_to_jsval`, `to_long`, `jsval` helpers).
- **Integration role**:
  - Compatibility layer for script hosts exposing VB/COM arrays into JScript.
- **Risks**:
  - `toArray` flattens multidimensional arrays linearly; semantics rely on SafeArray memory order.
  - Size accumulation in `toArray` multiplies dimension spans into `LONG size`; overflow risk on very large arrays.
  - `VBArray_value` is mostly stubbed (`E_NOTIMPL` for non-handled flags).
- **Study notes**:
  - Verify bounds/index order for multidimensional `getItem`/`toArray`.
  - Confirm host compatibility expectations for VBArray call vs construct behavior.

