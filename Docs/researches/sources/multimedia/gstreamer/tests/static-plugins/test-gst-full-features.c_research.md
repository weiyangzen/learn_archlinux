# Research: sources/multimedia/gstreamer/tests/static-plugins/test-gst-full-features.c

Source group: `group-025337-2064a6390341`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/tests/static-plugins/meson.build`

**Purpose**
- Conditionally wires static-plugin tests for `gstreamer-full` builds.
- Only defines/runs tests when `dependency('gstreamer-full-1.0', required: get_option('gst-full'))` is found.

**Important symbols/configuration**
- `get_option('gst-full')`: build option gate controlling whether missing dependency is an error.
- `dep.found()`: runtime Meson check before registering tests.
- Creates executables:
  - `test-gst-full-features` from `test-gst-full-features.c`
  - `test-gst-full` from `test-gst-full.c`
- Uses `gst_full_dep` for linking and `-DHAVE_CONFIG_H` for conditional config include paths.

**Dependencies**
- Meson dependency object for `gstreamer-full-1.0`.
- `gst_full_dep` variable must exist in wider Meson scope.

**Integration role**
- Test registration point tying source tests into the build/test pipeline for static/full plugin packaging behavior.

**Risks**
- Uses `dep` for detection but links with `gst_full_dep`; mismatch or missing `gst_full_dep` definition can break configure/build.
- If `gst-full` option is disabled or dependency absent, tests silently skip (reduced coverage).

**Study notes**
- Verify where `gst_full_dep` is defined and whether it is equivalent to `dep`.
- Confirm CI matrix includes at least one `gst-full` enabled job so these tests execute.

---

## `sources/multimedia/gstreamer/tests/static-plugins/test-gst-full-features.c`

**Purpose**
- CLI-driven assertion tool validating which plugin features are present/absent in a `gstreamer-full` registry setup.

**Important symbols/configuration**
- `assert_feature_names(names, feature_type, spook)`:
  - Splits comma-separated names.
  - Looks up via `gst_registry_find_feature(gst_registry_get(), name, feature_type)`.
  - If expected present: asserts non-null and plugin name equals `GST_PLUGIN_FULL_FEATURES_NAME`.
  - If expected absent (`spook=TRUE`): asserts null.
- Option flags:
  - Present: `--elements/-e`, `--typefinds/-t`, `--deviceproviders/-d`, `--dynamictypes/-l`
  - Absent: `--spook-elements/-E`, `--spook-typefinds/-T`, `--spook-deviceproviders/-D`, `--spook-dynamictypes/-L`
- Uses `gst_init_get_option_group()` with GLib option parsing; also calls `gst_init()` afterward.

**Dependencies**
- GStreamer core (`gst/gst.h`), registry/feature APIs, factory type IDs.
- GLib option parsing (`GOptionContext`, `GOptionEntry`).
- `config.h` when `HAVE_CONFIG_H` is defined.

**Integration role**
- Functional verification that static/full plugin composition exports only intended features and tags them as coming from the full-features plugin bundle.

**Risks**
- Double init pattern (`gst_init_get_option_group` + explicit `gst_init`) may be redundant; typically safe but worth consistency review.
- Assertions abort process; no granular report beyond first failure.
- Typo in comments (“instanciable”) is harmless but indicates test text polish gap.
- Behavior depends on `GST_PLUGIN_FULL_FEATURES_NAME` definition consistency across build config.

**Study notes**
- Check where test arguments are injected (likely Meson `test()` args elsewhere).
- Confirm expected feature names list covers both positive and negative cases in CI for meaningful regressions.

---

## `sources/multimedia/gstreamer/tests/static-plugins/test-gst-full.c`

**Purpose**
- Smoke/regression test for `libgstreamer-full` symbol behavior and minimal element factory usability.

**Important symbols/configuration**
- Asserts globals are non-null:
  - `_gst_caps_features_any`
  - `_gst_caps_features_memory_system_memory`
- Comment documents historical regression linked to `-Bsymbolic` causing duplicated variables in dynamic usage.
- Creates `"pipeline"` element with `gst_element_factory_make` and asserts creation succeeds.

**Dependencies**
- GStreamer core init and element factory APIs.
- Internal/exposed caps-feature globals expected to resolve correctly when linked/loaded.

**Integration role**
- Guards ABI/linker-level correctness for full library builds, then validates basic runtime factory availability.

**Risks**
- Relies on specific global symbols that may be sensitive to visibility/ABI changes.
- Very narrow runtime coverage (single element creation), so broader regressions can pass unnoticed.

**Study notes**
- Useful canary for linker flag regressions (`-Bsymbolic` class issues).
- Consider extending with additional lightweight runtime checks if broader protection is needed.

