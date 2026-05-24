# Research: sources/desktop/qtbase/src/corelib/tools/qiterator.qdoc

Source group: `group-014263-2b19efcd9da4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/corelib/tools/qiterator.h`
- **Purpose**: Defines Qt’s iterator helper layer: legacy Java-style iterator class generators (`Q_DECLARE_*_ITERATOR`) and modern key/value adapter utilities (`QKeyValueIterator`, `QKeyValueRange`).
- **Important symbols/config**:  
  - `QT_NO_JAVA_STYLE_ITERATORS` gates all Java-style iterator macro expansions.  
  - `Q_DISABLE_BACKWARD_ITERATOR` uses `QtPrivate::IfIteratorCanMoveBackwards` to SFINAE-disable reverse ops for forward-only iterators.  
  - `QKeyValueIterator<Key,T,Iterator,Traits>` wraps associative iterators and exposes `std::pair<Key,T>` semantics (`operator*`, arrow proxy).  
  - `QKeyValueRangeStorage` and `QKeyValueRange` provide `begin()/end()` over `keyValueBegin()/keyValueEnd()`, with `std::ranges::view_base` when ranges are available.
- **Dependencies**: `qglobal.h`, `qcontainertools_impl.h`, optional `<ranges>`, and container iterator APIs (`begin/end`, `constBegin/constEnd`, `key()/value()`).
- **Integration role**: Shared core infrastructure used by `QList`, `QMap`, `QHash`, etc. for both old Java-style APIs and STL/ranges-friendly key/value traversal.
- **Risks**:  
  - Java-style mutable iterators keep internal “last visited” state (`n`); misuse (`remove/setValue/value` before traversal step) is UB/assert territory.  
  - Reverse operations may be unavailable depending on iterator category.  
  - `operator->` on `QKeyValueIterator` returns proxy object, not stable pointer into container storage.
- **Study notes**: Track migration path from Java-style iterators to STL/ranges; understand `Traits` customization for non-standard iterators.

## `sources/desktop/qtbase/src/corelib/tools/qiterator.qdoc`
- **Purpose**: API documentation for `QKeyValueIterator` and all Java-style iterators (`QListIterator`, `QMutableListIterator`, `QMapIterator`, `QMutableMapIterator`, etc.).
- **Important symbols/config**: Documents semantics of `next/previous/peek/find/remove/setValue`, and explicitly warns about implicit-sharing iterator pitfalls.
- **Dependencies**: Mirrors declarations from `qiterator.h` and generated iterator classes in container headers.
- **Integration role**: Defines contract-level behavior (validity rules, traversal positioning, modification constraints) consumed by users and maintained as compatibility surface.
- **Risks**:  
  - Many functions note undefined behavior at front/back boundary misuse.  
  - Docs reflect both const and mutable iterator guarantees; divergence from implementation would be high risk.
- **Study notes**: Use this as authoritative behavior reference when auditing iterator bugs or compatibility regressions.

## `sources/desktop/qtbase/src/corelib/tools/qline.cpp`
- **Purpose**: Implements non-inline `QLineF` geometry operations and stream/debug operators for `QLine`/`QLineF`.
- **Important symbols/config**:  
  - `QLineF::length`, `angle`, `setAngle`, `fromPolar`, `unitVector`, `intersects`, `angleTo`.  
  - Conditional operators under `QT_NO_DEBUG_STREAM` / `QT_NO_DATASTREAM`.  
  - Uses `qt_is_finite` guard in intersection math.
- **Dependencies**: `qline.h`, `qmath.h` trig/hypot helpers, `qnumeric_p.h` finite checks, `QDataStream`, `QDebug`.
- **Integration role**: Core 2D primitive math for QtCore/painting-related codepaths and serialization/debugging interoperability.
- **Risks**:  
  - `unitVector()` divides by length with no explicit zero-length guard in body; relies on caller discipline/docs (`non-null` expectation).  
  - `intersects()` uses exact `denominator == 0` check for parallelism; floating precision edge cases may classify near-parallel lines unexpectedly.  
  - Angle normalization uses fuzzy comparisons around 360.
- **Study notes**: Compare docs’ geometric guarantees with numeric robustness in implementation; intersection algorithm is Graphics Gems-derived.

## `sources/desktop/qtbase/src/corelib/tools/qline.h`
- **Purpose**: Public declarations and extensive inline implementations for `QLine` (int) and `QLineF` (floating-point).
- **Important symbols/config**:  
  - `QLine`/`QLineF` constructors, geometry accessors, translation, center, conversions (`toLine`, `toLineF`).  
  - `QLineF::IntersectionType`.  
  - Equality/fuzzy comparison via `comparesEqual`, `qFuzzyCompare`, `qFuzzyIsNull`.  
  - API-compat toggles with `QT_CORE_REMOVED_SINCE(6, 8)`.
- **Dependencies**: `qpoint.h`, Qt comparison/type macros, `QDebug`/`QDataStream` forward declarations.
- **Integration role**: Header-level ABI/API for line primitives used widely across Qt modules; many methods are constexpr/inline for performance.
- **Risks**:  
  - `QLine` is int-bounded; overflow in client-side arithmetic remains possible (docs mention undefined behavior on out-of-range operations).  
  - `QLineF::isNull()` is fuzzy, so null-ness and exact `length()==0` can diverge.  
  - Iterator/serialization operators are optional via feature macros.
- **Study notes**: Important to distinguish exact vs fuzzy semantics and Qt 6.8+ equality API evolution.

## `sources/desktop/qtbase/src/corelib/tools/qlist.h`
- **Purpose**: Full template implementation of `QList` (Qt 6 dynamic contiguous array; `QVector` alias path in docs).
- **Important symbols/config**:  
  - Storage via `QArrayDataPointer<T>` and copy-on-write detach mechanics.  
  - Iterator classes (`iterator`, `const_iterator`) with optional `QT_STRICT_QLIST_ITERATORS`.  
  - Size/capacity APIs, `reserve/squeeze/resize/resizeForOverwrite`, modifiers (`append/prepend/insert/emplace/remove/erase/move`).  
  - `Q_DECLARE_SEQUENTIAL_ITERATOR(List)` and mutable variant connect Java-style iterators.  
  - `QStringView::toUcs4()` helper at end.
- **Dependencies**: `qarraydatapointer.h`, `qiterator.h`, `qcontainertools_impl.h`, type traits/comparison/hash support, STL algorithms/iterators.
- **Integration role**: One of Qt’s foundational containers; reused across core APIs and by `QMap` helpers returning `QList<Key>`/`QList<T>`.
- **Risks**:  
  - Implicit sharing means non-const access can detach and invalidate iterators/pointers.  
  - Some operations assert preconditions (index bounds, iterator validity); misuse in release can become UB.  
  - API has conditional behavior around rvalue refs (`pass_parameter_by_value`) and strict iterator mode.
- **Study notes**: Key for performance audits: prepend/insert/remove complexity, detach frequency, and iterator invalidation semantics.

## `sources/desktop/qtbase/src/corelib/tools/qlist.qdoc`
- **Purpose**: User-facing contract for `QList`/`QVector` alias, semantics, complexity guidance, and STL compatibility APIs.
- **Important symbols/config**: Documents Qt 6 shifts (QVector alias, C-compatible layout), implicit sharing behavior, iterator invalidation warnings, and new APIs (`resizeForOverwrite`, `assign`, `maxSize`).
- **Dependencies**: Tracks `qlist.h` API surface and examples.
- **Integration role**: Canonical behavioral/spec reference for developers; complements template-heavy implementation with constraints and complexity notes.
- **Risks**:  
  - Mismatch risk between documented invalidation/complexity and implementation changes.  
  - Explicit warnings about UB preconditions (bounds, iterator validity, reserve vs resize misuse).
- **Study notes**: Essential when evaluating behavior regressions across Qt 5→6 migration.

## `sources/desktop/qtbase/src/corelib/tools/qmakearray_p.h`
- **Purpose**: Private metaprogramming utilities for compile-time array creation and type-level quicksort-like ordering.
- **Important symbols/config**:  
  - `qMakeArray()` with optional manual element type and forwarded arguments.  
  - `QtPrivate::ArrayTypeHelper`, `ArrayType`.  
  - Type-list sort machinery: `QuickSortData`, `QuickSortFilter`, `QuickSort`, `QSortedData`.  
  - Explicit warning banner marks it as non-API/private.
- **Dependencies**: `qglobal_p.h`, `<array>`, `<type_traits>`, `<utility>`.
- **Integration role**: Internal helper for constexpr/static-data assembly patterns; supports compile-time ordered data extraction via `Values::data()`.
- **Risks**:  
  - Private header: no source/binary compatibility guarantee.  
  - Template recursion depth and compile-time cost can be high for large packs.  
  - Assumes participating `Values` types expose compatible static `data()` and comparability.
- **Study notes**: Treat as internal building block; avoid external reliance.

## `sources/desktop/qtbase/src/corelib/tools/qmap.h`
- **Purpose**: Implements implicitly shared `QMap` (unique keys) and `QMultiMap` (duplicate keys) atop `std::map`/`std::multimap`, plus iterator/key-value range integration.
- **Important symbols/config**:  
  - `QMapData<AMap>` shared backend with copy-filter/merge/erase helpers.  
  - CoW controls: `detach`, `referenceHoldingDetach`, `referenceHoldingDetachExcept(...)`.  
  - Iterators (`iterator`, `const_iterator`, `key_iterator`) and `QKeyValueIterator` typedefs.  
  - Range adapters `asKeyValueRange()` using `QtPrivate::QKeyValueRange`.  
  - Java-style iterators generated by `Q_DECLARE_ASSOCIATIVE_ITERATOR(Map/MultiMap)` and mutable variants.
- **Dependencies**: `qiterator.h`, `qlist.h`, shared-data/refcount headers, `qscopeguard`, `qpair`, STL map/algorithms.
- **Integration role**: Core associative container layer in QtCore; bridges Qt API style with STL backends and key/value iteration utilities used by algorithms and ranges.
- **Risks**:  
  - CoW + iterator/reference stability is subtle; many methods detach conditionally to protect references.  
  - Behavior differs between shared/non-shared and C++ feature availability (`__cpp_lib_node_extract`).  
  - Some operations copy large maps when shared (performance and memory spikes).
- **Study notes**: Focus on detach pathways and erase/insert/take semantics; these are the main correctness/perf hotspots in container-heavy code.

