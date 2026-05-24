# Research: sources/desktop/qtbase/src/corelib/tools/qhashfunctions.h

Source group: `group-014262-9690360f60ec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/corelib/tools/qhash.cpp`

- Purpose: Runtime implementation of Qt’s hashing backend, including seeded hashing, CPU-dispatched fast paths, and concrete `qHash(...)` overloads for core types (`QByteArrayView`, `QStringView`, `QLatin1StringView`, floating types, etc.).
- Important symbols/config:
  - `HashSeedStorage` + global `qt_qhash_seed`: process-wide hash seeding with env override via `QT_HASH_SEED`.
  - `qHashBits(...)`: central raw-bytes hashing entry point; chooses AES/VAES/ARM-crypto path when available, fallback otherwise.
  - `murmurhash(...)` and SipHash (`../../3rdparty/siphash/siphash.cpp`) as fallback primitives.
  - `ZeroExtension` + `ByteToWord` path: keeps Latin-1 hashing aligned with UTF-16 semantics.
  - Feature gates: `AESHASH`, `QT_COMPILER_SUPPORTS_HERE(AES|SSE4_2|VAES|CRYPTO)`, `QHASH_AES_SANITIZER_BUILD`, `QT_BOOTSTRAPPED`.
- Dependencies:
  - Public API contracts from `qhash.h` / `qhashfunctions.h`.
  - Private runtime/platform helpers: `qrandom_p.h`, `qsimd_p.h`, `qCpuHasFeature(...)`, `QRandomGenerator`.
  - External algorithm source: SipHash 3rd-party file.
- Integration role:
  - Supplies the seed behavior used by `QHash`/`QMultiHash` table operations.
  - Implements hashing behavior used by generic container logic in headers.
  - Carries extensive QDoc for `QHash`/`QMultiHash` APIs, behavior, and compatibility notes.
- Risks:
  - Complex architecture-specific SIMD/AES code paths increase maintenance and correctness risk.
  - Sanitizer-specific disabling indicates known “safe but noisy” memory access patterns in AES path.
  - Deterministic seed mode (`QT_HASH_SEED=0`) weakens collision-attack resistance if used in production.
  - Behavioral compatibility constraints across Qt versions are delicate (documented legacy paths, deprecated seed APIs).
- Study notes:
  - Read `qHashBits(...)` first, then trace fallback vs AES dispatch.
  - Compare `qHash(QLatin1StringView, ...)` vs `qHash(QStringView, ...)` to understand cross-encoding consistency.
  - Track seed lifecycle through `QHashSeed::{globalSeed,setDeterministicGlobalSeed,resetRandomGlobalSeed}`.

## `sources/desktop/qtbase/src/corelib/tools/qhash.h`

- Purpose: Full template implementation of `QHash<Key,T>` and `QMultiHash<Key,T>`, including storage layout, iterators, detach/copy-on-write, insert/find/erase APIs, and heterogeneous lookup-enabled overload sets.
- Important symbols/config:
  - `QHashPrivate::Node`, `MultiNode`, `MultiNodeChain`: value storage models for single-value vs multi-value hash entries.
  - `SpanConstants` + `Span<Node>`: compact bucket/span layout (128 buckets/span, byte offsets), minimizing overhead.
  - `GrowthPolicy::{bucketsForCapacity,bucketForHash}`: power-of-two bucket sizing and indexing.
  - `Data<Node>`: core hash-table state (`ref`, `size`, `numBuckets`, `seed`, `spans`) and algorithms (`findBucket`, `rehash`, `erase`).
  - API additions: `TryEmplaceResult`, `tryEmplace`, `tryInsert`, `insertOrAssign`, STL-compat wrappers.
  - SFINAE constraints for heterogeneous search and constructibility (`if_heterogeneously_searchable`, `if_key_constructible_from`).
- Dependencies:
  - `qhashfunctions.h` (`qHash`, `qHashEquals`, heterogeneous traits, hash combiners).
  - Qt container infrastructure (`qcontainertools_impl.h`, iterators, refcount, traits).
  - Relies on non-throwing destructors for stored types (`static_assert`).
- Integration role:
  - Primary container implementation used throughout QtCore and user code.
  - Uses seeded `qHash` from `qhashfunctions.h`/`qhash.cpp` for bucket placement and anti-collision randomization.
  - Provides both Qt-style and STL-style APIs, including key/value range iterators.
- Risks:
  - Open-addressing erase logic (hole-fix reinsertion) is correctness-critical and easy to regress.
  - Copy-on-write + iterator invalidation semantics are subtle.
  - Template/SFINAE overload matrix is large; risk of ambiguous resolution or behavior drift across compilers.
  - `QMultiHash` maintains both bucket count (`d->size`) and logical entry count (`m_size`), requiring strict consistency.
- Study notes:
  - Start with `Data::findBucketWithHash`, `findOrInsert`, `erase`, `rehash`.
  - Then examine public `QHash` mutating methods for detach behavior (`emplace`, `tryEmplace_impl`, `erase`).
  - Review `QMultiHash` chain handling separately (`insertMulti`, `take`, `remove(key,value)`, iterators over chains).

## `sources/desktop/qtbase/src/corelib/tools/qhashfunctions.h`

- Purpose: Hash-function interface layer and utilities: `qHash` overloads for fundamental/Qt types, seed API declarations, hash combiners (`qHashMulti`, range hash), heterogeneous-search traits, and `std::hash` bridges for selected Qt types.
- Important symbols/config:
  - `QHashSeed` API declaration (implemented in `qhash.cpp`).
  - `QHashPrivate::hash(size_t,size_t)`: core integer mixing primitive.
  - `QHashHeterogeneousSearch<...>` specializations (notably `QString`/`QStringView`/`QLatin1StringView`, `QByteArray`/`QByteArrayView`; some gated by `#ifndef Q_PROCESSOR_ARM`).
  - Qt 6 compatibility layer for single-arg `qHash` adapter; deprecation path toward Qt 7 two-arg-only hashing.
  - `qHashMulti`, `qHashMultiCommutative`, `qHashRange`, `qHashRangeCommutative`.
  - Macros to specialize `std::hash` by forwarding to seeded Qt `qHash`.
- Dependencies:
  - Qt string and byte-array types, optional `QBitArray`.
  - Standard `<functional>`, `<numeric>`, `<utility>`.
  - Runtime hash implementations exported from `qhash.cpp` (`qHashBits`, string/bitarray overloads, float-family overload exports).
- Integration role:
  - Contract layer consumed by `qhash.h` generic container templates and by user-defined key types.
  - Defines how seed propagates through composite hashing helpers and compatibility behavior.
  - Bridges Qt hashing into STL unordered containers for key Qt types.
- Risks:
  - Compatibility code (`QT6_ONLY/QT7_ONLY`, single-arg adapter) can hide behavior differences during migration.
  - Heterogeneous search correctness depends on the guarantee that cross-type equal keys hash identically.
  - `std::hash` forwarding seeds with `qHash(std::hash<int>{}(0))`; any change here affects interop hash stability expectations.
- Study notes:
  - Read `QHashPrivate::hash` and primitive overloads first.
  - Then inspect compatibility adapter and heterogeneous traits.
  - Finally trace combiners (`QHashCombine*`) to understand how container/key aggregation behaves.

