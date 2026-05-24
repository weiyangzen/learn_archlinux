# Research: sources/desktop/qtbase/tests/auto/corelib/global/qrandomgenerator/tst_qrandomgenerator.cpp

Source group: `group-015090-03058eae2390`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/corelib/global/qrandomgenerator/CMakeLists.txt`
- **Purpose**: Defines the `tst_qrandomgenerator` auto-test target for Qt Core RNG behavior.
- **Important configuration**:
  - Conditional standalone bootstrap:
    - If not building inside Qt (`NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT`), it sets `cmake_minimum_required(3.16)`, creates project, and finds `Qt6BuildInternals` with `STANDALONE_TEST`.
  - Uses `qt_internal_add_test(...)` with source `tst_qrandomgenerator.cpp`.
  - Links `Qt::CorePrivate`, indicating reliance on internal/private Qt APIs.
- **Dependencies**: Qt build internals and private core library target.
- **Integration role**: Hooks this RNG test into Qt’s auto-test infrastructure in both in-tree and standalone modes.
- **Risks**:
  - Private linkage (`Qt::CorePrivate`) can break when internals change.
  - Standalone/in-tree behavior may diverge if build internals evolve.

### `sources/desktop/qtbase/tests/auto/corelib/global/qrandomgenerator/tst_qrandomgenerator.cpp`
- **Purpose**: Comprehensive behavioral and statistical test suite for `QRandomGenerator`/`QRandomGenerator64`, including deterministic behavior, bounds correctness, copy semantics, and STL interop.
- **Important symbols/configuration**:
  - `QVERIFY_3TIMES(...)`: retries flaky/probabilistic assertions up to 3 times.
  - `setRNGControl(uint)`: internal hook into `qt_randomdevice_control` (active only with `QT_BUILD_INTERNAL`).
  - `RandomGenerator` helper: constructs from either fixed control data (`RandomDataMask`) or `global()` and applies RNG control flags.
  - `defaultRngResults[]`: fixed expected sequence for default-seeded generator determinism.
  - `HAVE_FALLBACK_ENGINE`: enabled on some BSD/Windows cases without `getentropy`.
  - Many `_data()` methods use Qt’s data-driven testing to run same checks across modes: fixed, global, system, and optional system fallback.
- **Dependencies**:
  - Qt: `QTest`, `QRandomGenerator`, `QRandomGenerator64`, private `qrandom_p.h`.
  - C++ STL: `<random>`, distributions, algorithms, `std::generate_canonical`, container/iterator usage.
  - Internal-only flags/macros: `QT_BUILD_INTERNAL`, `UseSystemRNG`, `SkipSystemRNG`, `SetRandomData`, `RandomDataMask`.
- **Integration role**:
  - Verifies Qt Core RNG contract stability (sequence, API shape, range guarantees, distribution sanity).
  - Confirms compatibility as a UniformRandomBitGenerator for standard library distributions/engines.
  - Exercises both user-facing API and internal entropy-control pathways.
- **Risks / fragility points**:
  - Statistical tests can still be flaky despite retry macro; thresholds are heuristic.
  - Internal-build-gated tests (`QSKIP` otherwise) reduce coverage in non-developer builds.
  - Hardcoded default sequence tightly couples test to engine implementation; intentional algorithm changes require test updates.
  - Platform entropy/fallback differences may cause edge-case behavior divergence.
  - Equality/copy semantics around `system()` RNG are subtle and can mask state-origin misunderstandings.
- **Study notes**:
  - Start with `knownSequence`, `copying*`, `systemRng`, and `bounded*` for core behavioral contract.
  - Then inspect `quality`, `boundedQuality*`, and `qualityReal` for statistical expectations and acceptance thresholds.
  - For internal controls, cross-read private RNG control definitions in `qrandom_p.h` and implementation to map flag effects precisely.
  - STL interop coverage is split across `seedStdRandomEngines`, `stdUniform*`, `stdGenerateCanonical`, and `stdRandomDistributions`.

