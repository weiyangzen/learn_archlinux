# Research: sources/desktop/mutter/src/tests/clutter/micro-bench/test-random-text.c

Source group: `group-011664-b95e492a87f8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/mutter/src/tests/clutter/micro-bench/meson.build`
- **Purpose:** Declares and builds Clutter micro-benchmark executables under Mutter’s test tree.
- **Important symbols/configuration:**
  - `clutter_tests_micro_bench_c_args`: adds `G_DISABLE_SINGLE_INCLUDES` and `GETTEXT_PACKAGE=<project>`, then appends `clutter_debug_c_args`.
  - `clutter_tests_micro_bench_tests`: base set (`test-picking`, `test-cogl-perf`), plus font-dependent tests when `have_fonts` is true.
  - `foreach test`: creates one `executable()` per test from `@test@.c` + shared `clutter_test_utils`.
- **Dependencies:** `clutter_includes`, `libmutter_test_dep`, `clutter_test_utils`, Meson feature flag `have_fonts`.
- **Integration role:** Central wiring point that determines which micro-bench binaries exist in the build and under what compile flags.
- **Risks:** Font-related benchmarks silently excluded when `have_fonts` is false; benchmark behavior depends on debug C args inherited from wider test config.
- **Study notes:** This file is the canonical manifest for this micro-bench suite; start here to know expected binaries.

### `sources/desktop/mutter/src/tests/clutter/micro-bench/test-cogl-perf.c`
- **Purpose:** GPU/paint-path micro-benchmark that stress-tests Cogl rectangle drawing with frequent color and transform state changes.
- **Important symbols/configuration:**
  - `STAGE_WIDTH/HEIGHT = 800x600`; rectangle size `5x5`.
  - `test_rectangles()`: two full-screen passes, each per-rect push/pop matrix, translate/rotate, recolor, draw.
  - `tests[]` dispatch with `state.current_test`.
  - Runtime env: `CLUTTER_VBLANK=none`, `CLUTTER_SHOW_FPS=1`; continuous redraw via `g_idle_add(queue_redraw, stage)`.
- **Dependencies:** Clutter, `clutter-mutter` (notably `CLUTTER_TYPE_TEST_ACTOR`), Cogl framebuffer/pipeline APIs, clutter test utils.
- **Integration role:** Focused benchmark for render batching/state-change costs inside the Clutter+Cogl stack.
- **Risks:** Very heavy per-frame draw workload; potential per-frame object lifetime concern (`cogl_pipeline_new()` each paint without visible unref in this file); benchmark may measure CPU transform overhead as much as GPU fill.
- **Study notes:** Comments in code explicitly discuss alternate batching/blending strategies; useful as a roadmap for what perf dimensions authors cared about.

### `sources/desktop/mutter/src/tests/clutter/micro-bench/test-picking.c`
- **Purpose:** Measures picking lookup performance (`clutter_stage_get_actor_at_pos`) under a scene with many reactive actors.
- **Important symbols/configuration:**
  - `N_ACTORS=100`, `N_EVENTS=5`.
  - Builds ring of colored `100x100` reactive actors around stage center.
  - `on_after_paint()` triggers `do_events()` every frame; `do_events()` probes positions along a circular trajectory.
  - Runtime env: `CLUTTER_VBLANK=none`, `CLUTTER_DEFAULT_FPS=1000`, `CLUTTER_SHOW_FPS=1`; continuous redraw enabled.
- **Dependencies:** Clutter stage/event/picking APIs, GLib math helpers/macros, clutter test utils.
- **Integration role:** Isolates picking cost from event compression by directly calling actor-at-position lookup.
- **Risks:** Synthetic access pattern (circular probes) may not represent real UI traffic; callback signatures rely on Clutter ABI expectations; no handling in `motion_event_cb` (always returns `FALSE`).
- **Study notes:** Good file to understand Clutter picking hot-path benchmarking without input subsystem noise.

### `sources/desktop/mutter/src/tests/clutter/micro-bench/test-random-text.c`
- **Purpose:** Text layout/render churn benchmark by rebuilding an entire stage of random text labels every idle cycle.
- **Important symbols/configuration:**
  - Random text length `1..10`, random ASCII printable chars, random font family/style and size `10..29`.
  - Each idle pass removes all stage children, then repopulates until vertical space is filled.
  - Prints elapsed time every 10 frames via `GTimer`.
- **Dependencies:** Clutter, Clutter Pango text actor API, GLib list/timer, clutter test utils.
- **Integration role:** Stresses actor lifecycle + text shaping/layout creation costs rather than steady-state rendering.
- **Risks:** Extremely allocation-heavy and GC/refcount-churn-heavy; uses `rand()` without explicit seeding in this file; frequent full-tree mutation can dominate results over pure glyph raster cost.
- **Study notes:** Useful contrast with `test-text-perf.c`, which is more steady-state and parameterized.

### `sources/desktop/mutter/src/tests/clutter/micro-bench/test-text-perf.c`
- **Purpose:** Parameterized text throughput benchmark reporting FPS, strings/sec, and chars/sec for repeated label rendering.
- **Important symbols/configuration:**
  - CLI args: `FONT_SIZE N_CHARS` (required).
  - `create_label()` builds a `Monospace <size>px` string of length `n_chars` using mixed-script Unicode ranges (Latin, digits, Cyrillic, Greek).
  - Auto-scaling logic fits labels to `800x600`; computes `rows`/`cols`; stage tiled with cloned labels.
  - Runtime env: `CLUTTER_VBLANK=none`, `CLUTTER_DEFAULT_FPS=1000`; continuous redraw; per-second metrics in `after-paint`.
- **Dependencies:** Clutter, Clutter Pango, GLib timer/string APIs, clutter test utils.
- **Integration role:** Controlled benchmark for text rendering throughput under configurable glyph count and font size.
- **Risks:** `atoi()` input not validated (negative/zero/huge values can skew or destabilize run); measured throughput blends layout/render/compositor costs.
- **Study notes:** Best candidate for reproducible perf sweeps because workload is externally parameterized.

### `sources/desktop/mutter/src/tests/clutter/micro-bench/test-text.c`
- **Purpose:** Visual/FPS micro-benchmark of text rendering across a 2D grid of font sizes and scale factors.
- **Important symbols/configuration:**
  - Stage `640x480`; grid `COLS=18`, `ROWS=20`.
  - Each cell creates a `ClutterText` label (`"OH"`), with row-driven font size and column-driven actor scale.
  - Top row/left column replaced with axis-like labels (`scale` and `px` markers).
  - Runtime env: `CLUTTER_VBLANK=none`, `CLUTTER_DEFAULT_FPS=1000`; per-second FPS print; key press triggers `clutter_test_quit`.
- **Dependencies:** Clutter, Clutter Pango, GLib timer/string helpers, clutter test utils.
- **Integration role:** Human-readable stress scene to compare text rendering performance across size/scale combinations in one frame.
- **Risks:** Benchmark couples many variables at once (font size, scale, label placement), so attribution is weaker than parameterized tests; group actor size uses `STAGE_WIDTH` for both dimensions (possibly intentional, but asymmetrical vs stage height).
- **Study notes:** Good exploratory benchmark; pair with `test-text-perf.c` for quantitative follow-up.

