# Research: sources/desktop/plasma-desktop/kaccess/plasma-kaccess.service.in

Source group: `group-011859-bed2243944e0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/kaccess/CMakeLists.txt`
- **Purpose:** Build and install the `kaccess` accessibility helper as a Plasma session component.
- **Important symbols/configuration:** `TRANSLATION_DOMAIN="kaccess"`, `kaccess_SRCS`, `add_executable(kaccess ...)`, installation of `kaccess.desktop`, autostart entry, notify metadata, and configured systemd user unit from `plasma-kaccess.service.in`.
- **Dependencies:** `kaccess_settings`, Qt Widgets + `Qt::GuiPrivate`, KF6 modules (CoreAddons/Config/I18n/Notifications/DBus/etc.), `X11::X11`.
- **Integration role:** Wires binary into both app registry and autostart/session startup paths; provides notification metadata and systemd user unit.
- **Risks:** Hard X11 linkage plus `Qt::GuiPrivate` (private API) can increase porting/ABI fragility; dual startup paths (desktop autostart + systemd unit) require careful coordination to avoid duplicate starts.
- **Study notes:** Check how `kaccess_settings` is generated (likely config schema-backed settings classes used in code).

## FILE: `sources/desktop/plasma-desktop/kaccess/Messages.sh`
- **Purpose:** Extract translatable strings into `kaccess.pot`.
- **Important symbols/configuration:** `$XGETTEXT \`find . -name \*.cpp\` -o $podir/kaccess.pot`.
- **Dependencies:** Standard KDE l10n extraction env (`XGETTEXT`, `podir`).
- **Integration role:** Part of translation update workflow.
- **Risks:** Shell backticks and unquoted `find` output are fragile; only scans `*.cpp`.
- **Study notes:** If extraction misses strings, first verify generation path/env vars in l10n tooling.

## FILE: `sources/desktop/plasma-desktop/kaccess/kaccess.cpp`
- **Purpose:** Runtime accessibility daemon logic for AccessX/XKB features, keyboard-modifier notifications, gesture confirmation UI, bell rerouting, and screen-reader toggling.
- **Important symbols/configuration:** `KAccessApp`; `modifierKeys[]`; `readSettings()` applies XKB controls (sticky/slow/bounce/mouse keys, gestures, timeout, feedback); `nativeEventFilter()` dispatches XKB events; `xkbStateNotify()/xkbBellNotify()/xkbControlsNotify()`; `notifyChanges()/applyChanges()` sync runtime + config; global shortcut `Meta+Alt+S` toggles screen reader.
- **Dependencies:** X11/XKB/XCB event stream, KF6 config/notifications/global-accel/dbus helpers, Qt UI/event loop, `org.kde.KWin` DBus interface for bell effect, external commands `gsettings` and `orca`.
- **Integration role:** Bridge between persisted accessibility settings, live XKB state, user notifications/dialog confirmation, and session-level accessibility behavior.
- **Risks:** X11-centric behavior (Wayland path intentionally reduced for modifier notifications); reliance on Qt private X11 header; external process assumptions (`gsettings`, GNOME schema, `orca`) may fail silently in non-GNOME setups; potential UX inconsistencies in generated confirmation text paths; frequent XKB map/control handling deserves leak/error-path review.
- **Study notes:** Key hotspot is `xkbControlsNotify()` state machine (`features` vs `requestedFeatures`) plus confirmation mode; verify event IDs match `kaccess.notifyrc`.

## FILE: `sources/desktop/plasma-desktop/kaccess/kaccess.desktop`
- **Purpose:** Desktop/autostart entry for `kaccess`.
- **Important symbols/configuration:** `Exec=kaccess`, `NoDisplay=true`, `OnlyShowIn=KDE`, `X-KDE-autostart-phase=0`, `X-systemd-skip=true`.
- **Dependencies:** KDE session/autostart infrastructure.
- **Integration role:** Ensures daemon is session-started without cluttering app launcher UI.
- **Risks:** Startup behavior depends on interaction with systemd user unit policy and `X-systemd-skip`.
- **Study notes:** Large localized `Name[...]` block is metadata only; behavior comes from a few core keys above.

## FILE: `sources/desktop/plasma-desktop/kaccess/kaccess.h`
- **Purpose:** Declares `KAccessApp` interface and owned state/settings objects.
- **Important symbols/configuration:** Inherits `QObject` + `QAbstractNativeEventFilter`; slots for change notification/apply/confirmation/screen-reader toggle; internal state fields (`features`, `requestedFeatures`, `xkb_opcode`, `keys[8]`, `state`).
- **Dependencies:** Generated accessibility settings headers, Qt widgets/core, X11/XKB/XCB headers, `fixx11h.h`.
- **Integration role:** Defines boundary between app bootstrap (`main.cpp`) and event-driven accessibility engine (`kaccess.cpp`).
- **Risks:** X11 header compatibility workaround (`#define explicit int_explicit`) indicates fragile include surface.
- **Study notes:** Member layout reflects config domains: Bell, Keyboard, KeyboardFilters, Mouse, ScreenReader, ActivationGestures.

## FILE: `sources/desktop/plasma-desktop/kaccess/kaccess.notifyrc`
- **Purpose:** Notification catalog for accessibility events with localized names/comments/sounds.
- **Important symbols/configuration:** Event IDs such as `modifierkey-latched`, `modifierkey-unlatched`, `modifierkey-locked`, `lockkey-locked`, `lockkey-unlocked`, `stickykeys`, `slowkeys`, `bouncekeys`, `mousekeys`; mostly `Sound=bell-window-system`; some events include `Action=Popup`.
- **Dependencies:** KDE notification system (`KNotification::event(...)` IDs in code must match).
- **Integration role:** User-facing text/audio definitions consumed when `kaccess.cpp` emits notifications.
- **Risks:** Very large i18n surface is easy to drift from emitted event IDs; grammar/consistency issues in strings can persist across locales.
- **Study notes:** Treat as contract file for notification IDs; any rename in code must be mirrored here.

## FILE: `sources/desktop/plasma-desktop/kaccess/main.cpp`
- **Purpose:** Process entrypoint and runtime bootstrap for `kaccess`.
- **Important symbols/configuration:** Forces `QT_QPA_PLATFORM=xcb`; validates XKB library and server extension versions; initializes `QApplication`, `KAboutData`, `KCrash`; installs `KAccessApp` as native event filter; `setQuitOnLastWindowClosed(false)`.
- **Dependencies:** Qt app/event loop, XKB API, KF6 about/i18n/crash facilities, plasma version macro.
- **Integration role:** Establishes X11/XKB preconditions and launches long-lived background event processing.
- **Risks:** Hard-forcing XCB can be brittle in mixed Wayland/XWayland environments; startup fails fast when XKB checks fail.
- **Study notes:** `KAccessApp::isFailed()` early exit is the internal guard for unsupported runtime context.

## FILE: `sources/desktop/plasma-desktop/kaccess/plasma-kaccess.service.in`
- **Purpose:** systemd user service template for running `kaccess`.
- **Important symbols/configuration:** `After=plasma-core.target`, `PartOf=graphical-session.target`, `ExecStart=@CMAKE_INSTALL_FULL_BINDIR@/kaccess`, `Restart=on-failure`, `Slice=background.slice`.
- **Dependencies:** systemd user session and CMake configure-time substitution.
- **Integration role:** Session-managed daemon lifecycle with restart semantics.
- **Risks:** Must stay consistent with desktop autostart strategy to avoid duplicate lifecycle control paths.
- **Study notes:** `PartOf=graphical-session.target` ties stop/start behavior to graphical session teardown/startup.

