# Research: sources/desktop/qtbase/tests/auto/network/access/qdecompresshelper/tst_qdecompresshelper.cpp

Source group: `group-016330-640b5cafa43a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/network/access/qdecompresshelper/10K.gz`

- **Purpose:** Small gzip fixture used by decompression safety tests.
- **Important symbols/config:** None (binary test data). Filename indicates ~10 KiB uncompressed target.
- **Dependencies:** Consumed by `tst_qdecompresshelper` via Qt resource path `:/10K.gz` (declared in CMake resource list).
- **Integration role:** “Safe” control sample in `archiveBomb()` (`shouldFail == false`) to validate non-bomb behavior.
- **Risks:** Binary blob is opaque in source review; correctness relies on fixture integrity.
- **Study notes:** Compare behavior against `:/4G.gz` in archive-bomb threshold logic.

### `sources/desktop/qtbase/tests/auto/network/access/qdecompresshelper/4G.br`

- **Purpose:** Brotli compressed large-data fixture (expected 4 GiB decompressed size).
- **Important symbols/config:** None (binary). Used from filesystem path (`srcDir + "/4G.br"`), not Qt resource.
- **Dependencies:** Only active when `QT_CONFIG(brotli)` is enabled.
- **Integration role:** Drives `decompressBigData()` (with/without count-ahead) for very large brotli streams.
- **Risks:** Very large logical output can stress runtime/time; platform/resource variance likely.
- **Study notes:** Distinct from gzip/zstd large fixtures because it bypasses RCC embedding.

### `sources/desktop/qtbase/tests/auto/network/access/qdecompresshelper/BLACKLIST`

- **Purpose:** Test blacklist metadata for CI/platform exclusions.
- **Important symbols/config:** `[bigZlib]` section, `macos arm` entry.
- **Dependencies:** Qt test infrastructure reads this to skip `bigZlib` on specified platform.
- **Integration role:** Prevents unstable/too-heavy execution where known problematic.
- **Risks:** Can hide regressions on excluded targets.
- **Study notes:** Keep aligned with `bigZlib()` runtime characteristics and memory expectations.

### `sources/desktop/qtbase/tests/auto/network/access/qdecompresshelper/CMakeLists.txt`

- **Purpose:** Build/test wiring for `tst_qdecompresshelper`.
- **Important symbols/config:**
  - `qt_internal_add_test(tst_qdecompresshelper ...)`
  - Sources include generated RCC files (`gzip.rcc.cpp`, `inflate.rcc.cpp`, `zstandard.rcc.cpp`) + test cpp.
  - `DEFINES SRC_DIR=...` used by test for filesystem fixtures.
  - Links `Qt::NetworkPrivate`.
  - Adds resource with file `10K.gz`.
- **Dependencies:** Qt build internals, NetworkPrivate, RCC-generated files.
- **Integration role:** Connects fixture embedding and test compilation.
- **Risks:** Resource/file list drift can silently break runtime fixture loading.
- **Study notes:** Only `10K.gz` is added via `qt_internal_add_resource`; other big fixtures come from generated RCC cpp or direct file path.

### `sources/desktop/qtbase/tests/auto/network/access/qdecompresshelper/gzip.rcc.cpp`

- **Purpose:** Auto-generated Qt resource object embedding `:/4G.gz`.
- **Important symbols/config:**
  - `qt_resource_data`, `qt_resource_name`, `qt_resource_struct`
  - `qInitResources_gzip()` / `qCleanupResources_gzip()`
  - `qResourceFeatureZlib()` feature hook
  - static initializer auto-registers resource.
- **Dependencies:** Qt resource system (`qRegisterResourceData`, `qUnregisterResourceData`), zlib feature marker.
- **Integration role:** Makes large gzip test asset available by resource path for big-data/archive-bomb tests.
- **Risks:** Generated file is non-maintainable by hand; large static arrays can affect build size/compile time.
- **Study notes:** Comments show source origin path at generation time; treat as derived artifact.

### `sources/desktop/qtbase/tests/auto/network/access/qdecompresshelper/inflate.rcc.cpp`

- **Purpose:** Auto-generated resource embedding `:/5GiB.txt.inflate` deflate fixture.
- **Important symbols/config:** Same RCC pattern as above; init/cleanup functions are `qInitResources_inflate()` / `qCleanupResources_inflate()`.
- **Dependencies:** Qt resource registration + zlib feature hook.
- **Integration role:** Supplies huge deflate stream used by `decompressBigData()` and `bigZlib()` overflow/size-path testing.
- **Risks:** Extremely large logical expansion path can trigger OOM/timeouts; guarded in tests with skips/exception handling.
- **Study notes:** Central fixture for validating behavior beyond 32-bit size boundaries.

### `sources/desktop/qtbase/tests/auto/network/access/qdecompresshelper/tst_qdecompresshelper.cpp`

- **Purpose:** Main unit/integration test suite for `QDecompressHelper`.
- **Important symbols/config:**
  - `initTestCase()/cleanupTestCase()` resource lifecycle (`gzip`, `inflate`, optional `zstandard`).
  - Encoding capability checks: `acceptedEncoding()`, `isSupportedEncoding()`.
  - Data-driven tests via `sharedDecompress_data()`.
  - Core APIs exercised: `setEncoding`, `feed` (copy/move), `read`, `hasData`, `uncompressedSize`, `setCountingBytesEnabled`, `setDecompressedSafetyCheckThreshold`, `isValid`, `errorString`.
  - Large-data tests: `decompressBigData`, `bigZlib`, archive bomb detection.
  - Conditional paths: `QT_CONFIG(brotli)`, `QT_CONFIG(zstd)`, `QT_ASAN_ENABLED`, `QT_POINTER_SIZE`, `QT_NO_EXCEPTIONS`.
- **Dependencies:** `QtNetwork/private/qdecompresshelper_p.h`, Qt Test framework, Qt file/resource IO.
- **Integration role:** Verifies correctness, multi-stream handling, partial reads, size counting, safety checks, and large-size edge cases.
- **Risks:**
  - Private header dependency couples tests to internal API evolution.
  - High memory/time pressure in big fixtures; platform-specific skipping required.
  - Safety-threshold bypass (`-1`) in big tests must stay test-only.
- **Study notes:** Strong coverage of both functional decode and defensive behavior (bomb ratio + giant stream arithmetic).

### `sources/desktop/qtbase/tests/auto/network/access/qdecompresshelper/zstandard.rcc.cpp`

- **Purpose:** Auto-generated resource embedding `:/4G.zst`.
- **Important symbols/config:** Standard RCC symbols/functions; `qInitResources_zstandard()` / `qCleanupResources_zstandard()`.
- **Dependencies:** Qt resource system; included in build source list, runtime use gated by `QT_CONFIG(zstd)` in tests.
- **Integration role:** Provides zstd large-stream fixture for parity with gzip/brotli big-data tests.
- **Risks:** Same generated-artifact and large-logical-size constraints as other RCC fixtures.
- **Study notes:** Even when compiled, test execution is conditional; keep resource/test gating consistent.

