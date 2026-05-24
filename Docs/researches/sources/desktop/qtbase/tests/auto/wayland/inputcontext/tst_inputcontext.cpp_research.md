# Research: sources/desktop/qtbase/tests/auto/wayland/inputcontext/tst_inputcontext.cpp

Source group: `group-016680-1eedba0b0955`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/wayland/inputcontext/CMakeLists.txt`

**Purpose**
- Declares the `tst_inputcontext` Qt auto-test target for Wayland input-context behavior.

**Important symbols/configuration**
- `qt_internal_add_test(tst_inputcontext ...)`
- Source set: `tst_inputcontext.cpp`
- Link dependency: `SharedClientTest` (provides shared Wayland/mock-compositor test infrastructure)

**Dependencies**
- Qt internal test build macros and the shared client-side test helper library.

**Integration role**
- Build-system entry that wires this test into QtBase’s Wayland test suite.

**Risks**
- Minimal file-level risk; failures here are mostly from missing/renamed `SharedClientTest` or source mismatch.

**Study notes**
- This file is purely target wiring; behavioral logic is entirely in `tst_inputcontext.cpp`.


### `sources/desktop/qtbase/tests/auto/wayland/inputcontext/tst_inputcontext.cpp`

**Purpose**
- Verifies how Qt Wayland selects and reconfigures `QPlatformInputContext` based on:
  - `QT_IM_MODULE`
  - `QT_WAYLAND_TEXT_INPUT_PROTOCOL`
  - compositor-advertised text-input globals (`TextInputManager`, `QtTextInputManager`)

**Important symbols/configuration**
- Test class: `tst_inputcontext : QObject, DefaultCompositor`
- Core helper:
  - `inputContextName()` reads current input context class name from `QGuiApplicationPrivate::platformIntegration()`.
  - `ensurePresentOnCompositor<T>()` / `ensureNotPresentOnCompositor<T>()` enforce singleton global presence.
- Module expectations:
  - `mComposeModule = "QComposeInputContext"`
  - `mIbusModule = "QIBusPlatformInputContext"` (fallbacks to compose if ibus invalid in `initTestCase()`)
  - `mTextInputModule = "QtWaylandClient::QWaylandInputContext"`
  - `mQtTextInputModule = "QtWaylandClient::QWaylandInputMethodContext"`
- Environment variables used:
  - `QT_IM_MODULE`
  - `QT_WAYLAND_TEXT_INPUT_PROTOCOL`
  - `XDG_RUNTIME_DIR` (temporary dir in `main`)
  - `QT_QPA_PLATFORM=wayland`

**Dependencies**
- Mock compositor/test infra: `mockcompositor.h`, `textinput.h`, `qttextinput.h`
- Qt internals: `qguiapplication_p.h`, QPA input context/integration/factory headers
- Qt Test framework (`QTest`, data-driven rows, `QTRY_COMPARE`)

**Integration role**
- Exercises runtime interaction between Qt Wayland QPA plugin registry handling and input-context plugin selection.
- Confirms dynamic reconfiguration when compositor globals are removed/added after app startup (`registry_global_remove()` / `registry_global()` path via event loop).

**Risks**
- Environment-sensitive behavior:
  - ibus plugin validity depends on host services; test mitigates by mapping expected ibus result to compose fallback.
- Async timing:
  - reconfiguration test relies on event-loop progress (`QTRY_COMPARE`), potentially flaky under slow CI.
- Global/env isolation:
  - modifies process env vars heavily; correctness depends on explicit unset/set sequence.
- Assumes singleton extension objects; multiple instances hard-fail via `QFAIL`.

**Study notes**
- Selection precedence is encoded by data rows; especially valuable cases:
  - empty/null `QT_IM_MODULE` with text-input globals present chooses Wayland text-input context.
  - explicit protocol ordering in `QT_WAYLAND_TEXT_INPUT_PROTOCOL` affects expected module choice.
- `selectingTextInputProtocol()` intentionally seeds `"qtvirtualkeyboard"` inside compositor thread and then unsets `QT_IM_MODULE` in test thread to isolate protocol-driven behavior.

