# Research: sources/desktop/qtbase/src/widgets/dialogs/qwizard_win_p.h

Source group: `group-014755-5523815a19b2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/widgets/dialogs/qwizard.cpp`

- **Purpose**: Main implementation of `QWizard` and `QWizardPage` (navigation, page lifecycle, field system, button states/layout, style-specific rendering, and public API behavior).
- **Important symbols/configuration**:
  - Field machinery: `QWizardField`, `QWizardDefaultProperty`, `fallbackProperties[]`, `changed_signal()`.
  - Layout/render machinery: `QWizardLayoutInfo`, `QWizardHeader`, `QWizardRuler`, `QWatermarkLabel`, `QWizardAntiFlickerWidget`.
  - Core state holder: `QWizardPrivate` (pages, history, options, buttons, pixmaps, style state, Vista helper hooks).
  - Page private state: `QWizardPagePrivate` (cached completeness tri-state, initialization/final/commit flags, per-page button text).
  - Config gates: `QT_CONFIG(wizard)`, `QT_CONFIG(style_windowsvista)`, `Q_OS_MACOS`, `QT_CONFIG(lineedit/spinbox/shortcut)`.
- **Dependencies**:
  - QtWidgets core (`QDialog`, layouts, labels/buttons/styles/pixmaps/events).
  - Qt meta-object/property system (`QObject::property`, signals/slots, class introspection).
  - Platform-specific branches: macOS AppKit for default background; Windows Vista helper API via `qwizard_win_p.h`.
- **Integration role**:
  - Orchestrates page transitions (`restart/back/next/setCurrentId`) and lifecycle (`initializePage/cleanupPage/validateCurrentPage`).
  - Implements dynamic button visibility/enabled/default logic from page completeness, options, commit/final semantics, and history.
  - Rebuilds UI structure per style/page content (`layoutInfoForCurrentPage` -> `recreateLayout` -> `updateLayout`), including watermark/header/title/subtitle handling.
  - Owns field registration/lookup/update and mandatory-field completion checks across pages.
- **Risks / sharp edges**:
  - High complexity from multiple style branches (Classic/Modern/Mac/Aero) plus platform-specific event handling.
  - Many hardcoded spacing/margin constants; visual regressions likely with style/DPI/theme changes.
  - Update suppression (`disableUpdatesCount`) requires strict pairing; imbalance can freeze repaint behavior.
  - Field index bookkeeping (`fieldIndexMap` + list mutation on object destruction) is fragile if altered.
  - Several assumptions around page history/nonlinear flow; custom `nextId()` implementations can expose edge paths.
- **Study notes**:
  - Follow runtime path: `setVisible(true)` -> `restart()` -> `switchToPage()` -> `_q_updateButtonStates()` -> `updateLayout()`.
  - For completion bugs, inspect `QWizardPage::isComplete()` plus mandatory-field registration and changed-signal wiring.
  - For UI issues, inspect `layoutInfoForCurrentPage()` decisions first, then `recreateLayout()` branch for active style.
  - For Windows Aero behavior, cross-read with `qwizard_win.cpp` hooks (`nativeEvent`, `handleAeroStyleChange`).

## `sources/desktop/qtbase/src/widgets/dialogs/qwizard.h`

- **Purpose**: Public API contract for `QWizard` and `QWizardPage` (enums, properties, signals/slots, virtual extension points).
- **Important symbols/configuration**:
  - Enums: `WizardButton`, `WizardPixmap`, `WizardStyle`, `WizardOption`; flags via `Q_DECLARE_FLAGS(WizardOptions, WizardOption)`.
  - Properties: wizard style/options/title/subtitle format/start/current page IDs.
  - Extensibility methods: `validateCurrentPage()`, `nextId()`, `initializePage()`, `cleanupPage()`, and page-level virtuals.
  - Private slot hooks into d-pointer: `_q_emitCustomButtonClicked`, `_q_updateButtonStates`, `_q_handleFieldObjectDestroyed`.
- **Dependencies**:
  - Core Qt Widgets headers (`qdialog.h`), QObject meta system (`Q_OBJECT`, `Q_PROPERTY`, `Q_ENUM`, flags).
  - Build guard `QT_REQUIRE_CONFIG(wizard)`.
- **Integration role**:
  - Defines stable public interface consumed by applications and used by Designer/introspection.
  - Connects public API to private implementation (`Q_DECLARE_PRIVATE`, friend declarations).
- **Risks / sharp edges**:
  - Enum values/layout expectations are tightly coupled to cpp/private code; reordering breaks behavior.
  - Protected field API on `QWizardPage` means subclass misuse can bypass intended completion signaling.
- **Study notes**:
  - Treat this as authoritative behavioral surface; verify semantics in `qwizard.cpp` when auditing behavior changes.
  - Keep enum/button count sync with private arrays/slot switch statements in implementation.

## `sources/desktop/qtbase/src/widgets/dialogs/qwizard_win.cpp`

- **Purpose**: Windows Vista/Aero-specific rendering and native event integration for wizard chrome/back button/title bar behavior.
- **Important symbols/configuration**:
  - `QVistaBackButton`: themed navigation button (`OpenThemeData`, `DrawThemeBackground`), ALT+Left shortcut.
  - `QVistaHelper`: DWM margin/title-bar control, native message handling (`WM_NCHITTEST`, non-client mouse msgs), custom painting, DPI-aware sizing.
  - Static DPR state: `QVistaHelper::m_devicePixelRatio`.
  - Build gate: `#if QT_CONFIG(style_windowsvista)`.
- **Dependencies**:
  - Win32/DWM/uxtheme APIs (`uxtheme.h`, `vssym32.h`, `dwmapi.h`, `MSG`, `HWND`, HDC/HBITMAP/GDI ops).
  - Qt platform internals (`QPlatformWindow`, native interface resources, high-DPI conversion helpers).
- **Integration role**:
  - Used by `QWizardPrivate` when style is `AeroStyle`; controls title bar extension, custom margins, native hit-testing, and non-client interaction.
  - Cooperates with wizard event/nativeEvent/resize/paint flows to emulate native Aero wizard behavior.
- **Risks / sharp edges**:
  - Heavy native API usage with manual resource handling; leaks/regressions possible if code paths change.
  - Relies on dynamic properties and platform-window timing; ordering issues can break title-bar customization.
  - Global/static DPR can be problematic with mixed-DPI/multi-window scenarios.
  - Behavior tied to legacy Vista/Aero assumptions; modern Windows composition differences may expose edge cases.
- **Study notes**:
  - Debug path starts at `QWizard::nativeEvent()`/`event()` in `qwizard.cpp`, then `QVistaHelper::handleWinEvent()/eventFilter()`.
  - Watch coordinate conversions (`QHighDpi::toNativePixels`, manual DPR scaling) when investigating hit-test/paint offsets.

## `sources/desktop/qtbase/src/widgets/dialogs/qwizard_win_p.h`

- **Purpose**: Private header for Windows Vista helper classes and internal API surface (`QVistaBackButton`, `QVistaHelper`).
- **Important symbols/configuration**:
  - Declares title-bar sizing helpers (`titleBarSizeDp`, `frameSizeDp`, `topOffset`, glow/icon/back button metrics).
  - Declares native integration methods (`updateCustomMargins`, `setDWMTitleBar`, `handleWinEvent`, `eventFilter`, `backingStoreDC`).
  - Explicitly marked non-public/unstable internal header.
- **Dependencies**:
  - Qt private widget/style headers and Windows types via `qt_windows.h`.
  - Gated by `QT_CONFIG(style_windowsvista)` and `QT_REQUIRE_CONFIG(wizard)`.
- **Integration role**:
  - Contract between `qwizard.cpp` and Windows-specific implementation in `qwizard_win.cpp`.
  - Encapsulates platform behavior so main wizard code can remain cross-platform with conditional hooks.
- **Risks / sharp edges**:
  - Private ABI/API: internal changes can ripple through dependent private code.
  - Static/shared state (`m_devicePixelRatio`) and pointer ownership (`backButton_`) require careful lifecycle coordination.
- **Study notes**:
  - Keep this file synchronized with cpp behavior; function declarations here map directly to Aero control flow used in `QWizardPrivate`.

