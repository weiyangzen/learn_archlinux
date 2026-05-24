# Research: sources/desktop/qtbase/tests/auto/corelib/tools/qhashseed/tst_qhashseed_helper.cpp

Source group: `group-016056-c94c79986a88`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/tools/qhashseed/CMakeLists.txt`

- **Purpose:** Defines build targets for the `tst_qhashseed` auto test and a helper executable used by process-based test cases.
- **Important symbols/configuration:**  
  - `QT_BUILD_STANDALONE_TESTS`, `QT_BUILDING_QT`: gate for standalone test setup.  
  - `find_package(Qt6BuildInternals ... STANDALONE_TEST)`: required when building outside full Qt tree.  
  - `qt_internal_add_test(tst_qhashseed ...)`: registers the QTest binary.  
  - `qt_internal_add_executable(tst_qhashseed_helper ...)` with `OUTPUT_DIRECTORY "${CMAKE_CURRENT_BINARY_DIR}/"`: ensures helper lands next to test runtime location.
- **Dependencies:** CMake 3.16+, Qt6 build internals, Qt test build macros.
- **Integration role:** Plumbing layer that guarantees the main test can spawn `./tst_qhashseed_helper` reliably during `environmentVariable()` checks.
- **Risks:** Relative helper path assumptions (`./tst_qhashseed_helper`) depend on working directory/output layout; if packaging/runners change cwd, process tests can fail.
- **Study notes:** This file is minimal but critical for cross-mode (in-tree vs standalone) test portability.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/tools/qhashseed/tst_qhashseed.cpp`

- **Purpose:** Validates `QHashSeed` behavior for environment-driven seeding, deterministic mode, reseeding uniqueness, seed bit-quality, and (conditionally) deprecated compatibility API.
- **Important symbols/configuration:**  
  - `initMain()` + `qunsetenv("QT_HASH_SEED")`: clears env before QTest startup via `QTEST_MAIN`.  
  - `initTestCase()`: hard-stop skip if env still set to avoid polluted results.  
  - `environmentVariable_data()` cases: unset, empty, `"0"`; skips Android/OHOS due to helper binary requirement.  
  - `environmentVariable()`: launches helper via `QProcess`, compares two printed seeds to assert process-stable seed and expected zero/non-zero behavior.  
  - `deterministicSeed()`: `QHashSeed::setDeterministicGlobalSeed()` must produce `0`; reset must restore non-zero random.  
  - `reseeding()`: multiple `resetRandomGlobalSeed()` calls should produce pairwise-distinct values.  
  - `quality()`: statistical sanity checks over 24 iterations (bit population, full-bit coverage via OR, rare/forbidden bad seed pattern).  
  - Compatibility block compiled only for `< Qt 7` and deprecation window: `qGlobalQHashSeed()` / `qSetGlobalQHashSeed()`.
- **Dependencies:** `QTest`, `qhashfunctions.h`, optional `QProcess` (`QT_CONFIG(process)`), Qt version/deprecation macros, platform macros.
- **Integration role:** Acts as regression guard for hash randomization quality and compatibility guarantees that affect container hashing behavior/process reproducibility/security posture.
- **Risks:**  
  - `quality()` uses probabilistic thresholds; low-entropy/CI-VM randomness anomalies could cause flaky failures.  
  - Hardcoded helper path and 5s process timeouts can fail under unusual runners/load.  
  - Test mutates global seed state; relies on test isolation/order within this binary.
- **Study notes:** Focus on how deterministic seed (`0`) is intentional for reproducible behavior, while default mode demands high entropy and broad bit dispersion.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/tools/qhashseed/tst_qhashseed_helper.cpp`

- **Purpose:** Small “appless” probe process that prints `QHashSeed::globalSeed()` twice.
- **Important symbols/configuration:**  
  - `QHashSeed seed1/seed2 = QHashSeed::globalSeed();`  
  - `printf("%zu\n%zu\n", ...)` outputs two lines consumed by parent test.
- **Dependencies:** `qhashfunctions.h`, C stdio.
- **Integration role:** External process oracle for `environmentVariable()`; verifies per-process seed initialization behavior without QCoreApplication overhead.
- **Risks:** Uses `%zu` (portable on modern toolchains but still format-sensitive); assumes seed type converts cleanly to `size_t`.
- **Study notes:** Helper intentionally avoids Qt app setup to isolate hash seed initialization path as early/runtime-global behavior.

