# Research: sources/desktop/xdg-desktop-portal-kde/src/xdg-desktop-portal-kde.notifyrc

Source group: `group-017735-87b33dab4b03`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/xdg-desktop-portal-kde/src/waylandintegration.cpp`
- **Purpose:** Implements the Wayland-facing backend for screencast stream creation and optional remote input injection (pointer/keyboard/touch) used by KDE’s portal service.
- **Important symbols/configuration:** `Q_GLOBAL_STATIC(...globalWaylandIntegration)` singleton; `FakeInput` Wayland extension at protocol version `6`; `WaylandIntegration::*` free-function API forwarding to `WaylandIntegrationPrivate`; `startStreaming(...)` waits on `ScreencastingStream::created/failed` with a 3000 ms timeout; notification event key `"screencastfailure"`.
- **Dependencies:** Qt (QObject, QEventLoop, QTimer, QGuiApplication, QWaylandClientExtension), KWayland client registry/window management, KDE notifications/i18n, generated Wayland protocol stubs (`org_kde_kwin_fake_input`, `wl_*` enums/fixed conversion), project-local `Screencasting`/`ScreencastingStream`.
- **Integration role:** Central adapter between portal D-Bus/session logic and compositor protocols; discovers `zkde_screencast_unstable_v1` and Plasma window management via registry; exposes stream constructors for output/window/workspace/region/virtual-output.
- **Risks:** Blocking local event loop during startup path; fixed 3s timeout may fail on slow compositor startup; fake input availability/authentication is compositor-dependent; asserts on input refcount underflow; pointer axis Y sign inversion is intentional but easy to regress.
- **Study notes:** Trace call chain from portal request handlers into these wrappers; verify where `acquireStreamingInput(true/false)` is balanced; cross-check `"screencastfailure"` handling with notifyrc definitions.

### FILE: `sources/desktop/xdg-desktop-portal-kde/src/waylandintegration.h`
- **Purpose:** Public namespace-level API surface for Wayland integration operations used by other portal modules.
- **Important symbols/configuration:** Namespace `WaylandIntegration`; `WaylandIntegration` QObject only carries signals; free functions for init, stream creation, fake input requests, and window-management access.
- **Dependencies:** Qt core/gui types, `screencasting.h`, KWayland forward declarations.
- **Integration role:** Decouples callers from private implementation/singleton details; provides stable entry points for remote desktop/screencast modules.
- **Risks:** API is global-function based (singleton-coupled), making lifecycle assumptions implicit.
- **Study notes:** Map each declaration to implementation in `waylandintegration.cpp`; confirm signal subscribers for `plasmaWindowManagementInitialized()`.

### FILE: `sources/desktop/xdg-desktop-portal-kde/src/waylandintegration_p.h`
- **Purpose:** Private implementation declarations for the concrete Wayland integration object and fake-input wrapper.
- **Important symbols/configuration:** `FakeInput` inherits `QWaylandClientExtensionTemplate` + generated protocol class; `WaylandIntegrationPrivate` stores registry/window management/screencasting state; flags `m_registryInitialized`, `m_waylandAuthenticationRequested`; refcount `m_streamInput`.
- **Dependencies:** Qt Wayland client extension, generated `qwayland-fake-input.h`, KWayland forward decls, local screencasting types.
- **Integration role:** Defines internal state machine behind public namespace API; encapsulates stream startup and input relay methods.
- **Risks:** Declares `setParentWindow(...)` but not shown in provided cpp segment (implementation location should be verified); dual authentication paths can diverge semantically.
- **Study notes:** Check for additional cpp files or later sections implementing missing declared methods and any parent-window behavior.

### FILE: `sources/desktop/xdg-desktop-portal-kde/src/xdg-desktop-portal-kde.cpp`
- **Purpose:** Main entrypoint for the KDE desktop portal daemon process.
- **Important symbols/configuration:** Unsets `QT_WAYLAND_RECONNECT`; sets `Qt::AA_DisableSessionManager`; ignores `SIGPIPE`; supports `--replace`; registers D-Bus service `org.freedesktop.impl.portal.desktop.kde` and object `/org/freedesktop/portal/desktop`; initializes `KCrash`.
- **Dependencies:** Qt application/CLI/DBus, KDE about/crash/localization, local `DesktopPortal` class and version macro.
- **Integration role:** Process bootstrapper and D-Bus service owner; starts event loop after portal object registration.
- **Risks:** Service registration failure exits immediately; singleton-service behavior depends on `--replace` and DBus queue flags.
- **Study notes:** Follow `DesktopPortal` constructor side effects to understand which sub-portals initialize at startup.

### FILE: `sources/desktop/xdg-desktop-portal-kde/src/xdg-desktop-portal-kde.notifyrc`
- **Purpose:** Notification metadata/translations for portal-related events.
- **Important symbols/configuration:** Global app metadata plus events: `screencastfailure`, `remotedesktopstarted`, `inputcapturestarted`, `inputcapturesessionrestored`; urgency and popup actions.
- **Dependencies:** KDE notification system (`KNotification`) and i18n catalog consumption.
- **Integration role:** User-facing policy/strings backing runtime notifications raised by portal components (confirmed direct use of `screencastfailure` in `waylandintegration.cpp`).
- **Risks:** String or event-key mismatch would silently degrade UX; translation completeness varies by locale/event.
- **Study notes:** Verify all event IDs are actually emitted in codebase; ensure urgency levels match security expectations for remote-input events.

### FILE: `sources/desktop/xdg-desktop-portal-kde/src/xdgshortcut.cpp`
- **Purpose:** Parses XDG shortcut-spec strings into Qt `QKeySequence`.
- **Important symbols/configuration:** Allowed modifier map (`SHIFT`, `CAPS`, `CTRL`, `ALT`, `NUM`, `LOGO`); tokenization by `'+'`; identifier parsing via regex; keysym lookup with `xkb_keysym_from_name`; conversion via `QXkbCommon::keysymToQtKey`.
- **Dependencies:** Qt core/gui (including private `qxkbcommon_p.h`), libxkbcommon symbols, regex.
- **Integration role:** Bridge between spec-level shortcut strings and Qt shortcut handling in portal shortcut features.
- **Risks:** `return false;` in unknown-key path is suspicious for `std::optional<QKeySequence>` and may create unintended value/compile fragility; parser is case-sensitive for modifiers; accepts trailing garbage by design/spec interpretation.
- **Study notes:** Add/verify tests for invalid key names, mixed-case modifiers, and `"CTRL+a;extra"` behavior; review whether `CAPS -> GroupSwitchModifier` matches intended spec semantics.

### FILE: `sources/desktop/xdg-desktop-portal-kde/src/xdgshortcut.h`
- **Purpose:** Declares the shortcut parser interface and references the XDG shortcuts spec.
- **Important symbols/configuration:** `XdgShortcut::parse(const QString&) -> std::optional<QKeySequence>`.
- **Dependencies:** Qt `QKeySequence`, `QString`, C++ `std::optional`.
- **Integration role:** Minimal public contract for modules needing shortcut-string parsing.
- **Risks:** Contract does not document normalization/case rules or trailing-text acceptance; callers may assume stricter validation than implementation provides.
- **Study notes:** Keep header comments synced with actual parser behavior and spec version used.

