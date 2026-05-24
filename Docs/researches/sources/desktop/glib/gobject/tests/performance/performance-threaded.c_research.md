# Research: sources/desktop/glib/gobject/tests/performance/performance-threaded.c

Source group: `group-009908-0d64fc5b2a05`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/glib/gobject/tests/performance/meson.build`

- **Purpose**: Defines build/test wiring for GObject performance binaries (`performance`, `performance-threaded`) and installed-test metadata generation.
- **Important symbols/config**:
  - `gobject_tests` map controls per-test args and flags.
  - `performance` default args include `--seconds 0`; marked `can_fail` on `host_system == 'gnu'` (linked FIXME issue).
  - `test_env` sets `G_TEST_SRCDIR` and `G_TEST_BUILDDIR`.
  - `test_deps`: `libm`, threading, GLib/GObject deps, test profile dep.
  - `test_cargs`: sets `G_LOG_DOMAIN` and undefines `G_DISABLE_ASSERT` to keep asserts active in tests.
  - Installed test `.test` files run each program with `--seconds 1`.
- **Dependencies**: Meson test framework, GLib/GObject build targets, installed-tests template variables from parent build.
- **Integration role**: Central registration point that compiles executables, tags them into suites (`gobject`, `performance`, `no-valgrind`), and hooks CI/installed-tests behavior.
- **Risks**:
  - `--seconds 0` in normal test args can produce trivial/edge timing behavior depending on binary logic.
  - GNU host marked as allowed failure may hide regressions if overused.
- **Study notes**:
  - Compare runtime defaults in C binaries vs Meson-injected args.
  - Verify why GNU-specific failure is still open (`issues/3148`) before tightening CI.

## `sources/desktop/glib/gobject/tests/performance/performance-run.sh`

- **Purpose**: Automates cross-commit benchmarking: checkout commit(s), optional patch/apply prep, build/install, run performance binary, and merge comparative output.
- **Important symbols/config**:
  - Required env: `COMMITS`.
  - Optional env: `PATCH`, `PREPARE_CMD`, `PERF`, `GLIB_PERFORMANCE_FACTOR`, `STRIP`.
  - Writes logs/results to `/tmp/glib-performance-last-cmd`, `/tmp/glib-performance-output.$I`, merged `/tmp/glib-performance-output.all`.
  - `merge_output()` aligns same-line metric labels across run outputs and prints percent delta from first commit.
- **Dependencies**: `git`, `meson`/`ninja`, GLib build tree at `./build`, Bash arrays/regex/sed/awk, optional `perf`, `strip`.
- **Integration role**: External orchestration tool for performance investigations and regression triage over commit ranges; complements in-tree benchmark binaries.
- **Risks**:
  - Uses `git checkout -f` and `git cherry-pick`; unsafe in dirty working trees.
  - Assumes line-stable benchmark output across runs; output format drift can break merge logic.
  - Hardcoded `/tmp` paths can collide across parallel invocations.
  - Swallows benchmark stderr/stdout failures via `|& tee ... || :` then checks `PIPESTATUS[0]`; workable but subtle.
- **Study notes**:
  - Repro quality depends heavily on CPU governor/process isolation (script comments already warn this).
  - `PERF` mode has extra parsing path for `seconds time elapsed`; verify for current perf output locale/format.

## `sources/desktop/glib/gobject/tests/performance/performance-threaded.c`

- **Purpose**: Threaded micro-benchmark harness focused on GType/interface lookup operations resembling `GtkListStore`-style interface checks.
- **Important symbols/config**:
  - `DEFAULT_TEST_TIME` (2s), CLI options: `--threads`, `--seconds`, `--list`, `--verbose`.
  - Type bootstrap via `simple_register_class()` and one-time `register_types()` guarded by `g_once_init_enter/leave`.
  - Bench targets:
    - `liststore-is-a`
    - `liststore-interface-peek`
    - `liststore-interface-peek-same`
  - Thread worker `run_test_thread()` collects per-iteration elapsed times in `GArray<double>`.
- **Dependencies**: GLib threading (`GThread`), timing (`GTimer`), type system (`g_type_is_a`, `g_type_interface_peek`, class refs).
- **Integration role**: Companion benchmark executable (`performance-threaded`) built by Meson to evaluate concurrent behavior/overheads in type checks.
- **Risks**:
  - Global type/static state is shared; mostly read-only after init, but benchmark realism depends on this assumption.
  - No outlier filtering (`FIXME`), so noisy scheduling can skew min/avg/max.
  - `n_threads=0` means single-thread mode, which can surprise users expecting auto CPU count.
- **Study notes**:
  - Good target for studying lookup cache effects (`peek` same interface repeatedly vs mixed interfaces).
  - Validate benchmark stability under thread counts > core count.

## `sources/desktop/glib/gobject/tests/performance/performance.c`

- **Purpose**: Main GObject performance benchmark suite covering object construction/finalization, type checks, signal emission, notify/property operations, and refcount paths.
- **Important symbols/config**:
  - Harness constants: `WARM_UP_N_RUNS`, `ESTIMATE_ROUND_TIME_N_RUNS`, `DEFAULT_TEST_TIME` (15s), `TARGET_ROUND_TIME` (8ms).
  - CLI/env control: `--seconds`, `--factor`, `--quiet`, `--verbose`, and `GLIB_PERFORMANCE_FACTOR`.
  - `PerformanceTest` struct standardizes lifecycle: `setup/init/run/finish/teardown/print_result`.
  - Warmup + factor estimation:
    - Optional fixed factor (`test_factor`) for reproducibility.
    - Otherwise estimates factor from min elapsed of sample rounds.
  - Statistical tracking uses Welford online variance; output uses **minimum corrected round time** for reported metric.
  - Defines synthetic `SimpleObject` and `ComplexObject` (+ interfaces/properties/signals) to benchmark hot GObject paths.
  - `tests[]` table enumerates all benchmark cases with tuned `base_factor`.
- **Dependencies**: GLib/GObject core APIs (types, signals, params, object lifecycle), timers, math (`sqrt`), environment parsing.
- **Integration role**: Primary performance signal generator consumed by Meson tests and by `performance-run.sh` for commit-to-commit comparisons.
- **Risks**:
  - Reporting min-time based throughput favors best-case; may underrepresent tail latency/regression variance.
  - `base_factor` values are calibrated constants; architecture/toolchain changes may distort comparability.
  - Some setup choices intentionally avoid certain overheads (extra ref in get/set tests), so results isolate specific costs but are not full end-to-end behavior.
  - `quiet` flag exists but is not used to suppress core output in this file.
- **Study notes**:
  - Distinguish “unhandled” vs “handled” signal/notify tests when interpreting changes in dispatch overhead.
  - For cross-commit work, keep `GLIB_PERFORMANCE_FACTOR` fixed to reduce adaptive-factor drift.
  - Review paired variants (`notify` vs `notify-by-pspec`, `refcount` vs `refcount-toggle`) to localize subsystem-level regressions quickly.

