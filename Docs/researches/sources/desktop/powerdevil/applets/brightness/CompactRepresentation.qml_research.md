# Research: sources/desktop/powerdevil/applets/brightness/CompactRepresentation.qml

Source group: `group-013212-37299ed9e8b7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/powerdevil/applets/brightness/BrightnessItem.qml`
- Purpose: Reusable delegate for a single brightness control row (icon, title, semantic label, slider) for either screen or keyboard brightness.
- Important symbols/configuration: `Type { Screen, Keyboard }`, aliased slider API (`value`, `minimumValue`, `maximumValue`, `stepSize`), computed `percentage`, `labelText` logic with discrete labels for low-range devices (`max` 1/2/3), `signal moved()`.
- Dependencies: `QtQuick`, `QtQuick.Layouts`, `PlasmaComponents3`, `Kirigami`; expects parent to provide `icon`, `text`, and required `type`.
- Integration role: Instantiated in `PopupDialog.qml` for per-display and keyboard sliders; emits `moved` so parents apply backend changes.
- Risks: `labelText` indexes arrays with `value`; if backend ever provides non-integer/out-of-range values for tiny ranges, labels could become undefined. `percentage` divides by `maximumValue` (safe only if backend keeps it >0).
- Study notes: Accessibility is mostly delegated to slider (`Accessible.name/description/onPressAction`), and keyboard focus forwarding (`Keys.forwardTo`) is central to interaction.

## `sources/desktop/powerdevil/applets/brightness/CMakeLists.txt`
- Purpose: Build/install definition for the Brightness & Color plasmoid and related logging/plugin dependencies.
- Important symbols/configuration: `add_subdirectory(plugin)`, `ecm_qt_install_logging_categories`, `plasma_add_applet(org.kde.plasma.brightness ... QML_SOURCES ...)`, `add_dependencies(... brightnesscontrolplugin)`.
- Dependencies: KDE ECM + Plasma CMake macros, local `plugin` target.
- Integration role: Registers all QML entrypoints into the applet package and ensures plugin backend is built first.
- Risks: Missing file in `QML_SOURCES` or plugin target name mismatch would break packaging/runtime loading.
- Study notes: This file is the authoritative list of shipped QML UI files for this applet.

## `sources/desktop/powerdevil/applets/brightness/CompactRepresentation.qml`
- Purpose: Compact tray/panel representation (icon-only clickable/scrollable surface).
- Important symbols/configuration: `MouseArea` root with `isConstrained` form-factor check, `isBrightnessAvailable`, accessibility as button, icon hover activation.
- Dependencies: `Plasmoid`, `PlasmaCore.Types`, `Kirigami.Icon`.
- Integration role: Used by `main.qml` as `compactRepresentation`, where wheel/mouse behavior is attached.
- Risks: This component itself does not enforce behavior gating; correctness relies on handlers in `main.qml`.
- Study notes: Minimal visual layer by design; interaction logic lives upstream.

## `sources/desktop/powerdevil/applets/brightness/DarkModeItem.qml`
- Purpose: Delegate row for toggling system dark mode and opening theme settings.
- Important symbols/configuration: `DarkModeControl.currentTheme/darkMode/otherTheme`, switch `onToggled`, optional configure button guarded by `KAuthorized.authorizeControlModule("kcm_landingpage")`.
- Dependencies: `KCMLauncher`, `KConfig.KAuthorized`, `PlasmaComponents3`, `Kirigami`, private `brightnesscontrolplugin` (for `DarkModeControl`).
- Integration role: Included near bottom of popup list (`PopupDialog.qml`) as a thematic control adjacent to Night Light.
- Risks: Depends on plugin-provided `DarkModeControl`; missing/partial backend support would degrade state display/toggle behavior.
- Study notes: Strong keyboard handling (`KeyNavigation`, `Keys.onPressed`) mirrors accessibility patterns used across rows.

## `sources/desktop/powerdevil/applets/brightness/KeyboardColorItem.qml`
- Purpose: Delegate row for syncing keyboard color to accent/highlight color.
- Important symbols/configuration: `KeyboardColorControl` instance with `supported` and `enabled`; visibility bound to support; switch toggles `enabled`; color swatch reflects state.
- Dependencies: `PlasmaComponents3`, `Kirigami`, private `brightnesscontrolplugin`.
- Integration role: Optional row between keyboard brightness and Night Light in popup.
- Risks: UI shows only boolean “follow accent color”; no error/latency handling if backend apply fails.
- Study notes: Navigation wiring keeps row skippable when unsupported (via `visible` and neighboring `KeyNavigation` bindings in parent).

## `sources/desktop/powerdevil/applets/brightness/Messages.sh`
- Purpose: Translation extraction helper script for JS/QML/CPP strings.
- Important symbols/configuration: Runs `$XGETTEXT` over `find . -name *.js -o -name *.qml -o -name *.cpp`, outputs `plasma_applet_org.kde.plasma.brightness.pot`.
- Dependencies: gettext tooling and KDE l10n env vars (`$XGETTEXT`, `$podir`).
- Integration role: Maintains localizable strings used heavily in all QML files.
- Risks: Broad `find` expression without explicit parentheses can be shell-sensitive in some contexts; assumes expected env vars are set.
- Study notes: Critical for keeping i18n keys in sync with UI text changes.

## `sources/desktop/powerdevil/applets/brightness/NightLightItem.qml`
- Purpose: Delegate row for Night Light status, suspend toggle, schedule/transition info, and settings launch.
- Important symbols/configuration: required `nightLightControl` (`DBus.Properties`), status state machine (`Unavailable/Not enabled/Not running/Day/Night/Transition`), `NightLightInhibitor.toggleInhibition()`, dynamic icon and transition-time labels.
- Dependencies: `KCMLauncher`, `KConfig.KAuthorized`, `PlasmaComponents3`, `Kirigami`, private `brightnesscontrolplugin`, `org.kde.plasma.workspace.dbus`.
- Integration role: Main Night Light control in popup; consumes DBus-derived properties declared in `main.qml`.
- Risks: Time rendering uses JS `Date(...).toLocaleTimeString`; locale/timezone formatting is environment-dependent. Correctness depends on DBus property freshness and expected units (ms).
- Study notes: This is the densest UI state logic in the applet and a key place to validate edge-case transitions.

## `sources/desktop/powerdevil/applets/brightness/PopupDialog.qml`
- Purpose: Full popup composition for all controls (per-screen brightness, keyboard brightness/color, Night Light, Dark Mode) with scroll/focus behavior.
- Important symbols/configuration: `required nightLightControl`, `ScrollView.positionViewAtItem`, dynamic `Repeater` over `screenBrightnessControl.displays`, manual neighbor-link maintenance in `onItemAdded/onItemRemoved`, step sizing (`maxBrightness/100`).
- Dependencies: `PlasmaExtras.Representation`, `PlasmaComponents3`, `Kirigami`, `DBus`, local QML delegates (`BrightnessItem`, `KeyboardColorItem`, `NightLightItem`, `DarkModeItem`), backend controls exposed by parent context.
- Integration role: Bound as `fullRepresentation` in `main.qml`; central container where backend controls become user-manipulable rows.
- Risks: Manual repeater neighbor bookkeeping can drift if model semantics change; `stepSize` may be fractional and backend rounding behavior must match expectations.
- Study notes: Focus/keyboard navigation is intentionally explicit to support accessibility and dynamic row visibility.

## `sources/desktop/powerdevil/applets/brightness/main.qml`
- Purpose: Applet root wiring UI representations to backend controls, DBus Night Light state, icon/status/tooltips, wheel and click actions, and contextual menu actions.
- Important symbols/configuration: `PlasmoidItem` root; `DBus.Properties` for `org.kde.KWin.NightLight`; derived booleans (`isNightLightActive`, `isNightLightInhibited`); `ScreenBrightnessControl`/`KeyboardBrightnessControl`; tooltip synthesis from model snapshots; compact wheel adjustment logic (ratio/small/large step); middle-click Night Light inhibition.
- Dependencies: QtQuick/QML layouts, `KAuthorized`, `KCMLauncher`, `PlasmaCore`, `Plasmoid`, `Kirigami`, `KItemModels`, private `brightnesscontrolplugin`, DBus module.
- Integration role: Entry point that owns state and exposes it to `CompactRepresentation` and `PopupDialog`; defines tray behavior and menu actions.
- Risks:  
  - Header SPDX line appears malformed (`natalie.clarius@kde.org` missing closing `>`), likely metadata hygiene issue.  
  - Tooltip synchronization workaround (`displayModelConnections`) is manual and can miss unexpected model signals.  
  - Behavior depends on multiple external services/plugins (PowerDevil/KWin Night Light/brightness plugin); partial service availability must be tolerated.
- Study notes: Core logic splits into three planes: DBus state normalization, backend control orchestration, and representation-specific input handling.

## `sources/desktop/powerdevil/applets/brightness/metadata.json`
- Purpose: KPlugin metadata manifest for discovery, localization, categorying, activation, and compatibility.
- Important symbols/configuration: `KPlugin.Name/Description/Icon/License`, `EnabledByDefault`, `FormFactors`, `X-Plasma-API-Minimum-Version: 6.0`, `X-Plasma-DBusActivationService: org.kde.Solid.PowerManagement`, `X-Plasma-Provides`.
- Dependencies: Plasma plugin loader and desktop metadata infrastructure.
- Integration role: Makes the applet installable/selectable in Plasma and binds it to expected runtime ecosystem.
- Risks: Metadata drift (name/icon/license/DBus activation) can cause UX inconsistency or activation issues even if QML is correct.
- Study notes: Extensive localized `Name`/`Description` indicates strong translation surface; consistency with extracted messages matters.

