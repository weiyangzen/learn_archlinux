# Research: sources/base-system/curl/tests/cmake/CMakeLists.txt

Source group: `group-001378-fc702c06ad22`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/curl/tests/cmake/CMakeLists.txt`
- **Purpose**: Consumer-side CMake integration test matrix for libcurl, validating multiple consumption modes and target names (namespaced and bare).
- **Important symbols/configuration**:
  - `TEST_CPP` toggles language/project (`test.cpp` vs `test.c`).
  - `TEST_INTEGRATION_MODE` drives branch: `find_package`, `add_subdirectory`, `FetchContent`, `ExternalProject`.
  - In `find_package` mode, it requires and validates `CURL_FOUND`, `CURL_SUPPORTS_HTTPS`, `CURL_SUPPORTS_Largefile`, `CURL_VERSION`, `CURL_VERSION_STRING`.
  - `FetchContent` inputs: `FROM_GIT_REPO`, `FROM_GIT_TAG`.
  - `ExternalProject` inputs: `FROM_ARCHIVE`, `FROM_HASH`, optional `CURL_TEST_OPTS`; static build path `_curl_static_lib`.
- **Dependencies**:
  - CMake modules: `FetchContent`, `ExternalProject`.
  - curl CMake package config (`find_package(CURL CONFIG)`), or source tree (`add_subdirectory(curl)`), or remote/local git/archive inputs.
  - Platform-specific link extras on Windows: `ws2_32`, `bcrypt`, plus `CURL_STATICLIB` define.
- **Integration role**:
  - Verifies exported targets:
    - Namespaced: `CURL::libcurl_static`, `CURL::libcurl_shared`, `CURL::libcurl`.
    - Bare (source-embedded modes): `libcurl_static`, `libcurl_shared`, `libcurl`.
  - Exercises repeated `find_package` inclusion behavior.
- **Risks / edge cases**:
  - `ExternalProject` disables many features (SSL, LDAP, HTTP2, compression, IPv6), so it validates linkage/integration, not full-feature runtime behavior.
  - Duplicate `-DCURL_ENABLE_SSL=OFF` in args suggests minor maintenance drift.
  - Variable assertion uses truthiness; empty/false-like values could fail even if deliberately defined.
- **Study notes**:
  - Good reference for how curl expects consumers to link across packaging styles.
  - Useful for diagnosing exported-target regressions and CMake config compatibility.

### `sources/base-system/curl/tests/cmake/test.c`
- **Purpose**: Minimal C consumer smoke executable proving headers/linkage/runtime symbol resolution.
- **Important symbols/configuration**:
  - Includes `<curl/curl.h>`.
  - Calls `curl_version()` and prints executable name.
- **Dependencies**:
  - libcurl link dependency and standard C I/O (`stdio.h`).
- **Integration role**:
  - Serves as lowest-complexity binary used by CMake test targets to confirm successful C integration.
- **Risks / edge cases**:
  - No libcurl initialization or network calls; does not validate transfer functionality.
- **Study notes**:
  - Pure ABI/header sanity probe; ideal for isolating packaging/link failures from runtime logic.

### `sources/base-system/curl/tests/cmake/test.cpp`
- **Purpose**: Minimal C++ consumer smoke test, including name-collision-style method name and global libcurl API usage.
- **Important symbols/configuration**:
  - `CurlClass::curl_multi_setopt(...)` is a user method, not libcurl’s function.
  - Uses `::curl_easy_setopt(nullptr, CURLOPT_URL, "https://example.com/")` to force global-namespace libcurl symbol resolution.
  - Prints `curl_version()`.
- **Dependencies**:
  - libcurl C headers usable from C++, iostream runtime.
- **Integration role**:
  - Checks C++ compilation/linking against libcurl and catches potential macro/name lookup issues.
- **Risks / edge cases**:
  - Passes `nullptr` to `curl_easy_setopt`; acceptable here as compile/link exercise but not valid functional usage.
  - No easy handle lifecycle or request execution.
- **Study notes**:
  - Specifically valuable for ensuring consumer C++ code can coexist with similarly named methods and still call libcurl APIs explicitly.

### `sources/base-system/curl/tests/cmake/test.sh`
- **Purpose**: Orchestrates end-to-end CMake consumer/provider integration tests across all modes, including build/install and binary execution.
- **Important symbols/configuration**:
  - `mode` selector: `all`, `ExternalProject`, `FetchContent`, `add_subdirectory`, `find_package`.
  - Tool overrides: `TEST_CMAKE_CONSUMER`, `TEST_CMAKE_PROVIDER`, `TEST_CMAKE_GENERATOR`, `TEST_CMAKE_FLAGS*`, `TEST_CMAKE_EXE_RUNNER`.
  - Shared curl-minimal build flags in `cmake_opts` (disable docs/manual/exe).
  - `runresults()` runs `file` and then each `test-consumer*` binary (non-fatal with `|| true`).
- **Dependencies**:
  - Shell tools: `git`, `gzip`, `sha256sum`, `file`, `tar`, `ln`.
  - CMake + generator (default Ninja).
  - Local git repo state (`git archive`, `git rev-parse HEAD`).
- **Integration role**:
  - `ExternalProject`: archives HEAD, hashes tarball, builds static curl as external dep.
  - `FetchContent`: points to local repo path + current commit.
  - `add_subdirectory`: symlink or extracted archive fallback (MSYS2/Cygwin compatible).
  - `find_package`: builds/install curl provider first, inspects generated `.pc`/CMake config/curl-config, then builds consumer with `CMAKE_PREFIX_PATH`.
- **Risks / edge cases**:
  - `runresults` masks runtime failures (`|| true`), so CI signal is mostly build/integration, not strict execution correctness.
  - Depends on git availability and valid repo metadata.
  - PATH manipulations are mode-specific and temporary; unexpected environment interactions possible.
- **Study notes**:
  - Strong blueprint for testing library consumability from multiple CMake integration paths.
  - The provider/consumer split in `find_package` mode is especially useful for packaging validation.

