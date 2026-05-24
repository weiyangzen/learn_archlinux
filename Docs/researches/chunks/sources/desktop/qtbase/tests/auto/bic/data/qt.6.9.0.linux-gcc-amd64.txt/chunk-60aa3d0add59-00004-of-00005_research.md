## CHUNK Notes: `qt.6.9.0.linux-gcc-amd64.txt` (bytes `786432-1048576`)

### Purpose
This chunk is ABI snapshot data (not executable source) for Qt 6.9.0 on Linux/GCC/amd64, used by `qtbase/tests/auto/bic` to detect binary compatibility regressions. It records class layout metadata and virtual dispatch structure.

### Important symbols/configuration captured
- Per-class ABI facts: `size`, `align`, `base size`, inheritance tree, and base offsets.
- Vtable symbols: `_ZTV*` entries with exact virtual function order.
- RTTI symbols: `_ZTI*`.
- Thunks/MI offsets: `_ZThn*`, negative offsets (for secondary base subobjects).
- Abstract interface contracts: many `__cxa_pure_virtual` slots.
- QObject/MOC ABI presence across many classes: `metaObject`, `qt_metacast`, `qt_metacall`, `QPrivateSignal`.
- Target profile encoded by filename: Qt `6.9.0`, `linux-gcc-amd64`.

### Major dependency surfaces seen in this chunk
- XML DOM wrappers: `QDom*`.
- OpenGL stack: `QOpenGL*`, versioned backend classes (`CoreBackend`/`DeprecatedBackend`), `QAbstractOpenGLFunctions`.
- Qt Designer extension/plugin interfaces: `QDesigner*`, `QExtensionManager`.
- SQL stack: `QSqlDriver`, `QSqlResult`, `QSqlQueryModel`/`QSqlTableModel`/`QSqlRelationalTableModel`.
- Help system: `QHelp*` models/widgets/engines.
- Network stack: `QAbstractSocket`, `QTcpSocket`, `QSslSocket`, `QNetworkAccessManager`, `QNetworkReply`, proxy/cache/cookie classes.
- Print stack: `QPrinter`, `QPrintDialog`, preview widgets.
- QML/Quick/Scene Graph: `QJSEngine`, `QQml*`, `QQuick*`, `QSG*`.

### Integration role in repository/tests
- Acts as a golden ABI manifest consumed by BIC tests.
- Enables diff-based validation that class memory layout and vtable shape remain stable across builds/toolchains.
- Cross-module coverage in one artifact helps catch ABI breakage even when API-level tests pass.

### Risks and what to watch
- Any class size/alignment/base-offset change can break binary compatibility.
- Reordering/adding/removing virtual methods changes vtables and breaks plugins/subclasses built against older binaries.
- Multiple inheritance cases are high risk (thunks/secondary vptr offsets), e.g. `QOpenGLWindow`, `QQuickItem` derivatives, extension plugin interfaces.
- Abstract interface changes (`__cxa_pure_virtual` slots) are especially breaking for out-of-tree implementers.
- Because this is a partial chunk, conclusions about completeness/order at file boundaries should be treated cautiously (chunk ends mid-`QQuickView` vtable block).

### Study notes
- Read this as ABI contract data, not implementation behavior.
- For compatibility triage, prioritize diffs in:
  1. `size/align/base size`
  2. vtable slot order/content
  3. inheritance offsets and thunk entries
  4. QObject metaobject-related slots across affected classes.
