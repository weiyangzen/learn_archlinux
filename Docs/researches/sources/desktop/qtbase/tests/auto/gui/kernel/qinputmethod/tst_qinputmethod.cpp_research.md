# Research: sources/desktop/qtbase/tests/auto/gui/kernel/qinputmethod/tst_qinputmethod.cpp

Source group: `group-016211-df9c64257ddc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/gui/kernel/qinputmethod/CMakeLists.txt`

**Purpose**
- Defines the `tst_qinputmethod` auto-test target for Qt GUI input method behavior.

**Important symbols/configuration**
- Conditional standalone setup:
  - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` then declares `project(...)` and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
- Test target:
  - `qt_internal_add_test(tst_qinputmethod ...)`
  - Sources: `tst_qinputmethod.cpp`
  - Linked libs: `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`

**Dependencies**
- Requires Qt internal test infra (`Qt6BuildInternals`) in standalone mode.
- Uses private Qt modules (`CorePrivate`, `GuiPrivate`), so this is tightly coupled to Qt internals.

**Integration role**
- Hooks this test into Qt’s internal CMake test pipeline; not intended as a public/third-party consumer test.

**Risks**
- Private API linkage increases breakage risk when internals change.
- Standalone/non-standalone branch can mask config issues if not exercised in CI matrices.

**Study notes**
- Compare with sibling Qt test CMake files to understand standard `qt_internal_add_test` patterns and private/public linkage boundaries.

---

### FILE: `sources/desktop/qtbase/tests/auto/gui/kernel/qinputmethod/tst_qinputmethod.cpp`

**Purpose**
- Verifies `QInputMethod` behavior end-to-end against a controlled test platform input context (`PlatformInputContext`), including visibility, geometry, update/query plumbing, and acceptance logic.

**Important symbols/configuration**
- `InputItem`:
  - Handles `QEvent::InputMethodQuery` and returns values for `Qt::ImEnabled`, `Qt::ImCursorRectangle`, `Qt::ImPreferredLanguage`.
  - `setEnabled()` triggers `qApp->inputMethod()->update(Qt::ImEnabled)`.
- `DummyWindow`:
  - Overrides `focusObject()` and emits `focusObjectChanged` when changed.
- `tst_qinputmethod::initTestCase()`:
  - Injects test context via private API: `QInputMethodPrivate::get(...)->testContext = &m_platformInputContext`.
- Test slots cover:
  - Visibility: `show/hide/setVisible`
  - Animation + signal emission (`animatingChanged`)
  - Keyboard rect + signal (`keyboardRectangleChanged`)
  - Input item transform and cursor mapping
  - Backend forwarding: `invokeAction`, `reset`, `commit`, `update`
  - Query event correctness (`ImPreferredLanguage`, `ImCursorRectangle`)
  - `inputDirection()` and `locale()` call-through counts
  - `inputMethodAccepted()` based on focused object’s `ImEnabled`
- Platform skips:
  - Skips when no `WindowActivation` capability.
  - Explicit skip on `minimal`, `offscreen`, and `xcb` with stated reasons.

**Dependencies**
- Qt test framework: `QTest`, `QSignalSpy`.
- Private headers: `qguiapplication_p.h`, `qinputmethod_p.h`, `qpa/qplatforminputcontext.h`.
- Shared test helper: `../../../shared/platforminputcontext.h`.
- Requires window activation/exposure in several tests (`qWaitForWindowExposed`, `requestActivate`, focus assertions).

**Integration role**
- Serves as an internal regression suite validating `QInputMethod` API behavior and signal propagation against platform input context contract.
- Confirms interaction between focus object IM query responses and platform context decisions.

**Risks**
- Platform-sensitive behavior causes skips and potential blind spots (especially `minimal/offscreen/xcb` notes).
- Uses private internals (`QInputMethodPrivate::testContext`), so refactors can silently break test setup.
- Signal/count-based assertions depend on exact call semantics and may be brittle across backend behavior changes.
- Minor naming typo in test slot `keyboarRectangle()` can reduce readability/searchability.

**Study notes**
- Cross-read with `shared/platforminputcontext.h` implementation to map each asserted counter/state to concrete backend methods.
- For failures, first check platform plugin/capability and focus activation path before debugging `QInputMethod` logic.
- The transform/cursor tests are a good reference for how `ImCursorRectangle` is expected to be mapped by `inputItemTransform()`.

