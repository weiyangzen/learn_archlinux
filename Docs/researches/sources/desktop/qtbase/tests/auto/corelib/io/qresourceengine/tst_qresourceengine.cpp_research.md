# Research: sources/desktop/qtbase/tests/auto/corelib/io/qresourceengine/tst_qresourceengine.cpp

Source group: `group-015222-d71219b0f22b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/corelib/io/qresourceengine/.gitattributes`
- Purpose: Forces LF handling for test resource inputs (`testqrc/test.qrc`, `*.txt`) to keep fixture bytes stable across platforms.
- Important symbols/configuration: `-crlf` disables CRLF conversion.
- Dependencies: Git attribute processing.
- Integration role: Prevents line-ending drift that would break byte-precise resource/content assertions in tests.
- Risks: Misconfigured Git checkout settings can still confuse contributors if global overrides conflict.
- Study notes: Relevant because `searchPath()` explicitly strips `\r`, indicating historical cross-platform newline sensitivity.

## `sources/desktop/qtbase/tests/auto/corelib/io/qresourceengine/.gitignore`
- Purpose: Ignores built test binary and generated runtime RCC artifact.
- Important symbols/configuration: `tst_qresourceengine`, `runtime_resource.rcc`.
- Dependencies: Build system output naming.
- Integration role: Keeps generated test outputs out of version control.
- Risks: If artifact names change, stale outputs may become accidentally tracked.
- Study notes: Matches CMake target/output names in this directory.

## `sources/desktop/qtbase/tests/auto/corelib/io/qresourceengine/CMakeLists.txt`
- Purpose: Defines and wires the `tst_qresourceengine` auto-test, test data collection, resource embedding, runtime RCC generation, and static plugin sub-build.
- Important symbols/configuration:
  - Standalone test bootstrap via `Qt6BuildInternals`.
  - `qt_internal_add_test(tst_qresourceengine ...)` with `Qt::CorePrivate` and `moctestplugin`.
  - `QT_DISCARD_FILE_CONTENTS TRUE` on `world.txt` to test empty resource payload behavior.
  - `qt_add_binary_resources(... runtime_resource.rcc ...)` with `-root "/runtime_resource/" -binary`.
  - Nested RCC embedding under `/nestedrcc`.
  - Android-specific `android_testdata.qrc`.
- Dependencies: Qt CMake APIs, `rcc`, staticplugin subdir, platform conditionals.
- Integration role: Central orchestration of all fixtures consumed by `tst_qresourceengine.cpp`.
- Risks: File globbing can mask missing explicit fixture declarations; platform-conditional paths can diverge in CI.
- Study notes: This file is the map of how runtime-vs-compiled resources are intentionally tested side-by-side.

## `sources/desktop/qtbase/tests/auto/corelib/io/qresourceengine/android_testdata.qrc`
- Purpose: Android-only packaged resource manifest for copying required fixtures to writable storage at test startup.
- Important symbols/configuration: Prefix `/android_testdata`; includes `runtime_resource.rcc`, `parentdir.txt`, and key `testqrc/*` files.
- Dependencies: Android resource packaging and `initTestCase()` copy logic.
- Integration role: Enables tests that require filesystem-backed RCC on Android where direct testdata lookup differs.
- Risks: List is explicit; new fixtures can be missed and cause Android-only failures.
- Study notes: Mirrors only necessary subset for runtime behavior tests.

## `sources/desktop/qtbase/tests/auto/corelib/io/qresourceengine/compressed.qrc`
- Purpose: Minimal RCC input manifest for compression algorithm tests.
- Important symbols/configuration: Single file entry `zero.txt`.
- Dependencies: `generateResources.sh` and `rcc`.
- Integration role: Source manifest for generating `uncompressed.rcc`, `zlib.rcc`, `zstd.rcc`.
- Risks: If fixture name changes, compression tests fail at lookup (`QResource("zero.txt")`).
- Study notes: Keeps compression tests focused on algorithm behavior, not tree complexity.

## `sources/desktop/qtbase/tests/auto/corelib/io/qresourceengine/generateResources.sh`
- Purpose: Regenerates binary RCC fixtures for compression test matrix.
- Important symbols/configuration:
  - Extracts `ZERO_FILE_LEN` from `tst_qresourceengine.cpp`.
  - Creates `zero.txt` with `/dev/zero`.
  - Runs `rcc --binary` for no compression, zlib (`--compress 9`), zstd (`--compress 19`).
- Dependencies: `awk`, `dd`, `rcc`, shell environment.
- Integration role: Produces deterministic fixture RCCs consumed by `compressedResource_data()`.
- Risks: Script-text coupling to exact `#define ZERO_FILE_LEN` format; tool availability/version differences.
- Study notes: Comment in C++ explicitly warns this script parses that define line.

## `sources/desktop/qtbase/tests/auto/corelib/io/qresourceengine/parentdir.txt`
- Purpose: Plain fixture content used in path-structure and parent-directory resolution assertions.
- Important symbols/configuration: Content `abcdefgihklmnopqrstuvwxyz ` plus newline in expected test bytes.
- Dependencies: Included via test data/resource manifests.
- Integration role: Validates relative-parent path behavior in resource tree.
- Risks: Even trivial whitespace change breaks strict content/size checks.
- Study notes: Used both as raw file fixture and via resource lookup.

## `sources/desktop/qtbase/tests/auto/corelib/io/qresourceengine/tst_qresourceengine.cpp`
- Purpose: Comprehensive Qt resource engine regression/behavior test suite.
- Important symbols/configuration:
  - Class `tst_QResourceEngine` with setup/teardown managing dual registration:
    - file-based `registerResource(path)` (dynamic file root, mmap path)
    - memory-based `registerResource(ptr, "/secondary_root/")` (buffer root)
  - Key tests: `compressedResource`, `checkStructure`, `searchPath`, `checkUnregisterResource`, `doubleSlashInRoot`, `setLocale`, `lastModified`, `resourcesInStaticPlugins`, `qtResourceEmpty`, `registerNestedRccFile`.
  - Platform handling for Android/OHOS/VxWorks.
  - `ZERO_FILE_LEN` constant coupled to generation script.
  - `Q_IMPORT_PLUGIN(PluginClass)` for static plugin resource registration test.
- Dependencies: QtTest, QResource, QFile/QFileInfo/QDir, QLocale, QScopeGuard, Qt plugin system, generated RCC fixtures.
- Integration role: Validates corelib resource semantics across runtime/built-in/nested/plugin/localized/compressed paths.
- Risks:
  - High platform-conditional complexity; behavior can diverge per OS.
  - Tests rely on fixture byte/size stability and resource tree ordering.
  - Unregister behavior checks depend on handle lifetime semantics; fragile against backend changes.
- Study notes: This file encodes many historical bug guards (`QTBUG-86088`, `QTBUG-130069`) and is the primary behavioral spec for this directory.

## `sources/desktop/qtbase/tests/auto/corelib/io/qresourceengine/uncompressed.rcc`
- Purpose: Prebuilt binary RCC fixture with no compression.
- Important symbols/configuration: Binary header begins with `qres`; contains `zero.txt` payload.
- Dependencies: Generated by `generateResources.sh` + `rcc --no-compress`.
- Integration role: Baseline path in `compressedResource_data()` for `QResource::NoCompression`.
- Risks: Binary artifact drift if regenerated with incompatible `rcc` behavior.
- Study notes: Size/content expected to map directly to raw zero buffer and `fromRawData` semantics.

## `sources/desktop/qtbase/tests/auto/corelib/io/qresourceengine/world.txt`
- Purpose: Source file for “empty resource contents” test path.
- Important symbols/configuration: Text `hello` in source, but CMake marks it with `QT_DISCARD_FILE_CONTENTS TRUE`.
- Dependencies: CMake resource generation property.
- Integration role: Confirms engine can expose an existing resource file with empty content.
- Risks: If discard property stops applying, `qtResourceEmpty()` will fail.
- Study notes: Intentional mismatch between source text and runtime expectation is key.

## `sources/desktop/qtbase/tests/auto/corelib/io/qresourceengine/zlib.rcc`
- Purpose: Prebuilt zlib-compressed RCC fixture.
- Important symbols/configuration: Binary `qres` container with compressed `zero.txt`.
- Dependencies: `rcc --compress-algo zlib --compress 9`.
- Integration role: Validates zlib compression metadata and decompression via both `QResource` and `QFile`.
- Risks: Environment/builds lacking expected zlib support would invalidate assumptions.
- Study notes: Test expects `QResource::ZlibCompression` and full round-trip data equality.

## `sources/desktop/qtbase/tests/auto/corelib/io/qresourceengine/zstd.rcc`
- Purpose: Prebuilt zstd-compressed RCC fixture.
- Important symbols/configuration: Binary `qres` container; zstd-compressed payload.
- Dependencies: `rcc --compress-algo zstd --compress 19`; runtime gated by `QT_CONFIG(zstd)`.
- Integration role: Exercises optional zstd path and feature-gated registration success.
- Risks: Feature variability across builds/platforms; test already models unsupported case.
- Study notes: Useful reference for how Qt tests optional compression backends without hard-failing unsupported builds.

