# Research: sources/desktop/libkscreen/backends/xcbeventlistener.cpp

Source group: `group-011469-0e1277c56855`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/desktop/libkscreen/backends/CMakeLists.txt](/home/sansha/Github/learn_archlinux/sources/desktop/libkscreen/backends/CMakeLists.txt)
- **Purpose**: Defines which backend submodules are built for `libkscreen` (`fake`, `kwayland`, optional `xrandr`).
- **Important configuration**: Gate is `XCB_RANDR_FOUND`; when true it adds `xrandr` backend and prints a status message.
- **Dependencies**: Build-time CMake variable from dependency discovery (likely `find_package`/feature checks in parent CMake).
- **Integration role**: Controls platform/backend coverage at compile time; downstream runtime backend availability depends on this switch.
- **Risks**: `if(${XCB_RANDR_FOUND})` is fragile style if var is unset/empty; `if(XCB_RANDR_FOUND)` is safer/idiomatic.
- **Study notes**: Trace where `XCB_RANDR_FOUND` is set in parent build scripts to understand when X11 support is excluded.

### [sources/desktop/libkscreen/backends/utils.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/libkscreen/backends/utils.cpp)
- **Purpose**: Heuristic mapper from connector/type strings to `KScreen::Output::Type`.
- **Important symbols**: `Utils::guessOutputType(const QString &type, const QString &name)`; `embedded` prefixes (`LVDS`, `IDP`, `EDP`, `LCD`, `DSI`) force `Panel`.
- **Dependencies**: Qt string APIs (`QString`, `QLatin1String`), `KScreen::Output::Type` enum.
- **Integration role**: Normalizes backend-reported connector metadata into stable output categories for UI/config logic.
- **Risks**:
  - Match order bug: generic `"DVI"` check appears before `"DVI-I"`, `"DVI-A"`, `"DVI-D"`, so specific DVI variants are effectively unreachable.
  - Case handling differs by branch (`startsWith(..., CaseInsensitive)` for name, but many `contains` checks are case-sensitive).
  - Unknown/fallback behavior is broad; atypical connector names may collapse to `Unknown`.
- **Study notes**: Validate against real connector strings from each backend (XRandR/Wayland) and consider reordering checks from most-specific to least-specific.

### [sources/desktop/libkscreen/backends/utils.h](/home/sansha/Github/learn_archlinux/sources/desktop/libkscreen/backends/utils.h)
- **Purpose**: Public declaration for output-type guessing helper in `Utils` namespace.
- **Important symbols**: `KScreen::Output::Type guessOutputType(const QString &type, const QString &name);`
- **Dependencies**: Includes `"output.h"` for `KScreen::Output::Type`; requires Qt `QString` via transitive includes.
- **Integration role**: Shared interface used by backend implementations to classify outputs consistently.
- **Risks**: Minimal in header itself; behavior risks live in implementation.
- **Study notes**: Check include hygiene (`QString` forward include) if compile units ever stop pulling Qt headers transitively.

### [sources/desktop/libkscreen/backends/xcbeventlistener.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/libkscreen/backends/xcbeventlistener.cpp)
- **Purpose**: X11 native event filter that subscribes to XRandR notifications and emits Qt signals for display topology changes.
- **Important symbols/configuration**:
  - Logging category: `KSCREEN_XCB_HELPER`.
  - Constructor probes XRandR extension/version, creates tiny X window, calls `xcb_randr_select_input(...)`, installs `QAbstractNativeEventFilter`.
  - Event handlers: `handleScreenChange`, `handleXRandRNotify`.
  - Signal paths: `screenChanged`, `outputsChanged`, `crtcChanged`, `outputChanged`.
- **Dependencies**: Qt GUI event system (`QGuiApplication`, `QX11Info` private header), XCB core + RandR APIs, local `xcbwrapper.h` for scoped XCB reply handling.
- **Integration role**: Bridges low-level XRandR async events into higher-level libkscreen update triggers.
- **Risks**:
  - `outputPropertyChanged` signal exists in header but property branch logs “ignored” and does not emit.
  - Uses private Qt header `qtx11extras_p.h`, increasing fragility across Qt versions.
  - Constructor can `qFatal` on version query error, turning transient X errors into process abort.
  - No explicit uninstall of native event filter in destructor (Qt object lifetime may still make this safe, but worth verifying).
- **Study notes**: Confirm consumers’ expectations for output-property changes and whether they intentionally ignore them.

### [sources/desktop/libkscreen/backends/xcbeventlistener.h](/home/sansha/Github/learn_archlinux/sources/desktop/libkscreen/backends/xcbeventlistener.h)
- **Purpose**: Declares `XCBEventListener` QObject + `QAbstractNativeEventFilter` interface and RandR-related signals.
- **Important symbols**:
  - `nativeEventFilter(...)` override.
  - Signals split by RandR era (`screenChanged`/`outputsChanged` for old path, `crtcChanged`/`outputChanged` for 1.2+).
  - Internal state: extension/event/error/version fields and internal X window ID.
- **Dependencies**: Qt core/gui headers, XCB core/RandR types.
- **Integration role**: Contract surface for X11 backend state-change notifications.
- **Risks**:
  - `m_event11` is declared but not initialized in shown constructor init list and not used here, indicating dead or risky state.
  - API exposes low-level XCB types directly, coupling callers to X11 specifics.
- **Study notes**: Check whether `m_event11` is legacy and removable; map which higher-level backend class owns this listener.

### [sources/desktop/libkscreen/backends/xcbwrapper.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/libkscreen/backends/xcbwrapper.cpp)
- **Purpose**: Implements shared XCB utility primitives: dedicated connection lifecycle, screen lookup, and RAII server grab.
- **Important symbols**:
  - Global static `sXRandR11XCBConnection`.
  - `XCB::connection()`, `XCB::closeConnection()`.
  - `XCB::screenOfDisplay(...)`.
  - `XCB::GrabServer` ctor/dtor (grab/ungrab + flush).
- **Dependencies**: XCB C APIs.
- **Integration role**: Isolates libkscreen XRandR calls from Qt’s own X connection and offers safe-ish RAII helpers.
- **Risks**:
  - Global mutable connection is not thread-safe.
  - Lifetime management relies on explicit `closeConnection()` usage.
  - Server grabs can stall other clients if held too long.
- **Study notes**: Find all call sites of `GrabServer` and `closeConnection()` to evaluate contention and shutdown correctness.

### [sources/desktop/libkscreen/backends/xcbwrapper.h](/home/sansha/Github/learn_archlinux/sources/desktop/libkscreen/backends/xcbwrapper.h)
- **Purpose**: Template-based typed wrapper around XCB request/reply cookies with lazy reply retrieval and cleanup.
- **Important symbols/configuration**:
  - `template<class ...> class Wrapper` manages cookie, optional window id, reply pointer.
  - Ownership helpers: `take()`, `cleanup()`, `takeFromOther(...)`.
  - Macro `XCB_DECLARE_TYPE(...)` creates concrete wrappers (`ScreenInfo`, `OutputInfo`, `CRTCInfo`, etc.).
  - `ScopedPointer` alias for POD-deleted replies.
- **Dependencies**: Qt `QScopedPointer`, Qt X11 private header, XCB/RandR APIs, C stdlib `free`.
- **Integration role**: Reduces repetitive XCB reply-handling boilerplate and centralizes discard/free semantics.
- **Risks**:
  - Copy constructor/assignment mutate the source (`const_cast` + `takeFromOther`), effectively move-like copy semantics; surprising and error-prone.
  - Uses global `XCB::connection()` internally, coupling wrapper behavior to singleton connection state.
  - Template `requestWindow` assumes first arg type convention for deriving `xcb_window_t`.
- **Study notes**: Treat wrapper instances as unique-ownership objects despite copyable API; verify no accidental copies in backend code paths.

