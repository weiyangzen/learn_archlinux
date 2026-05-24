# Research: sources/desktop/qtbase/tests/auto/corelib/text/qstringconverter/tst_qstringconverter.cpp

Source group: `group-015992-75689fe4f471`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/corelib/text/qstringconverter/CMakeLists.txt`

- **Purpose**: Defines the `tst_qstringconverter` Qt autotest target and bundles required test data.
- **Important symbols/config**:
  - Conditional standalone setup: `QT_BUILD_STANDALONE_TESTS`, `QT_BUILDING_QT`, `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - Test target: `qt_internal_add_test(tst_qstringconverter ...)`.
  - Private linkage: `Qt::CorePrivate` is explicitly required (test touches private feature system/internal behavior).
  - Resource embedding: `qt_internal_add_resource(... FILES "euc_kr.txt")` exposes file via Qt resource path (`:/euc_kr.txt`).
- **Dependencies**: Qt test infrastructure, Qt Core private APIs, and the resource file.
- **Integration role**: Build-system glue that makes the C++ test executable and ensures encoding fixture bytes are available at runtime.
- **Risks**:
  - Tight coupling to private APIs (`Qt::CorePrivate`) can break when internals change.
  - If resource wiring breaks, ICU byte-by-byte EUC-KR test coverage silently drops (row only added if file opens).
- **Study notes**: This file confirms the intended runtime data path for `QFile(":/euc_kr.txt")` used in the test code.

## `sources/desktop/qtbase/tests/auto/corelib/text/qstringconverter/euc_kr.txt`

- **Purpose**: Binary-like/legacy-encoding fixture used to test decoder behavior on EUC-KR byte streams.
- **Important symbols/config**: No code symbols; consumed as raw bytes from Qt resource system.
- **Dependencies**: Must be packaged into resources by CMake; test reads it as `QByteArray` in ICU-gated path.
- **Integration role**: Provides non-trivial multibyte input for `byteByByteConsistency_data()` to validate incremental decode consistency.
- **Risks**:
  - File contents are not human-stable in UTF-8 viewers; accidental normalization/re-encoding can invalidate expected behavior.
  - Text editors/VC tooling may “fix” bytes unintentionally.
- **Study notes**: Treat as byte fixture, not readable text. Preserve exact bytes and line endings.

## `sources/desktop/qtbase/tests/auto/corelib/text/qstringconverter/tst_qstringconverter.cpp`

- **Purpose**: Comprehensive regression and conformance test suite for `QStringConverter`, `QStringEncoder`, and `QStringDecoder` across UTF codecs, Latin1/System, ICU codecs, BOM handling, stateful conversion, invalid sequences, and platform-specific local-8bit conversion.
- **Important symbols/config**:
  - `Codec`, `CodecLimitation`, `codes`, `encodedBoms`, `TestString`, `testStrings`: core test matrices.
  - `localeIsUtf8()` gates behavior for `System` encoding and Windows ACP differences.
  - ICU-gated blocks: `#if QT_CONFIG(icu) || QT_CONFIG(winsdkicu)` add extended codec coverage (Shift-JIS, EUC, ISO-2022, UTF-7, HZ, Big5, etc.).
  - Windows-gated blocks: `QLocal8Bit::convertToUnicode_sys` / `convertFromUnicode_sys` with codepage and large-size edge cases.
  - Stress/concurrency: `threadSafety()` via `QThreadPool` and `LoadAndConvert`.
  - Finalization APIs: `finalizeEncoder`, `finalizeDecoder`, `finalizeStateful` validate flush semantics and error reporting.
  - Extensive invalid UTF-8 corpus in `utf8Codec_data()` (includes W3C malformed-sequence cases and regressions).
- **Dependencies**:
  - Qt Test (`QTest`), Qt Core public APIs, private converter internals (`qstringconverter_p.h`, `qglobal_p.h`), threadpool.
  - Optional ICU/winsdkicu runtime availability for many rows.
  - Resource fixture `:/euc_kr.txt`.
  - Windows API (`GetACP`) when `Q_OS_WIN`.
- **Integration role**:
  - Acts as a regression firewall for Qt text conversion correctness and API contracts (state handling, BOM policy, error behavior, move semantics, incremental decoding/encoding consistency).
  - Validates parity between converter APIs and legacy helpers (`QString::fromUtf8`, local8bit conversion internals).
- **Risks**:
  - Very broad matrix can be brittle across platform/locale/ICU availability differences.
  - Some tests are intentionally skipped/expected-fail (`QSKIP`, `QEXPECT_FAIL`), so known gaps remain (e.g., QTBUG-118834).
  - Large-memory 2GiB tests are environment-sensitive (OOM, 32-bit exclusions).
  - Resource-dependent row insertion means missing fixture can reduce coverage without hard failure.
- **Study notes**:
  - Read by thematic clusters: construction/invalid-object behavior, roundtrip/flags, BOM/header handling, stateful piecewise tests, ICU extended codecs, Windows local8bit internals.
  - `ConvertInvalidToNull` vs default replacement behavior is a recurring semantic axis.
  - `Stateless` flag materially changes chunked conversion outcomes; many regressions target this boundary.

