## CHUNK: `sources/desktop/qtbase/tests/auto/bic/data/qt.6.1.0.linux-gcc-amd64.txt` (chunk `00004/00004`)

### Purpose
This chunk is a GCC/ELF ABI snapshot segment used by Qt’s `bic` (binary compatibility) auto-tests. It records **vtable layouts**, **class sizes/alignments**, **inheritance graphs**, and **thunk entries** for many exported Qt 6.1.0 types on Linux amd64.

### Important symbols / configuration signals
- ABI structure markers:
  - `Vtable for ...`, slot offsets (`0, 8, 16...`)
  - `Class ... size=... align=...`
  - base/primary-base chains and secondary vptrs
  - thunk symbols like `_ZThn16_...` (this-adjusting thunks for non-primary base dispatch)
  - `__cxa_pure_virtual` slots identifying abstract interface points
- Strong QObject/meta-object signature pattern:
  - `metaObject`, `qt_metacast`, `qt_metacall`, event handlers
- Large interface-heavy regions in this chunk:
  - Qt Designer interfaces (`QDesigner*`, extension interfaces)
  - Qt SQL stack (`QSqlDriver`, `QSqlQueryModel`, `QSqlTableModel`, `QSqlRelationalTableModel`, `QSqlResult`)
  - Qt Help models/widgets (`QHelp*`)
  - Qt Network stack (`QAbstractSocket`, `QTcpSocket`, `QSslSocket`, `QNetwork*`, caches/replies)
  - Print support (`QAbstractPrintDialog`, `QPrintDialog`, `QPrinter`, preview types)
  - QML/Quick/SceneGraph (`QQml*`, `QQuick*`, `QSG*`)
  - SVG (`QSvgGenerator`, `QSvgRenderer`)

### Dependencies and integration role
- Cross-module ABI coverage is explicit: Widgets, Designer, SQL, Help, Network, PrintSupport, QML, Quick, SceneGraph, SVG, TestLib.
- This file is not executable logic; it is **reference data** for ABI regression detection in tests.
- Integration contract: current build ABI dumps must match this baseline (or intentional, reviewed deltas must update baseline).

### Risks
- Any change to class layout, virtual method order, inheritance shape, or abstract method set can break binary compatibility.
- Particularly fragile areas:
  - Multiple inheritance interfaces with thunks (`_ZThn16...`)
  - Public plugin/extension interfaces (`QDesigner*`, `QQml*Extension*`, `QSG*` abstract nodes/materials)
  - Model/view and network virtuals where slot movement is easy to trigger accidentally
- False confidence risk: this is only one platform/compiler baseline (`linux-gcc-amd64`), so ABI drift can still appear on other toolchains/ABIs.

### Study notes
- Treat this as a **golden ABI map**, not API docs.
- When investigating a BIC test failure, diff by:
  1. class `size/align`
  2. vtable slot order/count
  3. added/removed pure virtuals
  4. thunk entry shifts in secondary base sections
- This final chunk shows the tail of the reference file and is broad, touching most high-level Qt framework surfaces where ABI stability matters most.
