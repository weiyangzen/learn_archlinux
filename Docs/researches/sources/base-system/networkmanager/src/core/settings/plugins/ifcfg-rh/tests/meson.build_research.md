# Research: sources/base-system/networkmanager/src/core/settings/plugins/ifcfg-rh/tests/meson.build

Source group: `group-003982-88afbb38ed0d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/networkmanager/src/core/settings/plugins/ifcfg-rh/tests/meson.build`

### Purpose
Defines how the `ifcfg-rh` unit/integration test binary is built and registered in Meson’s test suite.

### Important symbols / configuration
- `exe = executable(...)`
  - Target name: `test-ifcfg-rh`
  - Source: `test-ifcfg-rh.c`
  - Build inputs:
    - `dependencies: libNetworkManagerTest_dep`
    - `c_args: test_c_flags`
    - `link_with: libnms_ifcfg_rh_core`
- `test(...)`
  - Test name: `ifcfg-rh/test-ifcfg-rh`
  - Runner: `test_script`
  - `timeout: 90`
  - Invocation args: `test_args + [exe.full_path()]` (passes built binary path to the shared test runner)

### Dependencies
- `libNetworkManagerTest_dep`: shared test dependency bundle (likely test utilities/framework linkage).
- `libnms_ifcfg_rh_core`: core library under test.
- `test_script`, `test_args`, `test_c_flags`: externally defined Meson variables (probably higher-level test infrastructure).

### Integration role
This file plugs the `ifcfg-rh` test into the broader NetworkManager test harness by:
- Building a dedicated test executable for plugin behavior.
- Running it through a common script-based test wrapper, consistent with repo-wide testing conventions.

### Risks / maintenance concerns
- Hidden coupling to outer Meson scope (`test_script`, `test_args`, flags) can break this test if parent definitions change.
- `timeout: 90` may be too short on slow CI environments, causing flaky failures.
- Link-time dependency on `libnms_ifcfg_rh_core` means ABI or symbol changes there can fail test builds even before runtime.

### Study notes
- Trace where `test_script`, `test_args`, and `test_c_flags` are defined to understand runtime environment and sanitizers.
- Review `test-ifcfg-rh.c` to map actual behavioral coverage (parser, keyfile conversion, edge cases).
- Compare with sibling plugin test `meson.build` files to identify shared patterns and plugin-specific deviations.

