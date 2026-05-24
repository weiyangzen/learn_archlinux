# Research: sources/gaming/wine/dlls/vbscript/tests/run.c

Source group: `group-019576-f46d72fe4365`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/vbscript/tests/run.c`

- **Purpose**
  - End-to-end Wine conformance test for VBScript Active Scripting behavior.
  - Validates parser/runtime semantics, COM dispatch binding, host callback contract, error translation, locale behavior, and cleanup/lifetime behavior.

- **Important symbols / configuration**
  - `DEFINE_EXPECT` / `SET_EXPECT` / `CHECK_CALLED` macro family: call-order and call-presence assertions across host stubs.
  - 32/64-bit interface alias block (`IActiveScriptParse32/64`, `IActiveScriptParseProcedure2_32/64`): ABI-neutral test code.
  - Large `DISPID_*` map for host-global object and test objects; drives deterministic dispatch testing.
  - Globals controlling behavior: `strict_dispid_check`, `strict_enter_script`, `allow_ui`, `uic_handling`, `site_lcid_override`, `onerror_hres`.
  - Core fake COM objects/vtables:
    - `Global` (`IDispatchEx`): host API surface consumed by scripts (`ok`, `reportSuccess`, `throwException`, etc.).
    - `testObj`, `collectionObj`, `indexedObj`, `RefObj`, `enumObj`, `unkObj`: targeted dispatch/enumeration/type/lifetime probes.
    - `ActiveScriptSite`, `ActiveScriptSiteWindow`, `ActiveScriptSiteUIControl`: script host/site callbacks and UI policy hooks.
  - Script lifecycle helpers: `create_script`, `create_and_init_script`, `parse_script*`, `close_script`, `parse_procedure`.

- **Dependencies**
  - COM/ActiveScript stack: `ole2.h`, `dispex.h`, `activscp.h`.
  - VBScript regexp COM availability probe: `vbsregexp55.h`, `CLSID_VBScriptRegExp`, `IID_IRegExp2`.
  - Wine test framework: `wine/test.h` (`ok`, `todo_wine_if`, `win_skip`, `START_TEST`, etc.).
  - Win32 locale/codepage APIs used for locale-sensitive expectations.

- **Integration role**
  - Acts as a regression harness for Wine’s `vbscript` engine implementation and host-interface interop.
  - Encodes expected Windows-compatible behavior for:
    - `ParseScriptText` flags/context handling.
    - Property get/put/putref dispatch semantics.
    - Error object (`Err`) surface and `EXCEPINFO` mapping.
    - `Option Explicit`, syntax/semantic error codes, and source position reporting.
    - Script-site callbacks (`OnEnterScript`, `OnLeaveScript`, `OnScriptError`) and UI handling (`MsgBox` path).
    - Locale interactions (`SetLocale` reset baseline, thread locale non-leak).

- **Risks / fragility points**
  - Locale-sensitive string checks are partially gated by `is_english`; non-English environments skip key string assertions.
  - Many behaviors depend on strict callback ordering via globals; easy to break if host callback timing changes.
  - UI tests (`MsgBox`) branch on engine behavior/version; can be flaky across older engines.
  - Heavy use of global mutable state (`expect_*`, error capture globals) increases coupling between subtests if reset paths regress.
  - Some tests intentionally mark divergences with `todo_wine_if`, so passing/failing interpretation requires care.

- **Study notes**
  - Best entry flow: `START_TEST(run)` → `run_tests()`; then inspect focused suites:
    - `test_parse_errors()` for parser error matrix and expected VBScript codes.
    - `test_callbacks()` for host callback and `Err` object behavior.
    - `Global_InvokeEx()` / `testObj_InvokeEx()` for dispatch contract details.
    - `test_isexpression()` for `SCRIPTTEXT_ISEXPRESSION` semantics.
  - File is both a behavior spec and a compatibility ledger: comments plus `ok(...)` predicates capture expected Windows behavior precisely.

