## CHUNK Notes — `sources/desktop/qtbase/tests/auto/bic/data/qt.6.2.0.linux-gcc-amd64.txt` (chunk 3/4)

### Purpose
This chunk is ABI baseline data for Qt 6.2.0 on Linux/GCC x86_64, listing class layouts, vtables, inheritance trees, and symbol-level virtual dispatch entries.  
It is test fixture data (not implementation code), used to detect binary compatibility drift.

### Important Symbols / Configuration Signals
- **Vtable blocks** (`Vtable for ...`, `_ZTV...`) show virtual method order, including destructors, event handlers, and overrides.
- **Typeinfo symbols** (`_ZTI...`) and **thunks** (`_ZThn16_...`, `_ZThn32_...`, etc.) expose multiple-inheritance ABI details.
- **Class layout metadata**: `size=`, `align=`, `base size=`, and inheritance offsets (e.g. `QGraphicsItem ... 16`).
- **Abstract API markers**: `__cxa_pure_virtual` entries (e.g., `QGraphicsTransform`, `QStylePlugin`, Designer interfaces).
- **Qt meta-object hooks** present broadly: `metaObject`, `qt_metacast`, `qt_metacall`, plus `QPrivateSignal` sentinel structs.
- Platform/config identity is baked into filename: `qt.6.2.0.linux-gcc-amd64` (compiler/ABI-specific golden file).

### Dependencies and Surface Covered in This Chunk
- Heavy coverage of **Qt Widgets** and **Graphics View**:
  - `QGraphics*` effects/layout/widget/scene/event classes
  - Classic widget stack (`QLineEdit`, `QLabel`, `QMenu`, `QMainWindow`, `QWizard`, etc.)
  - Model/view classes (`QListView`, `QTableView`, `QTreeView`, widget variants)
- **Qt OpenGL** ABI surface:
  - `QOpenGL*` objects, shader/program helpers, FBO/paint device, VAO, debug tools
  - Versioned backend structs (`QOpenGLFunctions_*_CoreBackend` and `*_DeprecatedBackend`) with large function-table sizes
- **Qt DOM** value-like wrappers (`QDomNode`, `QDomDocument`, etc.)
- **Designer interfaces** (`QDesignerCustomWidgetInterface`, collection interface)

### Integration Role
This file acts as a canonical ABI snapshot consumed by Qt’s binary-compatibility tests (`tests/auto/bic`).  
Any library-side change that alters:
- vtable entry order,
- virtual function presence/signature,
- class size/alignment,
- base-class offsets / thunk layout  
can cause test diffs and indicate ABI break risk.

### Risks / Fragility
- **High ABI sensitivity**: even “small” source changes (new virtual, reordered bases, added fields) can invalidate this baseline.
- **Compiler/platform lock-in**: data is GCC/Linux/amd64-specific; not portable across toolchains/architectures.
- **False confidence risk**: passing this baseline does not prove source/API compatibility, only binary layout compatibility for this target.
- Chunk is **partial**: starts mid-entry and ends mid-`QOpenGLWindow` hierarchy, so full-context verification requires adjacent chunks.

### Study Notes
- Read each class in 3 passes:
  1. `Vtable` entries (behavioral ABI)
  2. `Class ... size/align` (data ABI)
  3. inheritance tree with offsets/thunks (MI dispatch ABI)
- Thunk groups at negative offsets (`-16`, `-32`, `-40`) are key signs of secondary base subobjects and must stay stable for ABI.
- Compare related classes to infer specialization boundaries:
  - `QListView` vs `QListWidget`, `QTableView` vs `QTableWidget`, `QTreeView` vs `QTreeWidget`
  - `QOpenGLFunctions_*` backend size growth maps API surface expansion by GL version.
