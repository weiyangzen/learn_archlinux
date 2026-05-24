# Research: sources/desktop/qtbase/tests/auto/bic/data/qt.6.10.0.linux-gcc-amd64.txt

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/qtbase/tests/auto/bic/data/qt.6.10.0.linux-gcc-amd64.txt`
Chunk count: 5

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/qtbase/tests/auto/bic/data/qt.6.10.0.linux-gcc-amd64.txt/chunk-4b3672377c72-00001-of-00005_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/desktop/qtbase/tests/auto/bic/data/qt.6.10.0.linux-gcc-amd64.txt/chunk-4b3672377c72-00002-of-00005_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/desktop/qtbase/tests/auto/bic/data/qt.6.10.0.linux-gcc-amd64.txt/chunk-4b3672377c72-00003-of-00005_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/desktop/qtbase/tests/auto/bic/data/qt.6.10.0.linux-gcc-amd64.txt/chunk-4b3672377c72-00004-of-00005_research.md` |
| 5 | 1048576-1174327 | `Docs/researches/chunks/sources/desktop/qtbase/tests/auto/bic/data/qt.6.10.0.linux-gcc-amd64.txt/chunk-4b3672377c72-00005-of-00005_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-4b3672377c72-00001-of-00005`

## CHUNK: `sources/desktop/qtbase/tests/auto/bic/data/qt.6.10.0.linux-gcc-amd64.txt` (bytes 0-262144)

### Purpose
Platform-specific ABI baseline snapshot for Qt 6.10.0 (`linux-gcc-amd64`) used by QtBase BIC tests.  
This chunk records object layout and virtual dispatch metadata, not source logic.

### Important symbols / configuration surfaced
- Format is ABI-dump style:
  - `Class <name> size=<n> align=<n> ...`
  - `Vtable for <type> ...`
  - `VTT` / construction-vtable records for multiple inheritance cases.
- Strong coverage of:
  - libstdc++ runtime types (`std::exception`, `std::filesystem`, iostream classes, threading/futures, PMR).
  - QtCore object model (`QObject`, `QMetaObject`, `QMetaType`, `QVariant`, `QThread`, `QProcess`, model/view base classes).
  - Qt event hierarchy (`QEvent` descendants, pointer/input events).
  - Qt GUI primitives (`QGuiApplication`, `QScreen`, `QImage`, `QPixmap`, `QColor`, geometry types).
  - QtDBus interfaces/classes (`QDBus*` family).
- Configuration encoded in filename: Qt version `6.10.0`, target OS/compiler/arch `linux-gcc-amd64`.

### Dependencies visible from the dump
- GCC/libstdc++ ABI model (mangled symbols, vtables, VTT patterns).
- glibc/pthread/system structs appearing in layout list.
- Qt module cross-links: Core + Gui + DBus + Concurrent types coexist in one ABI artifact.

### Integration role
- Serves as a golden reference in `qtbase/tests/auto/bic/data/`.
- BIC tests can diff current build ABI against this snapshot to detect binary compatibility drift (size/alignment/inheritance/vtable-slot changes).

### Risks / fragility
- Highly toolchain-sensitive: compiler/libstdc++ updates can change many entries without Qt API source changes.
- Platform-specific by design; cannot generalize this file to other OS/compilers/architectures.
- Large surface area means noisy diffs; private/internal types can dominate churn.
- This is chunk 1/5 and ends mid-record, so complete conclusions require remaining chunks.

### Study notes
- Prioritize ABI-critical Qt public classes: `QObject`, `QCoreApplication`/`QGuiApplication`, `QAbstractItemModel` lineage, `QIODevice`/`QFile*`, `QEvent` hierarchy.
- Watch for regressions in:
  - class `size`/`align`,
  - base-class order,
  - vtable entry order/count (especially virtual overrides and pure-virtual slots).
- Separate “Qt-owned” changes from expected STL/libc churn to avoid false alarms.

### Chunk 2: `chunk-4b3672377c72-00002-of-00005`

## CHUNK Notes: `sources/desktop/qtbase/tests/auto/bic/data/qt.6.10.0.linux-gcc-amd64.txt` (bytes 262144–524288)

**Purpose**
- This chunk is an ABI baseline dump (Itanium C++ ABI style) for Qt 6.10.0 on Linux/GCC amd64.
- It records `vtable` layouts, RTTI symbols, class sizes/alignment, base-class layout, and virtual dispatch thunks for binary compatibility checks.

**Important symbols / configuration**
- Symbol patterns: `_ZTV*` (vtable), `_ZTI*` (RTTI typeinfo), `_ZThn*` (this-adjusting thunk), `__cxa_pure_virtual` (abstract virtual slots).
- Configuration implied by filename: `qt.6.10.0.linux-gcc-amd64` (platform/compiler/arch-specific ABI snapshot).
- Frequent ABI-sensitive fields: `size`, `align`, `base size`, virtual slot offsets, and secondary vptr blocks in multiple inheritance classes.

**Major API surfaces visible in this chunk**
- Accessibility: `QAccessible*` interfaces/events/widgets (`QAccessibleInterface`, text/value/table/action interfaces, `QAccessibleWidget`, `QAccessibleWidgetV2`).
- Core GUI/windowing/rendering: `QWindow`, `QSurface`, `QOffscreenSurface`, `QPaintDeviceWindow`, `QRasterWindow`, `QWidget`, `QPaintEngine`, `QPdfWriter`.
- Model/view: `QFileSystemModel`, `QStandardItemModel`, `QAbstractItemView`, `QColumnView`.
- Widgets and dialogs: `QAbstractButton`, `QSlider`, `QComboBox`, `QDialog`, `QFileDialog`, `QFontDialog`, etc.
- Layout/style: `QLayout`, `QGridLayout`, `QBoxLayout`, `QStyle`, `QCommonStyle`, many `QStyleOption*` POD-like classes.
- Gestures/graphics: `QGesture*`, `QGestureEvent`, `QGraphicsItem`, `QGraphicsObject`, `QGraphicsPathItem` (chunk ends mid-entry).

**Dependencies (inferred from class families)**
- Heavy cross-module coupling among QtCore (`QObject`, model base classes), QtGui (`QWindow`, painting, image/GL types), and QtWidgets (`QWidget` hierarchy, dialogs, layouts, item views).
- Plugin-oriented abstract interfaces appear (`QAccessiblePlugin`, `QImageIOPlugin`, `QIconEnginePlugin`, `QGenericPlugin`) with pure virtual contract points.

**Integration role**
- Serves as a golden reference for `qtbase/tests/auto/bic` to detect ABI regressions between builds/releases.
- Test tooling can diff this dump against newly generated output to catch incompatible changes in exported class ABI.

**Risks / compatibility hotspots**
- Virtual method reordering/addition/removal in any exported class changes vtable ABI.
- Class size/alignment or base-offset changes (especially multiple inheritance with secondary vptrs, e.g., `QWidget`, `QWindow`, `QPaintDeviceWindow`, `QLayout`) can break binary consumers.
- Replacing concrete virtuals with pure virtuals (or inverse) changes instantiation/dispatch contract.
- Toolchain/target-specific nature means comparisons must match compiler/arch/ABI settings exactly.

**Study notes**
- Treat each class block as an ABI contract: inheritance graph + vtable slot sequence + object layout.
- Prioritize review of widely subclassed bases (`QWidget`, `QAbstractItemView`, `QLayout`, `QGraphicsItem`, `QAccessibleInterface`) since small changes have broad blast radius.
- This chunk is partial; continue with adjacent chunks for complete class entries and full-file continuity.

### Chunk 3: `chunk-4b3672377c72-00003-of-00005`

## `sources/desktop/qtbase/tests/auto/bic/data/qt.6.10.0.linux-gcc-amd64.txt` (chunk `00003/00005`)

- **Purpose**
  - This chunk is an ABI baseline snapshot for Qt 6.10.0 on Linux/GCC/amd64, listing class layouts, vtables, RTTI symbols, and inheritance offsets for many `QtWidgets`/`QGraphics*` types.
  - It is test data for binary compatibility checks (detecting ABI drift across builds/releases).

- **Important symbols / configuration seen**
  - Itanium ABI symbols: `_ZTV*` (vtables), `_ZTI*` (typeinfo), `_ZThn*` (this-adjusting thunks), `__cxa_pure_virtual` (abstract slots).
  - Per-class ABI facts: `size`, `align`, `base size`, vtable entry count, and base-subobject offsets.
  - Heavy coverage of:
    - `QGraphics*` item/layout/effect/view/scene/event families.
    - Classic widget hierarchy (`QWidget`, `QFrame`, `QAbstractScrollArea`, `QAbstractItemView`, etc.).
    - Item-view widgets (`QListView`, `QTreeView`, `QTableView`, and `*Widget` variants).
  - Recurrent virtual hooks: `metaObject/qt_metacast/qt_metacall`, event handlers, paint/geometry methods, model-view methods, and `supportsExtension/setExtension/extension` in graphics-item paths.

- **Dependencies**
  - Depends on Qt Core object model (`QObject`), Qt GUI event/paint types (`QEvent`, `QPainter`, `QPaintDevice`), and Qt Widgets class hierarchies.
  - Compiler/ABI dependent: generated for GCC on amd64 with Itanium C++ ABI conventions.

- **Integration role**
  - Acts as the reference artifact consumed by Qt’s BIC auto-tests: current build output is diffed against this file to flag incompatible ABI changes.
  - Encodes not just API presence but exact binary contracts (vtable slot order, thunk offsets, object layout).

- **Risks / change sensitivity**
  - Any change in virtual method order/signature, class size/alignment, base-class order, or thunk offsets can break downstream binary compatibility.
  - Multiple inheritance classes (e.g., `QGraphicsWidget`, `QGraphicsProxyWidget`) are especially fragile due to secondary vtables and `-16/-32` offset thunks.
  - Abstract/pure-virtual markers (`__cxa_pure_virtual`) indicate contract points where accidental concretization/reordering would be ABI-visible.
  - This is platform/compiler-specific; compatibility conclusions must match the same target tuple.

- **Study notes**
  - Treat this chunk as a structural ABI map, not behavioral logic.
  - For reviews, prioritize:
    - vtable slot position stability,
    - object size/alignment stability,
    - inherited base offsets,
    - thunk symbol/offset consistency.
  - Chunk ends mid-entry (truncated `QWizard` tail), so final verification requires adjacent chunks/full file context.

### Chunk 4: `chunk-4b3672377c72-00004-of-00005`

## CHUNK Notes — `sources/desktop/qtbase/tests/auto/bic/data/qt.6.10.0.linux-gcc-amd64.txt` (chunk `00004/00005`)

### Purpose
This chunk is a generated **ABI baseline snapshot** (Qt 6.10.0, Linux GCC amd64) used by QtBase BIC tests to detect binary compatibility regressions.  
It records class layout and virtual dispatch surface, not behavior.

### Important symbols / configuration captured
- **ABI shape fields**: `size`, `align`, `base size`, inheritance tree, primary base selection.
- **Vtable contracts**: ordered entries for each class (`metaObject`, destructors, overrides, inherited slots).
- **Thunk entries**: symbols like `_ZThn16_...` / `_ZThn40_...` show `this`-pointer adjustments for multiple inheritance.
- **Interface markers**: many `__cxa_pure_virtual` entries indicate abstract plugin/extension interfaces.
- **Qt meta-object presence**: repeated `metaObject/qt_metacast/qt_metacall` confirms QObject-derived ABI surfaces.
- **C ABI structs**: many `Vk*` types with exact sizes/alignments are included as ABI-sensitive data layout.

### Dependency surface visible in this chunk
- **Qt Widgets / GUI / OpenGL**: `QWizardPage`, `QOpenGLWidget`, `QOpenGLWindow`, OpenGL function backend classes.
- **Qt Designer extension ecosystem**: large set of `QDesigner*Interface` and extension manager/factory types.
- **Qt SQL**: `QSqlDriver`, `QSqlQueryModel`, `QSqlTableModel`, `QSqlRelationalTableModel`, `QSqlResult`.
- **Qt Help**: content/index/search model+widget classes.
- **Qt Network / TLS**: `QAbstractSocket`, `QTcpSocket`, `QSslSocket`, `QNetworkAccessManager`, reply/cache/cookie/proxy types.
- **Qt Print Support**: `QAbstractPrintDialog`, `QPrintDialog`, `QPrinter`, preview classes.
- **Qt QML/Quick**: `QJSEngine`, `QQmlEngine`, `QQmlComponent`, `QQmlExtensionPlugin`, `QQuickItem`, `QQuickFramebufferObject`.
- **Vulkan headers**: extensive `Vk*` struct layout coverage.

### Integration role in the repository
This file is test data for ABI checks in `qtbase/tests/auto/bic`: current build output is compared against this baseline to flag changes in:
- class size/alignment,
- inheritance/object layout,
- vtable slot order/content,
- abstract interface method sets.

### Risks and change sensitivity
- **High ABI fragility**: reordering virtuals, adding virtuals in wrong place, changing base classes, or altering data members breaks compatibility.
- **Multiple inheritance risk**: thunk offsets (`-16`, `-40`) and secondary vptr blocks are easy to destabilize.
- **Plugin/interface risk**: Designer/QML extension interfaces with pure virtual sets are strict ABI contracts.
- **Toolchain/platform specificity**: this snapshot is compiler/arch specific; mismatched generation settings can cause noisy diffs.
- **Chunk is partial**: ends mid-record (`VkPhysicalDeviceMemoryProperties2`), so full-context validation needs adjacent chunks/files.

### Study notes
- Treat each `Vtable for X` block as the binary contract for dynamic dispatch.
- Negative vtable entries plus `_ZThn*` thunks indicate secondary base subobjects and adjusted calls.
- For ABI triage, prioritize classes with:
  - large vtables,
  - public plugin interfaces,
  - QObject + multiple inheritance,
  - cross-module foundational types (`QNetworkReply`, `QSqlResult`, `QQuickItem`, etc.).

### Chunk 5: `chunk-4b3672377c72-00005-of-00005`

## CHUNK Notes — `sources/desktop/qtbase/tests/auto/bic/data/qt.6.10.0.linux-gcc-amd64.txt` (chunk `00005/00005`)

### Purpose
This chunk is an ABI snapshot tail for Qt 6.10.0 on Linux/GCC/amd64, used as golden data in `tests/auto/bic`. It records binary layout facts (class/struct size, alignment, inheritance, vtables, pure-virtual slots) for compatibility regression checks.

### Important Symbols / Configuration Captured
- ABI metadata format: `size`, `align`, `base size`, `base align`, `vptr`, `primary-for`, `nearly-empty`, `empty`.
- Massive Vulkan type coverage (`Vk*`): core 1.1/1.2/1.3 plus many `KHR/EXT/NV/AMD/...` extension structs (e.g., ray tracing, sync2, dynamic rendering, external memory/fence/semaphore, fragment shading rate).
- Qt Quick / Scene Graph ABI surfaces:
  - `QQuick*` (`QQuickWindow`, `QQuickView`, `QQuickImageProvider`, `QQuickPaintedItem`, `QQuickRhiItem`, etc.)
  - `QSG*` (`QSGNode`, `QSGGeometryNode`, `QSGTexture`, `QSGMaterial`, `QSGRenderNode`, etc.)
- Test/support and other modules visible in tail: `QAbstractItemModelTester`, `QSignalSpy`, `QTestEventLoop`, `QSvgGenerator`, `QSvgRenderer`.
- Virtual dispatch stability markers: explicit vtable entry order, thunk symbols like `_ZThn16_...`, and `__cxa_pure_virtual` placeholders.

### Dependencies
- Toolchain/ABI model: GCC + Itanium C++ ABI on amd64 (LP64 assumptions embedded in sizes/offsets).
- Qt module ABI exposure from multiple libraries: Quick, QML, GUI, Scene Graph, Test, SVG.
- Vulkan header/type definitions at the version used to generate this baseline.

### Integration Role
This file is a reference artifact consumed by the binary compatibility test pipeline. Current build output is compared against it; any class layout/vtable drift signals potential ABI break or expected baseline update need.

### Risks
- High sensitivity to toolchain/platform drift (compiler version, flags, target ABI) causing noisy diffs.
- Vulkan extension/type churn can create large baseline changes unrelated to Qt logic changes.
- ABI-breaking risk areas highlighted by this chunk:
  - vtable reordering/addition/removal in public/protected polymorphic classes,
  - class size/alignment changes,
  - inheritance offset/thunk changes.

### Study Notes
- Treat this as **data**, not implementation logic; correlate failures with the generator/comparator in `tests/auto/bic`.
- For triage, focus first on Qt public classes in this chunk (`QQuick*`, `QSG*`, `QSvg*`, `QTest*`) before vendor Vulkan structs.
- When diffs appear, classify into:
  1. Intentional API/ABI change requiring baseline refresh,
  2. Unintentional ABI regression requiring code fix,
  3. Environment/toolchain mismatch requiring normalization.
