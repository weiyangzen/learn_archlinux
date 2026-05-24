# Research: sources/desktop/qtbase/tests/benchmarks/network/access/CMakeLists.txt

Source group: `group-016989-8882bde4a365`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/benchmarks/network/access/CMakeLists.txt`

### Purpose
Defines which network-access benchmark test subprojects are built under this QtBase benchmark directory, with feature-gated inclusion for cache- and private-test-related benchmarks.

### Important Symbols / Configuration
- `add_subdirectory(...)`: Registers benchmark subdirectories as build targets.
- `QT_FEATURE_networkdiskcache`:
  - When enabled, includes:
    - `qnetworkreply_from_cache`
    - `qnetworkdiskcache`
- `QT_FEATURE_private_tests`:
  - When enabled, includes:
    - `qdecompresshelper`

Always-included benchmark dirs:
- `qfile_vs_qnetworkaccessmanager`
- `qhttpheaders`
- `qnetworkreply`

### Dependencies
- CMake build system.
- Qt feature flags exposed as CMake variables:
  - `QT_FEATURE_networkdiskcache`
  - `QT_FEATURE_private_tests`
- Child `CMakeLists.txt` files in each listed subdirectory.

### Integration Role
Acts as an aggregator/dispatcher for benchmark coverage in `network/access`, ensuring feature-specific benchmarks are only compiled when the corresponding Qt capabilities or private test mode are available.

### Risks / Caveats
- Benchmark coverage varies by build configuration; disabled feature flags silently omit related benchmark suites.
- Missing or renamed subdirectories would break configure/generate at this aggregation layer.
- Private benchmark visibility depends on `QT_FEATURE_private_tests`, which may differ across CI/build profiles.

### Study Notes
- To understand actual benchmark logic, inspect each listed subdirectory’s own `CMakeLists.txt` and benchmark sources.
- For reproducibility across environments, record which `QT_FEATURE_*` values were active during configuration.

