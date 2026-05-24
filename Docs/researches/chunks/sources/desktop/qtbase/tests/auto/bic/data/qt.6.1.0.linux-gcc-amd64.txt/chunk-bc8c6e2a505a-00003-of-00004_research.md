## CHUNK `chunk-bc8c6e2a505a-00003-of-00004` — `sources/desktop/qtbase/tests/auto/bic/data/qt.6.1.0.linux-gcc-amd64.txt`

- **Purpose:** This chunk is ABI snapshot data (not source code) for Qt 6.1.0 on Linux/GCC/amd64, used by QtBase binary-compatibility tests to detect layout/vtable/signature drift.
- **What it records:** Per-class vtables (`_ZTV*`), RTTI refs (`_ZTI*`), class size/alignment/base-size, inheritance graph, base offsets, and thunked entries (e.g. `_ZThn16_*`) for multiple inheritance adjustment.
- **Major symbol groups in this chunk:**  
  `QGraphics*` (effects/layout/view/scene/event classes), `QWidget` hierarchy (`QLineEdit`, `QMenu`, `QSplitter`, `QToolButton`, etc.), model/view (`QListView`, `QTreeView`, `QTableView` + item classes), dialog stack (`QInputDialog`, `QWizard`), style/delegate/plugin interfaces (`QProxyStyle`, `QStyledItemDelegate`, `QStylePlugin`), DOM value classes (`QDom*`), and OpenGL stack (`QOpenGL*`, `QAbstractOpenGLFunctions`, per-version backend structs).
- **Dependencies visible from ABI graph:** Heavy cross-module coupling among `QtCore` (`QObject`, events/metaobject), `QtGui` (`QPaintDevice`, `QWindow`, OpenGL), `QtWidgets` (most classes here), plus `QtXml` (`QDom*`) and Qt Designer plugin interfaces.
- **Integration role:** This file acts as the canonical baseline for automated ABI checks; test tooling compares current build metadata against these entries to flag binary-incompatible changes.
- **Key compatibility-sensitive points:**  
  Virtual method order/count, pure-virtual slots (`__cxa_pure_virtual`), destructor slot placement, class size/align changes, base offset changes, and thunk signatures for secondary bases are all hard ABI surfaces.
- **Risks if changed upstream:** Even “small” refactors (adding/reordering virtuals, changing inheritance, altering hidden/private data size) can break plugin/library compatibility and fail BIC tests.
- **Study notes:**  
  The chunk is a partial window and ends mid-`QOpenGLWidget` vtable, so full interpretation of trailing classes requires adjacent chunk(s). Focus review on repeated ABI patterns: dual destructors, `QPrivateSignal` markers, and secondary-base thunk blocks (`-16`, `-32`, `-40` sections).
