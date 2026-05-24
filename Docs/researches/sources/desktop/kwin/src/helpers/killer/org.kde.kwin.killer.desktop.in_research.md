# Research: sources/desktop/kwin/src/helpers/killer/org.kde.kwin.killer.desktop.in

Source group: `group-011255-b0f10c0102e2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/src/helpers/killer/CMakeLists.txt`
- **Purpose:** Builds and installs `kwin_killer_helper`, wires UI generation/logging category, and installs a desktop entry used to launch the helper.
- **Important symbols/config:** `kwin_killer_helper_SRCS`, `ki18n_wrap_ui(...)`, `ecm_qt_declare_logging_category(... CATEGORY_NAME org.kde.kwin.killer)`, `configure_file(...org.kde.kwin.killer.desktop...)`.
- **Dependencies:** KDE Frameworks (`AuthCore`, `GuiAddons`, `I18n`, `Service`, `WidgetsAddons`, `WindowSystem`) plus Qt (`Widgets`, `Concurrent`, `GuiPrivate`).
- **Integration role:** Produces a libexec helper and a `NoDisplay` desktop entry, enabling KWin to invoke this tool in a desktop-integrated way.
- **Risks:** `Qt::GuiPrivate` and private Qt headers in code imply ABI fragility across Qt updates; desktop `Exec` depends on `@KWIN_KILLER_BIN@` substitution being set correctly upstream.
- **Study notes:** Track where `KWIN_KILLER_BIN` is defined and where this helper is invoked from KWin freeze-detection flow.

## FILE: `sources/desktop/kwin/src/helpers/killer/killdialog.cpp`
- **Purpose:** Implements the “Not Responding” dialog UX for a frozen app/window and emits `terminateRequested` when user chooses termination.
- **Important symbols/config:** `KillDialog` ctor builds text/icon/buttons; title cleanup strips `applicationName` from `windowName`; `setPid`, `setHostName`, `setBusy`; `showEvent` triggers warning beep.
- **Dependencies:** `KLocalizedString`, `KMessageDialog`, `KIconUtils`, Qt widgets/styles/screen APIs, generated `Ui_KillDialog`.
- **Integration role:** Frontend state machine for killer flow: initial warning, optional details, busy/terminating state, and user action dispatch.
- **Risks:** Caption normalization is heuristic (separator variants only); remote/local host display logic depends on exact `"localhost"` check; busy toggle correctness affects perceived responsiveness.
- **Study notes:** Verify i18n markup safety (uses escaped caption), and check UI behavior under RTL/icon overlay and narrow screens.

## FILE: `sources/desktop/kwin/src/helpers/killer/killdialog.h`
- **Purpose:** Declares the dialog API and signal contract used by the killer helper.
- **Important symbols/config:** `terminateRequested()` signal; public mutators `setPid`, `setHostName`, `setBusy`; `showEvent` override.
- **Dependencies:** `QDialog`, generated `ui_killdialog.h`, `pid_t` via `config-kwin.h`.
- **Integration role:** Serves as the boundary between process-kill orchestration (`killer.cpp`) and user-facing dialog behavior.
- **Risks:** `QString m_question;` appears unused in current implementation, suggesting stale state/member drift.
- **Study notes:** Confirm whether `m_question` is intentional for future use or removable cleanup.

## FILE: `sources/desktop/kwin/src/helpers/killer/killdialog.ui`
- **Purpose:** Qt Designer layout for modal “Not Responding” dialog with message, expandable details, status indicator, and action buttons.
- **Important symbols/config:** `QLayout::SetFixedSize`; `KCollapsibleGroupBox` (“Details”); `label_pid`/`label_hostname`; `widget_status` with `KBusyIndicatorWidget`; `QDialogButtonBox` with no standard buttons.
- **Dependencies:** Custom widgets `KBusyIndicatorWidget` and `KCollapsibleGroupBox`; consumed by `ki18n_wrap_ui`.
- **Integration role:** Provides stable widget object names consumed directly by `KillDialog` code for dynamic text, visibility, and button insertion.
- **Risks:** Fixed-size modal layout can be brittle with long translations/high DPI; runtime code must handle word-wrap and spacing to avoid clipping.
- **Study notes:** Cross-check object names against C++ usage to avoid runtime null/mismatch after UI edits.

## FILE: `sources/desktop/kwin/src/helpers/killer/killer.cpp`
- **Purpose:** Main helper executable: validates CLI args, shows kill dialog, attempts process termination (local/remote), escalates with polkit when needed.
- **Important symbols/config:** CLI options (`pid`, `hostname`, `windowname`, `applicationname`, `wid`, `timestamp`); Linux helpers `exeOf`, `bootId`, `writeApplicationNotResponding`; kill flow `SIGABRT` then `SIGKILL`; fallback `KAuth` action `org.kde.ksysguard.processlisthelper.sendsignal`.
- **Dependencies:** KDE (`KAuth`, `KService`, `KWindowSystem`, i18n), Qt (`QApplication`, parser, `QtConcurrent`), X11/XCB (`QX11Info`, `xcb_timestamp_t`), POSIX signals/wait APIs.
- **Integration role:** Bridges KWin event context (window id/timestamp/app metadata) to user confirmation and actual process signaling, including drkonqi ANR marker creation on Linux.
- **Risks:** Uses Qt private headers (`qplatformwindow_p.h`, `qtx11extras_p.h`) and X11-specific branching; remote termination depends on external `xon`; privilege path depends on specific KAuth helper availability; race/permission failures can still leave app alive.
- **Study notes:** Check caller contract for mandatory args, confirm Wayland vs X11 behavior (timestamp requirement only on X11), and inspect ANR JSON marker consumer path in drkonqi.

## FILE: `sources/desktop/kwin/src/helpers/killer/org.kde.kwin.killer.desktop.in`
- **Purpose:** Desktop entry template for the helper application, mainly for desktop integration and localized metadata.
- **Important symbols/config:** `Exec=@KWIN_KILLER_BIN@`, `NoDisplay=true`, `StartupNotify=false`, `Icon=tools-report-bug`, extensive `Name`/`Comment` translations.
- **Dependencies:** Build-time substitution of `@KWIN_KILLER_BIN@`; install target `${KDE_INSTALL_APPDIR}` from CMake.
- **Integration role:** Lets the helper be launched with proper desktop file identity (`org.kde.kwin.killer`) while staying hidden from normal app menus.
- **Risks:** Incorrect `Exec` substitution breaks invocation; translation staleness can desync UX text from runtime behavior.
- **Study notes:** Validate that desktop file name matches `QApplication::setDesktopFileName("org.kde.kwin.killer")` for consistent identity and portal/task-manager metadata.

