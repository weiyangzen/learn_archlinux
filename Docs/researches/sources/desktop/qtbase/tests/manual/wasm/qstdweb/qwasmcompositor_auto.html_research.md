# Research: sources/desktop/qtbase/tests/manual/wasm/qstdweb/qwasmcompositor_auto.html

Source group: `group-017360-d3a1847221c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/manual/wasm/qstdweb/CMakeLists.txt`
- **Purpose:** Defines three Qt WASM manual test targets (`files_auto`, `qwasmcompositor_auto`, `iodevices_auto`) and ensures their HTML/JS harness files are copied into build output.
- **Important symbols/configuration:** `qt_internal_add_manual_test(...)`; `LIBRARIES` includes `Qt::Core`, `Qt::CorePrivate`, `Qt::GuiPrivate`; per-test `UpdateFile_*` custom targets with `ALL`; `POST_BUILD` copy of `qtwasmtestlib.js`.
- **Dependencies:** Relies on sibling source files (`*_main.cpp`, `*_auto.html`) and shared helper `../qtwasmtestlib/qtwasmtestlib.cpp/js`.
- **Integration role:** Build glue between C++ test binaries (Emscripten outputs like `*_auto.js`) and browser-run HTML harnesses expected for manual WASM execution.
- **Risks:** Duplicated per-target copy logic can drift; `include_directories(../qtwasmtestlib/)` repeated; copy `DEPENDS` list includes `CMakeLists.txt`/cpp/html but not `qtwasmtestlib.js` changes directly.
- **Study notes:** Candidate for small CMake helper macro/function to reduce repetition and keep file-copy semantics consistent.

## FILE: `sources/desktop/qtbase/tests/manual/wasm/qstdweb/files_auto.html`
- **Purpose:** Browser harness for the `files_auto` WASM test.
- **Important symbols/configuration:** Loads remote `sinon-14.0.0.js` with SRI/crossorigin; loads local `qtwasmtestlib.js` and generated `files_auto.js`; on `window.onload` calls `runTestCase(files_auto_entry, logElement)`.
- **Dependencies:** Depends on generated Emscripten JS symbol `files_auto_entry` and test helper `runTestCase`.
- **Integration role:** Entry page that executes `files_main.cpp` test slots in browser and renders logs.
- **Risks:** External network dependency (`sinonjs.org`) can make test brittle/offline-unfriendly despite integrity pinning.
- **Study notes:** If reproducibility is critical, consider vendoring Sinon locally like other test assets.

## FILE: `sources/desktop/qtbase/tests/manual/wasm/qstdweb/files_main.cpp`
- **Purpose:** Tests WASM local file open/save flows via `QWasmLocalFileAccess`, with JS API stubbing for deterministic behavior.
- **Important symbols/configuration:** `FilesTest` QObject with slots: `selectOneFileWithFileDialog`, `selectMultipleFilesWithFileDialog`, `cancelFileDialog`, `rejectFile`, `saveFileWithFileDialog`; JS setup via `EM_ASM` (`mockOpenFileDialog`, `mockSaveFilePicker`); custom C++ mocking framework (`Matcher`, `Expectation`, `MockCallback`); `QWASMSUCCESS/QWASMFAIL/QWASMCOMPARE`.
- **Dependencies:** Qt Core + private WASM file access header (`qwasmlocalfileaccess_p.h`), Emscripten (`val`, `EM_ASM`), Sinon behaviors in page, `qtwasmtestlib`.
- **Integration role:** Validates cross-boundary callback contracts between Qt WASM C++ and browser File System Access APIs.
- **Risks:** Uses private Qt API (`*_p.h`) and custom mock machinery that may hide edge cases; static `callCount` inside repeated callback can leak state if slot reused in-process; heavy reliance on JS stubs matching real API behavior.
- **Study notes:** Good reference for C++/JS interop test patterns and callback sequencing expectations in Qt WASM.

## FILE: `sources/desktop/qtbase/tests/manual/wasm/qstdweb/iodevices_auto.html`
- **Purpose:** Browser harness for qstdweb I/O device tests.
- **Important symbols/configuration:** Loads `qtwasmtestlib.js` + generated `iodevices_auto.js`; calls `runTestCase(iodevices_auto_entry, logElement)` on load.
- **Dependencies:** Requires generated `iodevices_auto_entry` and shared wasm test library.
- **Integration role:** Thin launcher for running `iodevices_main.cpp` in browser.
- **Risks:** No external CDN dependency here; risk is mostly missing copied local JS assets.
- **Study notes:** Minimal harness pattern reused across suite.

## FILE: `sources/desktop/qtbase/tests/manual/wasm/qstdweb/iodevices_main.cpp`
- **Purpose:** Verifies qstdweb-backed `QIODevice` wrappers over JS binary containers (`Blob`, `Uint8Array`) for read/write correctness.
- **Important symbols/configuration:** `WasmIoDevicesTest` with slots `blobIODevice`, `uint8ArrayIODevice`; helpers `testByteValue`, `createTestArrayBuffer`; asyncify guard `qstdweb::canBlockCallingThread()` with skip path.
- **Dependencies:** `QtCore/private/qstdweb_p.h` (private), `qtwasmtestlib`, Emscripten runtime behavior for blocking/asyncify.
- **Integration role:** Confirms binary data path fidelity between JS typed arrays/blobs and Qt I/O abstractions in WASM builds.
- **Risks:** Requires asyncify-capable runtime for execution; private header dependency can break on internal refactors; tests mostly happy-path (limited failure-path coverage).
- **Study notes:** Useful for understanding expected semantics of `BlobIODevice` read-only behavior and `Uint8ArrayIODevice` in-place mutation visibility.

## FILE: `sources/desktop/qtbase/tests/manual/wasm/qstdweb/qwasmcompositor_auto.html`
- **Purpose:** Browser harness for compositor/input regression test.
- **Important symbols/configuration:** Loads `qtwasmtestlib.js` + `qwasmcompositor_auto.js`; runs `runTestCase(qwasmcompositor_auto_entry, logElement)` on load.
- **Dependencies:** Generated entry symbol and wasm test helper.
- **Integration role:** Launches compositor-related C++ test in browser.
- **Risks:** Paragraph text says “Running files auto test.” (likely copy/paste mismatch), which can confuse debugging logs.
- **Study notes:** Same harness skeleton as other tests; only human-facing label differs/inconsistent.

## FILE: `sources/desktop/qtbase/tests/manual/wasm/qstdweb/qwasmcompositor_main.cpp`
- **Purpose:** Regression test for keyboard event handling after OpenGL context reset/re-init in Qt WASM compositor path.
- **Important symbols/configuration:** Internal `Window : QWindow` creates `QRhi` twice in `init()` (intentional stress); emits `exposed`, `keyEventReceived`, `initFailed`; `QWasmCompositorTest` sets container elements through JS (`qtSetContainerElements`) and dispatches synthetic `KeyboardEvent('keydown')` into `.qt-window`.
- **Dependencies:** Qt GUI/windowing/RHI (`QWindow`, `QWindowSystemInterface`, `QRhi`), Emscripten `EM_ASM/val`, `qtwasmtestlib`.
- **Integration role:** Exercises interaction between compositor container setup, RHI lifecycle, and DOM-to-Qt input event routing.
- **Risks:** DOM query path (`shadowRoot.querySelector('.qt-window')`) is structure-sensitive; relies on private/implicit runtime DOM contract; double `QRhi::create` is test-specific behavior that may vary across backends.
- **Study notes:** Key example of end-to-end event injection for WASM GUI tests, including lifecycle cleanup through deferred lambdas in `m_cleanup`.

