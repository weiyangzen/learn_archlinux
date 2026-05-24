# Research: sources/desktop/qtbase/src/plugins/styles/android/qandroidstyle_p.h

Source group: `group-014658-fc81dbfd84e8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/desktop/qtbase/src/plugins/styles/android/CMakeLists.txt](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/plugins/styles/android/CMakeLists.txt)
- **Purpose**: Builds the Android widgets style plugin (`QAndroidStylePlugin`) as a Qt `styles` plugin with output name `qandroidstyle`.
- **Important symbols/configuration**: `qt_internal_add_plugin`, `PLUGIN_TYPE styles`, sources (`main.cpp`, `qandroidstyle.cpp`, `qandroidstyle_p.h`), link deps (`Qt::Core`, `Qt::Gui`, `Qt::WidgetsPrivate`).
- **Dependencies**: Private Qt Widgets API (`Qt::WidgetsPrivate`) indicates internal/non-stable interfaces.
- **Integration role**: Registers this module into Qt’s style plugin loading pipeline.
- **Risks**: Private module dependency can break across Qt internal refactors.
- **Study notes**: Use this file to confirm build-time wiring and binary/plugin naming when debugging plugin discovery.

### [sources/desktop/qtbase/src/plugins/styles/android/androidstyle.json](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/plugins/styles/android/androidstyle.json)
- **Purpose**: Declares plugin key(s) exposed via metadata.
- **Important symbols/configuration**: `"Keys": ["android"]`.
- **Dependencies**: Consumed by `Q_PLUGIN_METADATA(... FILE "androidstyle.json")` in plugin class.
- **Integration role**: Enables `QStyleFactory` lookup by style name `android`.
- **Risks**: Key mismatch would make runtime style selection fail silently/fallback.
- **Study notes**: First file to check if `-style android` is not recognized.

### [sources/desktop/qtbase/src/plugins/styles/android/main.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/plugins/styles/android/main.cpp)
- **Purpose**: Implements plugin entry class and style factory method.
- **Important symbols/configuration**: `QAndroidStylePlugin : QStylePlugin`, `Q_PLUGIN_METADATA(IID "org.qt-project.Qt.QStyleFactoryInterface" FILE "androidstyle.json")`, `create(const QString &key)`.
- **Dependencies**: Qt plugin system + `QAndroidStyle` private implementation.
- **Integration role**: Instantiates `QAndroidStyle` when requested key equals `"android"` (case-insensitive).
- **Risks**: Returns raw pointer ownership to Qt style factory; relies on correct lifecycle handling externally.
- **Study notes**: Minimal gatekeeper; behavior issues are almost entirely in `qandroidstyle.cpp`.

### [sources/desktop/qtbase/src/plugins/styles/android/qandroidstyle.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/plugins/styles/android/qandroidstyle.cpp)
- **Purpose**: Full Android-like `QFusionStyle` derivative for Qt Widgets, including drawing, sizing, hit-testing, and Android drawable/state emulation.
- **Important symbols/configuration**:
- `QAndroidStyle` constructor pulls platform-native resources: `"AndroidStandardPalette"`, `"AndroidQWidgetFonts"`, `"AndroidStyleData"`.
- `qtControl(...)` overloads map Qt elements (`ControlElement`, `PrimitiveElement`, etc.) to internal `ItemType`.
- Drawable hierarchy: `AndroidDrawable` + concrete `Color/Image/9Patch/Gradient/Clip/State/Layer`.
- Control hierarchy: `AndroidControl`, `AndroidCompoundButtonControl`, `AndroidProgressBarControl`, `AndroidSeekBarControl`, `AndroidSpinnerControl`.
- Overrides many style hooks: `drawPrimitive`, `drawControl`, `drawComplexControl`, `subElementRect`, `subControlRect`, `pixelMetric`, `sizeFromContents`, `styleHint`, `polish`.
- **Dependencies**:
- Qt Widgets painting/layout APIs (`QStyleOption*`, `QPainter`, `QFusionStyle`).
- Qt platform abstraction (`QPlatformNativeInterface`) for Android-fed theme JSON/fonts/palette.
- `QPixmapCache`, `QJsonObject`/`QVariantMap` for runtime style data.
- **Integration role**: Bridges Android theme/resource semantics into Qt Widgets rendering so desktop-side Qt widget controls mimic Android visual behavior.
- **Risks**:
- Heavy `reinterpret_cast` from native resources; wrong type/lifetime can crash.
- Multiple raw-pointer ownership trees; correctness depends on all parse paths setting members safely.
- Potential divide-by-zero in progress/slider fractions when `maximum == minimum`.
- `AndroidProgressBarControl::sizeFromContents` computes `sz` but returns `contentsSize` (likely logic bug/oversight).
- `alloca` in 9-patch draw path scales with div count; malformed style data could stress stack.
- Many nullable drawable paths; some call sites assume non-null children.
- **Study notes**:
- For rendering bugs, start at `qtControl(...)` mapping, then inspect parsed `AndroidStyleData`.
- For size/layout bugs, follow `subElementRect`/`sizeFromContents` overrides per control subtype.
- For progress/slider visuals, inspect `Layer`/`Clip` factor logic and orientation handling.

### [sources/desktop/qtbase/src/plugins/styles/android/qandroidstyle_p.h](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/plugins/styles/android/qandroidstyle_p.h)
- **Purpose**: Private declaration of Android style engine and all drawable/control helper types.
- **Important symbols/configuration**:
- Explicit private-header warning: not stable API.
- `QAndroidStyle` public override surface for Qt style system.
- `ItemType` enum (Qt↔Android control taxonomy).
- Drawable/control class declarations and factory (`AndroidDrawable::fromMap`).
- Internal storage: `AndroidControlsHash`, `m_standardPalette`, `m_checkBoxControl`.
- **Dependencies**: `QtWidgets/private/qfusionstyle_p.h`, other private widget globals; Qt Core containers/types.
- **Integration role**: Defines internal contract implemented in `qandroidstyle.cpp`; consumed by plugin entry and possibly internal style factory paths.
- **Risks**: Private ABI/API churn across Qt versions; downstream code must not depend on this header as stable interface.
- **Study notes**: Best high-level map of architecture before stepping through implementation; use it to locate which subclass handles each drawable/control behavior.

