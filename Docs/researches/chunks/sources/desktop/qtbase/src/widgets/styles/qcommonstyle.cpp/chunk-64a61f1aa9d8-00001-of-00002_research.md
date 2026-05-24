## `sources/desktop/qtbase/src/widgets/styles/qcommonstyle.cpp` (chunk `0-262144`, partial)

### Purpose
`QCommonStyle` is the core fallback style implementation for Qt Widgets. This chunk shows most of the rendering/layout policy for common controls (buttons, tabs, item views, scrollbars, spin boxes, title bars, etc.), plus default metrics/hints and standard icon lookup logic.

### Important symbols and configuration
- Core overrides:
  - `drawPrimitive(...)`
  - `drawControl(...)`
  - `drawComplexControl(...)`
  - `subElementRect(...)`
  - `subControlRect(...)`
  - `hitTestComplexControl(...)`
  - `pixelMetric(...)`
  - `sizeFromContents(...)`
  - `styleHint(...)`
  - `standardPixmap(...)`
- Private helpers:
  - Text/layout: `viewItemTextLayout`, `calculateElidedText`, `viewItemSize`, `viewItemDrawText`, `viewItemLayout`, `toolButtonElideText`, `tabLayout`
  - Animation registry: `animation`, `startAnimation`, `stopAnimation`, `removeAnimation`
  - Icon sources: `iconFromWindowsTheme`, `iconFromApplicationTheme`, `iconFromMacTheme`, `iconFromResourceTheme`
- Build-time feature gates heavily partition behavior:
  - `QT_CONFIG(itemviews|tabbar|toolbutton|progressbar|spinbox|slider|scrollbar|dockwidget|groupbox|combobox|dial|mdiarea|...)`
- Logging:
  - `Q_STATIC_LOGGING_CATEGORY(lcCommonStyle, "qt.widgets.commonstyle")`

### Dependencies
- Qt Widgets/Gui primitives (`QStyleOption*`, `QPainter`, `QPalette`, `QIcon`, `QPixmapCache`, `QTextLayout`, etc.).
- Platform/theme internals:
  - `QGuiApplicationPrivate::platformTheme()`
  - `QPlatformTheme` hints
  - `QStyleHelper` for DPI/scaling/utilities.
- Private headers (`qcommonstyle_p.h`, `qstylehelper_p.h`, `qstyleanimation_p.h`, etc.) indicate tight coupling with Qt internals.

### Integration role
- Acts as the shared default implementation under many concrete styles.
- Uses `proxy()->...` extensively, so derived/proxy styles can override pieces while reusing common behavior.
- Centralizes cross-platform fallback behavior when native/theme icons or hints are unavailable.

### Risks and maintenance concerns
- Very large switch-based rendering logic increases regression risk when changing enum handling.
- Many hardcoded constants (`+4`, `16`, margins/shifts) can cause subtle visual drift across DPI/themes.
- `QT_CONFIG` fragmentation can hide untested paths per platform/build profile.
- High-DPI, RTL, and text-elision paths are complex and easy to break (especially item views/tabs/toolbuttons).
- Cached item-view layout state (`cachedOption`, rect caches) and pixmap cache keying need careful invalidation assumptions.
- This chunk is truncated mid-`iconFromResourceTheme` (`SP_TabCloseButton` branch), so icon mapping coverage is incomplete in this view.

### Study notes
- Read by concern, not top-to-bottom:
  1. Geometry: `subElementRect` / `subControlRect`
  2. Painting: `drawPrimitive` / `drawControl` / `drawComplexControl`
  3. Sizing policy: `pixelMetric` / `sizeFromContents` / `styleHint`
  4. Icon resolution chain: platform -> app theme -> mac theme -> resource -> XPM fallback
- Track common patterns:
  - `qstyleoption_cast` type narrowing
  - `visualRect`/`visualAlignment` for RTL safety
  - `QStyleHelper::getDpr` for device-pixel-aware pixmaps
  - `State_*` flag combinations driving pressed/selected/focus rendering.
