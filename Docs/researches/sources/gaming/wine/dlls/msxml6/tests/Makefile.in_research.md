# Research: sources/gaming/wine/dlls/msxml6/tests/Makefile.in

Source group: `group-019210-2276f0fd3ef0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/msxml6/tests/Makefile.in`
- **Purpose:** Declares the `msxml6` test module build inputs for Wine’s test harness.
- **Important symbols/configuration:**
  - `TESTDLL = msxml6.dll` binds tests to the `msxml6` target.
  - `IMPORTS = oleaut32 ole32` pulls COM/OLE automation runtime deps.
  - `SOURCES = domdoc.c httpreq.c saxreader.c schema.c` defines per-feature test units.
- **Dependencies:** Wine test infrastructure plus COM libraries (`ole32`, `oleaut32`).
- **Integration role:** Entry-point manifest that ensures DOM, HTTP, SAX, and schema tests are linked into one test DLL.
- **Risks:** Build/test coverage depends on source list; removing/renaming files here silently drops test execution.
- **Study notes:** Use this file first to map test surface area and identify missing companion files (`saxreader.c`, `schema.c`) not included in this work item.

### `sources/gaming/wine/dlls/msxml6/tests/domdoc.c`
- **Purpose:** Regression suite for `DOMDocument60` behavior (DOM APIs, namespace handling, DTD policies, validation, parse errors, and parser properties).
- **Important symbols/configuration:**
  - `check_interface_()` validates COM interface exposure.
  - `_bstr_()` / `free_bstrs()` provide pooled BSTR lifecycle management for tests.
  - `email_xml*` fixtures encode DTD-valid and DTD-invalid cases mapped to expected MSXML error codes (`0xC00CE00D` etc.).
  - Key tested properties: `ProhibitDTD`, `NormalizeAttributeValues`, `MaxElementDepth`, `preserveWhiteSpace`, `validateOnParse`.
  - Test groups: `test_namespaces_as_attributes`, `test_create_attribute`, `test_leading_spaces`, `test_normalize_attribute_values`, `test_dtd_validation`, `test_max_element_depth_values`, plus owner/parent/interface checks.
- **Dependencies:** COM (`CoCreateInstance`, `IUnknown`), MSXML6 interfaces (`IXMLDOMDocument2`, `IXMLDOMNode`, `IXMLDOMParseError`), Wine test macros (`ok`, `todo_wine`, `broken`).
- **Integration role:** Encodes Windows-compat contract for DOM parsing/validation semantics; guards Wine msxml6 against behavior drift and verifies clone/property propagation.
- **Risks:**
  - Many `todo_wine`/`broken(...)` assertions indicate known divergence and version-specific behavior sensitivity.
  - Global BSTR pool is fixed-size (256); misuse in future edits can overflow assert path.
  - `test_leading_spaces` uses temp-file I/O and stream paths; parser/encoding edge cases can be platform-fragile.
- **Study notes:** Cross-reference comments `see dlls/msxml[34]/tests/domdoc.c` to trace historical compatibility intent and inherited expected behavior.

### `sources/gaming/wine/dlls/msxml6/tests/httpreq.c`
- **Purpose:** Validates `XMLHTTP60`, `ServerXMLHTTP60`, and `FreeThreadedXMLHTTP60` behavior, including COM interfaces, request lifecycle, response accessors, site/security integration, and callback/event flow.
- **Important symbols/configuration:**
  - `create_xhr()`, `create_server_xhr()`, `test_open()`, `test_server_open()` centralize object creation and open-call assertions.
  - Custom mock COM objects:
    - `IHTMLDocument2`/`IHTMLElementCollection` stubs,
    - `IServiceProvider` (`sp_QueryService`) and fake site (`site_QueryInterface`),
    - `IDispatch` event sink (`dispevent_Invoke`) for `onreadystatechange`.
  - Call-tracking macros: `DEFINE_EXPECT`, `SET_EXPECT`, `CHECK_EXPECT2`, `CHECK_CALLED`.
  - Security/site helpers: `set_safety_opt()`, `set_xhr_site()`.
  - Async callback path for `IXMLHTTPRequest2` via `xhr_callback` and event signaling in `test_FreeThreadedXMLHTTP60()`.
- **Dependencies:** `msxml6.h`, `mshtml.h`, `objsafe.h`, `dispex.h`, COM/OLE APIs, Wine test macros.
- **Integration role:** Exercises msxml6 HTTP stack compatibility across classic and server/free-threaded classes, including host security/query-service interactions expected by IE-style embedding.
- **Risks:**
  - External network dependency (`test.winehq.org`) introduces flakiness/skips and environment sensitivity.
  - Large hand-written vtable stubs are brittle if interface definitions evolve.
  - Global mutable state (`httpreq`, expectation flags/counters) can complicate future parallelization.
  - Infinite wait (`WaitForSingleObject(..., INFINITE)`) can hang if callback signaling regresses.
- **Study notes:** Separate “contract” assertions from `todo_wine` expectations when triaging failures; many failing checks represent known unimplemented parity rather than new regressions.

