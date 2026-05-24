# Research: sources/desktop/qtbase/src/plugins/styles/mac/qmacstyle_mac_p_p.h

Source group: `group-014659-0f3e3d9d0d33`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/plugins/styles/mac/CMakeLists.txt`
- **Purpose**: Declares and builds the macOS Qt Widgets style plugin target `QMacStylePlugin` (`qmacstyle` binary) under plugin type `styles`.
- **Important symbols/config**:
  - `qt_internal_add_plugin(QMacStylePlugin ...)`
  - `OUTPUT_NAME qmacstyle`
  - `PLUGIN_TYPE styles`
  - Sources: `main.mm`, `qmacstyle_mac.mm`, private headers
  - Links: `${FWAppKit}`, `Qt::Core`, `Qt::Gui`, `Qt::WidgetsPrivate`
  - `DISABLE_PRECOMPILE_HEADERS ON` for this target.
- **Dependencies**: macOS AppKit framework + Qt Widgets private internals.
- **Integration role**: Build-system registration point that makes the style loadable by Qt’s style plugin infrastructure.
- **Risks**:
  - Reliance on `Qt::WidgetsPrivate` and private headers increases break risk across Qt internals/version shifts.
  - PCH disabled may affect compile-time performance.
- **Study notes**: Pair with plugin metadata (`main.mm` + `macstyle.json`) to confirm runtime key/name resolution.

### `sources/desktop/qtbase/src/plugins/styles/mac/macstyle.json`
- **Purpose**: Declares style factory key(s) exposed by plugin metadata.
- **Important symbols/config**:
  - `"Keys": ["macOS"]`
- **Dependencies**: Consumed by `Q_PLUGIN_METADATA(... FILE "macstyle.json")` in `main.mm`.
- **Integration role**: Enables Qt style discovery by key through `QStyleFactory`/plugin loader.
- **Risks**:
  - Key mismatch risk if code-side key comparison diverges.
- **Study notes**: `main.mm` compares case-insensitively with `"macos"`, so `"macOS"` remains compatible.

### `sources/desktop/qtbase/src/plugins/styles/mac/main.mm`
- **Purpose**: Implements plugin entry class and style instantiation dispatch.
- **Important symbols/config**:
  - Class `QMacStylePlugin : QStylePlugin`
  - `Q_PLUGIN_METADATA(IID "org.qt-project.Qt.QStyleFactoryInterface" FILE "macstyle.json")`
  - `QStyle *create(const QString &key)` checks `key == "macos"` (case-insensitive)
  - Uses `QMacAutoReleasePool` for ObjC autorelease management inside factory call
  - Returns `QMacStyle::create()` or `0`.
- **Dependencies**:
  - `QtWidgets/qstyleplugin.h`
  - `qmacstyle_mac_p.h` (private style class)
  - `QtCore/private/qcore_mac_p.h` (mac-specific Qt core internals).
- **Integration role**: Runtime bridge from Qt plugin loader to concrete `QMacStyle`.
- **Risks**:
  - Private mac/core headers indicate non-public API coupling.
  - Returning raw pointer/`0` follows Qt plugin conventions but depends on caller ownership expectations.
- **Study notes**: Verify where `QMacStyle::create()` is defined (`qmacstyle_mac.mm`) for lifetime and initialization behavior.

### `sources/desktop/qtbase/src/plugins/styles/mac/qmacstyle_mac_p.h`
- **Purpose**: Private declaration of `QMacStyle` (macOS `QCommonStyle` specialization) public-to-plugin/internal interface.
- **Important symbols/config**:
  - Class `QMacStyle : QCommonStyle` with wide override surface:
    - Painting/layout metrics: `drawPrimitive`, `drawControl`, `drawComplexControl`, `pixelMetric`, `sizeFromContents`, etc.
    - Behavior/style hints/icons/palette: `styleHint`, `standardPixmap`, `standardIcon`, `standardPalette`
    - Lifecycle/event hooks: `polish/unpolish` (widget/app/palette), `event`, `layoutSpacing`
  - Factory: `static QMacStyle *create();`
  - PIMPL controls: `Q_DECLARE_PRIVATE(QMacStyle)`, copy/move disabled.
- **Dependencies**: Qt Widgets public + private global header.
- **Integration role**: Core style class contract used by plugin factory and implemented in platform-specific source.
- **Risks**:
  - Explicitly marked non-API/private; no stability guarantees.
  - Broad virtual override surface raises regression risk in rendering consistency/accessibility if changed.
- **Study notes**: Cross-check with `qmacstyle_mac_p_p.h` for internal state/cache mechanisms driving these overrides.

### `sources/desktop/qtbase/src/plugins/styles/mac/qmacstyle_mac_p_p.h`
- **Purpose**: Deep private implementation header for mac style internals (`QMacStylePrivate`), Cocoa mapping, geometry, rendering helpers, and caches.
- **Important symbols/config**:
  - Internal macros: `CT1/CT2` (packed control-type keys), `SIZE`, `return_SIZE`.
  - `QMacStylePrivate` enums:
    - `Direction` (`North/South/East/West`)
    - `CocoaControlType` mapping Qt controls to Cocoa concepts (buttons, combobox, slider, scrollbar, split view, etc.)
    - `Animates` (`AquaPushButton`, `AquaProgressBar`, etc.), with fixed `animateSpeed() = 33`.
  - `CocoaControl` struct:
    - Type/size pairing, equality, frame/title margin helpers, NS button style resolver.
  - Cocoa bridge helpers:
    - `cocoaControl`, `cocoaCell`, NS graphics context setup/restore, coordinate transforms
    - Rendering helpers (`drawNSViewInRect`, `drawProgressBar`, `drawFocusRing`, etc.)
  - State/caches:
    - `QHash<CocoaControl, NSView*>`, `QHash<CocoaControl, NSCell*>`
    - `backingStoreNSView`, `focusWidget`, `autoDefaultButton`, static `scrollBars`
    - `std::optional<QFont> smallSystemFont`.
- **Dependencies**:
  - Heavy QtCore/Gui/Widgets (including many feature-gated widget headers)
  - Qt private APIs (`qapplication_p.h`, `qcommonstyle_p.h`, `qstylehelper_p.h`, `qpainter_p.h`)
  - Cocoa/CoreGraphics forward declarations (`NSView`, `NSCell`, `CGContextRef`).
- **Integration role**: Central adaptation layer translating Qt style requests into native-looking macOS painting/metrics and control behavior.
- **Risks**:
  - High coupling to private Qt internals and Apple UI primitives; fragile across Qt/macOS updates.
  - Pointer caches to Cocoa objects (`NSView*`, `NSCell*`) can be lifetime-sensitive.
  - Feature-gated includes imply behavior matrix varies by Qt build config.
- **Study notes**:
  - Implementation file is required to confirm ownership/thread assumptions for Cocoa caches.
  - `AHIG` comment indicates design intent alignment with Apple HIG; useful when validating visual/UX parity.

