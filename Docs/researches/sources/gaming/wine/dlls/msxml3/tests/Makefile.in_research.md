# Research: sources/gaming/wine/dlls/msxml3/tests/Makefile.in

Source group: `group-019204-2f30ef8a6640`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/msxml3/tests/Makefile.in`

**Purpose**
- Declares the Wine test DLL build inputs for `msxml3` tests.

**Important symbols/config**
- `TESTDLL = msxml3.dll`: test target is attached to the `msxml3` module.
- `IMPORTS = oleaut32 ole32 user32 shlwapi`: links COM/OLE automation + Win32 utility dependencies needed by tests.
- `SOURCES`: test units (`domdoc.c`, `httpreq.c`, `saxreader.c`, etc.) plus `rsrc.rc` and `xmlparser.idl`.

**Dependencies**
- Build-time dependency on Wine test infrastructure and these imported system DLLs.
- Resource and IDL files are compiled into test artifacts.

**Integration role**
- Aggregates all `msxml3` test source files into one test DLL; this is the entry point for how `httpreq.c` and resource data become runnable tests.

**Risks**
- Adding/removing source files without updating this list can silently drop coverage.
- Import list drift can cause link failures or runtime test behavior differences.

**Study notes**
- Use this file first to map test surface area and identify which test files are actually built.


## FILE: `sources/gaming/wine/dlls/msxml3/tests/httpreq.c`

**Purpose**
- Comprehensive behavioral/compatibility test suite for `IXMLHttpRequest` and `IServerXMLHTTPRequest` in Wine’s `msxml3`, including COM interface behavior, ready-state transitions, headers/body handling, site/security integration, and error-info support.

**Important symbols/configuration**
- Core helpers/macros:
  - `EXPECT_REF`, `check_interface`, `DEFINE_EXPECT`/`SET_EXPECT`/`CHECK_EXPECT2`/`CHECK_CALLED`.
  - BSTR lifecycle helpers (`_bstr_`, `free_bstrs`) and ANSI/Wide compare utilities.
- External test endpoint constants:
  - `xmltestA`, `xmltestbodyA`, plus POST/referer URLs under `http://test.winehq.org/tests/...`.
- Mock COM objects:
  - Stub `IHTMLElementCollection` + `IHTMLDocument2` vtables.
  - `IServiceProvider` (`testprov`) and site object (`testsite`) to validate `IObjectWithSite` and service lookups.
  - Custom `IDispatch` event sink (`dispevent`) for `onreadystatechange`.
- Major test functions:
  - `test_XMLHTTP()`: main `IXMLHttpRequest` flow and edge cases.
  - `test_server_xhr()`: `IServerXMLHTTPRequest` behavior.
  - `test_safe_httpreq()`: `IObjectSafety` + same-origin style access checks.
  - `test_supporterrorinfo()`: `ISupportErrorInfo` identity/refcount checks.
  - `START_TEST(httpreq)`: COM init, availability gate, orchestration.

**Dependencies**
- COM/OLE/WinINet-related APIs and interfaces from `msxml2`, `mshtml`, `objsafe`, and Wine test framework (`wine/test.h`).
- Live network dependency on `test.winehq.org` for many assertions.
- Behavior versioning guards (`broken(...)`, `todo_wine`) account for Windows-version differences and Wine gaps.

**Integration role**
- Acts as conformance guardrail for Wine’s `msxml3` HTTP request implementation.
- Encodes expected cross-interface interactions (`IObjectWithSite` + service provider + security manager) that affect host/container integration, not just raw HTTP I/O.

**Risks**
- Flaky/offline environments: tests skip/fail when host is unreachable or DNS differs.
- External endpoint contract changes (server response text/headers) can break assertions.
- Many stubs return `E_NOTIMPL`; tests assume only specific methods are called, so implementation-side call-sequence changes may trigger “unexpected call”.
- `todo_wine` sections indicate known divergence; porting changes may need coordinated expectation updates.

**Study notes**
- Read in layers: helpers/macros -> mock interfaces -> `test_XMLHTTP` flow -> site/safety tests.
- The event sink `Invoke` is key for understanding expected ready-state callback semantics.
- `todo_wine` and `broken(...)` lines are valuable for tracking known compatibility debt and historical Windows quirks.


## FILE: `sources/gaming/wine/dlls/msxml3/tests/rsrc.rc`

**Purpose**
- Embeds XML/XSL test assets into the test binary resources.

**Important symbols/config**
- Resource entries:
  - `xmlview.xml XML "xmlview.xml"`
  - `xmlview.xsl XML "xmlview.xsl"`
- `@makedep` comments declare explicit build dependencies for these files.

**Dependencies**
- Depends on sibling files `xmlview.xml` and `xmlview.xsl` being present at build time.
- Uses RC resource compiler path in Wine build.

**Integration role**
- Supplies packaged test data for XML view-related tests without requiring filesystem lookup at runtime.

**Risks**
- Missing/renamed asset files will break build or resource-loading tests.
- Resource name/type changes can break consumers expecting exact identifiers.

**Study notes**
- Treat this as fixture plumbing; pair with `xmlview.c` to see how these embedded resources are consumed.

