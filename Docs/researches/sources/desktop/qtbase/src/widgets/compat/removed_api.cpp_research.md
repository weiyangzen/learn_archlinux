# Research: sources/desktop/qtbase/src/widgets/compat/removed_api.cpp

Source group: `group-014751-76681a4167ca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/widgets/compat/removed_api.cpp`

**Purpose**
- Provides compatibility implementations for Widgets APIs that were removed in newer Qt 6 minors, gated by `QT_WIDGETS_REMOVED_SINCE(...)`.
- Keeps old method signatures linkable by forwarding to current implementations.

**Important symbols / configuration**
- `#define QT_WIDGETS_BUILD_REMOVED_API`: marks this TU as part of removed-API compatibility build.
- `QT_WIDGETS_REMOVED_SINCE(6, 3)` block:
  - Reintroduces removed `addAction(...)` overloads in `QMenu`, `QToolBar`, `QMenuBar`.
  - All wrappers delegate directly to `QWidget::addAction(...)`.
- `QT_WIDGETS_REMOVED_SINCE(6, 7)` block:
  - Reintroduces older `QFileDialog` convenience overloads:
    - `getOpenFileContent(nameFilter, callback)` forwards with trailing `nullptr`.
    - `saveFileContent(fileContent, fileNameHint)` forwards with trailing `nullptr`.
- Feature guards:
  - `QT_CONFIG(menu)`, `QT_CONFIG(toolbar)`, `QT_CONFIG(menubar)`, `QT_CONFIG(filedialog)`.
  - `!QT_CONFIG(shortcut)` special case for `QMenu` overloads; comment notes `QKeySequence` trailing overloads are deprecated (not removed) and stay in `qmenu.cpp`.

**Dependencies**
- Internal/global: `qtwidgetsglobal.h`, `QT_USE_NAMESPACE`.
- Feature headers: `qmenu.h`, `qtoolbar.h`, `qmenubar.h`, `qfiledialog.h`.
- Semantic dependency on `QWidget::addAction` overload set and current `QFileDialog` overloads with extra trailing parameter.

**Integration role**
- Lives in `widgets/compat`, acting as a centralized shim layer for removed Widgets APIs.
- Compile-time inclusion depends on both “removed since” version gates and per-feature `QT_CONFIG` switches, allowing minimal compatibility surface per build config.

**Risks**
- Tight forwarding dependency: if base signatures/semantics change, these wrappers may silently change behavior or fail to compile.
- Configuration-matrix fragility: uncommon feature combinations (`!shortcut`, disabled modules) can hide build/test gaps.
- Potential ambiguity/overload-resolution edge cases if upstream overload sets evolve.

**Study notes**
- For full context, cross-check declarations in corresponding class headers and implementation in `qmenu.cpp` (especially deprecated-but-not-removed overload handling).
- Confirm how `QT_WIDGETS_BUILD_REMOVED_API` is enabled in build system to understand when these shims are shipped.

