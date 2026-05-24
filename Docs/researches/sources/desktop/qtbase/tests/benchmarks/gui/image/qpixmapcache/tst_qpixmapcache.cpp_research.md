# Research: sources/desktop/qtbase/tests/benchmarks/gui/image/qpixmapcache/tst_qpixmapcache.cpp

Source group: `group-016966-4e02dd975eb9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/benchmarks/gui/image/qpixmapcache/CMakeLists.txt`

**Purpose**
Builds a Qt benchmark executable `tst_bench_qpixmapcache` for `QPixmapCache` performance tests.

**Important symbols/configuration**
- `qt_internal_add_benchmark(...)`: Qt internal CMake helper for benchmark targets.
- `SOURCES`: `tst_qpixmapcache.cpp`.
- `LIBRARIES`: links `Qt::Gui` (for `QPixmapCache`, `QPixmap`) and `Qt::Test` (QTest/QBENCHMARK framework).

**Dependencies**
- Qt build system internals (`qt_internal_add_benchmark`).
- Qt modules: `Gui`, `Test`.

**Integration role**
- Registers this benchmark in qtbase benchmark suite; participates in CI/perf tracking for GUI image cache behavior.

**Risks**
- Uses Qt internal CMake API; portability outside qtbase/Qt superbuild is limited.

**Study notes**
- This file is minimal; most behavior lives in the C++ benchmark source.

---

### FILE: `sources/desktop/qtbase/tests/benchmarks/gui/image/qpixmapcache/tst_qpixmapcache.cpp`

**Purpose**
Implements microbenchmarks for `QPixmapCache` insert/find paths, comparing:
1. String-key API (`insert(QString, QPixmap)` / `find(QString, ...)`)
2. Key-handle API (`insert(QPixmap)` returning `QPixmapCache::Key` / `find(Key, ...)`)
Also includes a “style-like complex key” scenario.

**Important symbols/configuration**
- Test class: `tst_QPixmapCache : QObject` with QTest slots.
- Benchmark cases:
  - `insert_data()` / `insert()`
  - `find_data()` / `find()`
  - `styleUseCaseComplexKey_data()` / `styleUseCaseComplexKey()`
- `QBENCHMARK` wraps timed loops (`0..10000` inclusive).
- Global `QList<QPixmapCache::Key> keys;` used by int/key API tests.
- `styleStruct` + `qHash(styleStruct, seed)` to model structured keying via `QHash<styleStruct, QPixmapCache::Key>`.

**Dependencies**
- `<qtest.h>`: data-driven benchmarks (`QTest::addColumn`, `QFETCH`, `QBENCHMARK`).
- `<QPixmapCache>` and `QPixmap`.
- `QHash`, `QString`, `QChar`.

**Integration role**
- Provides benchmark data points for cache API tradeoffs and style-engine-like key construction overhead patterns within Qt GUI performance testing.

**Risks / caveats**
- `keys` is global and never cleared in `cleanup()`: cross-run accumulation may skew memory behavior.
- `find()` (key API branch) assumes `keys.at(i)` exists for all `i`; depends on prior successful population/order.
- In `styleUseCaseComplexKey()`, several assignments overwrite `myStruct.key` (`QChar(5)`, then `4`, `3`, later `200`), likely collapsing key uniqueness and reducing realism.
- `styleStruct` fields (`state`, `direction`, `complex`, `height`) are not initialized before hashing/equality comparisons in benchmark loop, which can make hash/equality behavior undefined/unreliable.
- `qHash(styleStruct)` hashes only `state`, causing heavy collisions for structured keys and likely distorting intended comparison.
- `QPixmap p` is default-constructed (likely null pixmap), so benchmark emphasizes cache/key machinery more than real pixmap payload handling.

**Study notes**
- Good target for understanding Qt benchmark style (`*_data` + `QFETCH` + `QBENCHMARK`).
- When interpreting results, treat this as API-overhead microbenchmark, not an end-to-end rendering workload.
- If extending research, verify whether these caveats are intentional stress patterns or latent benchmark quality issues in nearby commits/tests.

