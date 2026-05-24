# Research: sources/desktop/qtbase/src/corelib/tools/qvarlengtharray.qdoc

Source group: `group-014267-58055548d0d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/corelib/tools/qvarlengtharray.h`

- **Purpose:** Implements `QVarLengthArray<T, Prealloc>`, a low-level contiguous dynamic array with inline preallocated storage (stack/object memory) and heap fallback.
- **Important symbols/configuration:**  
  - `QVLAStorage<Size, Align, Prealloc>`: inline raw byte storage with alignment and BC size checks.  
  - `QVLABaseBase` / `QVLABase<T>`: capacity/size/pointer state and core algorithms (`reallocate_impl`, `append_impl`, `erase`, `assign_impl`, etc.).  
  - `QVarLengthArray<T, Prealloc>`: public API + STL-style API (`begin/end`, `emplace`, `push_back`, comparison, hash).  
  - Compile-time guards: `Prealloc > 0`, `std::is_nothrow_destructible_v<T>`, `QTypeInfo<T>` branches for complex/relocatable behavior.  
  - Feature/mode switches: `Q_QDOC`, `QT_DEPRECATED_SINCE`, C++20 `<=>` gates, Qt 7 inheritance-order BC branch.
- **Dependencies:** Heavy use of Qt internals (`qalloc`, `qcontainertools_impl`, `qhashfunctions`, `QtPrivate::fittedMalloc`, `q_uninitialized_relocate_n`, `sizedFree`) plus STL algorithms/iterators/memory primitives.
- **Integration role:** Foundational QtCore container used in perf-sensitive internals and public APIs; offers QList-like subset plus STL compatibility without implicit sharing.
- **Risks:**  
  - Iterator/reference invalidation on growth/reallocation.  
  - UB hazards if callers pass aliased/moved-from-in-container objects to rvalue append/erase-style ops (partly documented elsewhere).  
  - Behavior depends on `QTypeInfo` traits correctness (`isComplex`, `isRelocatable`).  
  - Manual lifetime/memory transitions (inline ↔ heap) are subtle and exception-safety is sometimes basic, not strong.
- **Study notes:** Focus on `reallocate_impl`, move ctor/assignment inline-vs-heap paths, and `erase` relocatable vs non-relocatable branches; these are core correctness/perf hotspots.

## FILE: `sources/desktop/qtbase/src/corelib/tools/qvarlengtharray.qdoc`

- **Purpose:** Public API documentation for `QVarLengthArray`, positioning it as a specialized optimization container.
- **Important symbols/configuration:** Documents constructors, resizing/reserving/squeezing, STL compatibility APIs, comparison/hash/non-member erase helpers, deprecations (`prepend`), and versioned API additions (`since` tags).
- **Dependencies:** Tied to qdoc system (`\class`, `\fn`, snippets), and conceptually to `QList` as comparison baseline.
- **Integration role:** Defines contract and behavioral expectations for users of the header implementation, including performance caveats and UB notes (notably rvalue append aliasing).
- **Risks:** Potential doc/implementation drift (e.g., subtle compare/normalization semantics, iterator invalidation details, constructor constraints).
- **Study notes:** Cross-check doc claims with `qvarlengtharray.h` around initialization, exception guarantees, and deprecated/conditional APIs.

## FILE: `sources/desktop/qtbase/src/corelib/tools/qvector.h`

- **Purpose:** Compatibility header; `QVector` functionality is effectively provided through `QList` in modern Qt.
- **Important symbols/configuration:** Includes `qlist.h`, `qcontainerfwd.h`; defines Java-style iterator aliases when `QT_NO_JAVA_STYLE_ITERATORS` is not set:
  - `QMutableVectorIterator = QMutableListIterator`
  - `QVectorIterator = QListIterator`
- **Dependencies:** Directly depends on `QList` types.
- **Integration role:** Preserves source compatibility for legacy `QVector` iterator naming without separate container implementation.
- **Risks:** Minimal local risk; main risk is user assumptions that `QVector` has independent behavior/perf characteristics in this Qt generation.
- **Study notes:** Treat this file as API shim, not algorithmic container code.

## FILE: `sources/desktop/qtbase/src/corelib/tools/qversionnumber.cpp`

- **Purpose:** Implements `QVersionNumber` behavior: segment access/export, normalization, comparison, parsing, formatting, prefix/common-prefix logic, hashing, and stream/debug operators.
- **Important symbols/configuration:**  
  - `QVersionNumber::compare`, `normalized`, `isPrefixOf`, `commonPrefix`, `toString`, `fromString`.  
  - `from_string(...)` overload set for `QLatin1StringView`, UTF-8 view, and `QStringView` (via Latin-1 conversion).  
  - Parsing uses `qstrntoull`, stores temporary segments in `QVarLengthArray<int, 32>`.  
  - `SegmentStorage` helpers (`setListData`, `resize`, `setVector`).  
  - Optional integrations guarded by `QT_NO_DATASTREAM` / `QT_NO_DEBUG_STREAM`.
- **Dependencies:** `qversionnumber.h`, `qhash`, locale parsing helper (`qlocale_tools_p.h`), optional datastream/debug APIs, and `QVarLengthArray`.
- **Integration role:** Central version semantic utility for QtCore/public consumers; supports metatype and serialization/debugging infrastructure.
- **Risks:**  
  - Marked `Qt-Security score:critical reason:data-parser`; parser must reject malformed/overflow inputs correctly.  
  - `QStringView` path converts to Latin-1: non-ASCII numeric-like text handling is intentionally narrow.  
  - Comparison semantics are segment-wise and not implicitly normalized (`1.0` vs `1` differ unless normalized first), which can surprise callers.
- **Study notes:** Validate edge cases in `fromString` (suffix index, trailing dots, overflow) and ensure callers understand `compare` vs `normalized().compare`.

## FILE: `sources/desktop/qtbase/src/corelib/tools/qversionnumber.h`

- **Purpose:** Declares `QVersionNumber` and its storage/iterator model, including compact inline storage optimization and public API surface.
- **Important symbols/configuration:**  
  - `SegmentStorage`: tagged union storing either inline signed-byte segments or heap `QList<int>*`.  
  - Inline layout constants depend on pointer size and endianness (`InlineSegmentMarker`, `InlineSegmentStartIdx`, `InlineSegmentCount`).  
  - `isUsingPointer()` uses pointer LSB tag bit; inline size encoded in marker byte.  
  - `It` iterator class: random-access const iterator returning values (no mutable segment references).  
  - API includes `compare`, `commonPrefix`, `fromString(QAnyStringView, qsizetype*)`, strong ordering declaration, optional deprecated `int*` overload.
- **Dependencies:** Qt comparison/type traits/metatype/list/span/string infrastructure; optional forward compatibility with `qtyperevision` depending on lean headers.
- **Integration role:** Public ABI/API definition for version numbers with low-allocation fast path for small segment counts and small integer values.
- **Risks:**  
  - Bit-level tagged-union storage is architecture-sensitive; correctness relies on endianness/pointer assumptions.  
  - Inline mode only stores 8-bit segment values; larger values force heap mode (important perf characteristic).  
  - Union aliasing note acknowledges historical UB concerns on some compilers.
- **Study notes:** Key to understand invariant boundaries: when data fits inline, how copy/move assignment handles pointer vs inline, and how iterator/reference typedefs intentionally model immutable-segment semantics.

