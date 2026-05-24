# Research: sources/desktop/qtbase/tests/auto/bic/data/QtDBus.6.0.0.linux-gcc-amd64.txt

Source group: `group-014885-d01abb702160`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/bic/data/QtDBus.6.0.0.linux-gcc-amd64.txt`

**Purpose**
- Golden ABI snapshot for the QtDBus module on `Qt 6.0.0`, `linux`, `gcc`, `amd64`.
- Used by Qt’s BIC (binary/source compatibility) tests to detect ABI drift by comparing class layout and virtual table structure against this baseline.

**Important symbols / configuration captured**
- ABI metadata per type: `size`, `align`, `base size`, inheritance chain, and emptiness/nearly-empty status.
- Vtable/VTT layouts with exact slot ordering and symbol names (including pure-virtual slots).
- Key QtDBus-facing types: `QDBusAbstractAdaptor`, `QDBusAbstractInterface(Base)`, `QDBusConnection(Interface)`, `QDBusPendingCall(Watcher)`, `QDBusError`, `QDBusMessage`, `QDBusServer`, `QDBusServiceWatcher`, `QDBusVirtualObject`.
- Cross-module QObject hierarchy details (`QObject`, `QIODevice`, model/proxy classes, etc.) that affect exported ABI indirectly.
- Toolchain/ABI context is encoded in filename (`linux-gcc-amd64`), so this file is platform/compiler-specific by design.

**Dependencies revealed by the dump**
- Heavy dependence on libstdc++ ABI (`std::*`, `__gnu_cxx::*`, exception/vtable internals, futures/threading types).
- glibc/pthread/time/system structs are embedded (`__pthread_*`, `timespec`, `timeval`, etc.).
- QtCore and related foundational Qt types are pervasive (`QObject`, `QMetaObject`, `QString`, `QVariant`, threading, I/O, model/view).
- DBus API ABI therefore sits on top of both QtCore ABI and compiler/runtime ABI.

**Integration role**
- Serves as test input data under `tests/auto/bic/data`.
- BIC tooling likely diffs current generated ABI dump vs this reference; any size/offset/vtable order change can fail compatibility checks.
- Protects downstream binary consumers that link against QtDBus from accidental ABI breaks.

**Risks / fragility**
- Highly sensitive to compiler version, STL implementation, target architecture, and build flags; wrong environment can cause noisy failures.
- Contains many transitive/non-QtDBus types, increasing churn surface and diff noise.
- Vtable slot order and multiple-inheritance layout changes are high-impact binary breaks even when source still compiles.
- Baseline can become stale if intentionally breaking ABI between major releases without synchronized test data updates.

**Study notes**
- Focus first on exported QtDBus classes and their vtables/sizes, then inspect dependent base classes.
- Treat `size/align/base size` and vtable order as primary compatibility invariants.
- Ignore the sheer volume of STL/internal types initially; use them mainly to diagnose toolchain-induced ABI deltas.

