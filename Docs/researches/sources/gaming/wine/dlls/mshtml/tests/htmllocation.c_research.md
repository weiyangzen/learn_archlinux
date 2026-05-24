# Research: sources/gaming/wine/dlls/mshtml/tests/htmllocation.c

Source group: `group-019094-1b23763ec83b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/gaming/wine/dlls/mshtml/tests/htmllocation.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mshtml/tests/htmllocation.c)
- **Purpose:** Verifies `IHTMLLocation` URL decomposition and related document domain behavior for `about:blank`, `http`, and `ftp`.
- **Important symbols/config:** `struct location_test`, `location_tests[]`, `test_*` accessors (`href/protocol/host/hostname/port/pathname/search/hash`), `perform_test`, `START_TEST(htmllocation)`.
- **Dependencies:** COM (`CoCreateInstance`, monikers, `IPersistMoniker`), MSHTML interfaces (`IHTMLDocument2/6`, `IHTMLLocation`), WinInet URL limits/constants.
- **Integration role:** Regression contract for Wine mshtml’s location parsing/normalization and COM error semantics (`E_POINTER`, `S_OK`).
- **Risks:** Version/platform variance (`IHTMLDocument6` skip, IE11-specific `port` null behavior), known `todo_wine` pathname slash mismatch.
- **Study notes:** Host expectation includes default ports (`:80`, `:21`); `toString()` expected to match `href`; `about:blank` fields intentionally mostly null.

### [sources/gaming/wine/dlls/mshtml/tests/iframe.html](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mshtml/tests/iframe.html)
- **Purpose:** Minimal iframe fixture with IE11 document mode hint.
- **Important symbols/config:** `<meta http-equiv="x-ua-compatible" content="IE=11">`, `<iframe id="ifr" src="about:blank">`.
- **Dependencies:** Consumed by test harness via resource embedding.
- **Integration role:** Stable baseline page for iframe/document-mode behavior tests.
- **Risks:** Very mode-sensitive; behavior differs if compatibility mode/meta handling changes.
- **Study notes:** No scripts; purely structural fixture.

### [sources/gaming/wine/dlls/mshtml/tests/img.png](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mshtml/tests/img.png)
- **Purpose:** Tiny PNG binary asset for resource/protocol loading tests.
- **Important symbols/config:** Appears to be a minimal 2x2 PNG payload.
- **Dependencies:** Referenced in `rsrc.rc` as `PNG` resource.
- **Integration role:** Validates non-HTML resource retrieval through `res:` paths.
- **Risks:** Binary corruption would silently break protocol/resource assertions.
- **Study notes:** Keep raw bytes unchanged; treat as fixture, not editable text.

### [sources/gaming/wine/dlls/mshtml/tests/jstest.html](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mshtml/tests/jstest.html)
- **Purpose:** Broad JS/DOM behavioral regression page targeting IE-style semantics.
- **Important symbols/config:** Many `test_*` functions; `runTests()` orchestrator; `runTest()` catch wrapper; `body onload="runTest()"`; `external.*` callbacks.
- **Dependencies:** `winetest.js` harness (`ok`, `win_skip`, `todo_wine`), host-provided `external` object, browser DOM/XHR APIs.
- **Integration role:** Core behavioral conformance surface for mshtml scripting engine integration.
- **Risks:** Highly brittle to engine differences (legacy attribute semantics, host object overriding, timing); global namespace side effects are intentional.
- **Study notes:** Covers tricky edge cases: `setAttribute/removeAttribute` modes, named element exposure on `document/window`, detached function calls, text node splits, iframe/window aliasing, `execScript`, async completion via `setTimeout(external.reportSuccess)`.

### [sources/gaming/wine/dlls/mshtml/tests/misc.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mshtml/tests/misc.c)
- **Purpose:** Tests `IHtmlLoadOptions` and Web Storage (`localStorage`/`sessionStorage`) COM behavior.
- **Important symbols/config:** `test_HTMLLoadOptions`, `create_doc_from_url`, `get_localstorage`, `get_sessionstorage`, `test_HTMLStorage`, `START_TEST(misc)`.
- **Dependencies:** MSHTML COM interfaces, moniker loading, WinInet error codes, OLE initialization.
- **Integration role:** Validates option storage/query contracts and origin/session scoping rules used by mshtml.
- **Risks:** Environment flakiness (`WININET_E_INTERNAL_ERROR` skip), hardcoded host URLs (`codeweavers.com`, `winehq.org`) and legacy behavior assumptions.
- **Study notes:** Explicitly checks null/empty key handling, Unicode keys/values, cross-document storage visibility, scheme/domain sensitivity, and deterministic `remainingSpace` deltas.

### [sources/gaming/wine/dlls/mshtml/tests/mshtml_test.h](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mshtml/tests/mshtml_test.h)
- **Purpose:** Shared helper to detect IE “Enhanced Security Configuration” (hardened mode).
- **Important symbols/config:** `is_ie_hardened()` reads registry value `...Internet Settings\ZoneMap\IEHarden`.
- **Dependencies:** Win32 registry APIs (`RegOpenKeyExA`, `RegQueryValueExA`, `RegCloseKey`).
- **Integration role:** Conditional test logic gate when hardened mode impacts outcomes.
- **Risks:** Duplicated implementation (comment notes copy in `urlmon` tests), so drift is possible.
- **Study notes:** Fails closed to non-hardened (`0`) on read/type errors.

### [sources/gaming/wine/dlls/mshtml/tests/navigation.js](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mshtml/tests/navigation.js)
- **Purpose:** Async iframe navigation behavior tests (`_parent`, `navigate`, `_self` open, detached iframe cases).
- **Important symbols/config:** `tests[]` sequence; `next_test()` chaining; `detached_iframe_doc()` exception expectations via `expect_exception`.
- **Dependencies:** Harness helpers (`ok`, `todo_wine`, `guard`, `next_test`, `external.trace`), fixture pages `blank.html`/`blank2.html`.
- **Integration role:** Exercises navigation state transitions and document detachment semantics.
- **Risks:** Event ordering/race sensitivity; behavior branches by `documentMode` and platform differences.
- **Study notes:** Strong focus on post-navigation access to stale `document` references and expected exceptions.

### [sources/gaming/wine/dlls/mshtml/tests/protocol.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mshtml/tests/protocol.c)
- **Purpose:** Deep COM protocol-handler tests for `res:`, `about:`, and `javascript:` implementations plus aggregation behavior.
- **Important symbols/config:** Expectation macros (`SET_EXPECT/CHECK_*`), protocol sink/bind info fake vtables, `test_res_protocol`, `test_about_protocol`, `test_javascript_protocol`, `test_com_aggregation`.
- **Dependencies:** URLMon/WinInet/SHLWAPI/OLE COM interfaces (`IInternetProtocol`, `IInternetProtocolInfo`, `IClassFactory`, etc.).
- **Integration role:** Verifies protocol parsing, query behavior, read lifecycle, error mapping, and COM identity/delegation contracts.
- **Risks:** Heavy OS/version divergence handling (`todo` paths, alternate HRESULT acceptance), some crash-prone cases disabled under `if (0)`, path assumptions via module filename.
- **Study notes:** `res_url_base` is built from executable path (`res://<exe>`), resource type fallback and explicit type behavior are intentionally tested.

### [sources/gaming/wine/dlls/mshtml/tests/reload.js](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mshtml/tests/reload.js)
- **Purpose:** Ensures `window.location.reload()` works in cross-origin script stream scenario.
- **Important symbols/config:** `async_test("reload", ...)`, sessionStorage flag `"skip reload test"`, `performance.navigation.type === 1` assertion post-reload.
- **Dependencies:** Harness async framework (`async_test`, `next_test`, `ok`), host bridge `external.writeStream`.
- **Integration role:** Regression for reload/navigation type semantics during streamed remote script execution.
- **Risks:** Relies on deprecated `performance.navigation`; external stream infra and network host availability can affect stability.
- **Study notes:** Two-phase logic avoids infinite reload loop by setting a sessionStorage sentinel.

### [sources/gaming/wine/dlls/mshtml/tests/rsrc.rc](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mshtml/tests/rsrc.rc)
- **Purpose:** Resource manifest embedding HTML/JS/CSS/PNG fixtures into test binary.
- **Important symbols/config:** `@makedep` annotations; resource IDs/types (`HTML`, numeric `2110`, custom `"test"`, `PNG`); alias entries (`blank2.html`, `123` from `blank.html`).
- **Dependencies:** Wine build/resource toolchain and all referenced fixture files.
- **Integration role:** Central wiring that enables `res:` protocol and in-memory fixture loading across many tests.
- **Risks:** Manifest drift breaks tests indirectly (missing/renamed resources, wrong type IDs).
- **Study notes:** `jstest-rtfile.html 2110` is a key non-HTML-type resource for explicit RT tests in `protocol.c`.

### [sources/gaming/wine/dlls/mshtml/tests/runscript.html](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mshtml/tests/runscript.html)
- **Purpose:** Minimal harness page that loads a script from query string at runtime.
- **Important symbols/config:** `document.location.search` parsing; `document.write('<script src="...">')` injection pattern.
- **Dependencies:** Used by test infrastructure to execute targeted script payloads.
- **Integration role:** Flexible entry point for script-loading behavior tests.
- **Risks:** Unsanitized query-to-script injection is intentional for tests but unsafe outside harness.
- **Study notes:** Works synchronously during parse; no additional logic in body.

