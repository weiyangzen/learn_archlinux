# Research: sources/desktop/qtbase/src/plugins/styles/mac/qmacstyle_mac.mm

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/qtbase/src/plugins/styles/mac/qmacstyle_mac.mm`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/qtbase/src/plugins/styles/mac/qmacstyle_mac.mm/chunk-648f104a2146-00001-of-00002_research.md` |
| 2 | 262144-306593 | `Docs/researches/chunks/sources/desktop/qtbase/src/plugins/styles/mac/qmacstyle_mac.mm/chunk-648f104a2146-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-648f104a2146-00001-of-00002`

## `sources/desktop/qtbase/src/plugins/styles/mac/qmacstyle_mac.mm` (Chunk 1/2)

### Purpose
Implements a large portion of Qt Widgets’ macOS native style engine (`QMacStyle`) by bridging Qt paint/style APIs to AppKit/CoreGraphics controls. This chunk covers control metrics, style hints, geometry/layout calculations, and much of primitive/control/complex-control rendering.

### Important symbols and configuration
- **Core classes**
  - `QMacStyle` (`QCommonStyle` subclass): overrides `pixelMetric`, `styleHint`, `drawPrimitive`, `drawControl`, `drawComplexControl`, `subElementRect`, icon helpers.
  - `QMacStylePrivate`: owns cached Cocoa controls/cells, focus-ring rendering, geometry helpers, NS graphics-context bridging.
  - `QMacStylePrivate::CocoaControl`: typed key (`type`, `size`) for cached native control instances + geometry/title margin helpers.
- **ObjC helper subclasses**
  - `QIndeterminateProgressIndicator`: reference-counted animator usage; hides/removes itself when idle.
  - `QVerticalSplitView`: forces vertical orientation semantics.
  - `QDarkNSBox`: custom dark-mode/group-box/tab-frame fallback rendering.
- **Feature/config gates**
  - `QT_CONFIG(...)` gates for `tabbar`, `tabwidget`, `scrollbar`, `wizard`, `mdiarea`, `accessibility`, etc.
  - `qt_apple_runningWithLiquidGlass()` toggles many Tahoe-era behavior paths.
  - Compile-time `QMAC_QAQUASTYLE_SIZE_CONSTRAIN` and env vars `QWIDGET_ALL_SMALL` / `QWIDGET_ALL_MINI`.
- **State/constants**
  - Extensive hard-coded Aqua/Tahoe geometry tables (`qt_mac_aqua_metrics`, default heights, shadow/focus margins, tab colors).
  - Static `scrollBars` registry and notification observer for `NSPreferredScrollerStyleDidChangeNotification`.

### Dependencies
- **Apple frameworks**
  - AppKit (`NSButton`, `NSSlider`, `NSScroller`, `NSProgressIndicator`, `NSWindow`, `NSGraphicsContext`, etc.).
  - CoreGraphics/CoreText for low-level drawing and menu checkmark text rendering.
- **Qt internals/public APIs**
  - Qt Widgets style system (`QStyleOption*`, `PrimitiveElement`, `ControlElement`, `ComplexControl`).
  - Private Qt headers (`qcore_mac_p`, `qstyleanimation_p`, `qmainwindowlayout_p`, `qtabbar_p`, `qmacstyle_p`), plus `QAppleIconEngine`.
- **Cross-layer glue**
  - `QMacCGContext` and explicit `setupNSGraphicsContext` / `restoreNSGraphicsContext` to mix QPainter and NS drawing safely.

### Integration role
- Acts as the macOS backend for widget styling, deciding:
  - native control choice (push/popup/pulldown/square/etc.),
  - size policy and frame/content rects,
  - platform behavior defaults (`styleHint`),
  - per-control painting path (Qt paint vs AppKit draw APIs),
  - OS-version/dark-mode-specific fallback/hacks.
- Coordinates animations for transient scrollbars and indeterminate progress bars through Qt style animations + Cocoa drawing.

### Risks and maintenance hotspots
- **High fragility from magic numbers**: many “as measured” offsets/margins for specific macOS versions/themes.
- **OS churn sensitivity**: repeated Liquid Glass/Tahoe branches suggest frequent breakage risk on new macOS releases.
- **Complex transform logic**: many manual `CGContext` rotations/flips/translations for vertical/RTL/inverted controls.
- **Cached native object state**: shared cached `NSView`/`NSCell` instances must be fully reset each draw to avoid state bleed.
- **Known technical debt called out inline**:
  - NSView positioning and backing-store mapping (`QTBUG-68023` comments),
  - tab/box clipping hacks,
  - focus ring approximations,
  - non-HIG hacks for sliders/ticks/sizegrip.
- **Partial-chunk caveat**: chunk ends mid-`drawComplexControl(CC_ToolButton)`; remaining logic may alter behavior assumptions.

### Study notes
- Follow-up in chunk 2 should confirm:
  - completion of `CC_ToolButton` path and any additional complex controls,
  - `subControlRect`/`sizeFromContents` behavior coupling with current metric tables,
  - whether cached Cocoa controls are consistently reconfigured before each paint.
- Good audit targets:
  - all `qt_apple_runningWithLiquidGlass()` branches,
  - comments marked `FIXME/TODO`,
  - paths that call private AppKit access (`qt_valueForPrivateKey`) or rely on deprecated behavior.

### Chunk 2: `chunk-648f104a2146-00002-of-00002`

### `sources/desktop/qtbase/src/plugins/styles/mac/qmacstyle_mac.mm` (chunk `648f104a2146-00002-of-00002`)
Note: this is a partial tail chunk, starting mid-function and covering style geometry/sizing/event logic.

**Purpose**
- Implements macOS-specific `QStyle` behavior for complex controls in `QMacStyle`, especially hit-testing, subcontrol geometry, widget content sizing, focus ring handling, and inter-control spacing.
- Bridges Qt style abstractions (`CC_*`, `SC_*`, `CT_*`) to Cocoa-native control metrics/rects.

**Important symbols / configuration**
- Core functions in this chunk:
  - `hitTestComplexControl(...)`
  - `subControlRect(...)`
  - `sizeFromContents(...)`
  - `drawItemText(...)`
  - `event(...)`
  - `layoutSpacing(...)`
- Frequent private helpers/types:
  - `QMacStylePrivate`, `cocoaControl(...)`, `cocoaCell(...)`
  - `effectiveAquaSizeConstrain(...)`, `aquaSizeConstrain(...)`
  - `QMacStylePrivate::CocoaControl`, control type enums (`Slider_*`, `Scroller_*`, window buttons, etc.)
- Compile-time gates:
  - `QT_CONFIG(dial|spinbox|tabwidget|tabbar|itemviews|graphicsview|combobox|accessibility)`
- Runtime branch:
  - `qt_apple_runningWithLiquidGlass()` alters tab/button sizing behavior.

**Dependencies**
- Qt widgets/style stack: `QCommonStyle`, `QStyleOption*`, `QStyleHelper`, `QApplication`, `QFocusFrame`, `QSizePolicy`.
- Cocoa/AppKit types: `NSSlider`, `NSSliderCell`, `NSScroller`, `NSStepperCell`, `NSButton`.
- Geometry interop heavily uses `QRectF::fromCGRect`, `toCGRect`, `visualRect`, RTL and upside-down corrections.

**Integration role**
- Central mapping layer from Qt logical controls to native mac geometry:
  - Slider/scrollbar hit tests and part rects (`knob`, `bar`, page areas).
  - Title bar button/label placement and spacing.
  - Combo box/group box/spin box/tool button sub-rect decomposition.
  - Content-size expansion rules for tabs, push buttons, combo boxes, menu items, item views, etc.
- Also handles focus-frame lifecycle via style `event()` and mac-specific mnemonic hiding in `drawItemText()`.

**Risks / fragility**
- Many hardcoded pixel constants and “guess/hack/FIXME” comments; potential regressions across macOS versions or font/control-size changes.
- Manual scrollbar hit-testing bypasses native `testPart:` due behavior mismatch; may drift if Cocoa behavior changes.
- Complex RTL/upsideDown and orientation transforms can produce subtle off-by-one or mirrored-geometry bugs.
- `LiquidGlass` special-casing suggests active adaptation to platform rendering changes; future OS updates are high-risk.
- Focus handling relies on dynamic widget discovery and `_q_spinbox_lineedit` property path.

**Study notes**
- Follow these first for deeper understanding:
  - `QMacStylePrivate::cocoaControl`, `adjustedControlFrame`, `combobox*Bounds`, `windowButtonCocoaControl`.
  - `setupSlider(...)` and `setupScroller(...)` (critical for rect correctness before Cocoa queries).
- Audit constants clustered around:
  - Tab heights, push-button width offsets, group-box label/checkbox offsets, spinbox stepper translations.
- Good test matrix areas:
  - RTL, vertical tabs/sliders, editable vs non-editable combo boxes, mini/small/large Aqua sizes, LiquidGlass on/off.
