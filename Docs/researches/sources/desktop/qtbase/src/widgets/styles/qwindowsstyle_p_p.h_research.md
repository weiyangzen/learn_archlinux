# Research: sources/desktop/qtbase/src/widgets/styles/qwindowsstyle_p_p.h

Source group: `group-014852-4a9420eaf69e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/widgets/styles/qwindowsstyle_p.h`

**Purpose**  
Declares the private/internal `QWindowsStyle` class (Windows-themed widget style) as a `QCommonStyle` subclass. It defines the style-facing API overrides used by Qt Widgets rendering/layout logic.

**Important symbols / configuration**  
- `#if QT_CONFIG(style_windows)`: whole class exists only when Windows style support is enabled at build time.  
- `class QWindowsStyle : public QCommonStyle`: main style object.  
- Full override surface for style behavior:
  - lifecycle/theme setup: `polish(...)`, `unpolish(...)`
  - painting: `drawPrimitive`, `drawControl`, `drawComplexControl`
  - geometry/sizing: `subElementRect`, `sizeFromContents`
  - metrics/hints/assets: `pixelMetric`, `styleHint`, `standardPixmap`, `standardIcon`
- D-pointer/private pattern:
  - forward decl `QWindowsStylePrivate`
  - protected ctor `QWindowsStyle(QWindowsStylePrivate &dd)`
  - `Q_DECLARE_PRIVATE(QWindowsStyle)`, copy/move disabled.

**Dependencies**  
- Internal widgets global header: `<QtWidgets/private/qtwidgetsglobal_p.h>`  
- Public style base: `<QtWidgets/qcommonstyle.h>`  
- Qt object system (`Q_OBJECT`) and style enums/types from Qt Widgets.

**Integration role**  
Acts as the Windows style plug-in point for widget look-and-feel. Qt’s style engine calls these overrides during painting, metric lookup, control layout, and app/widget polish phases.

**Risks / caveats**  
- Explicitly marked non-public API; unstable across Qt versions.  
- Wide override surface means regressions in rendering/metrics can impact many widgets.  
- Guarded by `QT_CONFIG(style_windows)`: feature absence changes behavior at compile time.

**Study notes**  
- Start from this header to map virtual entry points, then inspect corresponding `.cpp` implementation for control-by-control behavior.  
- Track interactions with `QWindowsStylePrivate` to understand stateful behavior and platform metric sourcing.

---

## FILE: `sources/desktop/qtbase/src/widgets/styles/qwindowsstyle_p_p.h`

**Purpose**  
Declares `QWindowsStylePrivate`, the private implementation/state holder for `QWindowsStyle`, including Windows-specific metrics helpers, Alt-key tracking, and cached caption colors.

**Important symbols / configuration**  
- `#if QT_CONFIG(style_windows)`: private class compiled only with Windows style support.  
- `class QWindowsStylePrivate : public QCommonStylePrivate` with `Q_DECLARE_PUBLIC(QWindowsStyle)`.  
- Metric helpers:
  - `pixelMetricFromSystemDp(...)`
  - `fixedPixelMetric(...)`
  - `nativeMetricScaleFactor(...)`
  - `InvalidMetric = -23576` sentinel.
- Input/state tracking:
  - `bool alt_down`
  - `QList<const QWidget *> seenAlt`
  - `hasSeenAlt(...)`, `altDown()`
- Cached colors for active/inactive caption/gradient caption text/background.
- Internal constants for menu/checkmark layout (`windowsItemFrame`, `windowsSepHeight`, etc.).

**Dependencies**  
- Internal headers: `qtwidgetsglobal_p.h`, `qcommonstyle_p.h`, `qwindowsstyle_p.h`  
- Qt container: `<qlist.h>`  
- Uses `QStyle::PixelMetric`, `QStyleOption`, `QWidget`, `QColor`.

**Integration role**  
Supplies non-public state and helper logic used by `QWindowsStyle` implementation for DPI-aware metrics, menu geometry constants, and keyboard/UI state decisions.

**Risks / caveats**  
- Private header intended for selected Qt internals (`qapplication_*.cpp`, `qwidget*.cpp`, `qfiledialog.cpp`); not ABI/API-stable.  
- Hardcoded numeric constants may diverge from modern platform UX expectations if not updated.  
- Sentinel/metric fallback paths need careful handling to avoid invalid sizing.  
- File ends with an extra trailing `;` after `#endif`; harmless but stylistically unusual.

**Study notes**  
- Correlate static metric helpers with callers in style implementation to see fallback order (system DPI vs fixed metrics).  
- Review how `alt_down`/`seenAlt` are updated via event flow to understand mnemonic/keyboard-UI behavior.

