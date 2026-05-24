# Research: sources/desktop/qtbase/tests/auto/bic/data/QtConcurrent.6.2.0.linux-gcc-amd64.txt

Source group: `group-014881-649a9fed7a78`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/bic/data/QtConcurrent.6.2.0.linux-gcc-amd64.txt`

### Purpose
ABI baseline snapshot for Qt 6.2.0 `QtConcurrent` on `linux-gcc-amd64`.  
It records class layouts (`size`, `align`, inheritance), vtables/VTTs, and selected symbolized type metadata used by binary-compatibility tests.

### Important symbols / configuration
- Filename encodes the ABI target matrix: `QtConcurrent` + `6.2.0` + `linux-gcc-amd64`.
- Core QtConcurrent ABI anchors present:
  - `QtConcurrent::ThreadEngineBase` (vtable with `run/start/finish/threadFunction/shouldStartThread/shouldThrottleThread`)
  - `QtConcurrent::TaskStartParameters`
  - `QtConcurrent::ThreadEngineBarrier`
  - `QtConcurrent::BlockSizeManager`
  - `QtConcurrent::Median`
- Concurrency/future substrate visible:
  - `QFutureInterfaceBase`, `QFutureWatcherBase`, `QThread`, `QThreadPool`, `QRunnable`
  - `std::__future_base::*`, `std::thread`, `std::mutex`, `std::condition_variable`
- QtCore object model ABI is heavily represented (`QObject`, `QAbstractItemModel` family, `QIODevice` family, etc.), plus many `std::*` and glibc/pthread structs.

### Dependencies
- Strongly tied to:
  - QtCore/QtConcurrent public and internal types
  - libstdc++ ABI (many `std::__*` internals, vtables, RTTI symbols)
  - glibc/pthread ABI structs (`pthread_*`, `timespec`, etc.)
  - GCC Itanium C++ ABI symbol conventions (`_ZTV*`, `_ZTI*`, construction vtables, VTTs)

### Integration role
Serves as golden data for `qtbase/tests/auto/bic` checks.  
Test tooling compares current build ABI against this snapshot to detect binary compatibility drift, especially class size/layout and virtual dispatch surface changes.

### Risks
- Toolchain sensitivity: different GCC/libstdc++/glibc revisions can change non-Qt internals and create noise.
- Platform lock-in: this baseline is only valid for `linux-gcc-amd64`.
- High noise-to-signal ratio: huge transitive type dump can obscure meaningful QtConcurrent ABI regressions.
- Address-like tokens in entries are non-portable and not semantically meaningful for compatibility decisions.

### Study notes
- Prioritize stable ABI fields when reviewing diffs:
  - `size`, `align`, inheritance graph
  - vtable entry order and presence of pure virtual slots
  - exported type identity (`_ZTI*`) for key QtConcurrent classes
- De-prioritize libstdc++ internal template helper types unless they affect exposed Qt ABI.
- For regressions, start from `QtConcurrent::*`, then `QFuture*`/threading classes, then only drill into STL/glibc fallout if needed.

