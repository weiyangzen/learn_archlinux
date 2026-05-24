# Research: sources/desktop/kscreen/hdrcalibrator/plasma-symbolic.svg

Source group: `group-010815-ec54b6cf77f4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kscreen/hdrcalibrator/CMakeLists.txt`
- **Purpose:** Build and install the `hdrcalibrator` executable as a Qt/QML KDE module (`org.kde.hdrcalibrator`), package QML/resources, and generate Wayland protocol client code.
- **Important symbols/configuration:** `TRANSLATION_DOMAIN`, `qt_policy(QTP0001 NEW)`, `ecm_add_qml_module`, `qt6_generate_wayland_protocol_client_sources` for `color-management-v1.xml`, logging category `HDRCALIBRATOR`.
- **Dependencies:** KDE Frameworks (`ConfigGui`, `CoreAddons`, `Crash`, `I18n`, `I18nQml`, `Screen`), Qt (`Qml`, `QuickControls2`, `WaylandClient`, `DBus`, `GuiPrivate`), generated include from `${CMAKE_BINARY_DIR}`.
- **Integration role:** Central wiring point that ties C++ backend, QML UI, assets (`graz.avif`, `plasma-symbolic.svg`), and Wayland HDR protocol bindings into one deliverable.
- **Risks:** Use of `Qt::GuiPrivate` and staging Wayland protocol can be brittle across Qt/protocol updates.
- **Study notes:** Confirm where generated Wayland headers land in build dir; inspect logging category usage across runtime diagnostics.

### `sources/desktop/kscreen/hdrcalibrator/Main.qml`
- **Purpose:** Fullscreen multi-step HDR calibration UI: peak luminance setup, SDR luminance tuning, and optional Windows HDR app compatibility write-back.
- **Important symbols/configuration:** `HdrCalibrator` singleton properties/invokables, `HdrHelper.setHdrParameters(...)`, `StackView` flow (`peakLuminanceConfiguration` → `sdrLuminanceConfiguration` → `windowsHdrConfiguration`), `resetConfigAndQuit()`, `onClosing: HdrCalibrator.safeQuit()`.
- **Dependencies:** QtQuick/Layouts/Controls, Kirigami, module `org.kde.hdrcalibrator`; image and SVG resources; `Application.screens`; Window/WindowContainer behavior.
- **Integration role:** Frontend controller that manipulates `KScreen::Output` values indirectly via `HdrCalibrator`, and applies per-window HDR metadata via `HdrHelper`.
- **Risks:** Hardcoded ranges (`100..2000`, `2550`, `10000`) may not fit all displays; nested `WindowContainer`/extra `Window` usage may be fragile; several TODOs indicate known limitations; behavior relies on Wayland/Qt quirks.
- **Study notes:** Trace each button path to config persistence points; review why icon uses manual color scaling pending `QTBUG-135232`.

### `sources/desktop/kscreen/hdrcalibrator/Messages.sh`
- **Purpose:** Extract translatable strings from `.cpp` and `.qml` into `hdrcalibrator.pot`.
- **Important symbols/configuration:** `$XGETTEXT`, `find . -name "*.cpp" -o -name "*.qml"`, output `$podir/hdrcalibrator.pot`.
- **Dependencies:** KDE translation tooling environment variables (`XGETTEXT`, `podir`), shell.
- **Integration role:** i18n pipeline hook for localization catalogs.
- **Risks:** `find` expression precedence can be error-prone in more complex patterns; currently simple and likely acceptable.
- **Study notes:** Verify this script is invoked by the project’s localization automation rather than manually.

### `sources/desktop/kscreen/hdrcalibrator/hdrcalibrator.cpp`
- **Purpose:** Runtime backend for calibration state, config apply sequencing, KWin interop, startup/output selection, and QML engine boot.
- **Important symbols/configuration:** `applyConfig()` with `KScreen::SetConfigOperation`, `m_compressor` timer debouncing, `safeQuit()`, `applyConfigForWindowsApps()` writing `kwinrc` `Windows_HDR` group + DBus `reloadConfig`, Night Light `inhibit` DBus call, output lookup by CLI arg.
- **Dependencies:** KScreen config ops, KConfig/KSharedConfig, KCrash/KAboutData/KLocalization, Qt DBus, QQmlApplicationEngine.
- **Integration role:** Bridge between QML controls and actual display/KWin configuration changes.
- **Risks:** Duplicate signal connection in `setOutput()` (`brightnessChanged` connected twice); raw pointer `m_setOp` lifecycle depends on finished callback timing; forced CLI arg requirement can fail launch paths.
- **Study notes:** Check whether duplicate signal connect causes duplicate UI updates; verify SetConfigOperation ownership semantics and whether explicit delete is required/handled by parent.

### `sources/desktop/kscreen/hdrcalibrator/hdrcalibrator.h`
- **Purpose:** Defines QML singleton API surface for display luminance calibration.
- **Important symbols/configuration:** `QML_ELEMENT`, `QML_SINGLETON`, `Q_PROPERTY` for `peakBrightnessOverride`, `brightness`, `sdrBrightness`, invokables `applyConfig`, `applyConfigForWindowsApps`, `safeQuit`.
- **Dependencies:** KScreen `Config/Output/GetConfigOperation/SetConfigOperation`, Qt QObject/QTimer/QML.
- **Integration role:** Contract layer exposed to QML; holds mutable output/config objects and operation state flags.
- **Risks:** No explicit guard against null `m_output`/`m_config` in getters/setters (assumes `setOutput()` called first).
- **Study notes:** Map each property notify signal to actual signal emission path from `KScreen::Output` connections.

### `sources/desktop/kscreen/hdrcalibrator/hdrhelper.cpp`
- **Purpose:** Wayland color-management helper that assigns HDR image descriptions to QQuickWindow surfaces.
- **Important symbols/configuration:** `ColorManagementGlobal` (client extension init), `ColorManagementSurface`, `PendingImageDescription::wp_image_description_v1_ready`, `HdrHelper::setHdrParameters`, `setImageDescription`, `eventFilter` on `QPlatformSurfaceEvent::SurfaceCreated`.
- **Dependencies:** Qt Wayland client extension APIs, generated `qwayland-color-management-v1` bindings, `QNativeInterface::Private::QWaylandWindow`, Wayland C protocol calls.
- **Integration role:** Low-level transport for per-window colorspace/luminance/render-intent metadata that QML requests via `HdrHelper`.
- **Risks:** Relies on private native interface (`QNativeInterface::Private`), protocol availability, and dynamic window-surface timing; extension deactivation path manually destroys object.
- **Study notes:** Validate thread/context assumptions for Wayland object lifetime; check if repeated `setHdrParameters` causes redundant creator objects but acceptable cost.

### `sources/desktop/kscreen/hdrcalibrator/hdrhelper.h`
- **Purpose:** Declares QML singleton helper and Wayland wrapper classes for color management.
- **Important symbols/configuration:** Enums `Colorspace {BT709Linear, BT2020PQ}` and `RenderIntent {Perceptual, RelativeColorimetricBPC}`, `setHdrParameters(...)`, `WindowParams` cache keyed by `QQuickWindow*`.
- **Dependencies:** QObject/QML, Qt Wayland extension template, generated `qwayland-color-management-v1.h`, STL `unordered_map`.
- **Integration role:** Type/interface boundary enabling QML to request HDR metadata application without direct protocol handling.
- **Risks:** Raw window-pointer map requires careful cleanup (handled via `destroyed` connection); class mix of QObject + Wayland wrappers can be lifetime-sensitive.
- **Study notes:** Cross-check declared but minimally used method `ColorManagementSurface::setImageDescription` against cpp implementation/actual call sites.

### `sources/desktop/kscreen/hdrcalibrator/plasma-symbolic.svg`
- **Purpose:** Symbolic icon asset rendered during peak luminance calibration visibility test.
- **Important symbols/configuration:** `currentColor` fill with `.ColorScheme-Text` class; viewBox `0 0 22 22`.
- **Dependencies:** QML `Kirigami.Icon` loads this SVG and applies dynamic color.
- **Integration role:** Visual target whose relative visibility indicates chosen peak brightness threshold.
- **Risks:** Fine line details may vary by scaling/filtering; theme-class color is effectively overridden by runtime tinting.
- **Study notes:** If calibration UX changes, this icon’s shape/contrast is a key variable in user perception.

