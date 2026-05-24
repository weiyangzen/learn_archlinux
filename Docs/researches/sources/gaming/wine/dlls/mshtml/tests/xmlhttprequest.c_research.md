# Research: sources/gaming/wine/dlls/mshtml/tests/xmlhttprequest.c

Source group: `group-019096-9e4315595c35`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/mshtml/tests/style.c`
- **Purpose:** Large COM-style regression suite for `mshtml` CSS/style behavior, covering `IHTMLStyle`, `IHTMLCurrentStyle`, `IHTMLCSSStyleDeclaration`, and newer interface generations (`IHTMLStyle2`…`IHTMLStyle6`, `IHTMLCSSStyleDeclaration2`).
- **Important symbols/config:** `is_ie9plus`, `compat_mode` (`COMPAT_NONE`/`COMPAT_IE9`), HTML fixtures (`doc_blank`, `doc_blank_ie9`), helper macros for assertions and style setters/getters, `todo_wine`/`broken` expectations for known divergence.
- **Dependencies:** Win32 COM/OLE (`CoCreateInstance`, `IPropertyNotifySink`, connection points), `mshtml` interfaces, Wine test framework (`ok`, `win_skip`, `todo_wine`).
- **Integration role:** Core compatibility contract for Wine’s `mshtml` implementation in quirks vs IE9 mode; validates parsing, normalization, invalid-value handling, current/runtime style separation, and interface availability.
- **Risks:** Highly brittle and long; behavior branches by IE mode and platform quirks; relies on message pumping and ready-state notifications; many legacy tolerance paths (`todo_wine`, `broken`) can hide regressions if not revisited.
- **Study notes:** Focus first on `run_test()`/`basic_style_test()` flow, then `test_body_style()` and per-interface helpers (`test_style2..6`, CSS declaration tests) to understand expected normalization and mode-dependent differences.

## FILE: `sources/gaming/wine/dlls/mshtml/tests/test_tlb.idl`
- **Purpose:** Defines a tiny test type library (`MSHTMLTest`) used by test infrastructure for ActiveX/IDispatch interop scenarios.
- **Important symbols/config:** `IActiveXTest` (dual interface), `DispActiveXTest` (dispinterface with `testfunc`/`testfunc2`), `ActiveXTest` coclass; fixed GUIDs; `#pragma makedep typelib`.
- **Dependencies:** `oaidl.idl`, `stdole2.tlb`.
- **Integration role:** Provides deterministic COM type metadata for tests needing typelib-based dispatch and event source behavior.
- **Risks:** GUID/signature changes would silently break binary expectations in COM tests.
- **Study notes:** Track this together with any tests that instantiate `ActiveXTest`; this file is contract data, not runtime logic.

## FILE: `sources/gaming/wine/dlls/mshtml/tests/utf16.css`
- **Purpose:** UTF-16 encoded CSS fixture (no BOM) for charset-decoding tests.
- **Important symbols/config:** CSS payload sets `body { background-color: #deadb8; }`.
- **Dependencies:** Consumed by loader/encoding tests.
- **Integration role:** Verifies CSS resource decoding path for UTF-16 input without BOM.
- **Risks:** Easy to corrupt if edited in non-binary-safe tooling.
- **Study notes:** Treat as encoding artifact; avoid reformatting.

## FILE: `sources/gaming/wine/dlls/mshtml/tests/utf16.js`
- **Purpose:** UTF-16 encoded JS fixture (no BOM).
- **Important symbols/config:** `document.wineTestProp = 1;`.
- **Dependencies:** Script loader charset handling.
- **Integration role:** Confirms JS decoding/execution after UTF-16 source decode.
- **Risks:** Same encoding-corruption risk as above.
- **Study notes:** Value is minimal by design; success is side-effect assignment.

## FILE: `sources/gaming/wine/dlls/mshtml/tests/utf16_bom.css`
- **Purpose:** UTF-16 CSS fixture with BOM.
- **Important symbols/config:** Same style payload as `utf16.css`.
- **Dependencies:** CSS parser + BOM detection.
- **Integration role:** Distinguishes BOM-driven charset detection from no-BOM path.
- **Risks:** BOM removal by editors invalidates test intent.
- **Study notes:** Keep exact bytes intact.

## FILE: `sources/gaming/wine/dlls/mshtml/tests/utf16_bom.js`
- **Purpose:** UTF-16 JS fixture with BOM.
- **Important symbols/config:** Same assignment `document.wineTestProp = 1;`.
- **Dependencies:** Script charset/BOM handling.
- **Integration role:** Confirms BOM-aware JS decoding and execution.
- **Risks:** Same BOM/encoding fragility.
- **Study notes:** Compare behavior against `utf16.js` to isolate BOM effects.

## FILE: `sources/gaming/wine/dlls/mshtml/tests/utf8.css`
- **Purpose:** UTF-8 CSS baseline fixture (no BOM).
- **Important symbols/config:** `.snd{} body {background-color: #deadb8;}`.
- **Dependencies:** Standard CSS loader path.
- **Integration role:** Control sample for non-UTF16 encoding tests.
- **Risks:** Low, except unintended content edits.
- **Study notes:** Use as baseline when diagnosing charset regressions.

## FILE: `sources/gaming/wine/dlls/mshtml/tests/utf8.js`
- **Purpose:** UTF-8 JS baseline fixture (no BOM).
- **Important symbols/config:** `document.wineTestProp = 1;`.
- **Dependencies:** Standard JS parser/loader path.
- **Integration role:** Control for script encoding tests.
- **Risks:** Minimal.
- **Study notes:** Directly comparable to UTF-16 and BOM variants.

## FILE: `sources/gaming/wine/dlls/mshtml/tests/utf8_bom.css`
- **Purpose:** UTF-8 CSS fixture with BOM.
- **Important symbols/config:** Same CSS payload as UTF-8 no-BOM file.
- **Dependencies:** BOM handling in CSS import/load.
- **Integration role:** Tests BOM-tolerant UTF-8 parsing.
- **Risks:** Hidden BOM can be dropped inadvertently.
- **Study notes:** Validate with byte-level diff if behavior changes.

## FILE: `sources/gaming/wine/dlls/mshtml/tests/utf8_bom.js`
- **Purpose:** UTF-8 JS fixture with BOM.
- **Important symbols/config:** Same property assignment payload.
- **Dependencies:** Script loader BOM support.
- **Integration role:** Confirms BOM-prefixed UTF-8 JavaScript execution.
- **Risks:** BOM loss during edits.
- **Study notes:** Keep as binary fixture, not a normal source file.

## FILE: `sources/gaming/wine/dlls/mshtml/tests/vbtest.html`
- **Purpose:** Mixed-language scripting test page for VBScript/JavaScript interoperability and default-script-language behavior.
- **Important symbols/config:** Shared `counter`; `ok()` bridge to `external.ok`; `runTest()` calls `external.reportSuccess`; checks named form exposure (`document.formname` and global `formname`).
- **Dependencies:** Host object `external` supplied by test harness; VBScript engine availability; MSHTML script-language switching rules.
- **Integration role:** Validates script engine selection across `<script>` tags with and without explicit `type`.
- **Risks:** Environment-sensitive (VBScript support may vary); failures can stem from host bridge, not parser alone.
- **Study notes:** Trace counter increments across VB/JS blocks to understand expected final `counter = 6`.

## FILE: `sources/gaming/wine/dlls/mshtml/tests/winetest.js`
- **Purpose:** JavaScript-side harness used by mshtml test pages.
- **Important symbols/config:** `tests` queue contract, `guard()`, `next_test()`, `sync_test()`, `async_test()`, `todo_wine` wrapper, message formatting with `file_prefix` and optional `test_name`.
- **Dependencies:** Host-provided `external` methods (`ok`, `trace`, `win_skip`, `broken`, `todo_wine_ok`, `reportSuccess`).
- **Integration role:** Standardizes async sequencing and failure reporting from JS to native Wine test runner.
- **Risks:** If `next_test()` is missed in async tests, suite stalls; exception wrapping in `guard()` is critical to prevent deadlocks.
- **Study notes:** Most JS test files assume this API surface; start here when debugging JS test harness issues.

## FILE: `sources/gaming/wine/dlls/mshtml/tests/xhr.js`
- **Purpose:** Browser-script-level behavioral tests for `XMLHttpRequest` and `XDomainRequest` across IE document modes.
- **Important symbols/config:** Uses `async_test`/`sync_test`; checks event order, ready-state transitions, `responseXML` prototypes, `overrideMimeType`, `abort`, `timeout`, `responseType`, `response`; heavy branching on `document.documentMode`.
- **Dependencies:** `winetest.js` harness, endpoints like `echo.php`, `delay_with_signal`, `blank.html`, and `xhr_iframe.html`.
- **Integration role:** High-level API conformance tests complementing low-level COM tests in `xmlhttprequest.c`.
- **Risks:** Timing/order sensitive; network/test-server dependent; mode-specific expected strings make regressions noisy.
- **Study notes:** Event-order arrays (`a.push(...)`) are the core assertions; read those expected sequences first.

## FILE: `sources/gaming/wine/dlls/mshtml/tests/xhr_iframe.html`
- **Purpose:** Helper page for cross-iframe messaging/XHR ordering tests.
- **Important symbols/config:** `window.onmessage` handlers for `"echo"`, `"async_xhr"`, `"sync_xhr"`; posts progress back to parent.
- **Dependencies:** Parent test page (`xhr.js` scenario), same-origin messaging context, `echo.php`.
- **Integration role:** Isolates iframe-local sync/async XHR behavior to verify blocking semantics across browsing contexts.
- **Risks:** Relies on strict message ordering; fragile under host/event-loop deviations.
- **Study notes:** This file is a deterministic event generator for parent-side assertions.

## FILE: `sources/gaming/wine/dlls/mshtml/tests/xmlhttprequest.c`
- **Purpose:** Native COM-level test suite for `IHTMLXMLHttpRequest`, `IHTMLXMLHttpRequest2`, and `IHTMLXDomainRequest`.
- **Important symbols/config:** Expectation macros (`DEFINE_EXPECT`, `SET_EXPECT`, `CHECK_CALLED`), custom `IDispatchEx` callbacks for event sinks, `create_xmlhttprequest()`, `test_sync_xhr()`, `test_async_xhr()`, `test_async_xhr_abort()`, `test_timeout()`, `test_xdr()`, `create_doc_from_url()`.
- **Dependencies:** `mshtml` COM interfaces, URL moniker/binding (`CreateURLMoniker`, `IPersistMoniker`), message pump, remote endpoints on `http://test.winehq.org/tests/...`, Wine test APIs.
- **Integration role:** Verifies low-level API contracts: header/state behavior before/after `open/send`, response parsing (`responseText`/`responseXML`), object safety flags, event argument shape, abort/timeout semantics, and XDR behavior.
- **Risks:** External network/test-server dependency; async event timing can differ by Windows version (`broken`/`todo_wine` paths); global mutable test state (`xhr`, counters) requires careful sequencing.
- **Study notes:** Start with lifecycle assertions in `test_sync_xhr` then compare async deviations; `test_event_args()` and `_test_disp()` define expected callback object model.

