## CHUNK Notes — `sources/desktop/qtbase/tests/auto/bic/data/qt.6.3.0.linux-gcc-amd64.txt` (chunk `230e4e3c0f18-00003-of-00004`)

- **Purpose**
  - This chunk is ABI snapshot data (class layout + vtable layout) for Qt 6.3.0 on Linux/GCC/amd64, used by QtBase BIC tests to detect binary compatibility regressions.

- **Important symbols/configuration captured**
  - Repeated ABI primitives: class `size`, `align`, base offsets, `vptr` placement, RTTI symbols (`_ZTI...`), vtable symbols (`_ZTV...`), and non-virtual thunks (`_ZThn16...`, `_ZThn32...`) for multiple inheritance adjustment.
  - Abstract/interface markers via `__cxa_pure_virtual` (e.g., `QGraphicsTransform`, `QStylePlugin`, designer interfaces).
  - Large virtual surface classes highlighted:
    - Graphics/view stack: `QGraphicsWidget`, `QGraphicsProxyWidget`, `QGraphicsScene`, scene event subclasses.
    - Widgets: `QScrollArea`, `QGraphicsView`, `QHeaderView`, `QListView/QListWidget`, `QTableView/QTableWidget`, `QTreeView/QTreeWidget`, `QTextEdit/QPlainTextEdit/QTextBrowser`, `QWizard`.
    - Style/delegate: `QProxyStyle`, `QItemDelegate`, `QStyledItemDelegate`.
    - OpenGL layer: `QOpenGL*` object types plus `QOpenGLFunctions_*_{Core,Deprecated}Backend` size tables.
  - Value-like/implicit-sharing style classes also listed with fixed size (e.g., many `QDom*`, `QOpenGLBuffer`, `QOpenGLTexture`).

- **Dependencies observed**
  - Strong dependence on `QObject` metaobject ABI (`metaObject`, `qt_metacast`, `qt_metacall`) across most classes.
  - Cross-module inheritance links:
    - `QtCore` (`QObject`, `QEvent`) + `QtGui` (`QPaintDevice`, OpenGL classes) + `QtWidgets` (widget hierarchy) + `QtXml` (`QDom*`) + `QtDesigner` interfaces.
  - Extensive reliance on stable C++ ABI conventions for multiple inheritance and thunk generation.

- **Integration role in repository**
  - Serves as golden/reference ABI data for automated binary-compat checks in `tests/auto/bic`.
  - Any class layout/vtable drift against this file likely flags a potential ABI break for Qt 6.x consumers.

- **Risks / fragility points**
  - High-risk classes: ones with deep or multiple inheritance and many virtuals (`QGraphicsWidget`, item views, `QOpenGLWindow`) due to thunk/offset sensitivity.
  - Compiler/ABI-environment coupling: this snapshot is GCC/Linux/amd64-specific; toolchain or target changes can alter symbol ordering/offsets.
  - Abstract interface changes (adding/reordering virtuals) can silently break plugin compatibility even if source compiles.

- **Study notes**
  - Treat this as **structural ABI evidence**, not behavior docs.
  - For ABI-impact reviews, prioritize:
    - vtable order stability,
    - base-class offset stability (`-16`, `-32` thunk blocks),
    - class `size/align` stability.
  - This chunk ends mid-stream (partial file view), so complete conclusions on full module coverage require adjacent chunks.
