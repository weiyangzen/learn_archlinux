## CHUNK Notes — `sources/desktop/qtbase/tests/auto/bic/data/QtPrintSupport.6.0.0.linux-gcc-amd64.txt` (chunk `...00003-of-00003`)

**Purpose**
- This chunk is ABI snapshot data (vtable layouts, class sizes/alignments, inheritance graphs, thunk entries) used by Qt’s BIC tests to detect binary-compatibility regressions for `QtPrintSupport` on Linux/GCC/amd64.
- It captures the tail of the symbol surface, especially QtWidgets/PrintSupport types and related QObject-based infrastructure.

**Important symbols / configuration signals**
- Repeated `Vtable for ...` blocks with exact slot ordering and function bindings (e.g., `QPrintDialog`, `QPrintPreviewDialog`, `QTableView`, `QTreeWidget`, `QTextEdit`).
- Concrete ABI facts: `size`, `align`, `base size`, and primary/secondary base layout.
- Multiple inheritance thunks are explicit (notably `-16` entries and `_ZThn16_...` symbols), showing QWidget + QPaintDevice layout offsets.
- Abstract/interface markers via `__cxa_pure_virtual` appear in classes like `QPrintEngine`, `QStylePlugin`, `QGraphicsTransform` (for abstract virtuals).
- Print stack-specific classes present here: `QAbstractPrintDialog`, `QPageSetupDialog`, `QPrintDialog`, `QPrinter`, `QPrintEngine`, `QPrinterInfo`, `QPrintPreviewDialog`, `QPrintPreviewWidget`.

**Dependencies observed**
- Heavy dependence on QtCore (`QObject`, metaobject methods), QtGui (`QPaintDevice`, `QPainter`, text/document layout), QtWidgets (`QWidget`, `QDialog`, item views, controls), and QtPrintSupport.
- Toolchain/ABI coupling to GCC Itanium C++ ABI mangling (`_ZTV`, `_ZTI`, `_ZThn...`).
- Some libstdc++ template artifact types (`__gnu_cxx::__stoa...`) are included in the dump tail.

**Integration role**
- Acts as a golden ABI reference consumed by automated BIC tests; current builds are compared against this file to catch incompatible vtable/order/size changes.
- Especially important for plugin/extender ecosystems that subclass Qt widgets/dialogs or rely on stable virtual dispatch.

**Risks / fragility**
- False alarms across compiler/version/flags/arch changes, since exact vtable/thunk layout is ABI- and toolchain-sensitive.
- High-risk classes are those with deep inheritance and many overrides (`QTreeView`, `QTableWidget`, `QTextBrowser`, print dialogs).
- Changes in virtual function order, added virtuals in middle, or class size/alignment shifts can silently break downstream binaries.
- Noise risk: unrelated standard-library template artifacts in the same dump can distract from Qt API/ABI signals.

**Study notes**
- Prioritize diffing these fields for compatibility reviews: class `size/align`, vtable entry count/order, and thunk offsets.
- For PrintSupport changes, track `QAbstractPrintDialog` → `QPrintDialog`/`QPageSetupDialog` and `QPrinter`/`QPrintEngine` first.
- For QWidget-derived types, verify secondary-base (`QPaintDevice`) thunk stability (`_ZThn16...`) because it signals MI layout consistency.
