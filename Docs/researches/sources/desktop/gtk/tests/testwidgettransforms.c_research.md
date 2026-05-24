# Research: sources/desktop/gtk/tests/testwidgettransforms.c

Source group: `group-010721-15e092acd419`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/tests/testwidgettransforms.c`
- **Purpose**: GTK test app for transform + hit-testing behavior. Rotates a child widget continuously and visualizes `gtk_widget_pick()` results and transformed bounds.
- **Important symbols/config**:
  - `GtkTransformTester` custom widget overrides `measure`, `size_allocate`, `snapshot`.
  - Global `scale` increases every allocation (`+2.5f`) to animate rotation.
  - `do_picking` toggled by header-bar toggle button controls hit-test overlay rendering.
  - CSS (`css` string) styles `test>button` and nested `image`.
- **Dependencies**: GTK4 widget lifecycle APIs, `GskTransform`, `graphene`, snapshot rendering, pick/coordinate translation APIs.
- **Integration role**: Diagnostic harness for coordinate transforms, picking correctness, and bounds computation under nontrivial transforms.
- **Risks/quirks**:
  - Uses global mutable state (`scale`, widget globals), not reusable/thread-safe.
  - Continuous `queue_allocate` tick can be CPU-heavy.
  - `GtkMatrixChooser` is declared but effectively a stub.
- **Study notes**:
  - Good reference for composing `GskTransform` (translate-rotate-translate back).
  - Shows practical comparison between local bounds and parent-space bounds.

### `sources/desktop/gtk/tests/testwindowdrag.c`
- **Purpose**: Minimal test for client-side window move/resize initiation via gestures.
- **Important symbols/config**:
  - `start_resize()` calls `gdk_toplevel_begin_resize()` with `GdkSurfaceEdge`.
  - `start_move()` calls `gdk_toplevel_begin_move()`.
  - `resize_button()`/`move_button()` attach `GtkGestureClick` controllers to icon widgets.
- **Dependencies**: GTK4 event controllers/gestures, GDK toplevel surface APIs, coordinate translation to root.
- **Integration role**: Verifies compositor/window-manager interaction for drag/move/resize paths and input event plumbing.
- **Risks/quirks**:
  - Infinite main loop (`while (TRUE)`) without explicit shutdown path.
  - Behavior depends on backend/compositor support.
- **Study notes**:
  - Demonstrates extracting button/timestamp/device from current gesture event before begin_move/resize calls.

### `sources/desktop/gtk/tests/testwindowsize.c`
- **Purpose**: Interactive testbed for dialog sizing behavior (`width_chars`, `max_width_chars`, default size, resizable flag).
- **Important symbols/config**:
  - Control widgets: `width_chars_spin`, `max_width_chars_spin`, `default_width_spin`, `default_height_spin`, `resizable_check`.
  - `show_dialog()` creates modal dialog, applies sizing properties, and tracks actual surface size via `"layout"` signal.
  - `set_label_idle()` updates status label with current `GdkSurface` dimensions.
- **Dependencies**: GTK4 dialog/window/label/spin widgets, GDK surface layout signal.
- **Integration role**: Manual regression tool for window sizing policy and label wrapping interactions.
- **Risks/quirks**:
  - Uses idle callback for layout label update; timing-sensitive but intentional.
  - Typo in lorem text (`"innn"`), cosmetic only.
- **Study notes**:
  - Useful for understanding interaction between text wrapping constraints and window default sizing.

### `sources/desktop/gtk/tests/testzoom.c`
- **Purpose**: Custom `GtkZoom` widget demo exposing `scale`/`angle` properties and applying transforms to a single child.
- **Important symbols/config**:
  - `GtkZoom` fields: `child`, `scale`, `angle`; GObject properties `PROP_CHILD`, `PROP_SCALE`, `PROP_ANGLE`.
  - `update_transform()` computes child bounds and applies fixed-layout child transform (`translate -> scale -> rotate -> center`).
  - UI binds slider adjustments to `zoom` properties via `g_object_bind_property`.
  - Optional builder input file (`argv[1]`) to provide child object `"child"`.
- **Dependencies**: GTK4 custom widget/GObject property system, `GtkFixedLayout`, `GskTransform`, `graphene`.
- **Integration role**: Focused example for transform-driven layout child manipulation and property-driven UI control.
- **Risks/quirks**:
  - Has a tick-callback “HACK” to force initial transform update.
  - Scale/angle property ranges constrain possible experiments (`0..100`, `0..360`).
- **Study notes**:
  - Good sample of custom container-style widget with owned child lifecycle (`dispose` + `gtk_widget_unparent`).

### `sources/desktop/gtk/tests/treestoretest.c`
- **Purpose**: Interactive exerciser for `GtkTreeStore` mutation APIs (insert/remove/prepend/append/set) with two synchronized views (raw + sorted).
- **Important symbols/config**:
  - Global `base_model` (`GtkTreeStore` with two string columns), `node_count`.
  - Mutation callbacks: `iter_insert`, `iter_remove`, `iter_change`, `iter_insert_with_values`, `iter_insert_before/after`, `iter_prepend`, `iter_append`.
  - `node_set()` assigns markup ID + random numeric text.
  - `make_window(view_type)` builds either unsorted or `GtkTreeModelSort` view.
- **Dependencies**: GTK tree view/model APIs, selection handling, cell renderers/columns, sorting model wrapper.
- **Integration role**: Regression and behavior inspection tool for tree model operations and sorted-view interaction.
- **Risks/quirks**:
  - Heavy global state; not modular.
  - Manual main-loop termination depends on `done` flag from destroy callback.
- **Study notes**:
  - Useful side-by-side comparison of base vs sorted model reactions to identical mutations.

### `sources/desktop/gtk/tests/variable.c`
- **Purpose**: Tiny statistics helper for weighted mean and standard deviation accumulation.
- **Important symbols/config**:
  - `variable_add_weighted()` updates `weight`, `sum`, `sum2`.
  - `variable_mean()` returns `sum / weight`.
  - `variable_standard_deviation()` computes `sqrt(sum2/weight - mean^2)`.
- **Dependencies**: `math.h` (`sqrt`), local `variable.h`.
- **Integration role**: Utility used by timing/performance test code (notably `video-timer.c`) to aggregate runtime stats.
- **Risks/quirks**:
  - No zero-weight guard; callers must avoid calling mean/stddev before samples exist.
- **Study notes**:
  - Implements numerically simple one-pass moment tracking; may be sensitive to floating-point cancellation for extreme data.

### `sources/desktop/gtk/tests/variable.h`
- **Purpose**: Public interface for `Variable` accumulator.
- **Important symbols/config**:
  - `Variable` struct: `weight`, `sum`, `sum2`.
  - `VARIABLE_INIT` macro for static init.
  - Function declarations for init/add/mean/stddev.
- **Dependencies**: None beyond C headers included by consumers.
- **Integration role**: Shared header enabling lightweight stats collection across GTK tests.
- **Risks/quirks**:
  - API contract is implicit (caller responsibility for nonzero weight).
- **Study notes**:
  - Designed for minimal overhead and stack/static usage.

### `sources/desktop/gtk/tests/video-timer.c`
- **Purpose**: Frame-timing simulation/visualization app to study scheduling, drop behavior, presentation latency, and optional clock-rate correction (`--pll`).
- **Important symbols/config**:
  - `FrameData` carries `angle`, `stream_time`, `clock_time`, `frame_counter`.
  - Threaded producer pushes frames into bounded queue (`MAX_QUEUE_LENGTH=5`) with mutex/cond.
  - Consumer (`on_update`) on frame clock decides when to display/drop frames using predicted presentation time + refresh interval.
  - Optional timing correction mode: `pll` flag, `time_factor` adjustment via `adjust_clock_for_phase()`.
  - Periodic stats via `Variable` accumulators (`latency_error`, `time_factor_stats`) every 5s.
  - CLI options: `--pll`/`-p`, `--fps`/`-f`.
- **Dependencies**: GTK4 drawing + frame clock/timings APIs, GLib threads/sync primitives, `variable.[ch]`, math/cairo draw path.
- **Integration role**: Advanced diagnostic for frame pacing and synchronization strategy evaluation against display timing feedback.
- **Risks/quirks**:
  - Producer thread runs unbounded forever; no shutdown coordination.
  - Queue backpressure blocks producer when full (intended), but app exit doesn’t join/clean thread.
  - “PLL” algorithm is heuristic (comment acknowledges non-classic PLL behavior).
- **Study notes**:
  - Strong reference for combining `GdkFrameClock` timing signals with app-level scheduling/drop policy.
  - Demonstrates practical metrics loop: collect predicted-vs-target latency and adaptive playback-rate correction.

