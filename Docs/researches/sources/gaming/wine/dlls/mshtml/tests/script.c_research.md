# Research: sources/gaming/wine/dlls/mshtml/tests/script.c

Source group: `group-019095-dd72d9f7d18c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/mshtml/tests/script.c`

### Purpose
Large Wine `mshtml` conformance test for script hosting and COM interop. It validates how Trident/MSHTML integrates with:
- custom ActiveScript engines,
- `IDispatchEx` invocation semantics,
- host services/security (`IServiceProvider`, `IInternetHostSecurityManager`, `IObjectSafety`),
- document/window scripting behavior,
- URLMon/HTTP protocol loading paths.

### Important Symbols and Configuration
- Expectation framework: `DEFINE_EXPECT`, `SET_EXPECT`, `CHECK_CALLED`, etc. drives strict call-order/assertion checks.
- Engine identifiers:
  - `CLSID_TestScript[]`, `CLSID_TestActiveX`, `TESTACTIVEX_CLSID`.
- Architecture switch:
  - `_WIN64` changes `CTXARG_T` and parse/debug vtable type aliases.
- Global runtime flags/state:
  - `is_ie9plus`, `is_english`, `skip_loadobject_tests`, `state/state2`, `window_dispex`, `site/site2`.
- Security-policy plumbing:
  - `GUID_CUSTOM_CONFIRMOBJECTSAFETY`,
  - `AXObjectSafety*` methods,
  - `test_security()` / `test_security_reg()`.
- Script host stubs:
  - `ActiveScript`, `ActiveScript2`, `ActiveScriptParse*`, `ActiveScriptProperty*`, class factories.
- External automation object:
  - `externalDisp` provides test-callable methods (`ok`, `trace`, `reportSuccess`, `testVars`, `setViewSize`, etc.).
- Custom HTTP protocol simulation:
  - `ProtocolHandler`, `ProtocolEx_StartEx`, async delay/switch logic, stream registration (`jsstream.php` path).

### Dependencies
- Heavy Win32/COM stack: OLE, Active Scripting, URLMon/WinInet, DocObject hosting, MSHTML interfaces.
- Wine test framework (`wine/test.h`) and shared helpers (`mshtml_test.h`).
- Registry writes under `HKCR` for script-engine and ActiveX safety category setup.
- Message loop usage for async completion and document ready-state observation.

### Integration Role
- End-to-end host-level validation, not unit-level logic.
- Exercises script execution flows from:
  - inline script (`simple_script_str`),
  - dynamically inserted `<script>`,
  - `execScript`,
  - moniker/HTTP loads with document mode variations.
- Verifies behavior across IE compatibility boundaries (notably IE9+ paths and IE10/11 property quirks).

### Risks / Fragility
- Environment-sensitive:
  - locale (`is_english`) gates tests,
  - IE hardening blocks execution,
  - old IE/engine capability differences produce `todo_wine`/`broken` paths.
- Timing-sensitive async protocol paths (`delay`, signaling, `QueueUserWorkItem`) can race.
- Registry mutation can fail or leave residue if cleanup path is interrupted.
- Many stubbed interfaces return `E_NOTIMPL`; accidental unexpected calls cause hard test failures.

### Study Notes
- Read in layers:
  1. Expectation macros and global flags.
  2. Script-engine COM stubs (`ActiveScript*`, class factories).
  3. Host object models (`externalDisp`, `funcDisp`, `scriptDisp`).
  4. Security-policy tests.
  5. Protocol handler and JS test runners.
- Key orchestrators:
  - `test_simple_script()` for core ActiveScript/MSHTML handshake.
  - `test_script_run()` for `IDispatchEx` behavior.
  - `run_js_tests()` for broader JS suite execution over custom HTTP transport.

