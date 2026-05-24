## `sources/desktop/qtbase/src/widgets/styles/qstylesheetstyle.cpp` (chunk `0-262144`, partial)

### Purpose
Implements `QStyleSheetStyle`, Qt Widgets’ stylesheet-aware proxy style. It parses CSS-like declarations (`QCss`), resolves them into `QRenderRule`s, and overrides style behavior (painting, geometry, palette, metrics, hints, subcontrol layout) while delegating to `baseStyle()` when possible.

### Important symbols and configuration
- `#if QT_CONFIG(style_stylesheet)`: whole unit is feature-gated; many widget-specific paths are additionally gated (`combobox`, `spinbox`, `tabbar`, `scrollbar`, etc.).
- Global guards/caches:
- `styleSheetCaches` (`QStyleSheetStyleCaches*`): caches style sheets, rules, render rules, palettes/fonts, etc.
- `globalStyleSheetStyle` + `RECURSION_GUARD`: prevents proxy recursion loops across nested/proxy styles.
- Pseudo-element system:
- `enum PseudoElement` + `knownPseudoElements[]`: maps CSS pseudo-elements to Qt subcontrols and names.
- Render data model:
- `QStyleSheet*Data` structs (`BorderData`, `BackgroundData`, `PaletteData`, `GeometryData`, etc.) in `QSharedDataPointer`.
- `QRenderRule`: central computed style object (box model, background/border drawing, palette/font/style hints, sizing/positioning).
- Style-hint plumbing:
- `knownStyleHints` and per-declaration parsing into `styleHints` hash.
- Selector/rule resolution:
- `QStyleSheetStyleSelector` bridges QObject/QWidget metadata to `QCss::StyleSelector`.
- `styleRules()`, `declarations()`, `renderRule()` compute and cache rule sets per widget/element/state.
- Lifecycle integration:
- `polish/unpolish/repolish`, `setGeometry`, `setProperties` (`qproperty-*`), `setPalette/unsetPalette`.
- Rendering overrides:
- Large overrides for `drawComplexControl`, `drawControl`, `drawPrimitive`, `pixelMetric`, `sizeFromContents`, `subControlRect`, `subElementRect` (chunk ends mid-`subElementRect`).

### Dependencies
- Qt Widgets styling stack: `QStyle`, `QWindowsStyle`, `QCommonStyle`, style options, painters.
- Qt CSS internals: `qcssparser_p.h`, `qcssutil_p.h`, `ValueExtractor`, `StyleSelector`.
- Widget/private internals: e.g., `qabstractscrollarea_p.h`, `qtabbar_p.h`, `qwidget_p.h`, animation private headers.
- `QGuiApplication`/`QApplication` palette + app stylesheet integration.
- Pixmap/icon loading path via `QStyleSheetStyle::loadPixmap(...)` (declared elsewhere).

### Integration role
- Sits between widgets and native/base style:
- Applies stylesheet-driven overrides selectively.
- Falls back to `baseStyle()` or `QWindowsStyle` for unsupported/partial paths.
- Coordinates widget attributes (`WA_StyleSheet`, `WA_StyledBackground`, hover/mouse tracking, opaque paint flags).
- Synchronizes dynamic style effects across widget tree through cache invalidation + `StyleChange` events.

### Risks and edge cases
- Security surface (explicitly tagged `Qt-Security score:critical reason:data-parser`):
- Parses app/object stylesheet strings.
- Loads pixmaps from stylesheet URIs.
- Applies `qproperty-*` values to writable/designable QObject properties.
- Global mutable state:
- `styleSheetCaches` and `globalStyleSheetStyle` are process-global; correctness assumes GUI-threaded usage.
- Recursion/forwarding complexity:
- Many base/proxy fallback branches; regressions can arise from subtle `hasDrawable()/hasNativeBorder()/baseStyleCanDraw()` combinations.
- Cache invalidation sensitivity:
- Correctness depends on `repolish/updateObjects/objectDestroyed` paths; stale cached rules are a risk if updates are missed.
- Performance:
- Heavy rule resolution and frequent `qobject_cast`/state-dependent branching across many painting calls.

### Study notes
- Best reading path:
1. `QRenderRule` ctor + helpers (`fixupBorder`, `draw*`, `configurePalette`).
2. Rule resolution (`styleRules`, `declarations`, `renderRule`, pseudo-class mapping).
3. Lifecycle (`polish/unpolish/setGeometry/setProperties/setPalette`).
4. Rendering overrides (`drawComplexControl` -> `drawControl` -> `drawPrimitive`).
- Verify in next chunk:
- Remaining `subElementRect` logic and any event/filter/polish helpers not yet seen.
- Correlate with `qstylesheetstyle_p.h` for cache structures and helper declarations (`loadPixmap`, `qt_styleSheet`, etc.).
