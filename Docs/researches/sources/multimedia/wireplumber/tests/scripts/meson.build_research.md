# Research: sources/multimedia/wireplumber/tests/scripts/meson.build

Source group: `group-026394-db20d43c63ef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/multimedia/wireplumber/tests/scripts/meson.build](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/tests/scripts/meson.build)

- **Purpose**: Defines Meson test targets for WirePlumber Lua script behavior, primarily around device-node linking/default-node resolution scenarios.
- **Important symbols/config**
  - `common_deps = [wplua_dep, pipewire_dep, wp_dep]`: shared runtime/build deps for the test harness executable.
  - `common_env = common_test_env` + env overrides:
    - `WIREPLUMBER_DATA_DIR` -> current source dir (ensures scripts/data are found from source tree).
    - `G_TEST_SRCDIR`, `G_TEST_BUILDDIR` -> GLib test path wiring.
  - `script_tester = executable('script-tester', '..'/'script-tester.c', dependencies: common_deps)`: central harness binary used by all listed `test()` entries.
  - Many `test()` registrations pass `args: ['script-tests', '<lua-file>.lua']`, mapping each test case name to a Lua script.
- **Dependencies**
  - Internal/external: WirePlumber Lua bindings (`wplua_dep`), PipeWire (`pipewire_dep`), WirePlumber core (`wp_dep`), GLib test env conventions (`G_TEST_*` vars), and `script-tester.c`.
- **Integration role**
  - Acts as the script-test registration layer in Meson: it compiles the harness once, then declares a suite of per-script tests covering playback/capture and multiple target-selection mechanisms (`target.object`, int/name forms, metadata, node target).
- **Risks / maintenance concerns**
  - High manual duplication in `test()` blocks; adding/removing Lua tests can drift naming/order consistency.
  - Reliance on source/build dir env correctness; path issues can cause false negatives.
  - Test intent is encoded mostly in filenames; weak discoverability if filenames and behavior diverge.
- **Study notes**
  - Case numbering (`00`..`17`) suggests an ordered scenario matrix; inspect corresponding `script-tests/*.lua` to understand semantic coverage.
  - There are two `00-...` patterns for different families (`linking...` and `default-nodes...`), so numeric prefixes are local to scenario groups, not globally unique semantics.
  - If extending coverage, consider generating `test()` entries from a list to reduce repetition and mismatch risk.

