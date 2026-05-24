# Research: sources/desktop/mutter/src/tests/clutter/performance/test-text-perf.c

Source group: `group-011665-87565936f564`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/src/tests/clutter/performance/create-report.rb`
- **Purpose:** Builds visual performance reports (`report.pdf`, `report.png`) from per-revision benchmark outputs in `reports/<rev>`, using commit list from `jobs`.
- **Important symbols/configuration:** `Database` stores `@runs` (revision order), `@vals` (metric name -> revision -> float), color palette `@colors`, canvas geometry/margins, and drawing methods (`drawbg`, `drawtext`, `draw_val`, `draw_limits`).
- **Dependencies:** Ruby + `cairo` gem; filesystem inputs `jobs` and `reports/*`.
- **Integration role:** Terminal post-processing stage after benchmark runs; turns textual `@ name:value` lines into trend plots across commits.
- **Risks:** `draw_val` divides by `(max - min)`; constant values can cause divide-by-zero. `val_min` is forced to `0` (not true min), which intentionally emphasizes noise but can visually distort scale. Missing report files silently drop data points.
- **Study notes:** Metric parsing is regex-driven (`/^@ (.*):(.*)/`), so output format from tests must stay stable.

## `sources/desktop/mutter/src/tests/clutter/performance/joblist`
- **Purpose:** Declarative input for retrospective commit sampling.
- **Important symbols/configuration:** Range syntax like `master~500..master % 32` (sample every 32nd commit) plus commented “interesting spans” for targeted deep dives.
- **Dependencies:** Consumed by `makejobs.rb`.
- **Integration role:** Controls breadth vs depth of historical performance testing without recomputing everything.
- **Risks:** Free-form text/comments rely on parser behavior in `makejobs.rb`; malformed ranges or spacing can produce unexpected job lists.
- **Study notes:** File is designed for iterative expansion: coarse sweep first, then denser local ranges around suspected regressions.

## `sources/desktop/mutter/src/tests/clutter/performance/makejobs.rb`
- **Purpose:** Expands `joblist` into concrete commit hashes, then outputs them in chronological order.
- **Important symbols/configuration:** Regex branches for ranged sampling (`A..B % N`), full ranges (`A..B`), and passthrough lines; uses shell pipelines over `git log`.
- **Dependencies:** Ruby runtime; external `git`, `grep`, `sed`.
- **Integration role:** Generates the `jobs` file consumed by performance runners/report generator.
- **Risks:** Heavy shell interpolation/backticks; fragile to unusual input; matching via `res.match(a.strip)` can produce false positives (substring-based containment). Uses `sed` idioms that may vary by platform.
- **Study notes:** Final ordering comes from walking full repo history in reverse then filtering selected commits.

## `sources/desktop/mutter/src/tests/clutter/performance/meson.build`
- **Purpose:** Declares build targets for clutter performance tests.
- **Important symbols/configuration:** Shared `clutter_tests_performance_c_args` defines test data dir, include policy, gettext package, and debug args; test list includes `test-picking`, conditionally `test-text-perf` when `have_fonts`.
- **Dependencies:** Meson, `libmutter_test_dep`, `clutter_test_utils`, include dirs from test/clutter build context.
- **Integration role:** Build-system entry point that produces executable benchmarks used by the performance pipeline.
- **Risks:** Font-dependent test gating can create environment-specific coverage differences.
- **Study notes:** All targets are `install: false`, indicating local/CI test usage rather than shipped binaries.

## `sources/desktop/mutter/src/tests/clutter/performance/test-common.h`
- **Purpose:** Shared utilities for FPS-oriented performance tests.
- **Important symbols/configuration:** `clutter_perf_fps_init()` disables vblank and raises default FPS cap; test duration from `CLUTTER_PERFORMANCE_TEST_DURATION` (default 10s); seeded RNG for reproducibility; FPS sampled via stage `"after-paint"` callback; report format `@ <id>: <fps>`.
- **Dependencies:** GLib (`GTimer`, env vars, RNG), Clutter/Mutter test harness (`clutter_test_init/main/quit`), event APIs.
- **Integration role:** Standardizes measurement setup and output so scripts can parse comparable metrics.
- **Risks:** Global static state (`testtimer`, `testframes`) is not reset-safe for multi-test-in-process reuse; forced non-vsync mode may diverge from real-world rendering; synthetic motion events can affect benchmark representativeness.
- **Study notes:** Output line format is intentionally aligned with `create-report.rb` parser expectations.

## `sources/desktop/mutter/src/tests/clutter/performance/test-picking.c`
- **Purpose:** Measures picking/event-hit performance under many reactive actors.
- **Important symbols/configuration:** `N_ACTORS=100`, `N_EVENTS=5`; circular actor layout; per-frame redraw (`g_idle_add(queue_redraw, stage)`) plus repeated `clutter_stage_get_actor_at_pos()` calls to stress pick path.
- **Dependencies:** Clutter, math (`sin/cos/fmod`), shared perf helpers from `test-common.h`.
- **Integration role:** One benchmark producer; emits parseable FPS line `@ test-picking: ...`.
- **Risks:** Tight redraw loop can stress CPU more than realistic frame scheduling; benchmark shape is sensitive to actor count and geometry constants.
- **Study notes:** Uses direct picking calls instead of synthesized events to avoid motion compression side effects.

## `sources/desktop/mutter/src/tests/clutter/performance/test-text-perf.c`
- **Purpose:** Measures text rendering/layout throughput for repeated labels.
- **Important symbols/configuration:** Defaults to `font_size=30`, `n_chars=400` when args absent; mixed character ranges (latin, digits, cyrillic, greek); computes rows/cols and scale to fill stage; continuous redraw loop for FPS measurement.
- **Dependencies:** Clutter + Clutter Pango text backend, GLib utilities, shared `test-common.h`.
- **Integration role:** Optional benchmark (built when fonts available) producing `@ test-text-perf: ...` for report aggregation.
- **Risks:** Font availability/renderer differences can change comparability across machines; fallback CLI behavior (silent defaults) can hide invocation mistakes.
- **Study notes:** Test stresses many text actors, not just single-label rendering, so it captures scene-level text cost under dense UI-like conditions.

