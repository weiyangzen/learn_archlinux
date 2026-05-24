# Research: sources/desktop/qtbase/src/widgets/styles/qstylesheetstyle.cpp

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/qtbase/src/widgets/styles/qstylesheetstyle.cpp`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/qtbase/src/widgets/styles/qstylesheetstyle.cpp/chunk-5eb749c7c560-00001-of-00002_research.md` |
| 2 | 262144-273150 | `Docs/researches/chunks/sources/desktop/qtbase/src/widgets/styles/qstylesheetstyle.cpp/chunk-5eb749c7c560-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-5eb749c7c560-00001-of-00002`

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

### Chunk 2: `chunk-5eb749c7c560-00002-of-00002`

## `sources/desktop/qtbase/src/widgets/styles/qstylesheetstyle.cpp` (CHUNK `chunk-5eb749c7c560-00002-of-00002`)

### Purpose in this chunk
This segment implements the tail of `QStyleSheetStyle` behavior for:
- sub-element geometry overrides (`subElementRect` cases for progress bars, tab widgets/bars, dock widgets, layout items, toolbar handle)
- event forwarding (`event`)
- stylesheet-driven font updates (`updateStyleSheetFont`, save/clear helpers)
- stylesheet-driven palette override (`styleSheetPalette`)
- RTL/LTR alignment normalization (`resolveAlignment`)
- “natural child” detection for propagation (`isNaturalChild`)
- DPR-aware pixmap loading (`loadPixmap`)

### Important symbols / configuration
- Style/pseudo machinery: `QRenderRule`, `renderRule(...)`, `hasStyleRule(...)`, `positionRect(...)`, `PseudoElement_*`, `PseudoClass_*`.
- Geometry APIs: `subElementRect`, `borderRect`, `contentsRect`, `QStyle::alignedRect`, `visualRect`.
- Conditional compilation:
  - `#if QT_CONFIG(tabbar)` for tab widget/tab bar logic.
  - `#if QT_CONFIG(toolbar)` for toolbar handle case.
  - file ends under `#endif // QT_CONFIG(style_stylesheet)`.
- Font propagation toggle:
  - `Qt::AA_UseStyleSheetPropagationInWidgetStyles` changes behavior significantly in `updateStyleSheetFont`.

### Dependencies visible here
- Qt Widgets/style types: `QWidget`, `QStyleOption*`, `QTabBar`, `QDockWidget`, `QStyle`, `QWindowsStyle`.
- Qt app/runtime: `QCoreApplication`, `QApplication`, `QScreen`, `QEvent`.
- Rendering resources: `QFont`, `QFontMetrics`, `QPalette`, `QPixmap`.
- Internal/private hooks: widget `d_func()`, `styleSheetCaches`, `_q_styleSheetWidgetFont` dynamic property, `RECURSION_GUARD`.

### Integration role
This code is the “last-mile adapter” that applies stylesheet rules to runtime widget behavior:
- It conditionally overrides default style geometry only when stylesheet rules require it, else falls back to base/parent style.
- It injects font/palette changes into widget state and event flow (`FontChange`) with propagation logic.
- It keeps visual correctness across directionality (RTL) and high-DPI assets (`@Nx` pixmaps).

### Risks / edge cases
- Font side effects: direct mutation of widget font data and manual `FontChange` dispatch can interact subtly with widget-specific font logic.
- Propagation complexity: behavior diverges based on `AA_UseStyleSheetPropagationInWidgetStyles`; bugs can appear only in one mode.
- Geometry regressions: many branches depend on presence/absence of box/border/position/font in rules; partial styles can shift controls unexpectedly.
- Internal coupling: reliance on private internals (`d_func`, cache structures, object-name conventions like `qt_`) is fragile across refactors.
- High-DPI loading: `screenAt(...)` may fail; fallback path exists, but mixed-screen scenarios can still produce asset mismatches.

### Study notes
- Read together with the first chunk (earlier `subElementRect` and class scaffolding) to understand full switch coverage and fallback policy.
- Trace `renderRule`, `extendedPseudoClass`, and `containerWidget` definitions to map rule resolution precedence.
- Verify call sites of `styleSheetPalette` and `updateStyleSheetFont` to understand when repaint/repolish cycles occur.
