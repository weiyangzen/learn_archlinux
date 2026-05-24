# Research: sources/desktop/plasma-workspace/ksecretprompter/tests/promptertest.cpp

Source group: `group-012636-eef8d7111bac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/ksecretprompter/tests/CMakeLists.txt`
- **Purpose**: Defines a small Qt/KF6 test executable `ksecretpromptertest` from `main.cpp`, `promptertest.cpp`, and `request.cpp`.
- **Important symbols/configuration**:
  - `set(ksecretpromptertest_SRCS ...)` centralizes source list.
  - `add_executable(ksecretpromptertest)` + `target_sources(...)` builds the test binary.
  - `target_link_libraries(...)` links Qt GUI/DBus stack and KDE frameworks (`KF6::I18n`, `KF6::WindowSystem`).
- **Dependencies**: Qt6 Core/Gui/Widgets/DBus, KDE Frameworks I18n + WindowSystem.
- **Integration role**: Build-system entrypoint for this manual/integration-style DBus prompt test tool.
- **Risks**:
  - No explicit test registration (`add_test`) shown, so likely not part of automated CTest runs.
  - Runtime behavior depends on desktop/session DBus + windowing backend.
- **Study notes**:
  - Useful as a “harness app” target, not a unit-test target.
  - Link choices hint the test exercises real window-system modality and DBus IPC.

---

### `sources/desktop/plasma-workspace/ksecretprompter/tests/main.cpp`
- **Purpose**: Minimal GUI app bootstrap that instantiates `PrompterTest` and runs event loop.
- **Important symbols/configuration**:
  - `QApplication` (not `QCoreApplication`) indicates GUI/windowing use.
  - `application.setQuitOnLastWindowClosed(false)` keeps process alive even if windows close.
  - `KLocalizedString::setApplicationDomain("ksecretpromptertest")` sets i18n domain.
- **Dependencies**: `PrompterTest`, Qt application runtime, KDE i18n.
- **Integration role**: Entrypoint that activates test logic entirely via `PrompterTest` constructor side effects.
- **Risks**:
  - No CLI parsing despite including `QCommandLineParser`; dead include suggests incomplete/legacy scaffolding.
- **Study notes**:
  - Behavior is asynchronous/event-driven; constructor-driven setup means failures may only appear at runtime.

---

### `sources/desktop/plasma-workspace/ksecretprompter/tests/promptertest.cpp`
- **Purpose**: Orchestrates a manual prompt-flow test by creating a request object, showing a window, then calling secret prompter DBus API with platform-appropriate window identifier.
- **Important symbols/configuration**:
  - Fixed request path: `"/org/kde/secretprompter/request/1"`.
  - `QTimer::singleShot(4s, ...)` delay allows manual window repositioning before prompt invocation.
  - `createCollectionPrompt(...)` async DBus call to:
    - service: `org.kde.secretprompter`
    - object: `/SecretPrompter`
    - interface/method: `org.kde.secretprompter.CreateCollectionPrompt`
    - args include request path, parent window id/handle, activation token (`""`), collection name (`"password"`).
  - Platform split via `KWindowSystem::platform()`:
    - X11: uses numeric `winId()`.
    - Wayland: exports window and waits for `KWaylandExtras::windowExported` handle.
    - Unknown: proceeds with empty window id.
- **Dependencies**: `Request`, Qt DBus/timer/widgets, KF6 windowing abstractions (`KWindowSystem`, `KWaylandExtras`).
- **Integration role**: Bridges GUI window identity into secret prompt API so modality/parenting can be verified on X11/Wayland.
- **Risks**:
  - Hardcoded request path can collide if multiple instances run.
  - `asyncCall` return not checked; DBus errors may be silent.
  - Wayland path relies on export callback timing and compositor support.
  - Unknown backend uses empty parent handle, reducing modality realism.
- **Study notes**:
  - Good reference for cross-backend parent-window passing to DBus services.
  - The 4-second delay is explicitly for manual QA, not deterministic automated testing.

---

### `sources/desktop/plasma-workspace/ksecretprompter/tests/promptertest.h`
- **Purpose**: Declares `PrompterTest` QObject wrapper for test orchestration.
- **Important symbols/configuration**:
  - `Q_OBJECT` enables meta-object features for signal/slot/lambda connections.
  - Only constructor/destructor are exposed; logic is constructor-driven.
- **Dependencies**: Qt `QObject`.
- **Integration role**: Public type consumed by `main.cpp`; encapsulates DBus/window setup implementation in `.cpp`.
- **Risks**:
  - Empty private section and minimal API suggest this class is a one-shot harness, not reusable component.
- **Study notes**:
  - Most behavior is intentionally in ctor for immediate startup execution.

---

### `sources/desktop/plasma-workspace/ksecretprompter/tests/request.cpp`
- **Purpose**: Implements a DBus virtual object that emulates/handles `org.kde.secretprompter.request` callbacks and consumes accepted secret payload via passed file descriptor.
- **Important symbols/configuration**:
  - In ctor: registers `QDBusVirtualObject` at `handle.path()` with `SubPath`.
  - `sendCancel()` emits `Dismiss` signal on request path, then unregisters object.
  - `handleMessage(...)`:
    - Accepts only method calls on `org.kde.secretprompter.request`.
    - Handles methods: `Accepted`, `Rejected`, `Dismissed`, `Retry`.
    - `Accepted`: expects one arg (`QDBusUnixFileDescriptor`), opens as `QFile`, reads secret bytes, replies with action `0`.
    - `Retry`: replies with action `1`; others mostly reply `0`.
    - Calls `deleteLater()` after handling.
  - `introspect(...)` returns XML interface description including:
    - property `Version` (`u`, read-only)
    - methods `Accepted(result:h)->action:i`, `Rejected()->action:i`, `Dismissed()`
    - signals `Retry(reason:s)`, `Dismiss`.
- **Dependencies**: Qt DBus virtual object APIs, unix FD handling, file I/O.
- **Integration role**: Callback endpoint that receives user decision/secret from secret prompter service and returns control action.
- **Risks**:
  - `Q_ASSERT(message.arguments().length() == 1)` only protects debug builds; release builds may mis-handle malformed calls.
  - Reads and logs secret (`qDebug()`), which is unsafe outside controlled test contexts.
  - Object self-deletes after one handled call; repeated/multi-step flows may require re-registration.
  - Minimal validation of sender/authenticity on session bus.
- **Study notes**:
  - Demonstrates DBus FD-passing pattern (`h` type -> `QDBusUnixFileDescriptor` -> `QFile`).
  - Introspection string is key for compatibility with remote caller expectations.

---

### `sources/desktop/plasma-workspace/ksecretprompter/tests/request.h`
- **Purpose**: Declares `Request` DBus virtual object interface used by the test harness.
- **Important symbols/configuration**:
  - Inherits `QDBusVirtualObject`; overrides `handleMessage` and `introspect`.
  - Stores request handle path in `m_handle`.
  - Exposes `sendCancel()` utility.
  - Declares signal `Cancel` (not used in provided source).
- **Dependencies**: Qt DBus object-path/virtual-object APIs.
- **Integration role**: Type contract used by `PrompterTest` to create per-request DBus endpoint.
- **Risks**:
  - `Cancel` signal appears unused, potentially stale API surface.
- **Study notes**:
  - Header clearly indicates this object is both DBus transport and lifecycle owner for one request path.

