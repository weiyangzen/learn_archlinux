# Research: sources/desktop/qtbase/tests/auto/bic/data/QtTest.6.1.0.linux-gcc-amd64.txt

Source group: `group-014895-eb08fb56e92e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/bic/data/QtTest.6.1.0.linux-gcc-amd64.txt`

### Purpose
This file is an ABI snapshot fixture for Qt’s binary compatibility tests (`tests/auto/bic`). It records class layout and virtual-table metadata for a Linux/GCC/amd64 build of QtTest 6.1.0, so test tooling can detect ABI drift across builds/releases.

### Important symbols / configuration signals
- Repeated `Class ... size=... align=...` blocks capture object layout invariants.
- `Vtable for ...` and `VTT for ...` blocks capture virtual dispatch/MI layout invariants.
- Contents span:
  - STL/libstdc++ internals (`std::*`, `__gnu_cxx::*`, futures/threading, iostreams, exceptions).
  - glibc/pthread/system structs (`pthread_*`, `timespec`, `_IO_FILE`, etc.).
  - QtCore/QtTest-facing types (`QObject`, `QAbstractItemModel`, `QIODevice`, `QThread`, `QSignalSpy`, `QTestEventLoop`, etc.).
- Filename encodes the baseline tuple: `QtTest.6.1.0.linux-gcc-amd64` (version + platform + compiler family + arch).

### Dependencies
- Compiler ABI behavior (GCC C++ ABI details).
- libstdc++ version and its internal type graph.
- glibc/pthread headers and platform data model (LP64 amd64).
- Qt module headers and moc-generated metaobject/vtable surfaces.

### Integration role
- Serves as “golden” expected output in BIC tests.
- Comparison tooling likely diffs current dump vs this file to flag:
  - size/alignment changes,
  - vtable slot/order changes,
  - inheritance graph changes.
- Acts as a release guardrail to preserve binary compatibility promises.

### Risks
- High brittleness to environment drift: compiler/libstdc++/glibc updates can change many entries without Qt API changes.
- Very noisy, transitive surface (thousands of symbols) makes root-cause triage costly.
- Internal/implementation-detail symbols (`__gnu_cxx`, `std::__detail`) may create false-positive churn if baselines are reused across toolchains.

### Study notes
- Treat this as generated test data, not hand-maintained logic.
- When ABI diffs appear, prioritize Qt public types first (`QObject` family, models, I/O, threading, QtTest classes) before stdlib/internal noise.
- Keep baselines partitioned by exact toolchain/target tuple; cross-tuple reuse is unreliable.

