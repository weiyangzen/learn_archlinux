# Research: sources/desktop/qtbase/tests/auto/corelib/io/qiodevice/android_testdata.qrc

Source group: `group-015183-47141b4712db`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/io/qiodevice/.gitignore`
- **Purpose**: Keeps local test artifacts out of version control.
- **Important entries**:
  - `tst_qiodevice`: built test binary.
  - `peektestfile`: runtime scratch file created by `peek()` / `peekAndRead()` tests.
- **Integration role**: Prevents noisy diffs from test runs in this directory.
- **Risks**: If output names change, stale artifacts may be tracked unless `.gitignore` is updated.
- **Study notes**: Confirms tests are expected to do real filesystem I/O in cwd.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/io/qiodevice/CMakeLists.txt`
- **Purpose**: Defines build/test target `tst_qiodevice` for Qt’s QIODevice auto tests.
- **Important symbols/config**:
  - Standalone guard: initializes project + `Qt6BuildInternals` when not in full Qt build.
  - `qt_internal_add_test(tst_qiodevice ...)`
  - `LIBRARIES Qt::Network` (network-dependent test cases need this).
  - `TESTDATA tst_qiodevice.cpp` (self-file used as readable fixture).
  - `QT_TEST_SERVER_LIST "apache2" "cyrus"` (expected server-side infra for network tests).
- **Dependencies**: Qt Core test infrastructure, Qt Network module, Qt internal test macros.
- **Integration role**: Hooks this suite into Qt’s automated test pipeline and data deployment model.
- **Risks**: Network-server assumptions can cause skips or flaky behavior in constrained CI.
- **Study notes**: The test data registration explains why source file is referenced via `QFINDTESTDATA`.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/io/qiodevice/android_testdata.qrc`
- **Purpose**: Packages `tst_qiodevice.cpp` as Android resource.
- **Important symbols/config**:
  - `<qresource prefix="/">`
  - `<file>tst_qiodevice.cpp</file>`
- **Dependencies**: Qt resource system (`.qrc`) and Android-specific test data flow.
- **Integration role**: Supports `initTestCase()` Android branch that copies `:/tst_qiodevice.cpp` to local dir when direct file access is unavailable.
- **Risks**: If file path/name changes without qrc update, Android tests fail early.
- **Study notes**: This is a compatibility bridge for platforms where test data is not plain filesystem-mounted.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/io/qiodevice/tst_qiodevice.cpp`
- **Purpose**: Comprehensive behavioral regression suite for `QIODevice` API semantics across device types (buffer/file/socket, sequential vs random-access, text vs binary).
- **Important symbols/config**:
  - Test class: `tst_QIODevice` with lifecycle `initTestCase()/cleanupTestCase()`.
  - Uses temp cwd via `QTemporaryDir`; Android bootstrap copies testdata from resource.
  - Network-gated tests (`constructing_QTcpSocket`, parts of `unget`) use `QtNetworkSettings` and skip when unavailable.
  - Custom device doubles:
    - `SequentialReadBuffer` (`isSequential() == true`) for sequential behavior.
    - `RandomAccessBuffer` for random-access + text-mode write behavior.
  - Data-driven tests via `QTest::*_data` for boundary sizes (4K/8K/16K/32K etc.), skip behavior, and transactions.
- **Dependencies**:
  - QtCore (`QIODevice`, `QBuffer`, `QFile`, `QDataStream`, `QTemporaryDir`, etc.).
  - QtNetwork (`QTcpSocket`).
  - Qt Test framework (`QTest`, `QCOMPARE`, `QSKIP`, warning capture).
  - `network-settings.h` test infra.
- **Integration role**:
  - Validates API contracts: `openMode`, `read/readLine/readLineInto`, `peek`, `ungetChar`, `skip`, transactions, `readAll` position behavior.
  - Cross-checks behavior consistency between sequential and random-access devices.
  - Verifies text-mode newline translation and platform-conditional behavior (Windows-specific write case).
- **Risks / fragility points**:
  - External network/server reliance introduces nondeterminism and skip-heavy runs.
  - Warning-string matching is exact; message text changes can break tests.
  - Platform conditionals (`Q_OS_ANDROID`, `Q_OS_WIN`) create coverage asymmetry.
  - Manual memory handling (`char *str` from `QDataStream`) must stay balanced; current code deletes in both rollback and success paths.
- **Study notes**:
  - Strong focus on edge/boundary sizes suggests historical bugs around internal buffer chunking.
  - `readLineInto` tests check subtle guarantees: output cleared on error, capacity non-shrinking, no-pos-advance on failure.
  - Transaction test pattern is useful as reference for incremental stream refill + rollback/commit correctness.

