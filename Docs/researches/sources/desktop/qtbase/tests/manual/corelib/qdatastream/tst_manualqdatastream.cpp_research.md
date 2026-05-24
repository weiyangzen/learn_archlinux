# Research: sources/desktop/qtbase/tests/manual/corelib/qdatastream/tst_manualqdatastream.cpp

Source group: `group-017075-a8fcf018a80d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/manual/corelib/qdatastream/CMakeLists.txt`
- **Purpose**: Registers a Qt manual test target `tst_manual_qdatastream` in the CMake build.
- **Important symbols/config**:  
  - `qt_internal_add_manual_test(...)` marks this as a manual (non-CI) test.  
  - `SOURCES`: `tst_manualqdatastream.cpp`  
  - `LIBRARIES`: `Qt::Core`  
  - `ENABLE_AUTOGEN_TOOLS uic` enables Qt autogen tooling.
- **Dependencies**: Qt internal CMake API + Qt Core module.
- **Integration role**: CMake-side entrypoint for building/running the large-data QDataStream stress test in Qt’s manual test suite.
- **Risks**: Minimal build-script risk; behavior relies on internal macro semantics and the source file doing all runtime gating.
- **Study notes**: Compare with `.pro` to ensure parity for dual build systems (CMake/qmake).

### FILE: `sources/desktop/qtbase/tests/manual/corelib/qdatastream/qdatastream.pro`
- **Purpose**: qmake equivalent of the manual test target.
- **Important symbols/config**:  
  - `CONFIG += testcase`  
  - `SOURCES += tst_manualqdatastream.cpp`  
  - `QT = core testlib`  
  - `TARGET = tst_manual_qdatastream`
- **Dependencies**: Qt Core + Qt TestLib in qmake flow.
- **Integration role**: Keeps legacy/alternate build path available for the same manual test.
- **Risks**: Potential drift from CMake config if one file is updated without the other.
- **Study notes**: Target/source naming matches CMake, indicating intended one-to-one build parity.

### FILE: `sources/desktop/qtbase/tests/manual/corelib/qdatastream/tst_manualqdatastream.cpp`
- **Purpose**: Manual stress/regression test for `QDataStream` behavior when serializing payloads larger than 4 GiB.
- **Important symbols/config**:  
  - `class tst_QDataStream : QObject` with QtTest slots.  
  - `initTestCase()` sets `QTEST_FUNCTION_TIMEOUT=9000000` and global data rows for `streamVersion` (`Qt_DefaultCompiledVersion`, `Qt_6_6`).  
  - `fill(...)` overloads generate huge datasets (`BaseSize = 4*GiB + 1`) for `QString`, `QByteArray`, `QList<char>`, `QSet`, `QMap`, `QHash`, plus C-string path via `std::string`.  
  - `stream_big<T>()` template serializes/deserializes and asserts version-dependent behavior:  
    - `< Qt_6_7`: expect `QDataStream::SizeLimitExceeded` and empty output buffer.  
    - `>= Qt_6_7`: round-trip equality checks.  
  - 64-bit gating via `#if QT_POINTER_SIZE > 4` / runtime `sizeof(void*)` checks.
- **Dependencies**: `QDataStream`, Qt containers, `QElapsedTimer`, `QTest`, `QScopeGuard`, C++ allocation exceptions, C-string utilities (`qstrlen`, `memcmp`).
- **Integration role**: Manual validation of the 4 GiB size-limit transition in stream format/version handling across multiple container/string types.
- **Risks**:  
  - Extremely high RAM/time cost (multi-GiB allocations, billions of inserts).  
  - `QSet/QMap/QHash` population at `4*GiB+1` elements is practically prohibitive on most systems.  
  - Test outcomes may be dominated by `std::bad_alloc` skips rather than functional assertions.  
  - Long timeout can mask hangs/perf regressions during manual runs.
- **Study notes**:  
  - Core compatibility assertion is version-gated failure vs success around `Qt_6_7`.  
  - This is intentionally excluded from automatic unit tests; treat as capability/stress check, not routine CI coverage.

