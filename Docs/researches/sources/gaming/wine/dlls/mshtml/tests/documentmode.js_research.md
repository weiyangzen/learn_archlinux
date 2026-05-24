# Research: sources/gaming/wine/dlls/mshtml/tests/documentmode.js

Source group: `group-019092-e5b467efd142`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/mshtml/tests/documentmode.js`

**Purpose**
- Large compatibility regression suite for Wine `mshtml`, validating IE-like behavior across `document.documentMode` values (legacy IE modes through IE11-like mode).
- Asserts DOM, BOM, JS runtime, events, storage, constructors, prototypes, and error-code behavior match native Internet Explorer quirks.

**Important symbols / configuration**
- `compat_version`: parsed from query string; drives expected mode behavior in `doc_mode` and conditional comments.
- `svg_ns`: SVG namespace used for namespace/prototype/type checks.
- `ready_states`, `rec`: globals used by async script-loading and event-attribute tests.
- `test_own_props(obj, name, props, todos, flaky)`: core helper for strict own-property enumeration checks.
- Test harness entrypoints:
  - `sync_test(...)`, `async_test(...)`, `ok(...)`, `todo_wine(...)`, `todo_wine_if(...)`, `win_skip(...)`, `next_test()`, `reportSuccess()`, `guard(...)`.
- External host bridge usage:
  - `external.getExpectedMimeType`, `external.writeStream`, `external.nullDisp`, `external.getVT`, `external.testHostContext`, `external.newRefTest`.
- Frequent mode gates: `if (v < 9)`, `if (v >= 10)`, `if (v >= 11)` where `v = document.documentMode`.

**Dependencies**
- Browser/runtime APIs: DOM/HTML/SVG/XHR/Storage/Performance/Event/MutationObserver/Crypto/typed arrays/Map/Set/WeakMap.
- Legacy IE APIs: `attachEvent`, `createEventObject`, `XDomainRequest`, `TextRange`, `document.selection`, `CollectGarbage`, `Enumerator`.
- Test resources/endpoints: `blank.html`, `about:blank`, `jsstream.php?simple`, and fixed-origin assumptions (`winetest.example.org`).

**Integration role**
- Acts as a high-coverage conformance/compat guard for Wine’s IE emulation layer.
- Encodes expected behavioral deltas by document mode, especially:
  - property exposure/enumerability,
  - exception numbers/names,
  - prototype chains,
  - legacy host-object semantics,
  - event ordering and storage-message delivery.

**Key risk areas**
- Flakiness risk from timing/network/storage/environment:
  - `performance.timing` sequencing, async `postMessage`, iframe storage events, `localStorage` availability, GC-sensitive `WeakMap` checks.
- Environment-coupled expectations:
  - strict origin/host formatting, legacy HRESULT-style exception numbers, native-IE-specific quirks.
- Maintenance risk:
  - monolithic file with many conditional branches and `todo_wine` expectations can hide regressions or create brittle updates.
- Parsing/mode quirks:
  - tests intentionally exercise quirks-mode syntax edge cases (`s["delete"](...)`, reserved-word property parsing).

**Study notes**
- Read by thematic blocks, not linearly:
  1. mode bootstrap (`doc_mode`, conditional comments, iframe mode),
  2. API surface exposure (`*_props` tests),
  3. semantics/error behavior (`eval`, `delete_prop`, `elem_attr*`, `__proto__`, getters/setters),
  4. modern objects (`Map/Set/WeakMap`, typed arrays, `Crypto`, `MutationObserver`),
  5. prototype/constructor contracts (`prototypes`, `prototype props`, `window own props`).
- Treat `todo_wine` sections as known divergence map between Wine and native IE behavior.

