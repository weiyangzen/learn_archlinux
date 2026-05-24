# Research: sources/desktop/mutter/src/tests/clutter/conform/timeline-interpolate.c

Source group: `group-011661-94f12aea22c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/src/tests/clutter/conform/gesture.c`
- **Purpose:** Conformance tests for `ClutterGesture` state machine behavior, event routing priority, sequence cancellation, multi-button handling, disposal safety, and press-count semantics.
- **Important symbols/config:** Custom `TestGesture` subclass overrides `should_handle_sequence()` to accept only `CLUTTER_BUTTON_PRESS`; helpers `wait_stage_updated()` + `after-update` synchronization; tests assert transitions across `WAITING`, `POSSIBLE`, `RECOGNIZING`, `CANCELLED`.
- **Dependencies:** Clutter core (`ClutterGesture`, `ClutterStage`, `ClutterVirtualInputDevice`, `ClutterGrab`), mutter test utils (`clutter_test_get_stage`, `clutter_test_flush_input`, seat helpers), GLib signal/lifecycle APIs.
- **Integration role:** Guards gesture engine invariants under synthetic input and actor/grab changes; validates capture/bubble ordering (`gesture_event_order*`) and click gesture multi-press reset behavior.
- **Risks:** Timing/event-loop dependence (`g_main_context_iteration` loops), potential flakiness if frame/update scheduling changes; relies on exact state transitions and implicit ordering.
- **Study notes:** Track tests around cancellation causes: pointer release while `POSSIBLE`, explicit grab-induced sequence cancel, and destruction while active. These are regression-prone paths.

## `sources/desktop/mutter/src/tests/clutter/conform/grab.c`
- **Purpose:** Verifies pointer/key-focus behavior and enter/leave event sequences when stage grabs are added/removed, including stacked and out-of-order ungrabs plus input-only grabs.
- **Important symbols/config:** `EventLog` + `event_log_compare()` assert exact event traces; actor tree `stage -> a -> b` and sibling `c`; `CLUTTER_EVENT_FLAG_GRAB_NOTIFY` filter for enter/leave semantics.
- **Dependencies:** Clutter grab APIs (`clutter_stage_grab`, `clutter_grab_dismiss`, `clutter_stage_grab_input_only_inactive`, `clutter_grab_activate`), virtual pointer device, GLib `GArray`.
- **Integration role:** Defines behavioral contract for grab stack semantics and focus restoration, critical for compositor correctness during modal interaction and pointer redirection.
- **Risks:** Order-sensitive expected logs can break with legitimate internal dispatch refactors; asynchronous polling (`while !last_event_is`) may hide hangs if no timeout.
- **Study notes:** Compare `grab_stack_*` vs `grab_unordered_ungrab_*` to understand stack restoration rules; input-only path validates event callback routing independent of actor target.

## `sources/desktop/mutter/src/tests/clutter/conform/interval.c`
- **Purpose:** Basic correctness tests for `ClutterInterval` value type handling, interpolation output, and cross-type value transforms.
- **Important symbols/config:** `clutter_interval_new(G_TYPE_INT,0,100)`, `clutter_interval_compute()` at `0/0.5/1`, and `clutter_interval_new_with_values(G_TYPE_FLOAT,NULL,NULL)` with `G_TYPE_DOUBLE` inputs.
- **Dependencies:** Clutter interval API + GLib `GValue`.
- **Integration role:** Protects animation/interpolation primitives used by timeline/easing systems.
- **Risks:** Limited coverage (only int/float and simple linear checks); doesn’t test edge fractions or invalid type transforms.
- **Study notes:** Good minimal spec for expected coercion behavior from `double` setters into float-typed interval storage.

## `sources/desktop/mutter/src/tests/clutter/conform/meson.build`
- **Purpose:** Build/test registration for Clutter conform suite executables.
- **Important symbols/config:** Test lists split into actor/classes/general; conditional font-dependent tests; env setup (`G_TEST_SRCDIR`, `G_TEST_BUILDDIR`, diagnostics off, schemas dir); `is_parallel: false`.
- **Dependencies:** Meson test/executable machinery, `libmutter_test_dep`, shared `clutter_test_utils`.
- **Integration role:** Central manifest controlling which conform tests compile/run and under what runtime environment.
- **Risks:** Missing entry here means test file silently not run; global `is_parallel: false` can increase CI runtime; env vars can mask diagnostics.
- **Study notes:** `gesture`, `grab`, `interval`, `pipeline-cache`, timeline variants are explicitly in `clutter_conform_tests_general_tests`.

## `sources/desktop/mutter/src/tests/clutter/conform/pipeline-cache.c`
- **Purpose:** Tests `ClutterPipelineCache` behavior for grouping, replacement, and slot indexing keyed by color-state transforms.
- **Important symbols/config:** `ClutterPipelineGroup` identity via static self-address tokens; color states (`sRGB`, `BT2020`, transfer functions); helper `assert_match_and_unref()` compares pipeline names.
- **Dependencies:** Clutter context/backend/pipeline cache APIs, `ClutterColorState` transform registration, Cogl pipeline creation/naming.
- **Integration role:** Ensures color-conversion rendering pipelines are cached/retrieved correctly per group+slot+state pair, avoiding cross-contamination.
- **Risks:** Name-based equality check is weak (doesn’t assert full pipeline equivalence); potential typo-like trailing space in `"srgb_srgb_to_bt2020_linear_2 "` test name may obscure comparisons.
- **Study notes:** `pipeline_cache_replace_pipeline` uses weak pointer checks to verify old pipeline object release on replacement.

## `sources/desktop/mutter/src/tests/clutter/conform/text-cache.c`
- **Purpose:** Regression-style test for `ClutterText` layout cache invalidation and relayout triggers across many property changes.
- **Important symbols/config:** `CallbackData` tracks previous/current `PangoLayout`, extents, and failure state; `check_result()` verifies both extents match a reference `PangoLayout` and whether layout pointer changed as expected.
- **Dependencies:** Clutter text/pango integration, Pango layout/attributes APIs, stage `paint` signal, legacy direct paint forcing.
- **Integration role:** Protects performance-sensitive text layout caching while preserving correctness of rendering extents after text/style/markup/wrap/justify/alignment changes.
- **Risks:** Uses manual redraw (`clutter_actor_paint`) and comments note known fragility; depends on exact layout object reuse semantics; includes known FIXME/broken area around wrap mode.
- **Study notes:** Valuable map of which property mutations should invalidate layout (`TRUE`) vs only repaint (`FALSE`), especially color/move vs font/attributes/markup.

## `sources/desktop/mutter/src/tests/clutter/conform/text.c`
- **Purpose:** Broad conformance coverage for `ClutterText`: UTF-8 handling, insert/delete semantics, cursor behavior, keyboard event editing, password char, and markup idempotency.
- **Important symbols/config:** `test_text_data` multi-byte samples (`ä`, `♥`); helpers `get_nbytes/get_nchars`, `insert_unichar`, `wait_for_change`, `send_keyval`; markup attribute validator checks expected Pango attrs while tolerating resource-scale attr.
- **Dependencies:** GLib UTF-8 APIs, Clutter text/editing APIs, virtual keyboard input, Pango layout/attribute iteration.
- **Integration role:** Core editing widget correctness guard, especially around byte/char boundaries and signal-driven cursor/text changes.
- **Risks:** Several `FIXME` comments indicate ambiguous cursor-position expectations after deletions; event-loop wait loops may be timing-sensitive.
- **Study notes:** `text_idempotent_use_markup` explicitly validates constructor property order (`text` then `use-markup` vs reverse) yields same rendered text+attributes.

## `sources/desktop/mutter/src/tests/clutter/conform/texture-fbo.c`
- **Purpose:** Validates `clutter_texture_new_from_actor` cloning with clipping behavior by pixel-readback.
- **Important symbols/config:** 2x2 colored source grid, stage black background, clip variants (rectangular clip and path clip via pre/post paint callbacks), `validate_part()` compares sampled pixels.
- **Dependencies:** Clutter actor graph, Cogl clip/path APIs, `clutter_stage_read_pixels`.
- **Integration role:** Regression test for offscreen/onscreen render-to-texture correctness with clipping state propagation.
- **Risks:** Pixel-read tests can be backend/GPU sensitive; known disabled scenario (`#if 0`) indicates incomplete offscreen-clone coverage.
- **Study notes:** Test intentionally validates only first repaint cycle to avoid recursion from readback-triggered paints.

## `sources/desktop/mutter/src/tests/clutter/conform/timeline-interpolate.c`
- **Purpose:** Confirms timeline elapsed-time interpolation remains coherent across long callback delays and loop boundaries.
- **Important symbols/config:** `TEST_TIMELINE_DURATION=3000`, tolerance `±500ms`; `new_frame_cb` sleeps (`g_usleep`) to force interpolation jumps; repeat count `-1`; completion/stop coordination.
- **Dependencies:** ClutterTimeline signals (`new-frame`, `completed`, `stopped`), clutter-test main loop helpers.
- **Integration role:** Protects timeline scheduler behavior when frame callbacks are delayed and timeline loops.
- **Risks:** Time-based tolerance still may be flaky under heavy load/slow CI; deliberate sleeps increase runtime and nondeterminism.
- **Study notes:** Checks that end frame (`duration`) is signaled before wrap and that post-wrap expected frame accounts for overflow math.

## `sources/desktop/mutter/src/tests/clutter/conform/timeline-progress.c`
- **Purpose:** Verifies progress computation for linear and step modes (`CLUTTER_STEP_START/END`) and explicit step quantization.
- **Important symbols/config:** Manual `clutter_timeline_advance()` at boundary-adjacent times; checks casted/scaled progress values for deterministic thresholds.
- **Dependencies:** ClutterTimeline progression APIs.
- **Integration role:** Defines mathematical contract for easing/progress mapping used by higher-level animations.
- **Risks:** Integer casts in assertions can hide small float discrepancies; duplicate step-start block suggests possible copy/paste redundancy.
- **Study notes:** Useful for boundary semantics: step-end holds `0` until final boundary; step-start jumps to `1` immediately after start tick.

## `sources/desktop/mutter/src/tests/clutter/conform/timeline-rewind.c`
- **Purpose:** Ensures rewinding timeline from end-frame inside `new-frame` callback does not hang.
- **Important symbols/config:** Duration `500ms`; watchdog timeout `10s` exits process on suspected hang; rewinds when `elapsed_time == duration`, later injects 1s sleeps after multiple rewinds.
- **Dependencies:** ClutterTimeline callbacks, GLib timeout/main loop, process `exit`.
- **Integration role:** Stress test for reentrancy/scheduler safety during callback-driven rewind loops.
- **Risks:** Hard `exit(EXIT_FAILURE)` is abrupt and bypasses normal teardown; sleep-based logic may behave differently across schedulers.
- **Study notes:** `rewind_count` threshold (>3) is pass criterion proxy that timeline kept progressing despite callback delays.

## `sources/desktop/mutter/src/tests/clutter/conform/timeline.c`
- **Purpose:** End-to-end timeline behavior test for frame emission, marker delivery, completion signaling, forward/backward direction, and behavior under induced frame skipping.
- **Important symbols/config:** `FRAME_COUNT=10`, `FPS=6`; three timelines with different marker setups and one backward direction; `check_timeline()` validates marker counts, optionally frame coverage, completion count.
- **Dependencies:** ClutterTimeline marker APIs (`add_marker_at_time`, `list_markers`), signal hooks (`marker-reached`, detailed `marker-reached::bar`, `new-frame`, `completed`), GLib timeouts/idles.
- **Integration role:** Acts as canonical functional validation for timeline markers and completion semantics under normal and delayed main-loop conditions.
- **Risks:** Relies on approximate frame-number derivation from ms timing; intentional delay source can create environment-dependent variability.
- **Study notes:** Distinguishes strict run (`check_missed_frames=TRUE`) vs delayed run (`FALSE`) to separate correctness of marker/completion from frame-drop tolerance.

