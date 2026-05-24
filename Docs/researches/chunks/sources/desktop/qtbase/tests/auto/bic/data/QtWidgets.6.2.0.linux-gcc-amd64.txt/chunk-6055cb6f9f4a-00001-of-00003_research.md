### CHUNK: `sources/desktop/qtbase/tests/auto/bic/data/QtWidgets.6.2.0.linux-gcc-amd64.txt` (bytes `0-262144`, part `1/3`)

**Purpose**
- This is an ABI snapshot file, not hand-written source code.
- It records class layout and virtual dispatch metadata (`size`, `align`, inheritance, `vtable`, `VTT`) for a Qt 6.2.0 Linux GCC amd64 build target.
- In `tests/auto/bic/data`, it serves as a golden baseline for binary-compatibility regression checks.

**Important symbols / configuration surfaced in this chunk**
- Naming encodes baseline dimensions: module/version/platform/toolchain/arch via `QtWidgets.6.2.0.linux-gcc-amd64`.
- ABI-critical records present:
  - Class layout: `size`, `align`, base offsets, “primary-for” relationships.
  - Virtual ABI: full vtable slot ordering and pure-virtual markers (`__cxa_pure_virtual`).
  - Complex C++ ABI machinery: construction vtables, VTT entries, thunks (notably multiple inheritance in `QWindow` with `QObject` + `QSurface`).
- Large hierarchy coverage in this partial chunk includes:
  - `std`/`__gnu_cxx` runtime and containers/exceptions.
  - QtCore foundations (`QObject`, `QMetaObject`, `QThread`, `QIODevice`, `QFile*`, model/view base classes).
  - Qt event system (`QEvent` tree, pointer/input events).
  - Accessibility interfaces/events (`QAccessible*`).
  - QtGui/painting/windowing (`QPaintDevice`, `QImage`, `QPixmap`, `QWindow`, `QScreen`, `QGuiApplication`).
- Chunk ends mid-token at `QIma...`, confirming this is incomplete (`1/3`).

**Dependencies visible from ABI surface**
- Strong coupling to GCC/libstdc++ ABI (many `std::__cxx11::*`, `std::_V2::*`, GNU internals).
- glibc/pthread types appear directly (`pthread_*`, `timespec`, `__locale_struct`), reflecting platform ABI exposure.
- Qt module layering is visible through inheritance and symbol presence (Core -> Gui -> Widgets-facing types).

**Integration role**
- Used by automated BIC tests to diff current generated ABI dumps against this reference.
- Changes here imply externally observable binary interface changes, not just internal implementation edits.

**Risks / pitfalls**
- Extremely toolchain-sensitive: GCC/libstdc++ or distro ABI differences can create noisy diffs.
- Many transitive STL/runtime symbols are present; not all changes are Qt API intent.
- Vtable slot shifts, base-offset changes, or class size/alignment drift are high-severity ABI breaks.
- Because this is only chunk 1/3, conclusions about full module coverage must stay provisional.

**Study notes**
- Prioritize reviewing ABI deltas in these clusters first: `QObject` lineage, `QAbstractItemModel`/proxy models, `QEvent` hierarchy, `QIODevice`/`QFile` stack, `QWindow` MI layout, `QAccessible` interfaces.
- Treat these as highest-signal ABI indicators:
  - class `size/align`,
  - base class ordering/offset,
  - vtable entry order/count,
  - pure-virtual vs concrete transitions.
- Keep in mind this file is generated data; edits should happen in source APIs/headers and then be regenerated/validated by test tooling.
