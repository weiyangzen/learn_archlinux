# Research: sources/desktop/qtbase/tests/auto/network/access/qnetworkreply/test/CMakeLists.txt

Source group: `group-016348-1d0a3eb3c0b8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/network/access/qnetworkreply/test/CMakeLists.txt`

### Purpose
Defines build/test wiring for the `tst_qnetworkreply` Qt auto-test, including source files, linked private Qt libs, required test data, server prerequisites, and embedded resources.

### Important symbols / configuration
- `test_data` list:
  - Manually appends fixed fixtures (`../empty`, `../rfc3252.txt`, `../resource`, `../bigfile`, `../certs`, `../index.html`, `../smb-file.txt`).
  - Uses `file(GLOB_RECURSE ... ../*.jpg)` to include JPEG fixtures dynamically.
- `qt_internal_add_test(tst_qnetworkreply ...)`:
  - `OUTPUT_DIRECTORY "${CMAKE_CURRENT_BINARY_DIR}/../"` places test artifact one level up from current binary dir.
  - `SOURCES`: main test and generated resource C++ files:
    - `../tst_qnetworkreply.cpp`
    - `../data/gzip.rcc.cpp`
    - `../data/zstandard.rcc.cpp`
  - `LIBRARIES`: `Qt::CorePrivate`, `Qt::NetworkPrivate`, `Qt::TestPrivate` (private APIs).
  - `TESTDATA ${test_data}` packages fixtures for test execution.
  - `QT_TEST_SERVER_LIST`: `"vsftpd" "apache2" "ftp-proxy" "danted" "squid"` indicates external server-backed test matrix.
  - `BUNDLE_ANDROID_OPENSSL_LIBS` ensures OpenSSL libs bundled for Android test runtime.
- `add_dependencies(tst_qnetworkreply echo)`:
  - Explicit build ordering dependency on target `echo`.
- `qt_internal_add_resource(...)`:
  - Registers resource collection `"qnetworkreply"` with `PREFIX "/"`, `BASE ".."`, and file `../resource`.

### Dependencies
- Qt internal CMake APIs: `qt_internal_add_test`, `qt_internal_add_resource`.
- Private Qt modules (`CorePrivate`, `NetworkPrivate`, `TestPrivate`), implying coupling to internal Qt behavior.
- External/environmental test services listed in `QT_TEST_SERVER_LIST`.
- Generated `.rcc.cpp` files must exist and stay in sync with expected resource content.
- `echo` target must be defined elsewhere in the test tree.

### Integration role
This file is the test harness declaration for `qnetworkreply` integration/behavior tests in Qt Network Access:
- Aggregates fixtures and resources.
- Declares runtime infrastructure needs (servers, OpenSSL on Android).
- Connects compiled test binary to broader Qt test framework conventions.

### Risks / maintenance concerns
- `GLOB_RECURSE` for `*.jpg` can cause nondeterministic fixture set changes when files are added/removed.
- Private Qt library linkage may break with internal API refactors.
- Hard dependency on named test servers can make CI/platform setup brittle.
- `add_dependencies(... echo)` silently fails expectations if `echo` target naming changes upstream.

### Study notes
- Follow-up files to inspect for behavior coverage:
  - `../tst_qnetworkreply.cpp` for test cases and server usage.
  - Any CMake target defining `echo`.
  - Resource generation inputs for `gzip.rcc.cpp` / `zstandard.rcc.cpp`.
- Validate how Qt CI resolves `QT_TEST_SERVER_LIST` and whether tests are gated/skipped when services are unavailable.

