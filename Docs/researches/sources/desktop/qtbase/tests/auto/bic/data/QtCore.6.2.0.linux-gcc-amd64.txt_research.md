# Research: sources/desktop/qtbase/tests/auto/bic/data/QtCore.6.2.0.linux-gcc-amd64.txt

Source group: `group-014884-246c7f6f6414`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/bic/data/QtCore.6.2.0.linux-gcc-amd64.txt`

- **Purpose:** ABI baseline snapshot for `QtCore` on `Qt 6.2.0`, `linux`, `gcc`, `amd64`, used by the `tests/auto/bic` suite to detect binary-compatibility regressions.
- **What the data captures:** Class layout (`size`, `align`, base layout), inheritance chains, virtual tables (`Vtable for ...`), and virtual table tables (`VTT`) for a very large set of types.
- **Important symbols/configuration:** Key Qt ABI anchors appear here, including `QObject`, `QCoreApplication`, `QEvent`/subclasses, `QIODevice`/`QFileDevice`/`QFile`, `QAbstractItemModel` and proxy/list/table model families, `QThread`, `QProcess`, animation classes, and many value/container/meta types (`QString`, `QByteArray`, `QVariant`, `QMetaType`, etc.).
- **Dependency surface reflected in dump:** Strong coupling to toolchain/runtime ABI details from `libstdc++` and glibc/pthread (`std::*`, `__gnu_cxx::*`, `__cxxabiv1::*`, `pthread_*`, `timespec`, locale and iostream internals).
- **Integration role:** Serves as golden reference input for automated ABI comparison in Qt’s BIC tests; future dumps are compared against this file to flag incompatible changes.
- **Primary risks:**  
  - Toolchain drift can create noisy diffs (especially `std`/`__gnu_cxx` internals) without actual Qt API intent changes.  
  - Real ABI breaks can occur from subtle changes: class size/alignment, base-class order, vtable slot order, or pure-virtual placement.  
  - Platform specificity means this baseline should not be reused across compiler/arch/OS variants.
- **Study notes:**  
  - Prioritize diffs in Qt public classes over STL/glibc internals.  
  - For polymorphic Qt types, check vtable slot position stability (append-only is usually safer than mid-table edits).  
  - Track inheritance/layout shifts in high-impact roots (`QObject`, `QIODevice`, `QAbstractItemModel`, `QEvent`) since many downstream classes depend on them.

