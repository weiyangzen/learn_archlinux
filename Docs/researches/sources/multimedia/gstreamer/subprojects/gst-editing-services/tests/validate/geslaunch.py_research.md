# Research: sources/multimedia/gstreamer/subprojects/gst-editing-services/tests/validate/geslaunch.py

Source group: `group-024006-bcd0a5211000`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/tests/validate/geslaunch.py`

- **Purpose**
  - Registers and runs GES validation tests through `gst-validate-launcher` using `ges-launch-1.0`.
  - Builds playback, render, scenario, and `.validatetest`-driven test cases from `.xges` projects and scenario files.

- **Important symbols / configuration**
  - `GES_LAUNCH_COMMAND`: platform-aware launcher binary (`.exe` on win32).
  - `GES_ENCODING_TARGET_COMBINATIONS`: render matrix of container/audio/video codecs.
  - `quote_uri(uri)`: normalizes path/URI encoding for GES argument passing.
  - `XgesProjectDescriptor`: parses `.xges` XML, extracts timeline duration and track counts.
  - `GESTest` base: common CLI argument assembly (`--videosink`, `--audiosink`, sample path args, project/test file selection).
  - `GESPlaybackTest`, `GESScenarioTest`, `GESRenderTest`: specialize runtime metric and argument behavior.
  - `GESTestsManager.register_defaults(...)`: core discovery/registration logic for projects, scenarios, and render permutations.
  - Options added: `--projects-paths`, `--ges-scenario-paths`, `--disable-recurse-paths`.

- **Dependencies**
  - Python stdlib: `os`, `sys`, `tempfile`, `urllib.parse`, `subprocess`, `xml.etree.ElementTree`.
  - Launcher framework types/utilities: `utils`, `GstValidateTest`, `TestsManager`, `ScenarioManager`, `MediaDescriptor`, `MediaFormatCombination`, `GstValidateEncodingTestInterface`.
  - External runtime tool: `ges-launch-1.0` with gst-validate integration (`--set-scenario` support check).

- **Integration role**
  - Installed into gst-validate launcher app path and loaded as the GES app test provider.
  - Connects GES project assets + scenario definitions to generic gst-validate test execution/reporting.
  - Produces both playback behavior coverage and encoding output coverage.

- **Risks / notable quirks in current code**
  - `XgesProjectDescriptor.get_protocol()` returns `Protocols.FILE`, but `Protocols` is not imported in this file.
  - Duration fallback logs via `self.error(...)`; depends on `MediaDescriptor` implementing that method.
  - `set_settings`: `os.makedirs(utils.url2path(options.dest)[0])` likely uses only first character of path (`[0]`), probably unintended.
  - Scenario option naming mismatch: parser uses `dest="scenarios_path"` but code checks `self.options.scenarios_path` and also parameter `scenarios_path`; mixed names can skip scenario discovery.
  - In `register_defaults`, project URI existence check uses `os.path.exists(proj_uri)` after URI conversion, which is unreliable for `file://...` strings.
  - `.xges` discovery joins `os.path.join(path, root, f)` where `root` already includes `path`; can produce malformed paths.

- **Study notes**
  - Trace `build_arguments()` flow for each subclass to understand exact CLI built per test type.
  - Verify URI/path handling boundaries (`path2url`/`url2path`) because many test registration paths depend on correct conversion.
  - Cross-check `ScenarioManager` API and expected option names to confirm whether `scenarios_path` typo is a real bug.

---

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/tests/validate/meson.build`

- **Purpose**
  - Meson wiring for GES validate tests: installs launcher script, configures dev env, and registers TAP tests executed via `gst-tester-<api_version>`.

- **Important symbols / configuration**
  - `install_data(['geslaunch.py'], install_dir: .../gst-validate-launcher/python/launcher/apps)`: makes custom launcher app discoverable.
  - `GST_VALIDATE_APPS_DIR` (devenv): points launcher to this source dir.
  - `gst_tester = find_program('gst-tester-@0@'.format(api_version), required: get_option('tests'))`.
  - Test list (`tests`): three `.validatetest` cases under `nle/`.
  - Runtime env keys per test:
    - `GST_PLUGIN_PATH_1_0`, `GST_PLUGIN_SYSTEM_PATH_1_0=''`
    - `GST_REGISTRY` (isolated registry file)
    - `GST_PLUGIN_SCANNER_1_0`
    - `GST_PLUGIN_LOADING_WHITELIST` limited to core + validate + base + GES build trees
    - `GST_VALIDATE_LOGSDIR` per test name
  - Test invocation: `gst_tester <test_file> --use-fakesinks`, timeout `180s`, protocol `tap`.

- **Dependencies**
  - Meson test framework.
  - Built GStreamer/GES plugins in current build root.
  - `gst-tester` binary matching API version.

- **Integration role**
  - Bridges build/test system with validate assets and launcher extension.
  - Ensures tests run in a controlled plugin/registry environment (reduces host contamination).
  - Provides TAP output for CI integration.

- **Risks / notable quirks**
  - Strict plugin whitelist may hide failures caused by implicit plugin dependencies not explicitly allowed.
  - Hardcoded `3 * 60` timeout may be tight on slower CI/ASAN/TSAN runs.
  - Uses `test_env = env` then mutates; behavior depends on Meson environment object semantics (copy vs shared reference).

- **Study notes**
  - Confirm how Meson `environment()` assignment behaves in loop to ensure per-test `GST_VALIDATE_LOGSDIR` isolation is truly independent.
  - Compare this validate env with top-level project test env to understand differences in plugin loading policy.

