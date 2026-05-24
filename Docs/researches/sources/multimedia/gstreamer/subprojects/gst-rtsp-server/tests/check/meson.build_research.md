# Research: sources/multimedia/gstreamer/subprojects/gst-rtsp-server/tests/check/meson.build

Source group: `group-025156-ac87eeb9e827`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/tests/check/meson.build`

### Purpose
Defines and wires the `gst-rtsp-server` C unit/integration test executables under Meson, including plugin discovery setup so tests run against the just-built tree rather than host-installed plugins.

### Important Symbols / Configuration
- `pluginsdirs`: Collects plugin directories when `gst_dep` is pkg-config based.
- `gst_plugin_scanner_dir` / `gst_plugin_scanner_path`: Resolves `gst-plugin-scanner` location from either pkg-config variables or the `gstreamer` subproject.
- `test_c_args`:
  - `-UG_DISABLE_ASSERT`, `-UG_DISABLE_CAST_CHECKS`: re-enable runtime checks in tests.
  - `GST_CHECK_TEST_ENVIRONMENT_BEACON` set to `GST_PLUGIN_LOADING_WHITELIST` to validate test env isolation.
  - `GST_TEST_FILES_PATH` points to `../files` test assets.
- `rtsp_server_tests`: Canonical list of test source units (e.g., `gst/client`, `gst/mediafactory`, `gst/onvif`), plus conditional `gst/rtspclientsink` based on `get_option('rtspclientsink')`.
- Per-test `env`:
  - `GST_PLUGIN_SYSTEM_PATH_1_0=''` to avoid system plugin contamination.
  - `GST_PLUGIN_LOADING_WHITELIST=...:gst-rtsp-server@<build_root>` restricts plugin loading.
  - `GST_REGISTRY=<builddir>/<test>.registry` isolates registry cache per test.
  - `GST_PLUGIN_PATH_1_0=[global_build_root] + pluginsdirs` prefers in-tree artifacts.
  - `GST_PLUGIN_SCANNER_1_0` explicit scanner path.
  - `CK_DEFAULT_TIMEOUT=120`; Meson `timeout: 120`; `is_parallel: false`.

### Dependencies
Each test executable links:
- `gstcheck_dep` (GStreamer check/test framework)
- `gstrtsp_dep`, `gstrtp_dep`, `gstvideo_dep`
- `gst_rtsp_server_dep` (module under test)

Build-time dependency probing:
- `gstreamer-plugins-base-${api_version}`
- `gstreamer-plugins-bad-${api_version}`
- `gst_dep` and potentially `subproject('gstreamer')`

### Integration Role
Acts as the test harness boundary between `gst-rtsp-server` and broader GStreamer plugin/runtime infrastructure. It ensures deterministic CI behavior by:
- pinning plugin/scanner sources to build outputs,
- isolating registries per test,
- serializing execution (`is_parallel: false`) to reduce global-state and port/resource conflicts typical in RTSP tests.

### Risks / Fragility
- Hardcoded whitelist segments (`gstreamer`, `gst-plugins-*`) may drift with renamed plugin packages.
- Serial-only execution increases test wall time.
- Strict environment isolation can hide issues that appear with real system plugin layouts.
- Conditional `rtspclientsink` test coverage depends on build option state, risking unnoticed regressions when disabled.
- Dual scanner resolution path (`pkgconfig` vs subproject) can diverge across build environments.

### Study Notes
- This file encodes reproducibility strategy for plugin-heavy tests; compare with other GStreamer subproject test `meson.build` files for shared conventions.
- `underscorify()` maps source paths (e.g., `gst/addresspool`) to executable/test names, which also keys registry filenames.
- The environment beacon macro and whitelist are key to understanding expected test sandbox guarantees.

