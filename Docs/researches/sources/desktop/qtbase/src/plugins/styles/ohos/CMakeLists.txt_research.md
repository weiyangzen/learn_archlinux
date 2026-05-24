# Research: sources/desktop/qtbase/src/plugins/styles/ohos/CMakeLists.txt

Source group: `group-014662-dfa114897785`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/plugins/styles/ohos/CMakeLists.txt`
- Purpose: Builds the `QOhosStylePlugin` Qt Widgets style plugin (`PLUGIN_TYPE styles`, output `qohosstyle`) and embeds style resources.
- Important symbols/config:
  - `qt_internal_add_plugin(QOhosStylePlugin ...)` with sources `main.cpp`, `qohosstyle.cpp`, `qohosstyle_p.h`.
  - Links `Qt::Core`, `Qt::Gui`, `Qt::WidgetsPrivate` (private API dependency).
  - `qt_internal_add_resource(... PREFIX "/" FILES resources/ic_gallery_material_select_checkbo.svg)`.
- Dependencies/integration role: Registers the OHOS style as a loadable Qt style plugin discoverable by style key.
- Risks:
  - Uses `Qt::WidgetsPrivate`, so internal Qt API changes can break build/runtime across versions.
  - Resource is configured in CMake while `ohos.qrc` also exists; duplication can drift.
- Study notes: This is generated from qmake (`ohos.pro`) and contains a note that `DISTFILES` (`ohosstyle.json`) was ignored by conversion.

## FILE: `sources/desktop/qtbase/src/plugins/styles/ohos/main.cpp`
- Purpose: Plugin entry point exposing style factory implementation.
- Important symbols/config:
  - `class QOhosStylePlugin : public QStylePlugin`.
  - `Q_PLUGIN_METADATA(IID "org.qt-project.Qt.QStyleFactoryInterface" FILE "ohosstyle.json")`.
  - `create(const QString &key)` returns `new QOhosStyle()` for key `"ohos"` (case-insensitive).
- Dependencies/integration role: Bridges Qt plugin loader to concrete style class in `qohosstyle_p.h`.
- Risks: Key mismatch between JSON and code would make plugin undiscoverable.
- Study notes: Minimal, canonical Qt style plugin pattern.

## FILE: `sources/desktop/qtbase/src/plugins/styles/ohos/ohos.qrc`
- Purpose: Legacy/alternate Qt resource collection file listing the checkbox SVG.
- Important symbols/config: Resource prefix `/`, file `resources/ic_gallery_material_select_checkbo.svg`.
- Dependencies/integration role: Intended to define `:/resources/...` path used by style painting code.
- Risks: In this build path, CMake adds resources directly; this `.qrc` may be redundant and can diverge.
- Study notes: Verify whether this file is still consumed anywhere or kept for qmake compatibility.

## FILE: `sources/desktop/qtbase/src/plugins/styles/ohos/ohosstyle.json`
- Purpose: Declares plugin style keys.
- Important symbols/config: `"Keys": ["ohos"]`.
- Dependencies/integration role: Consumed by `Q_PLUGIN_METADATA(... FILE "ohosstyle.json")`.
- Risks: Any rename here must stay aligned with `main.cpp` string check.
- Study notes: Single-key mapping; no extra metadata.

## FILE: `sources/desktop/qtbase/src/plugins/styles/ohos/qohosstyle.cpp`
- Purpose: Full OHOS visual style implementation for Qt Widgets, deriving from `QCommonStyle` and overriding painting/layout/metrics/hints/polish behavior.
- Important symbols/config:
  - Large constant set for sizing/radii/margins/alpha (`checkBoxOrRadioButton...`, `slider...`, `tab...`, etc.) defines style system.
  - Helpers for custom painting (`drawRoundedRect`, `drawEllipse`, `drawPolyline`, `roundedPathInRect`, etc.).
  - Core overrides:
    - `drawPrimitive`, `drawControl`, `drawComplexControl`
    - `subControlRect`, `subElementRect`
    - `sizeFromContents`, `pixelMetric`, `styleHint`
    - `polish`, `unpolish`, `standardPalette`
  - Uses private Qt APIs: `QGuiApplicationPrivate::platformTheme()`, `QPlatformTheme` palettes.
  - Uses embedded SVG (`:/resources/ic_gallery_material_select_checkbo.svg`) for checked checkbox mark.
- Dependencies/integration role:
  - Integrates deeply with Qt Widgets rendering pipeline across buttons, check/radio, menus, sliders, progress bars, spinbox, scrollbars, tabs, groupbox, combobox, titlebar, item views, tooltips, MDI.
  - Palette-driven behavior makes it theme-aware while forcing OHOS geometry/interaction conventions.
- Risks:
  - Private API reliance (`Qt::WidgetsPrivate`) increases breakage risk on Qt internals changes.
  - Per-paint SVG load in checkbox path can be a hotspot; caching would be safer.
  - `drawProgressBarContent` computes fraction with `(maximum - minimum)` denominator; potential divide-by-zero edge case.
  - Several geometry hacks depend on widget class names/parent types (`QExpandingLineEdit`, `QComboBoxListView`), which are brittle.
  - Extensive magic numbers may cause DPI/scaling inconsistencies if not validated across platforms.
- Study notes:
  - Best read path: `pixelMetric/styleHint` (policy) -> `subControlRect/subElementRect/sizeFromContents` (geometry) -> `draw*` overrides (rendering).
  - Pay attention to “HACK” comments; they explain intentional deviations from `QCommonStyle`.

## FILE: `sources/desktop/qtbase/src/plugins/styles/ohos/qohosstyle_p.h`
- Purpose: Class declaration for `QOhosStyle` with all overridden `QCommonStyle` extension points.
- Important symbols/config:
  - `class Q_WIDGETS_EXPORT QOhosStyle : public QCommonStyle`.
  - Declares full override surface for primitive/control/complex drawing, geometry, metrics, hints, polish, and palette.
  - `Q_DISABLE_COPY(QOhosStyle)`.
- Dependencies/integration role: Public internal contract between plugin factory (`main.cpp`) and implementation (`qohosstyle.cpp`).
- Risks: Header tracks a large override API; Qt signature changes can force broad maintenance.
- Study notes: Good index of behavior areas before diving into the large `.cpp` implementation.

