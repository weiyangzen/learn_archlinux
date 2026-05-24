# Research: sources/desktop/qtbase/tests/auto/bic/data/QtCore.6.0.0.linux-gcc-amd64.txt

Source group: `group-014882-945316dc8757`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/bic/data/QtCore.6.0.0.linux-gcc-amd64.txt`

### Purpose
This is a **golden ABI snapshot** for `QtCore` (Qt 6.0.0, Linux, GCC, amd64) used by Qt’s `tests/auto/bic` flow to detect binary compatibility regressions.

### Important symbols / configuration captured
- **Class layout metadata**: `size`, `align`, `base size`, inheritance chains.
- **Virtual ABI metadata**: full **vtable/VTT layouts**, including slot order and pure virtual markers.
- **Cross-cutting ABI surface**:
  - STL/libstdc++ types (`std::exception`, `std::type_info`, `std::future_error`, iterators, hash internals).
  - libc/glibc/pthread structs (`pthread_*`, `timespec`, `locale`, `_IO_FILE`).
  - Core Qt types and hierarchies (`QObject`, `QCoreApplication`, `QIODevice/QFile`, model/proxy model families, animation classes, threading classes, JSON/CBOR/XML classes, etc.).
- **Target/toolchain fingerprint**:
  - Itanium ABI symbol naming (`_ZTV...`, `_ZTI...`).
  - GCC/libstdc++ internal namespaces (`__gnu_cxx`, `std::__detail`), implying compiler+stdlib coupling.

### Dependencies
- Build/runtime ABI depends on:
  - **Compiler ABI** (GCC C++ ABI behavior).
  - **libstdc++ version** (internal type graph and vtables).
  - **glibc/pthread ABI** for C structs/types appearing in the dump.
  - **QtCore public/private class definitions** for exported/visible types.

### Integration role
- Acts as a **reference artifact** in automated BIC checks: current build output is compared against this file.
- Flags changes in exported object layout or virtual dispatch shape that could break downstream binary consumers.

### Risks
- **Environment sensitivity**: compiler/libstdc++/glibc upgrades can cause non-functional diffs.
- **Noise from non-Qt symbols**: many STL/glibc internals increase churn and review burden.
- **High ABI fragility areas**:
  - Classes with virtual methods (vtable slot order changes are breaking).
  - Public value types (size/alignment/base layout changes are breaking).
- **False positives** likely if comparison is run with mismatched toolchain/target tuple.

### Study notes
- Prioritize deltas in:
  - `QObject`-derived public APIs and model/proxy hierarchies.
  - `QIODevice`/`QFile*` family virtual tables.
  - Threading/future-facing classes (`QThread`, `QFutureInterfaceBase`, std future machinery).
- Treat pointer addresses in dump lines as incidental; ABI signal is in **structure/ordering**, not runtime addresses.
- For triage, classify changes as:
  1. layout-only (size/align/base),
  2. vtable-slot changes,
  3. inheritance graph changes,
  4. toolchain-induced noise.

