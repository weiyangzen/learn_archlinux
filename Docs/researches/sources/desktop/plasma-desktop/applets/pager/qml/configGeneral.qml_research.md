# Research: sources/desktop/plasma-desktop/applets/pager/qml/configGeneral.qml

Source group: `group-011756-c6d66df40278`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/applets/pager/qml/config.qml`
- **Purpose**: Declares the pager plasmoid configuration model and registers a single config category/page (`General`) pointing to `configGeneral.qml`.
- **Important symbols/config**:
  - `ConfigModel` / `ConfigCategory` from `org.kde.plasma.configuration`.
  - `name`, `icon`, `source` establish the KCM page metadata.
- **Dependencies**:
  - `QtQuick`
  - `org.kde.plasma.configuration`
  - Translation helper `i18nc(...)` (provided by KDE i18n runtime in QML context).
- **Integration role**: Entry-point for the settings dialog; without this file, `configGeneral.qml` would not be exposed in the plasmoid configuration UI.
- **Risks**:
  - `source: "configGeneral.qml"` is a string path contract; renames/moves can silently break settings page loading.
  - Relies on globally available i18n functions (`qmllint disable unqualified` hints reduced static safety).
- **Study notes**:
  - This file is intentionally minimal; most behavior and config key bindings live in `configGeneral.qml`.

### `sources/desktop/plasma-desktop/applets/pager/qml/configGeneral.qml`
- **Purpose**: Implements the “General” settings UI and binds widget options to plasmoid configuration keys.
- **Important symbols/config**:
  - Root: `KCM.SimpleKCM`.
  - Mode switch: `isActivityPager` (`Plasmoid.pluginName === "org.kde.plasma.activitypager"`).
  - Config-bound properties:
    - `cfg_displayedText`, `cfg_currentDesktopSelected` (int enums via radio buttons)
    - `cfg_showWindowOutlines`, `cfg_showWindowIcons`, `cfg_showOnlyCurrentScreen`, `cfg_wrapPage` (checkbox aliases)
    - `cfg_pagerLayout` (combobox index, activity pager only)
  - UI logic:
    - `showWindowIcons.enabled` depends on `showWindowOutlines.checked`.
    - Activity vs desktop wording is dynamically switched in labels/text.
- **Dependencies**:
  - `QtQuick`, `QtQuick.Controls`
  - `org.kde.kirigami`, `org.kde.plasma.plasmoid`, `org.kde.kcmutils`
- **Integration role**:
  - Defines the persisted config keys consumed by runtime logic in `main.qml` (`displayedText`, `showWindowOutlines`, `showWindowIcons`, `showOnlyCurrentScreen`, `wrapPage`, `pagerLayout`, `currentDesktopSelected`).
- **Risks**:
  - Integer enum coupling (`0/1/2`) is implicit; mismatches with runtime assumptions can cause wrong behavior.
  - Property aliasing to control state means control ID changes can break config binding.
- **Study notes**:
  - Treat this as the canonical config schema for this plasmoid’s QML layer.
  - Useful to map every `cfg_*` here to `Plasmoid.configuration.*` reads in `main.qml`.

### `sources/desktop/plasma-desktop/applets/pager/qml/main.qml`
- **Purpose**: Full runtime UI/interaction logic for virtual desktop/activity pager, including layout, navigation, tooltips, drag-and-drop window moving, and contextual actions.
- **Important symbols/config**:
  - Root: `PlasmoidItem`; mode flags `isActivityPager`, `vertical`.
  - Model: `PagerModel` (`pagerType`, `showDesktop`, `showOnlyCurrentScreen`, screen metadata, `refresh`, `changePage`, `moveWindow`, `addDesktop`, `removeDesktop`, `drop`).
  - Layout math:
    - `aspectRatio`, `effectiveRows`, `effectiveColumns`, scale factors for mapping real window geometry to miniature pager cells.
  - Config usage:
    - `wrapPage` for wheel navigation wraparound.
    - `showWindowOutlines` / `showWindowIcons` for window miniature rendering.
    - `displayedText` for label generation.
    - `currentDesktopSelected` mapped to `PagerModel.showDesktop`.
    - `pagerLayout` affects activity pager row/column strategy.
  - Interaction:
    - Wheel accumulates `wheelDelta` by 120-step normalization.
    - Desktop click/key activation switches page.
    - Window outline dragging reparents to root during drag, then `moveWindow(...)` on release.
    - Drag hover timer (`dragTimer`) triggers delayed desktop switching.
  - Accessibility:
    - `Accessible.name/description/role` on desktop hit targets.
  - Context menu actions:
    - Activity manager toggle, add/remove desktops, open relevant KCMs (Wayland/X11 split).
- **Dependencies**:
  - Qt: `QtQuick`, `QtQuick.Layouts`
  - KDE/Plasma: `org.kde.plasma.plasmoid`, `org.kde.plasma.core`, `org.kde.ksvg`, `org.kde.plasma.components`, `org.kde.draganddrop`, `org.kde.plasma.activityswitcher`, `org.kde.kirigami`, `org.kde.kcmutils`, `org.kde.config`
  - Applet module: `plasma.applet.org.kde.plasma.pager` (provides `PagerModel` and model roles)
- **Integration role**:
  - Primary bridge between plasmoid config, Plasma desktop/activity backends, and user interactions.
  - Encodes UX behavior that must remain consistent with KWin virtual desktop/activity semantics.
- **Risks**:
  - Heavy reliance on dynamic model roles (`Geometry`, `IsMinimized`, etc.); backend role changes break delegates at runtime.
  - Manual geometry scaling/reparenting in drag flow is complex and prone to edge-case desync/flicker.
  - Repeated `pagerModel.refresh()` after some actions is a correctness workaround; may hide lifecycle coupling/perf cost.
  - Tooltip rich text generation uses sanitization for window titles; correctness depends on sanitize coverage.
  - Layout calculations assume non-zero counts/sizes; guarded in places, but resizing/state transitions remain sensitive.
- **Study notes**:
  - Best entry points for behavior tracing: `onWheel`, `PagerModel` bindings, `WindowDelegate.onReleased`, `Plasmoid.contextualActions`.
  - For bug triage, verify config key mapping first, then `PagerModel` role availability, then drag/layout math.

