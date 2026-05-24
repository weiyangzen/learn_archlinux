# Research: sources/desktop/mutter/src/tests/clutter/interactive/test-keyframe-transition.c

Source group: `group-011662-e83f45a955fa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/mutter/src/tests/clutter/interactive/meson.build`
- Purpose: Builds the `test-interactive` binary for Clutter interactive demos/tests and wires generated test discovery metadata.
- Important symbols/config: `clutter_tests_interactive_c_args` defines `TESTS_DATADIR`, `GETTEXT_PACKAGE`, and disables single includes; `-Wl,--export-dynamic` is set in `clutter_tests_interactive_link_args`.
- Dependencies: Uses Meson primitives, `libmutter_test_dep`, shared test include dirs (`clutter_includes`, `clutter_tests_includes`), and `clutter_test_utils`.
- Integration role: `custom_target('gen-test-unit-names')` generates `test-unit-names.h` from listed test sources; `test-main.c` consumes this to list/dispatch unit tests.
- Risks: `test-bind-constraint.c` exists in this folder but is not listed in `clutter_tests_interactive_test_sources` here, so it appears excluded from this binary in this snapshot.
- Study notes: `--export-dynamic` is critical for runtime `g_module_symbol()` lookup in `test-main.c`.

### `sources/desktop/mutter/src/tests/clutter/interactive/test-animation.c`
- Purpose: Demonstrates click-triggered actor property animations (position/size/color/rotation/opacity) with easing and staged timing.
- Important symbols/config: Global `is_expanded`; handlers `on_recognize` and `on_rect_transitions_completed`; nested easing state (`save_easing_state`/`restore_easing_state`) for mixed timing.
- Dependencies: Clutter actor APIs, `ClutterClickGesture`, Cogl colors, `clutter-test-utils` stage/test loop helpers.
- Integration role: Exposes `test_animation_main` and `test_animation_describe` symbols for dynamic dispatch by `test-main`.
- Risks: Global state toggling is simple but non-reentrant; input is disabled during animation via `reactive=FALSE`, so interrupted interaction paths are intentionally suppressed.
- Study notes: Good reference for combining concurrent property animations with different easing/delay on the same actor.

### `sources/desktop/mutter/src/tests/clutter/interactive/test-bind-constraint.c`
- Purpose: Demonstrates `ClutterBindConstraint` offset animation by expanding/collapsing a 3x3 rectangle layout around a center actor.
- Important symbols/config: `rects[]`, `colors[]`, `names[]`, `is_expanded`; string-addressed animated properties like `@constraints.x-bind.offset` and `@effects.desaturate.enabled`.
- Dependencies: Clutter constraints/effects APIs, fragment shader via `clutter_shader_effect_new`, Cogl color parsing.
- Integration role: Standalone interactive demo with exported `test_bind_constraint_main/describe`; useful for testing constraint-driven animation behavior.
- Risks: Uses legacy `clutter_actor_animate()` varargs/property-string API (fragile to property-name changes); custom GLSL string has a typo in variable name (`desaturare_glsl_shader`) but functional.
- Study notes: Shows practical use of named constraints/effects to animate nested meta-properties.

### `sources/desktop/mutter/src/tests/clutter/interactive/test-binding-pool.c`
- Purpose: Implements a custom `KeyGroup` actor class to demonstrate `ClutterBindingPool` action mapping for keyboard navigation/activation.
- Important symbols/config: `KeyGroup` GObject type, custom `activate` signal, actions `move-left`, `move-right`, `activate`; overridden `paint` draws selection highlight.
- Dependencies: GObject type system/macros, Clutter key symbols/binding pool, Cogl pipeline/framebuffer drawing.
- Integration role: Validates class-level keybinding dispatch and custom actor input handling in a reusable pattern.
- Risks: Selection starts at `-1`, so activation before movement does nothing by design; custom paint path must remain consistent with Clutter paint lifecycle.
- Study notes: Useful example of class-level action installation (`clutter_binding_pool_get_for_class`) and invoking behavior via `clutter_binding_pool_activate`.

### `sources/desktop/mutter/src/tests/clutter/interactive/test-cogl-point-sprites.c`
- Purpose: Renders animated firework-like particles using Cogl point sprites and manual physics updates in `after-paint`.
- Important symbols/config: `N_FIREWORKS`, `N_SPARKS` (power-of-two ring buffer), `GRAVITY`, `TIME_PER_SPARK`, `TEXTURE_SIZE`; `Data` struct owns simulation state and pipeline.
- Dependencies: Clutter stage loop, Cogl texture/pipeline/framebuffer APIs, GLib timers/random.
- Integration role: Exercises lower-level rendering path and point-sprite coordinate support (`cogl_pipeline_set_layer_point_sprite_coords_enabled`).
- Risks: Heavy per-frame CPU work and continuous redraw (`g_idle_add`) can stress performance; simulation state is stack-allocated in `main` and relies on loop lifetime.
- Study notes: Good reference for combining Clutter scene lifecycle with direct Cogl rendering and temporal simulation.

### `sources/desktop/mutter/src/tests/clutter/interactive/test-content.c`
- Purpose: Demonstrates a custom `ClutterContent` implementation that paints colored padded rectangles plus text glyph markers.
- Important symbols/config: `ColorContent` GObject implementing `CLUTTER_TYPE_CONTENT`; `paint_content` builds `ClutterPaintNode` tree (`color_node`, `text_node`).
- Dependencies: Clutter content/paint node APIs, Clutter Pango layout/text nodes, Cogl color operations.
- Integration role: Tests content rendering contract independent of actor subclasses; shared `ClutterContent` instance applied to multiple actors.
- Risks: Minimal class boilerplate means no property notifications/introspection support; random sizing/counts make visual output non-deterministic.
- Study notes: Clear template for authoring lightweight custom content painters.

### `sources/desktop/mutter/src/tests/clutter/interactive/test-events.c`
- Purpose: Interactive event tracer printing detailed event routing/state for keyboard, pointer, touch, scroll, tablet/pad, and focus transitions.
- Important symbols/config: `input_cb`, `capture_cb`, `key_focus_in_cb`, `get_event_state_string`, `fill_keybuf`; uses backend sprite focus resolution for non-key events.
- Dependencies: `clutter-mutter.h` (sprite/focus APIs), Clutter event APIs, GLib string helpers.
- Integration role: Diagnostic tool for event propagation and key-focus behavior across reactive/non-reactive actors and grouped actors.
- Risks: `fill_keybuf` uses `sprintf`/`strcat` into fixed buffer (`keybuf[128]`), so long modifier/key combinations could overflow in edge cases.
- Study notes: Strong reference for understanding actor-vs-stage event source resolution and captured/bubbled phases.

### `sources/desktop/mutter/src/tests/clutter/interactive/test-grab.c`
- Purpose: Demonstrates actor grab semantics for pointer/keyboard routing, including toggle and actor-destruction scenarios.
- Important symbols/config: `grab_pointer_cb`, `toggle_grab_pointer_cb`, `cyan_press_cb`, `red_release_cb`, `blue_release_cb`, shared debug logger `debug_event_cb`.
- Dependencies: Clutter stage grab APIs (`clutter_stage_grab`, `clutter_grab_dismiss`), backend sprite focus querying via `clutter-mutter.h`.
- Integration role: Behavioral testbed for grab lifecycle corner cases (release, toggle, destroy while grabbed).
- Risks: Grab objects stored as actor data must be dismissed on all teardown paths; destruction path is intentionally aggressive for robustness testing.
- Study notes: Useful for validating input capture expectations when multiple reactive actors compete.

### `sources/desktop/mutter/src/tests/clutter/interactive/test-keyframe-transition.c`
- Purpose: Demonstrates grouped keyframe transitions with auto-reverse and transition lifecycle reporting.
- Important symbols/config: `colors[]`, `PADDING`, `SIZE`; `ClutterTransitionGroup` containing `x` and `y` keyframe transitions; `on_transition_stopped`.
- Dependencies: Clutter timeline/transition/keyframe APIs, GLib random.
- Integration role: Validates keyframe interpolation/easing and grouped transition orchestration.
- Risks: Visual path includes random Y target, so outputs are nondeterministic; relies on actor names for readable logs.
- Study notes: Good minimal example of multi-property keyframe animation with midpoint easing control.

### `sources/desktop/mutter/src/tests/clutter/interactive/test-main.c`
- Purpose: Entry-point dispatcher for the interactive suite; lists tests, prints descriptions, or executes selected test symbol.
- Important symbols/config: `get_symbol_with_suffix`, `get_unit_name_main`, `get_unit_name_description`; CLI flags `--list-all` and `--describe`; `test_unit_names[]` from generated header.
- Dependencies: GLib option parsing/string utilities, `GModule` self-symbol lookup (`g_module_open(NULL,0)`), generated `test-unit-names.h`.
- Integration role: Core harness that binds build-time test source enumeration to runtime symbol invocation (`<unit>_main`, `<unit>_describe`).
- Risks: Uses `g_error()` for missing units/symbols (hard abort); symbol naming depends on filename-to-unit normalization (`-` to `_`).
- Study notes: `--export-dynamic` linker flag in Meson is necessary for this dynamic symbol strategy.

### `sources/desktop/mutter/src/tests/clutter/interactive/test-stage-sizing.c`
- Purpose: Validates stage resizing behavior via clickable “Shrink” and “Expand” controls.
- Important symbols/config: `shrink_clicked_cb`, `expand_clicked_cb`; UI built from box/bin layouts and align/bind constraints.
- Dependencies: Clutter layout managers (`box`, `bin`), constraint APIs, Clutter text for button labels.
- Integration role: Small interaction test for stage sizing policy and dynamic layout response.
- Risks: Unbounded expand path may create very large stage sizes; shrink clamps at zero dimensions.
- Study notes: Useful quick harness for testing layout stability under live stage-size changes.

### `sources/desktop/mutter/src/tests/clutter/interactive/test-text-field.c`
- Purpose: Exercises single-line `ClutterText` entry behavior, password masking/max length, selection/cursor APIs, and custom Unicode hex input mode.
- Important symbols/config: `on_captured_event` state machine using actor data keys (`unicode-mode`, `unicode-str`); helpers `create_label`, `create_entry`; underline preedit feedback with Pango attrs.
- Dependencies: Clutter text APIs, Pango attribute lists, Clutter grid layout, GLib string/unicode helpers.
- Integration role: Rich interactive test for text input/editing semantics and IM-like preedit handling.
- Risks: Backspace handling truncates `str->len - 1` without explicit empty-check in Unicode mode; assumes valid sequence length during conversion.
- Study notes: Strong example of using `captured-event` to intercept/transform key handling before default text processing.

### `sources/desktop/mutter/src/tests/clutter/interactive/test-text.c`
- Purpose: Demonstrates multi-line editable text with shared `ClutterTextBuffer` across two text actors and optional file-backed content load.
- Important symbols/config: shared `buffer`, runic default string `runes`, font constant `FONT`, different selection colors per actor.
- Dependencies: Clutter text/pango, GLib file loading (`g_file_get_contents`), stage focus/input APIs.
- Integration role: Tests buffer sharing semantics and synchronized editing across multiple views.
- Risks: `utf8` from file load/default concat is not freed after `clutter_text_set_text`; acceptable for short-lived test but a leak pattern.
- Study notes: Useful for understanding shared-buffer editing behavior and text actor configuration matrix (editable/selectable/wrap/cursor colors).

### `sources/desktop/mutter/src/tests/clutter/interactive/wrapper.sh.in`
- Purpose: Shell wrapper for launching a specific interactive unit and printing a ready-to-use `gdb` command.
- Important symbols/config: positional `UNIT_TEST=$1`, breakpoint symbol name transformation via `tr '-' '_'`, final exec of `@abs_builddir@/test-interactive`.
- Dependencies: POSIX `sh`, Meson configure-time substitution (`@abs_builddir@`), libtool/gdb expected in user environment for debugging flow.
- Integration role: Developer convenience entrypoint around `test-interactive`, especially for per-test debugging.
- Risks: Diagnostic `echo` lines are unquoted and informational only; actual executable invocation correctly quotes `"$@"`.
- Study notes: Mirrors harness naming convention (`<unit>_main`) and can quickly validate symbol/dispatch assumptions.

