# Research: sources/gaming/wine/dlls/vbscript/vbregexp.c

Source group: `group-019572-a707f5731892`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/vbscript/regexp.c`
- **Purpose:** Core VBScript regex engine (Mozilla-derived): parses pattern text into an AST (`RENode`), emits compact bytecode (`REOp` program), and executes it with an explicit backtracking VM.
- **Important symbols/config:**
  - Compile path: `ParseRegExp` / `ParseTerm` / `ParseQuantifier` -> `EmitREBytecode`.
  - Runtime path: `regexp_execute` -> `InitMatch` -> `MatchRegExp` -> `ExecuteREBytecode` / `SimpleMatch`.
  - Key structs: `CompilerState`, `REGlobalData`, `REProgState`, `REBackTrackData`, `RECharSet`.
  - Flags consumed throughout: `REG_FOLD`, `REG_MULTILINE`, `REG_STICKY`.
  - Bytecode constraints: 16-bit jump offsets (`OFFSET_MAX`), compact varint-like indices (`WriteCompactIndex`/`ReadCompactIndex`).
- **Dependencies:** `vbscript.h` (`heap_pool_t`, Wine/VBScript runtime types), `regexp.h` (`regexp_t`, captures), CRT wide-char helpers (`towupper`, `iswspace`), Wine debug/logging.
- **Integration role:** Low-level engine used by `vbregexp.c` COM `RegExp` object (`regexp_new`, `regexp_set_flags`, `regexp_execute`, `regexp_destroy`).
- **Risks/edge cases:**
  - Backtracking can still be expensive; `backTrackLimit` exists but defaults to `0` (effectively unlimited unless set).
  - Error reporting macros are mostly stubbed/no-op in this file, so diagnostics are limited and many failures collapse to `E_FAIL`.
  - Complex offset patching (`REOP_ALT*`/jump fixups) and manual stack memory arithmetic are correctness-sensitive.
- **Study notes:** Track one pattern end-to-end: parse node (`REOP_QUANT`/`REOP_ALT`) -> emitted bytes -> VM case in `ExecuteREBytecode`; this is the fastest way to understand behavior differences.

---

### `sources/gaming/wine/dlls/vbscript/regexp.h`
- **Purpose:** Public/internal regex interface contract for VBScript DLL.
- **Important symbols/config:**
  - Flags: `REG_FOLD`, `REG_GLOB`, `REG_MULTILINE`, `REG_STICKY`.
  - Match state: `RECapture`, `match_state_t` (input pointer, match length, capture array).
  - Compiled regex container: `regexp_t` (flags, paren/class counts, class list, source, bytecode program).
  - API: `regexp_new`, `regexp_destroy`, `regexp_execute`, `regexp_set_flags`, `alloc_match_state`.
- **Dependencies:** `heap_pool_t` allocator model; `WCHAR`, `DWORD`, `HRESULT` Windows types.
- **Integration role:** Shared boundary between regex VM (`regexp.c`) and COM wrapper (`vbregexp.c`).
- **Risks:** `match_state_t` is variable-sized (`parens[1]` tail allocation); callers must size via `alloc_match_state`/`parenCount` correctly.
- **Study notes:** Keep flag semantics aligned with VBScript COM properties (`IgnoreCase`, `Global`, `Multiline`) in `vbregexp.c`.

---

### `sources/gaming/wine/dlls/vbscript/utils.c`
- **Purpose:** Implements a lightweight `IEnumVARIANT` wrapper over `SAFEARRAY` for VBScript runtime iteration.
- **Important symbols/config:**
  - `safearray_iter` COM object with lock ownership (`owned`) and linear index tracking.
  - `create_safearray_iter` validates `FADF_VARIANT`, locks array, computes flattened size via `get_safearray_size`.
  - `Next` supports only `celt == 1`; uses `VariantCopy` from raw `SAFEARRAY` storage.
- **Dependencies:** COM (`IEnumVARIANT`), OLEAUT (`SAFEARRAY`, `VariantCopy`, lock/unlock), Wine debug.
- **Integration role:** Utility for script-side enumeration constructs over arrays.
- **Risks/limitations:**
  - `Skip`, `Reset`, `Clone` are `E_NOTIMPL`.
  - Non-`VT_VARIANT` arrays rejected (`E_NOTIMPL`), limiting compatibility.
  - Assumes locked array data layout and element size correctness.
- **Study notes:** If extending compatibility, first target `Skip`/`Reset` plus non-variant array adaptation.

---

### `sources/gaming/wine/dlls/vbscript/vbdisp.c`
- **Purpose:** Core VBScript dispatch/object plumbing: class instance dispatch (`vbdisp_t`), global script dispatch (`ScriptDisp`), function references, and type-info exposure.
- **Important symbols/config:**
  - Name resolution: `vbdisp_get_id`, `disp_get_id`, RB trees (`func_tree`, `var_tree`).
  - Invocation paths: `invoke_vbdisp`, `invoke_variant_prop`, `disp_call`, `disp_propput`.
  - Lifecycle hooks: `run_terminator`, `collect_objects`, `clean_props`.
  - Type info: dynamic `ITypeInfo`/`ITypeComp` implementations (`ScriptTypeInfo*`) and class typelib builder (`build_class_typeinfo`).
  - Error mapping: `map_vbs_exception` translates HRESULTs to VBScript runtime errors.
- **Dependencies:** COM Automation (`IDispatchEx`, `ITypeInfo`, `ICreateTypeLib2`, `SAFEARRAY`), runtime internals (`exec_script`, dynamic vars, code ctx refcount helpers), RB/list utilities.
- **Integration role:** Main bridge between VBScript runtime semantics and COM callers/hosts.
- **Risks/limitations:**
  - Many `IDispatchEx` surface methods are `E_NOTIMPL` (member deletion/enumeration/property metadata).
  - Reference/lifecycle is intricate (`Class_Terminate` reentrancy + refcount choreography).
  - Const/global-var and some invocation flag combinations are partially implemented.
- **Study notes:** Trace two flows separately: internal same-context fast path (`unsafe_impl_from_IDispatch`) vs external COM path (`IDispatchEx_InvokeEx`/`IDispatch_Invoke`).

---

### `sources/gaming/wine/dlls/vbscript/vbregexp.c`
- **Purpose:** COM-facing VBScript RegExp implementation (`IRegExp2`/`IRegExp`) plus result object model (`Match2`, `SubMatches`, `MatchCollection2`).
- **Important symbols/config:**
  - Typeinfo bootstrap: `init_regexp_typeinfo`, cached `typelib`/`typeinfos[]`.
  - Regex object state: `RegExp2 { pattern, regexp_t*, pool, flags }`.
  - Operations: `RegExp2_Execute`, `RegExp2_Test`, `RegExp2_Replace`.
  - Replacement parser supports `$&`, ``$` ``, `$'`, `$$`, `$1..$99`.
  - Collection/enumeration: `MatchCollectionEnum`, `create_enum_variant_mc2`.
- **Dependencies:** Regex engine API from `regexp.c/.h`; COM type library (`vbscript.dll\3`); Automation types (`BSTR`, `VARIANT`, `IDispatch`).
- **Integration role:** User-visible `VBScript.RegExp` class factory (`VBScriptRegExpFactory_CreateInstance`) built on the internal engine.
- **Risks/limitations:**
  - Several `GetTypeInfo` methods in match/submatch objects are still `E_NOTIMPL`.
  - `Execute` global loop relies on engine progress semantics; empty-pattern handling is custom (special-cased).
  - `Replace` is string-only replacement (variant converted to BSTR), not callback replacement.
- **Study notes:** Best reading order is `RegExp2_Execute` -> `regexp_execute` contract -> `create_match2/create_sub_matches`; then `RegExp2_Replace` for substitution semantics.

