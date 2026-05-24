# Research: sources/multimedia/wireplumber/tests/script-tester.c

Source group: `group-026390-0a4bcc3ccb80`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/wireplumber/tests/meson.build`

- **Purpose**
  - Defines WirePlumber test-runtime setup in Meson, including an optional Valgrind test setup and a shared environment for all test subdirs.

- **Important symbols / configuration**
  - `valgrind = find_program('valgrind', required: false)`: enables Valgrind-only test setup when available.
  - `glib_supp` option/path resolution: uses `-Dglib-supp=` override or derives `${glib prefix}/share/glib-2.0/valgrind/glib.supp`.
  - `add_test_setup('valgrind', exe_wrapper: [...], env: valgrind_env, timeout_multiplier: 2)`: wraps tests with leak-check settings and `G_SLICE=always-malloc`.
  - `common_test_env`: isolates test env (`HOME=/invalid`, `XDG_RUNTIME_DIR=/invalid`, custom `XDG_CONFIG_HOME`, `XDG_STATE_HOME`, `WIREPLUMBER_*` dirs, debug flags).
  - Runtime dir discovery via deps:
    - `spa_dep.get_variable(...plugindir...)` -> `SPA_PLUGIN_DIR`
    - `pipewire_dep.get_variable(...moduledir...)` -> `PIPEWIRE_MODULE_DIR`
    - `pipewire_dep.get_variable(...confdatadir...)` -> `PIPEWIRE_CONFIG_DIR`
  - Test subtree inclusion: always `wp`, `examples`; conditionally `wplua`, `scripts`, `modules` when `build_modules`.

- **Dependencies**
  - Meson features: `find_program`, `environment`, `add_test_setup`, filesystem checks.
  - External runtime/tooling: Valgrind, GLib suppression file, PipeWire/SPA pkg-config variables.

- **Integration role**
  - Centralizes deterministic test process environment and wires test folders into the build graph.
  - Bridges system-installed PipeWire/SPA paths into test execution when available.

- **Risks**
  - If `glib.supp` is missing, Valgrind runs but results may be noisy/misleading.
  - `PIPEWIRE_RUNTIME_DIR=/tmp` can cause cross-test/process interference on shared hosts.
  - Invalid `HOME`/`XDG_RUNTIME_DIR` is intentional isolation but may expose code paths that assume these are usable.

- **Study notes**
  - Check top-level Meson options for `glib-supp` and `build_modules`.
  - Verify downstream test definitions actually select the `valgrind` setup where intended.


### `sources/multimedia/wireplumber/tests/script-tester.c`

- **Purpose**
  - Provides a GLib test runner for Lua script/component tests in WirePlumber, including a helper plugin (`WpScriptTester`) exposing action signals to test scripts.

- **Important symbols / configuration**
  - `ScriptRunnerFixture`: wraps `WpBaseTestFixture` plus registered helper plugin instance.
  - `WpScriptTester` (`WpPlugin` subclass):
    - Holds `pw_stream *stream` and back-pointer to fixture.
    - Property: `test-fixture` (construct-only pointer).
    - Action handlers:
      - `create-stream` -> `wp_script_tester_create_stream()`
      - `restart-plugin` -> `wp_script_tester_restart_plugin()`
  - Stream creation path:
    - Builds `WpProperties` with `PW_KEY_MEDIA_TYPE=Audio`, `PW_KEY_NODE_NAME=stream-node`.
    - Creates `pw_stream_new(...)`.
    - Uses `spa_format_audio_raw_build()` with `F32`, `2ch`, `44100Hz`.
    - Connects with `PW_STREAM_FLAG_AUTOCONNECT | PW_STREAM_FLAG_MAP_BUFFERS`.
  - Component loading:
    - `load_component()` calls `wp_core_load_component(...)` async, waits via main loop until `on_plugin_loaded()`.
    - `load_components()` bootstraps Lua scripting/settings and (for `script-tests`) default-node/linking scripts + server modules (`adapter`, `link-factory`, `audiotestsrc` SPA lib).
  - Suite selection in `main()`:
    - `script-tests` -> `/lua/linking-tests` with `script_tests_setup`.
    - otherwise -> `/lua/wprun/tests` with `base_tests_setup`.

- **Dependencies**
  - WirePlumber core/plugin/test fixture APIs.
  - PipeWire stream/context APIs (`pw_stream_*`, `pw_context_*`).
  - SPA audio format utilities.
  - GLib/GObject test framework and async patterns.

- **Integration role**
  - Acts as test harness glue between Lua policy scripts and a controllable C-side test environment.
  - Injects a test-only plugin object into core so Lua can trigger controlled actions (stream creation/plugin restart).

- **Risks**
  - Signal registration likely has an indexing bug: both `create-stream` and `restart-plugin` are stored into `signals[ACTION_CREATE_STREAM_NODE]`, overwriting prior ID.
  - `self->stream` is created/connected but no explicit disconnect/destroy shown in teardown path here; potential lifetime/leak concerns (may rely on fixture/core teardown).
  - `create_stream` treats any non-`"playback"` value as input without validation.
  - `wp_script_tester_restart_plugin()` assumes plugin lookup succeeds; no null-check before activate/deactivate calls.

- **Study notes**
  - Trace how Lua scripts invoke these action signals (likely through plugin object lookup).
  - Confirm whether overwritten `signals[]` entry is unused bookkeeping or a latent defect.
  - Review base fixture teardown guarantees for PipeWire stream/plugin cleanup.

