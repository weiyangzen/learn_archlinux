# Research: sources/desktop/qtbase/src/gui/compat/removed_api.cpp

Source group: `group-014286-c62fa541abf3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/gui/compat/removed_api.cpp`

### Purpose
Compatibility shim file for Qt GUI removed/deprecated APIs. It conditionally reintroduces legacy symbols/functions for specific removal epochs (`6.4`, `6.6`, `6.7`, `6.8`, `6.11`) so older client code can still link/compile when corresponding compatibility macros are enabled.

### Important symbols / configuration
- `#define QT_GUI_BUILD_REMOVED_API`: marks this TU as building removed API support.
- `QT_GUI_REMOVED_SINCE(x, y)`: gates each compatibility block by Qt version-removal boundary.
- `QT_USE_NAMESPACE`: uses Qt namespace macros consistently.
- `#ifndef QT_NO_CONTEXTMENU`: excludes context-menu compatibility wrapper when context menus are disabled.

Key compatibility functions implemented here:
- `bool Qt::mightBeRichText(const QString &text)`  
  - Adapter from `QString` to current API form (`qToStringViewIgnoringNull`).
- `QPageLayout` legacy margin setters:
  - `setMargins(const QMarginsF&)`
  - `setLeftMargin(qreal)`, `setRightMargin(qreal)`, `setTopMargin(qreal)`, `setBottomMargin(qreal)`
  - All forward to newer overloads with `OutOfBoundsPolicy::Reject`.
- `QWindowSystemInterface::handleContextMenuEvent(...)`
  - Legacy non-template form forwarding to templated `DefaultDelivery` variant.

### Dependencies
Headers pulled per version block:
- `qpagesize.h` (noted duplicate `operator==` symbol handling)
- `qpixmapcache.h` (inlined API)
- `qtextdocument.h`
- `qpagelayout.h`
- `<qpa/qwindowsysteminterface.h>` (guarded by `QT_NO_CONTEXTMENU`)
- `qpainter.h`, `qquaternion.h` (inlined/weak-overload related)

### Integration role
Acts as a central “removed API backfill” translation unit in `qtbase/gui/compat`, providing out-of-line definitions for APIs that were removed or inlined elsewhere, preserving ABI/API continuity for compatibility builds.

### Risks
- Macro-gated behavior can differ by build config/version, making symbol availability non-obvious.
- Forwarding wrappers lock legacy semantics (e.g., forced `OutOfBoundsPolicy::Reject`) that may differ from caller expectations if newer defaults evolved.
- Commented notes about duplicate declarations/symbol emission indicate platform/linker sensitivity.
- As APIs are inlined/templated upstream, keeping wrapper signatures synchronized is a maintenance risk.

### Study notes
- Read alongside declarations in corresponding headers (`qtextdocument.h`, `qpagelayout.h`, `qwindowsysteminterface.h`) to confirm exact removed signatures.
- Trace `QT_GUI_REMOVED_SINCE` definition to understand when each block is compiled in your build.
- For ABI investigations, inspect generated symbols from this TU under different Qt version/config macro sets.

