## `sources/desktop/qtbase/tests/auto/bic/data/qt.6.5.0.linux-gcc-amd64.txt` (chunk `00005/00005`)

### Purpose
This chunk is part of a **BIC (binary compatibility) baseline dump** for Qt 6.5.0 on Linux/GCC/amd64. It records ABI-shaping facts (vtable slots, class size/alignment, inheritance) that tests can diff against newer builds.

### Important symbols / configuration surfaced in this chunk
- `QSvgGenerator`:
  - Vtable entries include destructor variants plus `QPaintDevice::devType`, `QSvgGenerator::paintEngine`, `QSvgGenerator::metric`, and inherited paint-device hooks.
  - Layout: `size=24`, `align=8`, single inheritance from `QPaintDevice`.
- `QSvgRenderer`:
  - Vtable includes Qt meta-object methods: `metaObject`, `qt_metacast`, `qt_metacall`, destructor variants, then inherited `QObject` event handlers.
  - Layout: `size=16`, `align=8`, inherits `QObject`.
  - Includes `QSvgRenderer::QPrivateSignal` empty marker type.
- Many `__gnu_cxx::__stoa<...>::_Save_errno` and `::_Range_chk` local helper classes:
  - Repeated for `char`/`wchar_t` and integer/float/double/long double conversions.
  - Indicates libstdc++ template instantiations captured in this ABI text.
- Qt private helper locals:
  - `QtPrivate::invokeMethodHelper(... )::R`
  - `QtPrivate::q_relocate_overlap_n_left_move(...QDesignerWidgetBoxInterface::Widget*...)::Destructor`

### Dependencies indicated
- Qt modules/classes: `QObject`, `QPaintDevice`, Qt meta-object system, QtPrivate internals.
- SVG stack presence via `QSvgGenerator` / `QSvgRenderer`.
- Toolchain ABI imprint from libstdc++ (`__gnu_cxx` templates).
- Designer-related type leakage in template instantiation (`QDesignerWidgetBoxInterface::Widget*`).

### Integration role in the repo
This file acts as a **golden ABI snapshot** under `qtbase/tests/auto/bic/data/`, likely consumed by auto tests to detect ABI drift (especially vtable/order/layout changes) across Qt releases or patches.

### Risks / compatibility sensitivities
- Any change to vtable slot order, virtual function set, class size, alignment, or inheritance for recorded classes can break binary compatibility checks.
- Noise from toolchain-specific template internals (`__gnu_cxx::__stoa`) makes the baseline sensitive to compiler/libstdc++ version differences.
- Cross-module/private type appearances imply seemingly unrelated refactors may still perturb ABI dumps.

### Study notes
- Treat this as **generated reference data**, not hand-maintained logic.
- For ABI investigations, prioritize:
  - vtable entry index changes,
  - class `size/align` deltas,
  - base-class relationship changes.
- When diffs involve only `__gnu_cxx` helper artifacts, verify whether it is true Qt ABI change vs toolchain drift.
