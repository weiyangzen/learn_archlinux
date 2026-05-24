# Research: sources/gaming/wine/dlls/vbscript/tests/vbscript_defs.h

Source group: `group-019577-344d8b92d964`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/vbscript/tests/vbscript.c`

- **Purpose:** End-to-end conformance tests for Wine’s VBScript engine and VBScript RegExp COM objects, focused on Active Scripting lifecycle, name resolution, dispatch/typeinfo behavior, named-item scoping, persistence semantics, and error/reporting parity with native behavior.
- **Important symbols/configuration:**
  - `DEFINE_EXPECT`/`SET_EXPECT`/`CHECK_CALLED` macros implement strict callback/order assertions.
  - 32/64-bit parse interface remapping (`IActiveScriptParse32` vs `64`) keeps tests ABI-correct.
  - Mock host COM objects: `ActiveScriptSite` (`IActiveScriptSite` vtbl) plus multiple `IDispatch` named items (`global`, `visible`, `codeonly`, `persistent`, `shadowing`).
  - Core helpers: `create_vbscript()`, `parse_script()`, `get_script_dispatch()`, `test_state()`, `get_disp_id()`.
  - Key test groups: engine state transitions (`test_vbscript*`), dispatch/global scope (`test_scriptdisp`), persistence (`test_code_persistence`), type metadata (`test_script_typeinfo`, `test_vbdisp_typeinfo`), named item semantics (`test_named_items`, shadowing tests), cross-parse redefinition (`test_cross_parse_name_redef`), RegExp COM surface (`test_RegExp`, `test_RegExp_Replace`).
- **Dependencies:**
  - COM/ActiveScript/OLE headers: `ole2.h`, `activscp.h`, `objsafe.h`, `dispex.h`.
  - Generated RegExp interfaces via `vbsregexp55.h`.
  - Wine test framework (`wine/test.h`) and COM runtime (`CoInitialize`, `CoCreateInstance`).
- **Integration role:** Acts as behavioral contract for Wine VBScript implementation; validates host-engine interaction, callback timing, object lifetime/refcounting, and compatibility edge cases against expected native semantics.
- **Risks/gotchas:**
  - Heavy dependence on callback ordering and exact HRESULTs; brittle under intentional engine internal changes.
  - Global mutable expectation counters can make failures cascade/noisy.
  - Includes `todo_wine` expectations documenting known mismatches (especially TypeInfo/CreateTypeLib-related behavior).
  - Some checks are environment-dependent (e.g., `REGDB_E_CLASSNOTREG` skips when VBScript RegExp class is unavailable).
- **Study notes:**
  - Read this file as a spec of VBScript host embedding behavior, not only unit tests.
  - Named-item context and `SCRIPTTEXT_ISPERSISTENT`/`SCRIPTTEXT_ISEXPRESSION` handling are critical compatibility hotspots.
  - TypeInfo tests reveal subtle COM automation compatibility requirements beyond script execution itself.

## FILE: `sources/gaming/wine/dlls/vbscript/tests/vbscript_defs.h`

- **Purpose:** Central DISPID constants for VBScript RegExp object model used by IDL/tests.
- **Important symbols/configuration:** Defines dispatch IDs for `RegExp` properties/methods (`PATTERN`, `IGNORECASE`, `GLOBAL`, `MULTILINE`, `EXECUTE`, `TEST`, `REPLACE`) and match/match-collection/submatches members.
- **Dependencies:** Included by `vbsregexp55.idl` (and transitively generated headers/tests).
- **Integration role:** Keeps numeric dispatch contract aligned across typelib generation and test assertions.
- **Risks/gotchas:** DISPID drift would silently break automation compatibility; this file is a single source of truth for those IDs.
- **Study notes:** Small but high-impact: changing values affects binary COM dispatch behavior, not just compile-time symbols.

## FILE: `sources/gaming/wine/dlls/vbscript/tests/vbsregexp55.idl`

- **Purpose:** IDL/type library definition for Microsoft VBScript Regular Expressions 5.5 COM interfaces/classes used by Wine and tests.
- **Important symbols/configuration:**
  - Library: `VBScript_RegExp_55` (`uuid(3f4daca7-...)`, version `5.5`).
  - Interfaces: `IRegExp`, `IRegExp2`, `IMatch`, `IMatch2`, `IMatchCollection`, `IMatchCollection2`, `ISubMatches`.
  - `IRegExp2::Replace` takes `VARIANT replaceVar` (broader than `IRegExp::Replace` BSTR).
  - Coclasses: `RegExp` (default `IRegExp2`), plus noncreatable `Match`, `MatchCollection`, `SubMatches`.
  - Uses DISPID constants from `vbscript_defs.h`.
- **Dependencies:** `oaidl.idl`, `stdole2.tlb`, and shared DISPIDs header.
- **Integration role:** Defines COM ABI/typelib contract consumed by generated header (`vbsregexp55.h`), implementation, and `vbscript.c` interface-level tests.
- **Risks/gotchas:**
  - Interface UUID/signature mismatches would break COM QI and automation clients.
  - Dual/oleautomation annotations and DISPIDs are compatibility-critical for late binding.
- **Study notes:** Treat as authoritative API contract; tests in `vbscript.c` verify runtime behavior against this IDL-defined surface.

