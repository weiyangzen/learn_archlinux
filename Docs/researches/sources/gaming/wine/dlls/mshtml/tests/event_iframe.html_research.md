# Research: sources/gaming/wine/dlls/mshtml/tests/event_iframe.html

Source group: `group-019093-4508095fda1e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/mshtml/tests/dom.js`

- **Purpose**: Large DOM/API conformance suite for Wine `mshtml`, focused on IE-compatible behavior across document, element, style, iframe, URL, selector, storage, animation, parser, prototype, and host-object boundaries.
- **Important symbols/config**:
  - Test harness calls: `sync_test`, `async_test`, `ok`, `todo_wine`, `todo_wine_if`, `win_skip`, `next_test`, `guard`.
  - Heavy use of `external` host hooks (`setViewSize`, `getExpectedMimeType`, `nullDisp`, etc.).
  - Explicit edge-case checks for legacy/IE semantics (`attachEvent`-era behavior, `msMatchesSelector`, `documentMode` checks, `NoModificationAllowedError` expectations).
- **Dependencies**:
  - Requires harness globals and `external` COM-style bridge.
  - Uses additional fixtures/resources: `runscript.html?frame.js`, `emptyfile`, `empty/file`, cross-origin iframe pages.
  - Depends on browser-like environment with `performance`, `matchMedia`, `DOMParser`, typed arrays, `XMLSerializer`, etc.
- **Integration role**:
  - Acts as a regression wall for `mshtml` DOM bindings and JS host integration.
  - Encodes both standards-ish and intentionally IE-specific behavior; many checks guard compatibility with native IE quirks.
- **Risks**:
  - **High flake potential** in async tests (`animation`, `requestAnimationFrame`, iframe load, `matchMedia` resizing).
  - Locale/environment sensitivity (`document.lastModified`, style defaults, computed values).
  - Network/resource assumptions can break in isolated CI.
  - `todo_wine` markers indicate known divergence, so failures may be expected.
- **Study notes**:
  - Best read by domain clusters: selection/text APIs, traversal/selectors, CSSOM, storage, parser/prototypes, cross-window globals.
  - Useful for identifying where Wine intentionally mirrors historical IE instead of modern web platform behavior.

---

## `sources/gaming/wine/dlls/mshtml/tests/es5.js`

- **Purpose**: Exhaustive ES5+ behavior suite for JScript/`mshtml` integration, including descriptors, strict-ish object semantics, array methods, typed arrays/DataView, parser/grammar edge cases, host object context rules, and global property mutability.
- **Important symbols/config**:
  - HRESULT-like constants (`JS_E_*`, `E_INVALIDARG`) are central; tests validate exact engine error codes.
  - Helper utilities: `check_enum`, `test_own_data_prop_desc`, local `expect_exception` patterns.
  - Feature buckets: `Object.defineProperty/defineProperties`, `freeze/seal/preventExtensions`, `bind`, `JSON.parse`, RegExp quirks, typed arrays, `DOMParser`, `matchMedia`, console APIs, lexical `let`/function scoping behavior.
- **Dependencies**:
  - Requires `external` for locale/host interop (`listSeparator`, `isEnglish`, `nullDisp`, `testHostContext`, `setViewSize`).
  - Browser globals (`window`, `document`, `performance`, `screen`, typed array constructors).
  - Some tests depend on cross-origin iframes/resources.
- **Integration role**:
  - Core compatibility specification for Wine’s script engine embedding and DOM-hosted JS runtime behavior.
  - Bridges pure language semantics with host object semantics (notably context substitution and callable behavior on builtins).
- **Risks**:
  - Very sensitive to engine version differences; many branches include `broken(...)`/`todo_wine`.
  - Locale and platform updates can alter formatting (`toLocaleString`) and cause false regressions.
  - Massive surface area means failures may be hard to localize without grouping by feature family.
- **Study notes**:
  - Treat as a behavioral matrix: language semantics + host object contracts + error-code fidelity.
  - Typed array/DataView block is especially valuable for low-level correctness and cross-type coercion behavior.

---

## `sources/gaming/wine/dlls/mshtml/tests/event_iframe.html`

- **Purpose**: Minimal fixture page with two iframes loading the same remote URL, likely used to test multi-frame event/loading interactions.
- **Important symbols/config**:
  - Two `<iframe>` elements targeting `http://test.winehq.org/tests/hello.html`.
- **Dependencies**:
  - External network/resource availability.
- **Integration role**:
  - Static HTML fixture supporting event-related test scenarios (parallel iframe loads/origin handling).
- **Risks**:
  - Network dependency and HTTP endpoint availability.
- **Study notes**:
  - No inline harness logic; behavior is driven by parent tests that load/inspect this page.

---

## `sources/gaming/wine/dlls/mshtml/tests/events.html`

- **Purpose**: HTML-driven integration test page for legacy IE event model (`attachEvent`, `fireEvent`, `window.event`), script loading state transitions, inline `<script for=... event=...>` bindings, and mixed DOM/event interoperability.
- **Important symbols/config**:
  - Global flags/counters: `testevent_divid2_called`, `testevent_document_called`, `cnt`, `extern_cnt`, readiness logs.
  - Key test functions: `ondataavailable_test`, `test_scriptfor`, `test_handler_this`, `test_insert_script`, `test_attach_event`, `test_listener_order`, `test_attach_in_attach`.
  - Inline and external script `onreadystatechange` sequencing checks.
  - Uses both HTTP and HTTPS external scripts/images.
- **Dependencies**:
  - `winetest.js` harness (`ok`, `trace`, `reportSuccess`).
  - `externscr.js` fixture and remote assets (`test.winehq.org`).
- **Integration role**:
  - End-to-end page fixture validating `mshtml` script/event plumbing in realistic document lifecycle conditions.
- **Risks**:
  - Strong timing and network sensitivity.
  - Legacy-only behavior may conflict with modern DOM expectations.
  - Script readyState behavior differs by engine build (`broken(...)` tolerated paths).
- **Study notes**:
  - Useful for diagnosing event ordering and old IE APIs that unit-style JS tests may not expose.
  - Cross-check with `events.js` for pure JS/event-object validation versus HTML lifecycle-driven behavior.

---

## `sources/gaming/wine/dlls/mshtml/tests/events.js`

- **Purpose**: Programmatic event model conformance suite covering capture/bubble ordering, listener mutation during dispatch, propagation control, default prevention, event initialization semantics, specialized event classes, error/message events, and trust/target/source invariants.
- **Important symbols/config**:
  - Async gate test: `content_loaded` closure validates DOMContentLoaded order.
  - Core coverage: `addEventListener`/`removeEventListener`, `attachEvent` interplay, `eventPhase`, `stopPropagation`, `stopImmediatePropagation`, `cancelBubble`, `preventDefault`, `dispatchEvent`.
  - Event constructors/init APIs: `Event`, `MouseEvent`, `UIEvent`, `KeyboardEvent`, `CustomEvent`, `MessageEvent`.
- **Dependencies**:
  - Test harness globals (`sync_test`, `async_test`, `ok`, `todo_wine`, `next_test`).
  - Browser/DOM runtime and remote iframe endpoint for `postMessage` origin checks.
- **Integration role**:
  - Canonical reference for event-dispatch semantics in Wine `mshtml`, especially hybrid legacy+standard model behavior.
- **Risks**:
  - Sequencing assertions are strict; minor dispatch ordering deviations break many tests.
  - Async tests (`error_event`, `message event`, image loading) are susceptible to environment variability.
- **Study notes**:
  - Strong file for understanding Wine’s intended event compatibility profile and where it intentionally preserves IE quirks.

---

## `sources/gaming/wine/dlls/mshtml/tests/exectest.html`

- **Purpose**: Script execution semantics test page focused on dynamic `<script>` behavior, `document.write` execution, `.src`/`.text` assignment timing, and appended-script execution order.
- **Important symbols/config**:
  - Counters: `extern_cnt`, `exec_cnt`, `executed`.
  - Key scenarios:
    - `document.write` injecting executable script.
    - Setting `script.src` before/after insertion.
    - Reassigning `script.text` on attached/detached nodes.
    - Interaction between `.src` and `.text` on same element.
- **Dependencies**:
  - `external.ok` and `external.reportSuccess`.
  - `externscr.js` fixture increments `extern_cnt`.
- **Integration role**:
  - Regression harness for parser/execution pipeline and dynamic script loading behavior.
- **Risks**:
  - Ordering-sensitive checks can fail with async loader changes.
  - Behavior is intentionally non-modern in places (IE compatibility focus).
- **Study notes**:
  - Good companion to `events.html` for script lifecycle/ready behavior.

---

## `sources/gaming/wine/dlls/mshtml/tests/externscr.js`

- **Purpose**: Minimal external script fixture used to assert script load/execution counts and callback timing.
- **Important symbols/config**:
  - `extern_cnt++`.
  - Optional callback hook: `if("on_externscr" in window) on_externscr();`
- **Dependencies**:
  - Host page must define `extern_cnt`; optional `on_externscr`.
- **Integration role**:
  - Shared deterministic side-effect probe for multiple script-loading tests.
- **Risks**:
  - Implicit global reliance (`extern_cnt`) can mask setup bugs if missing/overwritten.
- **Study notes**:
  - Small but central fixture; many higher-level assertions depend on this counter being monotonic and synchronous at expected points.

---

## `sources/gaming/wine/dlls/mshtml/tests/frame.js`

- **Purpose**: Iframe fixture exposing controlled globals for cross-window/global-object tests.
- **Important symbols/config**:
  - `global_value = "global value"`.
  - `global_object.get_global_value()` accessor closure.
- **Dependencies**:
  - Loaded via iframe in other tests (notably `dom.js` iframe tests).
- **Integration role**:
  - Verifies function/value access across frame boundaries and global object ownership semantics.
- **Risks**:
  - Minimal; main risk is assumptions about load timing from parent async tests.
- **Study notes**:
  - Intent is to test identity/binding across window contexts, not logic complexity.

