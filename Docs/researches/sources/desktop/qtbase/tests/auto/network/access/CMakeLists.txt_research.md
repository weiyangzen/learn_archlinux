# Research: sources/desktop/qtbase/tests/auto/network/access/CMakeLists.txt

Source group: `group-016322-583b763818bb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/network/access/CMakeLists.txt`

### Purpose
Top-level test aggregation file for QtBase network/access auto tests. It controls which test subdirectories are included in the build based on feature flags.

### Important symbols / configuration
- `add_subdirectory(...)`: Registers each test module for build/execution.
- `QT_FEATURE_networkdiskcache`: Gates `qnetworkdiskcache` tests.
- `QT_FEATURE_http`: Gates HTTP-related test suites:
  - `qnetworkreply_local`
  - `qformdatabuilder`
  - `qnetworkrequestfactory`
  - `qrestaccessmanager`
- `QT_FEATURE_private_tests`: Gates internal/private protocol-stack tests:
  - `qhttp2connection`, `qhttpheaderparser`, `qhttpheadershelper`
  - `qhttpnetworkconnection`, `qhttpnetworkreply`
  - `hpack`, `http2`, `hsts`, `qdecompresshelper`

### Dependencies
- Depends on Qt’s CMake feature system (`QT_FEATURE_*`) being precomputed by parent configuration.
- Implicitly depends on each listed subdirectory containing valid `CMakeLists.txt` and test targets.
- Private-test branches likely depend on internal/private Qt network APIs not available in public-only builds.

### Integration role
- Acts as a routing layer between configured Qt features and the concrete network test suites.
- Ensures test coverage aligns with enabled product capabilities (e.g., no HTTP tests when HTTP is disabled).
- Separates public API tests from deeper internal validation via `QT_FEATURE_private_tests`.

### Risks / caveats
- Feature-gated omissions can hide regressions if CI matrices don’t include all relevant feature combinations.
- Adding new network functionality without updating this file can silently reduce intended coverage.
- Private tests may diverge from public behavior expectations if only run in limited internal configurations.

### Study notes
- For coverage analysis, map each `add_subdirectory` target to its test binary and CI job matrix.
- Verify which build presets enable `QT_FEATURE_http`, `QT_FEATURE_networkdiskcache`, and `QT_FEATURE_private_tests`.
- Compare this list against `tests/auto/network/access/*` directory contents to detect unregistered suites.

