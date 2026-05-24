# Research: sources/desktop/plasma-workspace/ksplash/ksplashqml/plasma-ksplash.service.in

Source group: `group-012639-7d3bd930edfd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/ksplash/ksplashqml/CMakeLists.txt`
- Purpose: Builds and installs the `ksplashqml` executable plus its D-Bus XML and systemd user unit.
- Important symbols/configuration:
  - `ksplashqml_SRCS`: `main.cpp`, `splashapp.*`, `splashwindow.*`
  - `target_link_libraries`: Qt Quick/DBus + KDE Frameworks + PlasmaQuick + LayerShellQt
  - `ecm_qt_declare_logging_category`: defines `KSPLASHQML_DEBUG` (`org.kde.plasma.ksplashqml`)
  - Installs `org.kde.KSplash.xml` and configured `plasma-ksplash.service`
- Dependencies: Qt6, KF6 (`ConfigCore`, `Package`, `WindowSystem`), PlasmaQuick, `PW::KWorkspace`, LayerShellQt, ECM macros.
- Integration role: Declares runtime packaging points so session startup can launch splash and other components can call the D-Bus interface.
- Risks: Build/runtime break if library targets change; service/XML install paths must match distro/session expectations.
- Study notes: Logging category registration here is key for tracing runtime behavior from C++ files.

## FILE: `sources/desktop/plasma-workspace/ksplash/ksplashqml/main.cpp`
- Purpose: Minimal bootstrap for splash app process.
- Important symbols/configuration:
  - `QCoreApplication::setApplicationName("ksplash")`: forces config scope to `ksplashrc` (not `ksplashqmlrc`)
  - `Qt::AA_DisableSessionManager`
  - `QSurfaceFormat::ResetNotification` and default alpha buffer enabled
  - Creates `SplashApp` and runs `exec()`
- Dependencies: `SplashApp`, Qt Quick windowing/surface APIs.
- Integration role: Ensures process-level Qt settings are applied before `SplashApp` initializes D-Bus/screens/theme logic.
- Risks: Global surface-format changes can affect rendering behavior; wrong app name would break config lookup.
- Study notes: Small file, but config naming decision is architecturally significant.

## FILE: `sources/desktop/plasma-workspace/ksplash/ksplashqml/org.kde.KSplash.xml`
- Purpose: D-Bus introspection contract for splash control.
- Important symbols/configuration:
  - Interface: `org.kde.KSplash`
  - Method: `setStage(stage: string)`
- Dependencies: Freedesktop D-Bus introspection format.
- Integration role: External startup components advance splash progress by calling `setStage`.
- Risks: Contract drift vs `Q_CLASSINFO`/slot signature in `SplashApp` would break callers.
- Study notes: Keep this XML synchronized with exported QObject API.

## FILE: `sources/desktop/plasma-workspace/ksplash/ksplashqml/plasma-ksplash.service.in`
- Purpose: systemd user service template to start splash during session boot.
- Important symbols/configuration:
  - `PartOf=graphical-session.target`
  - `After=plasma-kwin_wayland.service`
  - `ExecStart=@CMAKE_INSTALL_FULL_BINDIR@/ksplashqml`
  - `Type=oneshot`, `Slice=background.slice`, `TimeoutSec=40sec`
- Dependencies: systemd user session, CMake substitution.
- Integration role: Startup orchestration entrypoint for launching `ksplashqml`.
- Risks: `Type=oneshot` with a GUI process can be delicate if lifecycle expectations differ; timeout must exceed worst-case theme/load time.
- Study notes: Ordering after KWin Wayland aligns with later Wayland layer-shell behavior.

## FILE: `sources/desktop/plasma-workspace/ksplash/ksplashqml/splashapp.cpp`
- Purpose: Core app controller for stage progression, D-Bus endpoint, screen/window management, and Wayland integration.
- Important symbols/configuration:
  - CLI flags: `--test`, `--window`, `--nofork`, `--pid`; positional `theme`
  - Theme resolution from `[KSplash]` config (`Engine`, `Theme`)
  - Registers `/KSplash` object and `org.kde.KSplash` service on session bus
  - Stage model: deduplicated string stages -> numeric stage count; exits at stage `6`
  - Wayland path sets stage `"wm"` early and enables `LayerShellQt::Shell::useLayerShell()`
  - Per-screen `SplashWindow` creation; updates on `screenAdded`
- Dependencies: Qt DBus/screen/timer, KConfig, KWindowSystem, LayerShellQt, `SplashWindow`.
- Integration role: Bridges external D-Bus stage events to per-screen QML windows (`setStage` propagation).
- Risks:
  - `--nofork` and `--pid` are parsed but unused here (potential stale interface).
  - Hardcoded terminal stage `6` assumes fixed pipeline size.
  - D-Bus registration failures are not checked explicitly.
- Study notes: The dedupe behavior in `setStage(QString)` means repeated stage names are ignored, preventing regressions/noise from callers.

## FILE: `sources/desktop/plasma-workspace/ksplash/ksplashqml/splashapp.h`
- Purpose: Public class definition for splash application controller.
- Important symbols/configuration:
  - Inherits `QGuiApplication`
  - `Q_CLASSINFO("D-Bus Interface", "org.kde.KSplash")`
  - Scriptable slot: `setStage(const QString&)`
  - Internal timer/event override and `adoptScreen(QScreen*)`
  - State: `m_stage`, `m_windows`, test/window mode flags, stage history, theme
- Dependencies: Qt object model/signals-slots and `SplashWindow` forward declaration.
- Integration role: Declares D-Bus-facing API and internal lifecycle hooks used by `splashapp.cpp`.
- Risks: Interface changes here require syncing XML introspection and callers.
- Study notes: Slot annotation and class info are the C++ side of the D-Bus contract.

## FILE: `sources/desktop/plasma-workspace/ksplash/ksplashqml/splashwindow.cpp`
- Purpose: Per-screen splash window implementation and QML theme loading/runtime behavior.
- Important symbols/configuration:
  - Inherits `PlasmaQuick::QuickViewSharedEngine`
  - Wayland: configures LayerShell window (overlay, exclusive zone, exclusive keyboard, target screen)
  - Window flags vary by mode/platform (`Frameless`, `StaysOnTop`, `BypassWindowManagerHint`, fullscreen fallback)
  - Safety close: `QTimer::singleShot(30000, close)`
  - `setGeometry` first-time path loads `Plasma/LookAndFeel` package, optionally overridden by KDE config `LookAndFeelPackage` or CLI theme
  - Loads `splashmainscript`; on error falls back to package fallback (non-test mode), otherwise exits
  - `setStage` sets QML root property `"stage"`
- Dependencies: PlasmaQuick, KPackage loader, KConfig, KWindowSystem, LayerShellQt, Qt Quick/QML.
- Integration role: Visual frontend receiving numeric stage updates from `SplashApp`; ties stage state to QML theme script.
- Risks:
  - Uses `Q_ASSERT(rootObject())` then null-check: debug vs release behavior differs.
  - `exit(1)` on theme failures is abrupt and may end user startup feedback.
  - 30s forced close may hide slow-start diagnostics.
- Study notes: Theme/path resolution precedence is important: CLI theme > KDE LookAndFeel setting > package default.

## FILE: `sources/desktop/plasma-workspace/ksplash/ksplashqml/splashwindow.h`
- Purpose: Interface for per-screen splash window.
- Important symbols/configuration:
  - Constructor carries mode/theme/screen inputs
  - Public `setStage(int)` and overridden `setGeometry(const QRect&)`
  - Input handlers (`keyPressEvent`, `mousePressEvent`) for test-mode close behavior
  - Immutable mode/theme members (`const bool/QString`)
- Dependencies: QScreen, PlasmaQuick base class, Qt event classes.
- Integration role: Defines contract used by `SplashApp` to create/update windows.
- Risks: `setGeometry` marked `virtual` (not `override`) may hide signature mismatch issues if base changes.
- Study notes: Header shows intentional immutability for construction-time mode/theme decisions.

