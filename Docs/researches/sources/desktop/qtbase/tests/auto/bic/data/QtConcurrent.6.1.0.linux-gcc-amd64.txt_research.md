# Research: sources/desktop/qtbase/tests/auto/bic/data/QtConcurrent.6.1.0.linux-gcc-amd64.txt

Source group: `group-014880-22ddce34f087`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/bic/data/QtConcurrent.6.1.0.linux-gcc-amd64.txt`

- **Purpose:** ABI baseline snapshot for Qt 6.1.0 (`linux-gcc-amd64`) used by QtBase BIC tests. It records class layout and virtual table shape so later builds can be checked for binary compatibility regressions.
- **Important symbols/configuration:**  
  - Encoded target tuple in filename: `QtConcurrent.6.1.0.linux-gcc-amd64` (version + OS + compiler family + arch).  
  - Core recorded fields: `size`, `align`, base-class layout, and vtable entries/slot order.  
  - QtConcurrent-facing entries visible here include `QtConcurrent::ThreadEngineBase`, `QtConcurrent::TaskStartParameters`, `QtConcurrent::BlockSizeManager`, `QtConcurrent::ThreadEngineBarrier`.  
  - Concurrency/runtime coupling is visible via `QFutureInterfaceBase`, `QFutureWatcherBase`, `QThread`, `QThreadPool`, `QRunnable`, plus many `std::*` threading/future classes.
- **Dependencies surfaced by the dump:**  
  - Heavy dependence on `libstdc++` ABI (`std::exception` hierarchy, futures, mutex/condvar, containers).  
  - glibc/pthread ABI types (`__pthread_*`, `timespec`, etc.).  
  - QtCore object model/metaobject ABI (`QObject`, model/proxy classes, `QIODevice` lineage, event classes).
- **Integration role in repo/tests:** Golden data file for automated BIC comparison in `tests/auto/bic`; test tooling diffs current generated ABI against this reference to catch incompatible class/vtable/layout changes.
- **Risks:**  
  - Toolchain-sensitive: compiler/libstdc++ updates can create noise unrelated to Qt source changes.  
  - Platform-specific: baseline is not portable across OS/arch/compiler triples.  
  - High churn surface from non-Qt symbols can obscure meaningful QtConcurrent ABI breaks if filtering is weak.
- **Study notes:**  
  - Prioritize Qt-owned symbols (especially `QtConcurrent::*`, `QFuture*`, `QThread*`) over `std::*` bulk when reviewing diffs.  
  - Vtable slot order and class size/alignment changes are the highest-signal ABI break indicators.  
  - Treat this file strictly as a compatibility contract artifact, not behavioral documentation.

