# Research: sources/desktop/qtbase/src/widgets/styles/qcommonstylepixmaps_p.h

Source group: `group-014849-43ab1e3aca0d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/widgets/styles/qcommonstyle.h`

- **Purpose**: Public base style class (`QCommonStyle`) for Qt Widgets, implementing the `QStyle` interface with common/default behavior.
- **Important symbols/config**:
  - `QCommonStyle : public QStyle`
  - Full override surface for rendering/layout (`drawPrimitive`, `drawControl`, `drawComplexControl`, `subElementRect`, `subControlRect`, `pixelMetric`, `styleHint`, `standardIcon`, `standardPixmap`, etc.)
  - Lifecycle hooks: `polish/unpolish` for `QPalette`, `QApplication`, and `QWidget`.
  - PIMPL via `QCommonStylePrivate`, copy disabled.
- **Dependencies**: `qstyle.h`, widgets global export macros, QObject meta-object system.
- **Integration role**: Core extension point for concrete styles (e.g., Fusion) and proxy styles; central dispatch for widget painting and metrics.
- **Risks**: Any override regression affects broad widget rendering consistency; virtual surface is large and tightly coupled to style-option correctness.
- **Study notes**: Use this as the “public contract map”; then inspect `_p.h` and concrete style implementations for behavior.

## `sources/desktop/qtbase/src/widgets/styles/qcommonstyle_p.h`

- **Purpose**: Private implementation class backing `QCommonStyle`; non-API internal helpers and caches.
- **Important symbols/config**:
  - `QCommonStylePrivate : QStylePrivate`
  - Text/layout helpers: `calculateElidedText`, item-view layout/draw helpers (`viewItemLayout`, `viewItemDrawText`, `viewItemSize`) under `QT_CONFIG(itemviews)`.
  - Optional animation store (`QHash<const QObject*, QStyleAnimation*>`) under `QT_CONFIG(animation)`.
  - Theme icon sourcing methods: Windows/macOS/application/resource theme fallbacks.
  - `rtl()` helper resolves direction using option or app global.
- **Dependencies**: Private Qt headers (`qstyle_p.h`, `qguiapplication_p.h`, `qstyleanimation_p.h`), config guards for optional modules.
- **Integration role**: Centralizes reusable rendering logic, caching, and theme/icon lookup for all `QCommonStyle`-derived styles.
- **Risks**: Private API instability by design; cache-validity checks are strict and can miss subtle state changes if fields evolve.
- **Study notes**: Important for understanding performance and feature-guarded behavior paths (`itemviews`, `animation`, `toolbutton`, `tabbar`).

## `sources/desktop/qtbase/src/widgets/styles/qcommonstylepixmaps_p.h`

- **Purpose**: Internal static XPM asset table for classic/common style pixmaps and indicators.
- **Important symbols/config**:
  - Guarded by `#ifndef QT_NO_IMAGEFORMAT_XPM`.
  - Large set of `static const char * const ..._xpm[]` (title/menu/window controls, dialog icons, warning/info/question, etc.).
  - Comment notes SVG originals under `styles/images`.
- **Dependencies**: XPM image format support; consumed by style code that builds pixmaps/icons.
- **Integration role**: Fallback/embedded raster resources for style drawing without external runtime file dependencies.
- **Risks**: Visual aging/scaling artifacts on modern HiDPI; manual pixel assets are harder to evolve consistently.
- **Study notes**: Mostly data, not logic; useful when tracing legacy icon appearance mismatches.

## `sources/desktop/qtbase/src/widgets/styles/qdrawutil.cpp`

- **Purpose**: Implementation of low-level widget drawing utilities (`qDrawShade*`, `qDrawWin*`, `qDrawPlain*`, `qDrawBorderPixmap`).
- **Important symbols/config**:
  - Defensive parameter validation with `qWarning` on invalid geometry/widths.
  - HiDPI handling via `QStyleHelper::getDpr`, coordinate scaling, and half-pixel translation.
  - `QPainterStateGuard` used widely to preserve painter state.
  - `qDrawBorderPixmap` implements 9-slice-like drawing with `QTileRules` (`StretchTile`, `RepeatTile`, `RoundTile`) and opaque/translucent fragment batching.
  - Antialiasing toggled off in specific transformed non-OpenGL paths for correctness/perf.
- **Dependencies**: `QPainter`, `QPalette`, `QStyleHelper`, paint engine internals, var-length arrays, margins/tile rules from header.
- **Integration role**: Shared primitive drawing backend used by styles and widgets; especially important for frame/panel rendering and border-image behavior.
- **Risks**:
  - Pixel-perfect math is sensitive to DPR/transforms.
  - Repeat-tile edge handling adjusts last fragment size; off-by-one errors here can cause seams.
  - Utility functions intentionally ignore active `QStyle` policy (documented warning), so misuse can break style consistency.
- **Study notes**: If visual artifacts appear, inspect DPR branches + translated coordinates first; then tile-fragment width/height corrections for repeats.

## `sources/desktop/qtbase/src/widgets/styles/qdrawutil.h`

- **Purpose**: Public declarations for Qt Widgets drawing utility functions and border-pixmap tiling support.
- **Important symbols/config**:
  - API for shaded, Windows-style, plain, and rounded-rect frame primitives.
  - `QTileRules` struct (horizontal/vertical `Qt::TileRule`).
  - Internal `QDrawBorderPixmap::DrawingHint` flags for opacity optimization.
  - Overloads for point/rect convenience and default arguments.
- **Dependencies**: Core/Gui types (`QMargins`, `QPixmap`, `Qt::TileRule`) and forward-declared painter/palette/geometry classes.
- **Integration role**: Stable callable utility layer used by style implementations and custom widget paint code.
- **Risks**: API encourages manual drawing paths that may diverge from current style conventions if used directly.
- **Study notes**: Pair with `qdrawutil.cpp` for exact rendering semantics (especially rounded rect and border-pixmap behavior).

## `sources/desktop/qtbase/src/widgets/styles/qfusionstyle.cpp`

- **Purpose**: Main implementation of Fusion style (`QFusionStyle`) painting, metrics, hints, geometry, icons, and polish/unpolish behavior.
- **Important symbols/config**:
  - Compiled under `QT_CONFIG(style_fusion) || defined(QT_PLUGIN)`.
  - Extensive overrides: `drawPrimitive`, `drawControl`, `drawComplexControl`, `pixelMetric`, `sizeFromContents`, `subControlRect`, `subElementRect`, `styleHint`, icon/pixmap providers.
  - Uses cached painting (`QCachedPainter`, `QPixmapCache`) and helper routines (`qt_fusion_gradient`, `qt_fusion_draw_arrow`, `qt_fusion_draw_mdibutton`).
  - High-contrast and color-scheme awareness (`QGuiApplicationPrivate::platformTheme()`).
  - Animation integration for indeterminate progress bars via `QStyleAnimation`.
  - Many feature guards (`QT_CONFIG(...)`) for optional widgets.
- **Dependencies**: `QCommonStyle` private/public internals, many widget option types, `qdrawutil`, private helper headers (`qstylehelper_p.h`, `qapplication_p.h`, `qwidget_p.h`), platform theme APIs.
- **Integration role**: Cross-platform default-looking custom style not bound to OS-native theme; central rendering path when Fusion is active.
- **Risks**:
  - Very broad and branch-heavy paint logic; regressions can be subtle and widget-specific.
  - Private API reliance (`_p` headers, platform theme internals) increases maintenance sensitivity.
  - HiDPI + antialiasing + half-pixel translations can cause edge artifacts if changed carelessly.
- **Study notes**: Best studied by feature slice (buttons, menus, sliders, scrollbars, titlebar) and by override class (`drawPrimitive` vs `drawControl` vs `drawComplexControl`).

## `sources/desktop/qtbase/src/widgets/styles/qfusionstyle_p.h`

- **Purpose**: Private (non-public API) class declaration for `QFusionStyle`.
- **Important symbols/config**:
  - Inherits `QCommonStyle`; declares full override surface for painting, metrics, hints, subcontrol geometry, icons, polish.
  - Adds internal helpers `isHighContrast()` and `colorScheme()`.
  - Protected ctor accepts `QFusionStylePrivate &` for PIMPL wiring.
- **Dependencies**: `qcommonstyle.h`, private widgets global header; guarded by `QT_CONFIG(style_fusion)`.
- **Integration role**: Interface boundary between consumers of Fusion style object and its implementation in `.cpp`.
- **Risks**: Marked non-API; signature changes possible across Qt versions.
- **Study notes**: Use as a quick checklist of everything Fusion customizes vs inherited common behavior.

## `sources/desktop/qtbase/src/widgets/styles/qfusionstyle_p_p.h`

- **Purpose**: Private-private implementation details for Fusion (`QFusionStylePrivate`), mainly color policy/constants.
- **Important symbols/config**:
  - Inherits `QCommonStylePrivate`; sets `animationFps` in ctor (in `.cpp`).
  - Defines reusable colors (`lightShade`, `darkShade`, `topShadow`, `innerContrastLine`).
  - Color derivation helpers: `highlight`, `highlightedText`, `outline`, `highlightedOutline`, `tabFrameColor`, `buttonColor`.
  - macOS special-case logic for system palette highlight matching.
  - Menu layout constants (`menuItemHMargin`, `menuArrowHMargin`, `menuRightBorder`, `menuCheckMarkWidth`).
  - Reads platform `colorScheme` and `contrastPreference`.
- **Dependencies**: `qcommonstyle_p.h`, platform theme/private GUI application headers.
- **Integration role**: Central style palette heuristics and constants used across Fusion rendering methods.
- **Risks**: Heuristic color math may produce low contrast in edge palettes/themes; relies on private platform-theme behavior.
- **Study notes**: Key file for visual tuning and accessibility behavior; inspect first when changing Fusion’s global look.

