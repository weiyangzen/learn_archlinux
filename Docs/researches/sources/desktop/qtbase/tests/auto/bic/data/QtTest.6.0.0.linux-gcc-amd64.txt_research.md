# Research: sources/desktop/qtbase/tests/auto/bic/data/QtTest.6.0.0.linux-gcc-amd64.txt

Source group: `group-014894-475b1273eaba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/bic/data/QtTest.6.0.0.linux-gcc-amd64.txt`

**Purpose**
- Golden ABI snapshot for Qt’s BIC (binary compatibility) tests on `QtTest` for `Qt 6.0.0` / `linux` / `gcc` / `amd64`.
- Captures type layout and virtual dispatch metadata used to detect ABI drift across builds.

**Important symbols / configuration captured**
- Per-type memory ABI: `size`, `align`, base layout, inheritance chains.
- Polymorphic ABI: `Vtable`, `VTT`, and construction vtables (notably for iostream and QObject hierarchies).
- Large coverage of:
  - C++ runtime/STL (`std::*`, `__gnu_cxx::*`, `__pstl::*`)
  - libc/pthread structs (`pthread_*`, `timespec`, `timex`, etc.)
  - QtCore/QtTest classes (`QObject`, `QAbstractItemModel`, `QIODevice`, `QThread`, `QSignalSpy`, `QTestEventLoop`, etc.).
- File naming encodes ABI target tuple; this is effectively configuration for comparison scope.

**Dependencies implied**
- Compiler/stdlib ABI: GCC + libstdc++ internals (many `std::__*` and `__gnu_cxx` entries).
- Platform ABI: glibc + pthread type layouts.
- Qt module ABI: QtCore and QtTest class hierarchies and virtual interfaces.

**Integration role**
- Serves as baseline input data for automated ABI comparison tests in `qtbase/tests/auto/bic`.
- Test pipeline likely regenerates current dump and diffs against this file to flag binary-incompatible changes.

**Risks / fragility**
- Highly toolchain-sensitive: GCC/libstdc++ or glibc updates can cause non-Qt diffs/noise.
- Platform-specific baseline (`linux-gcc-amd64`): not portable to other compilers/architectures.
- Includes many internal/runtime types; can obscure meaningful Qt API/ABI regressions.
- Text dump scale is large, making manual triage error-prone.

**Study notes**
- Prioritize diffs in Qt public-facing classes and virtual method tables over STL/internal noise.
- Watch for ABI break indicators: changed `size/align`, base reordering, new/removed virtual slots, reordered vtable entries.
- Use this file as a strict historical contract for this exact environment, not as a cross-platform ABI reference.

