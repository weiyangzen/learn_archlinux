## `sources/desktop/qtbase/src/widgets/styles/qcommonstyle.cpp` (chunk `262144-267438`)

### Purpose
This chunk covers the tail of `QCommonStyle`’s icon pipeline and lifecycle hooks:
- Resolving standard icons through multiple theme/resource fallbacks.
- Generating derived icon pixmaps for `Disabled`/`Selected` states.
- Basic style spacing/polish/unpolish behavior and cache cleanup.

### Important symbols and configuration
- `QCommonStyle::standardIcon(...)`
  - Fallback order:
    1. `iconFromWindowsTheme`
    2. `iconFromApplicationTheme`
    3. `iconFromMacTheme`
    4. `iconFromResourceTheme`
    5. XPM fallback (`SP_TitleBarMenuButton`) when `QT_NO_IMAGEFORMAT_XPM` is not set
    6. `proxy()->standardPixmap(...)` as final fallback
- `QT_NO_IMAGEFORMAT_PNG` / `QT_NO_IMAGEFORMAT_XPM`
  - Compile-time gates for PNG/XPM-based icon sources.
- `qt_intensity(uint r, uint g, uint b)`
  - Weighted luminance helper (`30/59/11` style weights).
- `QCommonStyle::generatedIconPixmap(...)`
  - `QIcon::Disabled`: converts to ARGB32 and remaps colors via a palette-derived lookup table.
  - `QIcon::Selected`: overlays `QPalette::Highlight` at alpha `0.3` using `CompositionMode_SourceAtop`.
  - `Active`/`Normal`: unchanged.
- `QCommonStyle::layoutSpacing(...)` returns `-1` (defer/default behavior).
- `polish(QPalette&)` calls `QCachedPainter::cleanupPixmapCache()`.
- `unpolish(QApplication*)` clears `d->tabBarcloseButtonIcon`.

### Dependencies
- Qt GUI/widgets primitives: `QIcon`, `QPixmap`, `QImage`, `QPainter`, `QPalette`, `QStyleOption`, `QWidget`, `QApplication`.
- Private style internals via `Q_D(const QCommonStyle)` and style proxy mechanism.
- Resource/theme icon loaders defined elsewhere in this file/class private impl.
- Included MOC output: `moc_qcommonstyle.cpp`.

### Integration role
- Acts as central default style behavior for icon retrieval and icon-state rendering in Qt Widgets.
- Ensures platform/application/resource themes are tried before generic pixmap fallback.
- Provides consistent disabled/selected icon appearance tied to current palette, affecting broad widget UI rendering.

### Risks / edge cases
- `generatedIconPixmap` dereferences `opt` (`opt->palette`) with no null-check; callers must provide valid `QStyleOption`.
- Disabled-icon recoloring uses legacy heuristic constants (`191`, `91`, `51`, `130`), which may produce uneven contrast under unusual palettes.
- Color remap loops are per-pixel and may be costly on large icons if uncached/repeated.
- Compile-time image-format exclusions can reduce icon fidelity/availability depending on build flags.

### Study notes
- If researching icon behavior regressions, start from `standardIcon` fallback order and build flags (`QT_NO_IMAGEFORMAT_*`).
- For appearance issues in disabled/selected states, inspect `generatedIconPixmap` palette math and composition mode.
- Cache/lifecycle interactions: `polish(QPalette&)` cache cleanup and `unpolish(QApplication*)` icon reset can explain theme-switch artifacts.
