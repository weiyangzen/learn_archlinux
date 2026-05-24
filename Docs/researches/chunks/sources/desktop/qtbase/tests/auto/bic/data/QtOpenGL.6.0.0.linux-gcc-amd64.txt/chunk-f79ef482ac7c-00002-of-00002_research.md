## `sources/desktop/qtbase/tests/auto/bic/data/QtOpenGL.6.0.0.linux-gcc-amd64.txt` (chunk `00002/00002`)

- **Purpose**
  - This chunk is ABI-baseline data (not implementation code): class sizes, alignments, inheritance layout, and vtable slot maps used by Qt’s BIC (binary compatibility) tests for QtOpenGL on Linux/GCC/amd64.
  - It captures the expected binary shape of exported/public Qt types so regressions can be detected by diffing generated ABI dumps against this reference.

- **Important symbols/configuration observed**
  - Rich RTTI/vtable records for GUI/text classes and OpenGL classes, including:
    - `QRasterWindow`, `QOpenGLWindow` with multi-inheritance layout (`QPaintDeviceWindow` + `QWindow` + `QSurface` + `QPaintDevice`) and non-zero base offsets (`-16`, `-40` thunks).
    - `QStandardItemModel` large model vtable surface (`index/parent/data/setData/roleNames/mime/drop/sort/...`).
    - Abstract/pure-virtual markers:
      - `QSyntaxHighlighter` vtable contains `__cxa_pure_virtual`.
      - `QValidator` vtable contains `__cxa_pure_virtual` for `validate`, with `fixup` concrete.
  - OpenGL API exposure is represented by many versioned backend structs:
    - `QOpenGLFunctions_X_Y_CoreBackend` and `_DeprecatedBackend` with per-version `Functions` payload sizes (large variability, e.g. 1.0 deprecated is very large).
    - `QAbstractOpenGLFunctions::initializeOpenGLFunctions` present as key virtual API init point.
  - Utility/std template artifacts appear at the end (`__gnu_cxx::__stoa...::_Save_errno/_Range_chk`), reflecting toolchain-emitted ABI symbols included in dump output.

- **Dependencies implied by this ABI surface**
  - Core Qt object/metaobject system: `QObject`, `metaObject`, `qt_metacast`, `qt_metacall`.
  - Windowing/paint stack: `QWindow`, `QSurface`, `QPaintDevice`, `QPaintDeviceWindow`.
  - OpenGL stack: `QOpenGL*` wrappers and version-function backends/factory/profile types.
  - C++ ABI/runtime components: RTTI (`_ZTI*`), vtables (`_ZTV*`), thunk symbols (`_ZThn*`), `__cxa_pure_virtual`, libstdc++ templates.

- **Integration role in repository**
  - Serves as golden reference input for automated binary-compatibility tests under `qtbase/tests/auto/bic/data`.
  - Likely consumed by a test harness that compares current build ABI dumps to detect source changes that would break ABI guarantees for Qt 6.0.0 compatibility expectations.

- **Risks / fragility**
  - Highly platform/toolchain specific (`linux-gcc-amd64`): compiler version/flags can alter layout names/thunks and create noise.
  - Any virtual function reorder/add/remove, base-class change, or size/alignment change will trip BIC checks.
  - Presence of stdlib template internals can produce churn across libstdc++ revisions, increasing false-positive risk if not normalized by tooling.
  - As this is only chunk 2/2, upstream context (header metadata or earlier class groups) is missing from this view.

- **Study notes**
  - For ABI reviews, prioritize:
    - class `size/align`,
    - vtable ordering,
    - base offsets/thunks in multi-inheritance classes.
  - Cross-check `QOpenGLWindow` vs `QRasterWindow` layouts to understand paint/device/window ABI patterns reused across Qt GUI surfaces.
  - Treat backend `Functions` struct size changes as strong signal of OpenGL API surface evolution.
