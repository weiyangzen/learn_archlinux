# Research: sources/desktop/qtbase/tests/auto/bic/data/qt.6.11.0.linux-gcc-amd64.txt

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/qtbase/tests/auto/bic/data/qt.6.11.0.linux-gcc-amd64.txt`
Chunk count: 5

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/qtbase/tests/auto/bic/data/qt.6.11.0.linux-gcc-amd64.txt/chunk-115f773b0823-00001-of-00005_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/desktop/qtbase/tests/auto/bic/data/qt.6.11.0.linux-gcc-amd64.txt/chunk-115f773b0823-00002-of-00005_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/desktop/qtbase/tests/auto/bic/data/qt.6.11.0.linux-gcc-amd64.txt/chunk-115f773b0823-00003-of-00005_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/desktop/qtbase/tests/auto/bic/data/qt.6.11.0.linux-gcc-amd64.txt/chunk-115f773b0823-00004-of-00005_research.md` |
| 5 | 1048576-1178056 | `Docs/researches/chunks/sources/desktop/qtbase/tests/auto/bic/data/qt.6.11.0.linux-gcc-amd64.txt/chunk-115f773b0823-00005-of-00005_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-115f773b0823-00001-of-00005`

## CHUNK Notes — `sources/desktop/qtbase/tests/auto/bic/data/qt.6.11.0.linux-gcc-amd64.txt` (bytes 0–262144)

### Purpose
This chunk is a **platform/compiler-specific ABI snapshot** for Qt 6.11.0 on Linux GCC amd64.  
It records class layouts and polymorphic metadata (`size`, `align`, base layout, `vptr`, vtables, VTT/construction vtables) used by Qt’s binary compatibility tests.

### Important Symbols / Configuration
- File naming encodes ABI target: `qt.6.11.0.linux-gcc-amd64`.
- Core record types:
  - `Class ... size=... align=... base size=...`
  - `Vtable for ...`
  - `VTT for ...` and construction vtables (notably iostream hierarchies).
- Strongly represented ABI surfaces in this chunk:
  - **STL/libstdc++ ABI**: exceptions, `std::thread`, `std::future`, `std::filesystem`, PMR, iostream RTTI/vtables.
  - **QtCore/QtGui object model ABI**: `QObject`, `QCoreApplication`, `QGuiApplication`, `QEvent` trees, model/view classes, IO classes (`QIODevice`, `QFile*`), threading (`QThread`, `QThreadPool`), property binding, JSON/CBOR, DBus, text/paint types.

### Dependencies
- Compiler/runtime ABI from **GCC + libstdc++**.
- Linux libc/pthread internals (`pthread_*`, `timespec`, `_IO_FILE`, etc.).
- Qt module ABI across at least `QtCore`, `QtGui`, `QtDBus`, `QtConcurrent` (visible from symbol families).

### Integration Role
This data acts as a **golden baseline** for BIC tests: current build dumps are compared against these entries to detect binary-incompatible changes (layout/vtable/virtual method order/inheritance differences).

### Risks
- High sensitivity to toolchain drift (GCC/libstdc++/flags), causing noisy diffs unrelated to intentional Qt API changes.
- STL/internal symbols are implementation-specific; upgrades can trigger broad baseline churn.
- Large monolithic snapshot is hard to review manually; signal can be buried in volume.
- This chunk is partial and ends mid-record (`QAbstractTextDocumentLayout`), so interpretation must stay local.

### Study Notes
- Treat this file as **generated ABI evidence**, not hand-maintained source logic.
- For compatibility investigations, prioritize:
  1. Qt public/polymorphic classes (`QObject` descendants, model/view, event hierarchy).
  2. Vtable order and inheritance depth changes.
  3. Size/alignment deltas on exported value types.
- Use grouped reading by subsystem (events, IO, model/view, threading, DBus) to reduce cognitive load during diff triage.

### Chunk 2: `chunk-115f773b0823-00002-of-00005`

## CHUNK Research Notes — `sources/desktop/qtbase/tests/auto/bic/data/qt.6.11.0.linux-gcc-amd64.txt` (bytes 262144–524288)

### Purpose
This chunk is an ABI snapshot for Qt 6.11.0 on Linux/GCC/amd64, listing class layout and virtual tables used by `qtbase` binary compatibility (BIC) tests. It captures exact ABI surface, not behavior.

### Important symbols/configuration
- ABI metadata fields: `size`, `align`, `base size`, base offsets.
- Itanium C++ ABI symbols:
- `_ZTV*` (vtables), `_ZTI*` (RTTI), `_ZThn*` (this-adjusting thunks for multiple inheritance).
- `__cxa_pure_virtual` marks abstract slots.
- Extensive `QPrivateSignal` empty nested types (Qt signal API hardening pattern).
- Platform/config specificity is embedded in filename: `qt.6.11.0.linux-gcc-amd64`.

### Key dependency/inheritance patterns in this chunk
- Core roots: `QObject`, `QPaintDevice`, `QSurface`, `QLayoutItem`.
- Heavy multiple inheritance and offset-adjusted dispatch:
- `QWidget` = `QObject` + `QPaintDevice`.
- `QWindow` / `QOffscreenSurface` = `QObject` + `QSurface`.
- `QPaintDeviceWindow` / `QRasterWindow` stack `QWindow` + `QPaintDevice`.
- Broad subsystem coverage appears together: Accessibility (`QAccessible*`), model/view (`QAbstractItemView`, `QFileSystemModel`, `QStandardItemModel`), text/doc (`QText*`), painting (`QPaintEngine`, `QPdfWriter`), widgets/dialogs/layouts/styles, graphics scene (`QGraphicsItem`, `QGraphicsObject`), gestures.

### Integration role
This file serves as a canonical baseline fixture for automated ABI regression checks in Qt tests. Changes in vtable order, class size/alignment, or base offsets would be detected as compatibility-impacting deltas.

### Risks
- Very high sensitivity to compiler/ABI/toolchain: regenerating under different flags/compiler versions can create noisy diffs.
- Manual edits are unsafe; this is generated, machine-verified data.
- ABI breaks can occur from seemingly small C++ changes (new virtuals, reordered members, altered inheritance).
- Multiple inheritance classes are especially fragile due to thunk/offset changes.

### Study notes
- Largest/high-risk interfaces in this chunk include `QAbstractItemView` (very large vtable), `QWidget` family, and accessibility bridge types with many interface casts.
- “Nearly-empty” interface classes (`size=8`, pure-virtual-heavy) define ABI contracts more than state.
- Thunk blocks (`-16`, `-40`, etc.) are strong signals of secondary-base dispatch and should be watched during ABI reviews.

### Chunk 3: `chunk-115f773b0823-00003-of-00005`

### `sources/desktop/qtbase/tests/auto/bic/data/qt.6.11.0.linux-gcc-amd64.txt` (chunk `115f773b0823-00003-of-00005`)

**Purpose**
- This chunk is ABI snapshot data (vtable layouts, class sizes/alignment, inheritance offsets) for Qt 6.11.0 on Linux/GCC/amd64.
- It is test fixture content for binary compatibility checking, not implementation logic.

**Important symbols / configuration captured**
- Extensive `Vtable for ...` blocks with slot order and function bindings.
- `Class ... size=... align=... base size=...` layout records.
- Multiple inheritance/adjustor-thunk evidence (`_ZThn16_...`, `_ZThn32_...`) and secondary vptr regions.
- Frequent `__cxa_pure_virtual` entries marking abstract interface points.
- Heavy coverage of:
  - Graphics View framework: `QGraphicsItem` family, `QGraphicsTextItem`, `QGraphicsWidget`, `QGraphicsProxyWidget`, `QGraphicsScene` and scene event classes.
  - Graphics effects/layout/transforms: `QGraphicsEffect`, `QGraphicsBlurEffect`, `QGraphicsLayout`, `QGraphicsAnchorLayout`, `QGraphicsTransform`, `QGraphicsScale`, `QGraphicsRotation`.
  - Widgets/model-view stack: `QHeaderView`, `QListView/QListWidget`, `QTableView/QTableWidget`, `QTreeView/QTreeWidget`, delegates, editors, plus common widgets (`QLineEdit`, `QMenu`, `QToolBar`, `QTextEdit`, etc.).

**Dependencies visible from the ABI graph**
- Core Qt object model: `QObject` metaobject virtuals (`metaObject`, `qt_metacast`, `qt_metacall`) across many classes.
- Widget hierarchy dependence: `QWidget`, `QFrame`, `QAbstractScrollArea`, `QAbstractItemView`, `QPaintDevice`.
- Graphics hierarchy dependence: `QGraphicsItem`, `QGraphicsObject`, `QGraphicsLayoutItem`, `QEvent`.
- This file is clearly tied to one toolchain/target ABI (`linux-gcc-amd64`).

**Integration role**
- Serves as a golden baseline for Qt’s BIC (binary compatibility) tests: generated ABI dumps are diffed against this data to detect breaks (vtable reordering, size/offset changes, virtual signature movement).
- Especially important for public API classes where ABI stability is required across patch/minor releases.

**Risks / caveats**
- Highly compiler/platform-specific; not portable to Clang/MSVC/other architectures.
- Even harmless source edits (new virtuals, reordered bases, padding changes) can trigger ABI diff failures.
- Chunk is partial (starts mid-sequence, ends truncated at `QWidgetAction` vtable), so complete class coverage is not guaranteed from this slice alone.

**Study notes**
- Repeated vtable “shape families” (e.g., many 64–72-entry widget tables) are useful for spotting accidental divergence.
- Presence of adjustor thunks is a key signal of MI ABI complexity; these are high-risk areas for regressions.
- For deeper analysis, correlate this snapshot with neighboring chunks and the test harness that generates/compares these dumps.

### Chunk 4: `chunk-115f773b0823-00004-of-00005`

## Chunk Notes: `sources/desktop/qtbase/tests/auto/bic/data/qt.6.11.0.linux-gcc-amd64.txt` (chunk 4/5)

### Purpose
This chunk is an ABI snapshot for Qt 6.11.0 on Linux/GCC/amd64, used by `qtbase` auto BIC tests to validate binary compatibility.  
It records vtable layouts, class sizes/alignments, inheritance graphs, and thunk offsets for exported Qt types.

### Important symbols and configuration
- File naming encodes test target: `qt.6.11.0.linux-gcc-amd64` (Qt version + toolchain/platform ABI).
- ABI artifacts shown:
  - `Vtable for ...`, `Class ... size= align=`
  - RTTI/vtable symbols like `_ZTV*`, `_ZTI*`
  - this-adjustor thunks like `_ZThn16_*`, `_ZThn40_*`
  - pure-virtual markers `__cxa_pure_virtual`
- Frequent `QPrivateSignal` empty helper types indicate Qt signal API pattern stability.
- Multiple inheritance offsets are explicit (for example `QPaintDevice`/`QSurface` secondary bases in `QOpenGLWindow`).

### Dependencies surfaced in this chunk
- Core/object model: `QObject`, `QWidget`, `QDialog`, `QPaintDevice`, item models.
- OpenGL stack: `QOpenGL*`, `QAbstractOpenGLFunctions`, versioned backend function tables (`1.0` through `4.5`, core/deprecated).
- Qt Designer interfaces/extensions: many `QDesigner*Interface` and extension APIs.
- SQL stack: `QSqlDriver`, `QSqlResult`, `QSql*Model` hierarchy.
- Help stack: `QHelp*` engines/models/widgets.
- Network stack: `QAbstractSocket`, `QTcpSocket`, `QSslSocket`, `QNetwork*`, `QLocal*`, `QDns*`.
- Print stack: `QAbstractPrintDialog`, `QPrinter`, preview/dialog classes.
- QML/Quick stack: `QJSEngine`, `QQmlEngine`, `QQmlComponent`, `QQuickItem`, `QQuickFramebufferObject`.
- Vulkan C structs (`Vk*`) with fixed size/alignment entries.

### Integration role
This data is the golden reference consumed by ABI-check tests. Build/test tooling compares current generated ABI dumps against this file; changes in size, vtable slot order, inheritance offsets, or symbol presence indicate potential source/binary compatibility breaks.

### Risks and compatibility sensitivity
- Highly toolchain/target specific; mismatched compiler flags or ABI mode can cause noise.
- Vtable slot drift is high-risk: reordering virtuals or changing overrides breaks plugin/consumer binaries.
- Multiple inheritance thunk offset changes (`-16`, `-40`) are ABI-breaking even if source compiles.
- Large interface surfaces (`QDesigner*`, `QSql*Model`, `QQuickItem`) increase accidental ABI regression risk.
- Chunk is partial and ends mid-`VkImageResolve` record; full-file context is required for exhaustive conclusions.

### Study notes
- Treat this as ABI contract data, not behavioral docs.
- For regressions, diff by class family and first identify:
  - size/alignment deltas,
  - vtable index moves,
  - base-layout/offset changes.
- Prioritize reviewing polymorphic framework extension points (`QDesigner*`, `QNetworkReply`, `QQmlExtensionPlugin`, `QQuickItem`) because downstream plugins/subclasses depend on exact layout.

### Chunk 5: `chunk-115f773b0823-00005-of-00005`

## `sources/desktop/qtbase/tests/auto/bic/data/qt.6.11.0.linux-gcc-amd64.txt` (chunk 5/5)

- **Purpose**
  - This chunk is an ABI snapshot segment for Qt 6.11.0 on Linux/GCC/amd64.
  - It records class/struct layout metadata (`size`, `align`, inheritance) and vtable slot order, not runtime behavior.

- **Important symbols / configuration visible in this chunk**
  - Massive Vulkan ABI surface: many `Vk*` structs, including core (`Vulkan11/12/13`) and extension/vendor types (`KHR`, `EXT`, `NV`, `AMD`, `QCOM`, `HUAWEI`, `VALVE`, `INTEL`, etc.).
  - Qt Quick + Scene Graph ABI-critical classes and vtables:
    - `QQuickTextureFactory`, `QQuickImageProvider`, `QQuickAsyncImageProvider`
    - `QQuickPaintedItem`, `QQuickRhiItem`, `QQuickWindow`, `QQuickView`
    - `QSGNode` family (`QSGGeometryNode`, `QSGClipNode`, `QSGTransformNode`, `QSGRenderNode`, `QSGTextNode`, etc.)
    - `QSGMaterial` / `QSGMaterialShader` / texture-material classes
  - Test/support classes also appear: `QAbstractItemModelTester`, `QSignalSpy`, `QTestEventLoop`.
  - Graphics-related Qt extras: `QSvgGenerator`, `QSvgRenderer`.
  - File naming encodes platform baseline: `qt.6.11.0.linux-gcc-amd64`.

- **Dependencies indicated by symbols**
  - Vulkan headers/ABI types.
  - Qt modules implied by class families: Qt Quick, Qt QML, Qt GUI/Windowing, Qt Test, Qt SVG.
  - C++ ABI details (vtable layout, thunks, pure-virtual slots) tied to GCC/Linux ABI.

- **Integration role**
  - Acts as a golden ABI data file for `qtbase` binary compatibility tests (BIC).
  - Used to detect ABI drift/regressions across Qt builds by comparing type layouts and virtual method tables.

- **Risks / maintenance concerns**
  - Highly toolchain/platform-specific; using a different compiler/target can invalidate comparisons.
  - Header churn (especially Vulkan extension growth) can produce noisy diffs.
  - Vtable slot or inheritance-offset changes in public/protected classes may indicate real binary breaks.
  - Pointer-like addresses in dump entries are incidental and should not be treated as stable identifiers.

- **Study notes**
  - Treat this as structural ABI data, not API docs.
  - For ABI review, focus on:
    - class size/alignment deltas,
    - vtable entry order changes,
    - multiple-inheritance/thunk sections (notably `QQuickPaintedItem`, `QQuickRhiItem`, `QQuickWindow`/`QSurface`).
  - Grouping symbols by subsystem (Vulkan structs vs QQuick vs QSG vs QTest) helps triage large diffs quickly.
