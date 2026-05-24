# Research: sources/desktop/qtbase/tests/manual/wasm/qtloader/tst_qtloader.html

Source group: `group-017361-1ea2803bd7d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/manual/wasm/qtloader/tst_qtloader.html`

- **Purpose**: Minimal browser test host page for manual/interactive Qt WASM `QtLoader` tests.
- **Important symbols/configuration**:
  - Loads Sinon 14 from CDN with SRI (`integrity`) and CORS settings.
  - Loads Qt WASM loader script from repo path: `/src/plugins/platforms/wasm/qtloader.js`.
  - Loads test module `tst_qtloader.js` as `type="module"` and `defer`.
- **Dependencies**: Browser runtime, network access to `sinonjs.org`, local availability of `qtloader.js` at the given absolute path.
- **Integration role**: Entry HTML that wires external mocking/assertion (`sinon`) + production loader + local test logic.
- **Risks**:
  - External CDN dependency can break offline/reproducible testing.
  - Absolute `/src/...` script path assumes specific server root layout.
- **Study notes**: This file is infrastructure only; all test behavior is in `tst_qtloader.js`.

## `sources/desktop/qtbase/tests/manual/wasm/qtloader/tst_qtloader.js`

- **Purpose**: Defines a small async test suite for `QtLoader` using shared `TestRunner`.
- **Important symbols/configuration**:
  - `QtLoaderTests` class with lifecycle hooks:
    - `beforeEach()`: `sinon.stub(window, 'alert')`
    - `afterEach()`: `sinon.restore()`
  - Test cases:
    - `sampleTestCase()` and `sampleTestCase2()` assert `window.alert` called once, then wait via `setTimeout` (4000ms / 1000ms).
    - `constructQtLoader()` smoke-constructs `new QtLoader({})`.
  - Async IIFE creates `new TestRunner(new QtLoaderTests())` and calls `runAll()`.
- **Dependencies**:
  - `../shared/testrunner.js` (`TestRunner` contract likely auto-discovers/runs methods).
  - Global `sinon` from HTML.
  - Global `QtLoader` from `qtloader.js`.
- **Integration role**: Validates test harness plumbing (hooks/assertions/async execution) and basic loader constructability.
- **Risks**:
  - Time-based waits make tests slower/flakier and not behavior-focused.
  - Relies on browser globals (`sinon`, `QtLoader`); load-order errors fail tests immediately.
  - `constructQtLoader` has no assertions beyond “no throw”.
- **Study notes**:
  - Appears closer to scaffold/smoke coverage than deep functional verification.
  - Good next reading target is `../shared/testrunner.js` to confirm test discovery and hook semantics.

