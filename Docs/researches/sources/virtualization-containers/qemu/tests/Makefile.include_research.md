# Research: sources/virtualization-containers/qemu/tests/Makefile.include

Source group: `group-036798-12ab745f068a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/tests/Makefile.include`

- **Purpose**: Top-level GNU Make test orchestration layer for QEMU’s `tests/` tree, including help text, suite entrypoints, target-specific TCG/functional test fan-out, and cleanup.
- **Important symbols/config**:
  - `check-help` prints supported test targets and knobs (`SPEED`, `GTESTER_OPTIONS`, `TCG_TEST_FILTER`).
  - `ifneq ($(wildcard config-host.mak),)` gates most logic on configured build context.
  - `CONFIGURED_TCG_TARGETS`, `TCG_TESTS_TARGETS` derive runnable guest TCG test targets from configured headers and compiler support.
  - Pattern-generated rules: `build-tcg-tests-%`, `run-tcg-tests-%`, `clean-tcg-tests-%`, `distclean-tcg-tests-%`.
  - `FUNCTIONAL_TARGETS` derives per-softmmu functional targets from `ninja-targets`.
  - Consolidated targets: `check`, `check-build`, `check-clean`, plus `clean`/`distclean` extensions.
- **Dependencies**:
  - Relies on `config-host.mak`, Meson/Ninja outputs (`ninja-targets`, generated config files), subdir makefiles under `tests/tcg/*`, Python script `scripts/clean_functional_cache.py`.
  - Uses env/tools: `$(MAKE)`, `$(NINJA)`, `$(PYTHON)`, `quiet-command`, `SUBDIR_MAKEFLAGS`.
- **Integration role**: Bridge between Meson-generated build artifacts and legacy/CI-friendly make targets; central dispatch point for regression and per-target test execution.
- **Risks**:
  - Silent drift if Meson target naming changes (`libqemu-%.a`, `%-softmmu` filters).
  - Dynamic target generation can mask missing configurations until runtime.
  - `check` target is empty here; behavior depends on included fragments elsewhere.
- **Study notes**:
  - Trace target derivation flow: `ninja-targets` -> `TARGETS` -> `FUNCTIONAL_TARGETS`.
  - Validate how `all-check-targets` is populated to understand `check-softfloat`/`check-tcg` visibility.
  - Confirm where `check` gets concrete prerequisites in higher-level make includes.

---

### `sources/virtualization-containers/qemu/tests/dbus-daemon.sh`

- **Purpose**: Wrapper around `dbus-daemon` for dbus-vmstate tests, rewriting the provided `--config-file` with a controlled policy before launching daemon.
- **Important symbols/config**:
  - `write_config()` emits full `<busconfig>` XML with restrictive defaults (`deny own="*"` / `deny send_type="method_call"`) and selective allows.
  - Explicitly allows bus introspection/properties interactions plus QEMU service namespaces: `org.qemu`, `org.qemu.VMState1`, `org.qemu.vnc`.
  - Argument parser intercepts `--config-file=*`, writes config at that path, forwards all args to final `exec dbus-daemon $ARGS`.
- **Dependencies**:
  - Shell (`/bin/sh`), `dbus-daemon`, filesystem write access to config path.
  - Uses `dirname` and here-doc generation.
- **Integration role**: Deterministic test harness component for D-Bus policy scenarios without requiring static system config edits.
- **Risks**:
  - Manual argument reconstruction (`ARGS="$ARGS $1"; shift`) is fragile with whitespace/shell quoting.
  - Overwrites supplied config file path unconditionally.
  - Policy is broad in some receive/send dimensions; intended for test isolation but not production hardening.
- **Study notes**:
  - Compare with dbus-vmstate tests to see which allow/deny clauses are exercised.
  - Check if any tests depend on denied interfaces (`UpdateActivationEnvironment`, `org.freedesktop.systemd1.Activator`) as negative cases.

---

### `sources/virtualization-containers/qemu/tests/meson.build`

- **Purpose**: Meson entrypoint for test subdirectories; generates QAPI test code, builds `libtestqapi`, wires special test dependencies, and conditionally includes accel-specific test trees.
- **Important symbols/config**:
  - `test_qapi_outputs`: expected generated QAPI C/H outputs for schema tests.
  - `custom_target('Test QAPI files', ...)` runs `qapi_gen` with `--suppress-tracing` due to documented build graph constraint.
  - `test_qapi_sources`/`test_qapi_headers` split generated artifacts by extension.
  - `libtestqapi` static library and `testqapi` declared dependency exported for tests.
  - `test_deps = { 'test-qht-par': qht_bench }` enforces benchmark binary availability for that test.
  - Conditional `if 'CONFIG_TCG' in config_all_accel` adds `fp` and `tcg/plugins` subdirs.
- **Dependencies**:
  - Meson functions/objects (`custom_target`, `static_library`, `declare_dependency`).
  - Inputs from `qapi-schema/*`, generator tool `qapi_gen`, `qapi_gen_depends`, and earlier-defined `genh`.
  - Subdirs: `bench`, `qemu-iotests`, `decode`, `audio`, `unit`, `qapi-schema`, `qtest`, `migration-stress`, `functional`, `tracetool`.
- **Integration role**: Core build-graph composer for all tests; especially important as coordination point between generated QAPI artifacts and multiple suite subtrees.
- **Risks**:
  - Explicit suppression of trace generation is a known technical debt and coupling point with top-level Meson ordering.
  - Generated-file path handling note indicates potential fragility around cross-directory outputs.
  - `test_deps` map requires downstream consumers to honor dependency wiring correctly.
- **Study notes**:
  - Track consumers of `testqapi` in subdirs to understand schema test linkage.
  - Review top-level `meson.build` ordering constraints referenced in the comment for future refactor impact.

---

### `sources/virtualization-containers/qemu/tests/test-qht-par.c`

- **Purpose**: GLib test executable that validates `qht-bench` parallel-run behavior by shelling out and asserting success exit status.
- **Important symbols/config**:
  - `TEST_QHT_STRING` baseline command: `tests/qht-bench ... -R -S0.1 -D10000 -N1`.
  - `test_qht(int n_threads, int update_rate, int duration)` builds command with `-n/-u/-d`, runs via `system()`, asserts `rc == 0`.
  - Quick vs non-quick registration via `g_test_quick()`:
    - quick: 1s tests (`/qht/parallel/2threads-0%updates-1s`, `/...20%...`)
    - non-quick: 5s variants.
- **Dependencies**:
  - QEMU headers (`qemu/osdep.h`), GLib test framework (`g_test_*`, `g_assert_cmpint`), external binary `tests/qht-bench`.
  - Build dependency is declared in Meson through `test_deps`.
- **Integration role**: Smoke/perf-regression-style gate ensuring qht benchmark scenarios complete under selected thread/update profiles.
- **Risks**:
  - Uses `system()` with shell command string, so failures can be opaque and platform/shell-sensitive.
  - Asserts raw `system()` return value equals `0`; does not decode signal/exit detail.
  - Redirecting stdout/stderr to `/dev/null` reduces diagnostics on failure.
- **Study notes**:
  - Cross-check `qht-bench` CLI semantics (`-R`, `-S`, `-D`, `-N`) to interpret workload profile.
  - If flaky behavior appears, first step is removing redirection for richer failure data.

