# Research: sources/desktop/qtbase/tests/auto/bic/data/QtConcurrent.6.0.0.linux-gcc-amd64.txt

Source group: `group-014879-d8c54e5e5c77`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/bic/data/QtConcurrent.6.0.0.linux-gcc-amd64.txt`

**Purpose**
- ABI baseline snapshot for QtConcurrent on Qt 6.0.0, Linux/GCC/amd64.
- Records class layout and polymorphic ABI details (`size`, `align`, inheritance, vtables/VTTs) used by Qt’s binary-compatibility tests.

**Important symbols / configuration**
- Configuration is encoded in filename: `QtConcurrent.6.0.0.linux-gcc-amd64` (version + OS + compiler + arch).
- Core QtConcurrent ABI entries visible here:
  - `QtConcurrent::ThreadEngineBase` (with virtual API like `run`, `start`, `finish`, `threadFunction`).
  - `QtConcurrent::TaskStartParameters`, `ThreadEngineBarrier`, `BlockSizeManager`.
- Related concurrency/runtime surfaces:
  - `QFutureInterfaceBase`, `QFutureWatcherBase`, `QThread`, `QThreadPool`, `QRunnable`, mutex/condition types.
- Large transitive ABI surface included:
  - `std::*`, `__gnu_cxx::*`, pthread/glibc structs, and many `QtCore`/model/event classes (QObject hierarchy, I/O classes, model/proxy models, etc.).

**Dependencies**
- Strongly tied to GCC/libstdc++ ABI and glibc/pthread layouts.
- Depends on QtCore object model ABI (QObject vtables/signals/metaobject methods), not just QtConcurrent-local types.

**Integration role**
- Serves as golden reference data under `tests/auto/bic/data`.
- BIC test tooling likely compares current build ABI dumps against this file to detect incompatible changes in published binaries.

**Risks**
- High sensitivity to toolchain/environment drift (GCC/libstdc++/glibc version changes can alter many entries).
- Contains implementation-detail symbols (`__gnu_cxx`, internal std types) that can create noisy diffs unrelated to intentional Qt API changes.
- Baseline updates require strict reproduction conditions; otherwise false positives/negatives in ABI checks.

**Study notes**
- Prioritize reviewing QtConcurrent-prefixed and Qt public class/vtable entries over std/glibc noise.
- For break analysis, focus on:
  - changed `size/align`,
  - vtable slot order/signature changes,
  - base-class graph changes.
- If regenerating baseline, keep platform/compiler tuple identical to filename contract.

