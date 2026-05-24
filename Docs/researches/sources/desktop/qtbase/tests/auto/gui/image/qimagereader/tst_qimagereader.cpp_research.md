# Research: sources/desktop/qtbase/tests/auto/gui/image/qimagereader/tst_qimagereader.cpp

Source group: `group-016151-5ba83294aff8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/.gitignore`

**Purpose**
- Keeps local test build/runtime artifacts out of version control.

**Important symbols/configuration**
- Ignores `tst_qimagereader` (test binary) and `junk` (likely temp output/debug artifact).

**Dependencies**
- None at runtime; Git behavior only.

**Integration role**
- Supports clean working tree during local/autotest runs.

**Risks**
- Very low. If test output names change, stale artifacts may appear in `git status`.

**Study notes**
- Treat as maintenance metadata; no functional test behavior here.

---

## `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/BLACKLIST`

**Purpose**
- Marks known failing test cases on specific platform backend(s).

**Important symbols/configuration**
- Blacklists:
  - `setClipRect:SVG: rect` on `wayland`
  - `setClipRect:SVGZ: rect` on `wayland`
  - `setScaledClipRect:SVG: rect` on `wayland`
  - `setScaledClipRect:SVGZ: rect` on `wayland`

**Dependencies**
- Qt test blacklist mechanism and platform tag matching.

**Integration role**
- Prevents CI noise from known Wayland-specific SVG clipping behavior differences.

**Risks**
- Can hide regressions if stale.
- Needs periodic revalidation when SVG renderer/Wayland stack changes.

**Study notes**
- Correlates directly with SVG subrect rounding logic in `setScaledClipRect()` test.

---

## `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/CMakeLists.txt`

**Purpose**
- Builds and packages `tst_qimagereader` and its test assets/resources.

**Important symbols/configuration**
- Standalone test bootstrapping path:
  - `find_package(Qt6BuildInternals ... STANDALONE_TEST)`
- Collects test data via `GLOB_RECURSE` from `images/*` and `baseline/*`.
- `qt_internal_add_test(tst_qimagereader ...)` links:
  - `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`, `Qt::Network`
- Creates embedded resources from `images/*` via `qt_internal_add_resource(...)` with `/` prefix.
- Sets `QT_RESOURCE_ALIAS` to preserve relative paths inside resource system.

**Dependencies**
- Qt internal CMake APIs and Qt private modules.
- Test data layout (`images/`, `baseline/`).

**Integration role**
- Ensures both filesystem-based and `:/` resource-based test paths work, which many tests rely on.

**Risks**
- `GLOB_RECURSE` may silently include unintended files.
- Private module linkage increases coupling to Qt internals.

**Study notes**
- Dual data strategy (filesystem + qrc resource) is intentional and central to this suite.

---

## `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/android_testdata.qrc`

**Purpose**
- Minimal Android-specific resource bundle for this test set.

**Important symbols/configuration**
- Embeds:
  - `images/trans.gif`
  - `images/kollada-noext`
- Resource prefix `/`.

**Dependencies**
- Qt resource compiler (RCC), Android test packaging path.

**Integration role**
- Supports tests needing resource access on Android where filesystem assumptions differ.

**Risks**
- Partial asset list can cause Android-only gaps if additional tests assume full `images/`.

**Study notes**
- `kollada-noext` directly supports auto-detection/no-extension format probing scenarios.

---

## `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/tst_qimagereader.cpp`

**Purpose**
- Comprehensive regression and behavior test suite for `QImageReader` (and related read/write pathways).

**Important symbols/configuration**
- Main test class: `tst_QImageReader : QObject`.
- Central helpers/macros:
  - `SKIP_IF_UNSUPPORTED(format)` for plugin-dependent skips.
  - File-open error message helpers.
  - `is_sorted_unique(...)` utility.
- Network test helper class: `Server` (`QTcpServer` + `QTcpSocket`) for streamed-device reads.
- Test infra fields:
  - `prefix` from `QFINDTESTDATA("images/")`
  - `QTemporaryDir m_temporaryDir` for transient files.
- Entry point: `QTEST_MAIN(tst_QImageReader)`.

**Dependencies**
- Qt Test + Qt GUI image stack:
  - `QImageReader`, `QImageWriter`, `QImage`, `QColorSpace`
- Qt network classes for device-stream tests.
- Image plugins/backends for bmp/png/jpeg/gif/svg/svgz/xpm/xbm/pbm/pgm/ppm/etc.
- Resource assets under `images/` and baseline references under `baseline/`.

**Integration role**
- Validates:
  - Format detection (extension/content/manual format)
  - Decoding correctness, clipping/scaling, animation behavior
  - Device/file/resource parity
  - Corrupt-input handling and warning expectations
  - Color space + ICC profile round-trips
  - Metadata/text preservation
  - Device pixel ratio conventions (`@2x`, `@3x`)
  - Security/regression issues (buffer handling, fuzz-related cases)

**Key coverage clusters**
- Basic API semantics: `getSetCheck`, `setFormat`, `fileNameProbing`, `supportedFormats`, `supportedMimeTypes`.
- Decode matrix by format: `readImage`, `imageFormat`, `sizeBefore*`, `readFromDevice`, `readFromResources`.
- Geometry operations: `setScaledSize*`, `setClipRect`, `setScaledClipRect`, `autoTransformSizes`.
- GIF-specific behavior: animation support, frame count/order, loop count, historical bug regressions.
- Robustness/corruption: `readCorruptImage`, `readCorruptBmp`, `xpmBufferOverflow`, `xbmBufferHandling`.
- Fidelity/round-trip: `pixelCompareWithBaseline`, `saveFormat`, `saveColorSpace`, `invalidColorspaceRoundTrip`.
- Metadata: `readText`, `preserveTexts`.
- Detection edge cases: `autoDetectImageFormat`, `testIgnoresFormatAndExtension`, junk-prefixed files and device-position tracking.

**Risks**
- Platform/backend variability:
  - SVG clipping/rounding differences (partly mitigated by blacklist and RGB444 conversion).
- Plugin availability:
  - Some tests only meaningful when relevant image plugin is built; skips can mask coverage loss.
- Fragile expected warning strings:
  - Exact message matching may break across codec/library updates.
- Timing/network flakiness:
  - `readFromDevice()` uses event loop + 5s timeout.
- Behavior tied to external libraries:
  - JPEG/PNG numeric tolerance and text handling can vary by codec version/build options.

**Study notes**
- This file is a regression history map: many test names encode prior bug IDs/edge cases.
- For debugging failures, first classify by axis: plugin missing vs decoder regression vs platform rendering variance.
- The most integration-sensitive tests are resource-vs-filesystem parity, format autodetection toggles, and color profile round-trips.

