# Research: sources/desktop/qtbase/util/wasm/batchedtestrunner/qtestoutputreporter.css

Source group: `group-017502-1130a9082e7d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/util/wasm/batchedtestrunner/README.md`
- **Purpose**: Defines runtime contract for the WASM batched test webpage, including query args, execution modes (batched vs standalone), and global API (`window.qtTestRunner`).
- **Important symbols/config**: `qtestname`, `qbatchedtest`, `quseemrun`, `qtestoutputformat`; runner/test status enums; result map shape (`status`, `output`, `exitCode`).
- **Dependencies**: Assumes test module behavior: no-arg run lists test classes; first arg selects class in batch mode.
- **Integration role**: Serves as behavioral spec for `qwasmtestmain.js`, `BatchedTestRunner`, output UI, and emrun adapter.
- **Risks**: README says `qtTestRunner.results['tst_mytest'].textOutput`, but implementation stores `output`; potential consumer mismatch.
- **Study notes**: This file is the best entry point for expected protocol and URL-driven control flow.

## FILE: `sources/desktop/qtbase/util/wasm/batchedtestrunner/batchedtestrunner.html`
- **Purpose**: Minimal host page for test runner UI + Qt GUI surface.
- **Important symbols/config**: Loads `qtestoutputreporter.css`; module script `qwasmtestmain.js` with `data-qtestname="@APPNAME@"`; containers `#test-output-container` and `#qt-gui-container`.
- **Dependencies**: Placeholder `@APPNAME@` requires build-time substitution.
- **Integration role**: Bootstraps runtime and provides DOM mount points consumed by main JS and Qt wasm instance.
- **Risks**: If placeholders are not substituted, standalone test discovery can fail.
- **Study notes**: HTML is intentionally thin; logic is centralized in JS modules.

## FILE: `sources/desktop/qtbase/util/wasm/batchedtestrunner/batchedtestrunner.js`
- **Purpose**: Core orchestrator for loading wasm test modules, enumerating test classes, executing tests, collecting outputs/status.
- **Important symbols/config**: `RunnerStatus`, `TestStatus`, `BatchedTestRunner.#TestBatchModuleName = 'test_batch'`; events `onStatusChanged`, `onTestStatusChanged`, `onTestOutputChanged`.
- **Dependencies**: `ModuleLoader`-compatible loader API (`loadEmscriptenModule`), `AbortedError`, `EventSource`, `window.setTimeout`.
- **Integration role**: Central state machine backing both visual reporting and emrun forwarding; exported instance is `window.qtTestRunner`.
- **Risks**:
  - Uses `window.qtTestRunner.results` internally to compute final status instead of `this.#results` (tight global coupling).
  - Failed count uses sum of exit codes, so non-binary exit semantics can distort “number of failed”.
  - `#getTestClassNames` splits by single spaces; fragile if output format varies.
- **Study notes**: `ProgramError` maps negative exit codes to `Error`; runtime aborts map to `Crashed`.

## FILE: `sources/desktop/qtbase/util/wasm/batchedtestrunner/emrunadapter.js`
- **Purpose**: Bridges runner events to emrun HTTP protocol (`^out^...`, `^exit^...`) with output batching.
- **Important symbols/config**: `EmrunCommunication.#BATCHING_DELAY = 300`; `postOutput`, `waitUntilAllSent`, exit mapping in `#toExitCode`.
- **Dependencies**: `fetch('stdio.html')`, runner status events, `RunnerStatus`/`TestStatus`.
- **Integration role**: Enables CI/headless orchestration via emrun while preserving runner internals.
- **Risks**:
  - **Bug**: `run()` calls `this.#onTestOutputChanged(testName, output)` but `testName` is undefined.
  - `postOutput` calls in loop are not awaited in `#onTestOutputChanged`; relies on internal batching behavior.
  - Exit posting intentionally expected to throw when emrun closes unless `--serve_after_exit`.
- **Study notes**: Adapter is append-only forwarding; it does not own execution lifecycle.

## FILE: `sources/desktop/qtbase/util/wasm/batchedtestrunner/qtestoutputreporter.css`
- **Purpose**: Split-pane layout and semantic coloring for test output + counters.
- **Important symbols/config**: Two-pane flex body; sticky `.counter-box`; semantic vars for good/bad/warning/info/ignore.
- **Dependencies**: Class names emitted by `qtestoutputreporter.js` (`.pass`, `.fail`, `.output-line`, `.light-background`, etc.).
- **Integration role**: Presentation layer for `UI`, `Counters`, and line-level output rendering.
- **Risks**: Hardcoded `100vh` and two equal flex panes can be restrictive for embedded contexts/small screens.
- **Study notes**: Counter labels/cells stay hidden via `.zero` until non-zero incidents occur.

## FILE: `sources/desktop/qtbase/util/wasm/batchedtestrunner/qtestoutputreporter.js`
- **Purpose**: Builds output UI, classifies test lines, tracks incident counters, and reflects runner status.
- **Important symbols/config**: `IncidentType` enum set (mirrors Qt logger); `ScannerFactory` supports `txt` and `xml`; `VisualOutputProducer` subscribes to runner events.
- **Dependencies**: `RunnerStatus`/`TestStatus`, DOM APIs, CSS class contract.
- **Integration role**: Optional “in-page” observer attached in `qwasmtestmain.js`; converts raw output lines into readable/colored feedback.
- **Risks**:
  - **Bug**: `VisualOutputProducer.run()` also calls `this.#onTestOutputChanged(testName, output)` with undefined `testName`.
  - Counters depend on line regex patterns; nonstandard logger output or other formats (`tap`, `junitxml`, `lightxml`) won’t be parsed.
- **Study notes**: Output handling is incremental (`#processedLines`) to avoid reprocessing prior lines.

## FILE: `sources/desktop/qtbase/util/wasm/batchedtestrunner/qwasmjsruntime.js`
- **Purpose**: Runtime substrate for capability detection, resource fetching, wasm compilation/loading, and module execution.
- **Important symbols/config**: `Platform`, `ResourceLocator`, `ResourceFetcher`, `CompiledModule`, `ModuleLoader`, `AbortedError`.
- **Dependencies**: Browser APIs (`fetch`, `WebAssembly`, `Blob`, `CustomEvent`, `window`), Emscripten-style module factory export.
- **Integration role**: Used by `BatchedTestRunner` through `ModuleLoader` to fetch `.js` + `.wasm` and execute tests with captured stdout.
- **Risks**:
  - `ResourceLocator` constructor updates local `rootPath` after assigning `#rootPath`, so missing trailing slash fix is ineffective.
  - `Platform.#canCompileStreaming` uses `WebAssembly.compileStreaming !== 'undefined'` instead of `typeof ... !== 'undefined'`.
  - `CompiledModule.make` uses `eval(js)` (security and debuggability concerns).
  - `testFinished` event listener is global and not scoped/removed, potential cross-run interference.
- **Study notes**: `exec()` relies on test harness calling `notifyTestFinished(code)`; otherwise completion semantics are fragile.

## FILE: `sources/desktop/qtbase/util/wasm/batchedtestrunner/qwasmtestmain.js`
- **Purpose**: Entry script that parses URL args, configures adapters/UI, instantiates runner, and starts execution.
- **Important symbols/config**: `StandardArg` (`qvisualoutput`, `qtestname`, `qbatchedtest`, `quseemrun`, `qtestoutputformat`); output format allowlist.
- **Dependencies**: `parseQuery`, runtime loader classes, `BatchedTestRunner`, `EmrunAdapter`, `VisualOutputProducer`.
- **Integration role**: Composition root linking all modules and publishing global `window.qtTestRunner`.
- **Risks**:
  - Calls `parseQuery(location.search)` though implementation ignores args; benign but inconsistent.
  - Format allowlist includes values with no scanner support, so counters/UI classification may silently degrade.
  - For non-batch mode, missing `qtestname` depends on script `data-qtestname`; build/HTML mismatch can hard-fail.
- **Study notes**: Unknown query keys are forwarded as “functions” arguments to test executable.

## FILE: `sources/desktop/qtbase/util/wasm/batchedtestrunner/util.js`
- **Purpose**: Shared lightweight utilities for query parsing and event dispatch.
- **Important symbols/config**: `parseQuery()` returns `Map<string,string>` from `window.location.search`; `EventSource` encapsulates listener registration + private `fireEvent`.
- **Dependencies**: Browser location, `decodeURIComponent`.
- **Integration role**: Foundational helper used by main bootstrap and runner event channels.
- **Risks**:
  - `parseQuery` naïvely splits on `=` and `&`; encoded separators or repeated keys are not robustly handled.
  - Empty value normalized to `''`, which can be semantically different from missing key and must be handled by callers.
- **Study notes**: `EventSource` is intentionally minimal (no removeListener, no once, no error isolation).

