# Research: sources/desktop/qtbase/tests/benchmarks/network/CMakeLists.txt

Source group: `group-016988-d0eb5f5729be`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/benchmarks/network/CMakeLists.txt`

### Purpose
Top-level CMake orchestration for QtBase network benchmark tests. It sets up SSL header include behavior for private tests and includes benchmark subdirectories.

### Important symbols / configuration
- `QT_FEATURE_private_tests`: gates special include-path handling for private test builds.
- `QT_FEATURE_openssl`, `QT_FEATURE_openssl_linked`, `QT_FEATURE_ssl`: drive OpenSSL-related include setup and whether SSL benchmarks are added.
- `include_directories($<TARGET_PROPERTY:... ,INTERFACE_INCLUDE_DIRECTORIES>)`: pulls include dirs from target interface properties.
  - `OpenSSL::SSL` used when OpenSSL is linked.
  - `WrapOpenSSLHeaders::WrapOpenSSLHeaders` used when headers are wrapped (not linked OpenSSL mode).
- `add_subdirectory(access|kernel|socket)`: always included benchmark groups.
- `if(QT_FEATURE_openssl) add_subdirectory(ssl)`: SSL benchmarks only when OpenSSL feature is enabled.

### Dependencies
- CMake generator expressions and target properties.
- Qt feature flags exposed in the build system.
- Targets: `OpenSSL::SSL`, `WrapOpenSSLHeaders::WrapOpenSSLHeaders`.
- Child benchmark directories: `access`, `kernel`, `socket`, optionally `ssl`.

### Integration role
Acts as the network benchmark entry point under QtBase tests:
- Normalizes include-path behavior for SSL headers in private-test configurations.
- Delegates actual benchmark definitions to child directories.
- Conditionally wires SSL benchmark suite into the build graph.

### Risks
- If expected targets (`OpenSSL::SSL` or `WrapOpenSSLHeaders::WrapOpenSSLHeaders`) are unavailable/misconfigured, include-path resolution may fail.
- Feature-flag combinations are subtle; incorrect flag state could skip needed include dirs or omit SSL benchmarks unexpectedly.
- Uses directory-scoped `include_directories`, which can have broader-than-intended scope compared with target-scoped includes.

### Study notes
- Verify how `QT_FEATURE_*` values are produced in this repo’s Qt configuration pipeline.
- Check child `ssl` benchmark CMake for assumptions about header availability.
- Confirm whether modern target-based include propagation could replace directory-level includes in this test area.

