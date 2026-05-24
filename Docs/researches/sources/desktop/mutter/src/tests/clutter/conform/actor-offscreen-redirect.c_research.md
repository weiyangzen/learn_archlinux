# Research: sources/desktop/mutter/src/tests/clutter/conform/actor-offscreen-redirect.c

Source group: `group-011660-82bb455a1855`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/mutter/src/tests/clutter/conform/actor-clone.c`
- **Purpose:** Verifies that cloning an unmapped/hidden actor (with offscreen redirect enabled) does not break destruction/lifetime handling.
- **Important symbols/config:** `actor_clone_unmapped()`, `on_presented()`, `CLUTTER_OFFSCREEN_REDIRECT_ALWAYS`, weak pointers (`g_object_add_weak_pointer`) to assert finalization.
- **Dependencies:** Clutter actor/stage lifecycle APIs, stage `"presented"` signal, GLib main loop iteration.
- **Integration role:** Guards clone/offscreen pipeline behavior in scene graph teardown paths.
- **Risks:** Relies on asynchronous paint/present loop (`while (!was_presented)`), so backend/timing regressions can hang or flake.
- **Study notes:** This is a focused lifetime regression test: hide source/container, show stage, wait for first present, then destroy clone/source/container and assert all weak refs are nulled.

## FILE: `sources/desktop/mutter/src/tests/clutter/conform/actor-color-state.c`
- **Purpose:** Confirms actor color-state defaults, constructor injection, runtime mutation, and reset behavior.
- **Important symbols/config:** `clutter_actor_get/set/unset_color_state()`, `clutter_color_state_params_new()`, expected defaults: sRGB + gamma22.
- **Dependencies:** Clutter color pipeline types (`ClutterColorimetry`, `ClutterEOTF`), test context from `clutter_test_get_context()`.
- **Integration role:** Validates color-management metadata contract at actor API boundaries.
- **Risks:** Uses `g_critical()` on allocation failures but continues; assertions later will fail noisily if setup fails.
- **Study notes:** Four cases map directly to API semantics: implicit default, explicit property construction, setter override, and unset returning standard defaults.

## FILE: `sources/desktop/mutter/src/tests/clutter/conform/actor-destroy.c`
- **Purpose:** Tests actor destruction ordering/signals and child cleanup invariants with a custom `ClutterActor` subclass.
- **Important symbols/config:** `TestDestroy` type overrides `destroy`; fields `bg`, `label`, `destroyed`; signal callbacks for `"destroy"`, `"parent-set"`, `"notify"`.
- **Dependencies:** GObject subclassing (`G_DEFINE_TYPE`), Clutter child management APIs.
- **Integration role:** Protects against regressions where destroy emits parent/property notifications unexpectedly or corrupts child lists.
- **Risks:** Assumes exact child counts during destroy phases; implementation changes in internals could require test updates.
- **Study notes:** Key assertion: child `"destroy"` fires while parent still exists, but no `"parent-set"`/generic `"notify"` is emitted for the external child during teardown.

## FILE: `sources/desktop/mutter/src/tests/clutter/conform/actor-event-hold.c`
- **Purpose:** Validates synthetic touchpad hold event construction/delivery and field decoding.
- **Important symbols/config:** `HoldTestCase[]` matrix (BEGIN/END/CANCEL), `clutter_event_touchpad_hold_new()`, stage `"captured-event::touchpad"` handler.
- **Dependencies:** `clutter-mutter` event APIs, virtual devices, pointer sprite/focus readiness loop.
- **Integration role:** Ensures event payload correctness for gesture input stack.
- **Risks:** Depends on pointer sprite focus initialization loop and event loop timing; can be backend-sensitive.
- **Study notes:** Checks position, finger count, phase, and that motion deltas/axes are null or zero for hold events.

## FILE: `sources/desktop/mutter/src/tests/clutter/conform/actor-graph.c`
- **Purpose:** Comprehensive conformance suite for actor child graph operations, ordering, signals, and no-op reorder semantics.
- **Important symbols/config:** `ChildNotifyData`, `notify::first-child` / `notify::last-child`, APIs for add/insert/remove/replace/reorder/set-index/contains.
- **Dependencies:** Core Clutter scene graph APIs, GLib signal system, list traversal helpers.
- **Integration role:** Acts as the main behavioral contract for container graph mutation semantics and emitted notifications.
- **Risks:** Large stateful test surface; subtle ordering or signal policy changes can trigger many failures. No-op behavior checks are strict.
- **Study notes:** Particularly valuable sections: `actor_noop_child()` (proves idempotent reordering emits no side effects) and `actor_container_signals()` (mutation during `child-added` callback).

## FILE: `sources/desktop/mutter/src/tests/clutter/conform/actor-invariants.c`
- **Purpose:** Verifies visibility/realize/map invariants and recursion rules across parent/child relations.
- **Important symbols/config:** tests for initial state, shown-unparented, explicit `realize`, mapping via stage visibility, `show-on-set-parent`, clone mapping isolation.
- **Dependencies:** Stage from test utils, actor lifecycle APIs (`show/hide/realize/map`).
- **Integration role:** Defines expected state-machine behavior for actor lifecycle transitions.
- **Risks:** Some expectations are policy-specific (e.g., `show-on-set-parent` flags); backend policy changes may require synchronized updates.
- **Study notes:** Distinguishes non-recursive visibility/realize from recursive map effects and includes clone behavior where clone can map independently of source group visibility.

## FILE: `sources/desktop/mutter/src/tests/clutter/conform/actor-iter.c`
- **Purpose:** Tests `ClutterActorIter` forward/backward traversal, removal during iteration, and iterator struct assignment behavior.
- **Important symbols/config:** `clutter_actor_iter_init/next/prev/remove/is_valid`, randomized child counts (`g_random_int_range(10,50)`).
- **Dependencies:** Clutter iterator APIs, GLib random and assertions.
- **Integration role:** Protects iterator correctness and mutation safety guarantees.
- **Risks:** Randomized sizes are bounded but can complicate debugging reproduction without fixed seed.
- **Study notes:** `actor_iter_assignment()` confirms copied iterator state can traverse independently in opposite direction.

## FILE: `sources/desktop/mutter/src/tests/clutter/conform/actor-layout.c`
- **Purpose:** Validates layout manager placement and margin effects using point-picking assertions.
- **Important symbols/config:** `clutter_flow_layout_new(HORIZONTAL)`, `clutter_box_layout_new()`, margin setters, `clutter_test_assert_actor_at_point()`.
- **Dependencies:** Clutter layout managers, actor geometry/color APIs.
- **Integration role:** Ensures basic geometry contracts for flow/box layout and margin offsets.
- **Risks:** Pixel-level point checks can be sensitive to allocation rounding or future layout algorithm tweaks.
- **Study notes:** Uses three fixed-size child actors to make expected hit points deterministic.

## FILE: `sources/desktop/mutter/src/tests/clutter/conform/actor-meta.c`
- **Purpose:** Confirms actor meta containers (actions/constraints/effects) can be added, queried, and fully cleared.
- **Important symbols/config:** `clutter_actor_add_*`, `clutter_actor_has_*`, `clutter_actor_clear_*`.
- **Dependencies:** Click gesture, bind constraint, blur effect classes.
- **Integration role:** Sanity guard for meta list bookkeeping and clear APIs.
- **Risks:** Minimal; mainly detects regressions in bookkeeping flags.
- **Study notes:** Straight lifecycle: add one of each meta type, assert present, clear each type, assert absent.

## FILE: `sources/desktop/mutter/src/tests/clutter/conform/actor-offscreen-redirect.c`
- **Purpose:** Deep behavioral test for offscreen redirect modes and repaint caching semantics.
- **Important symbols/config:** custom `FooActor` paint counter/opacities, custom `FooGroup::has_overlaps`, redirect modes (`ALWAYS`, `AUTOMATIC_FOR_OPACITY`, `ON_IDLE`), pixel reads.
- **Dependencies:** Clutter paint pipeline, Cogl framebuffer reads/draw, stage repaint hooks, idle callbacks.
- **Integration role:** Verifies compositor optimization rules: when content repaint is needed vs when cached FBO reuse is valid.
- **Risks:** Highly timing/render-path sensitive; pixel tolerance and paint-count assumptions can flake across render backends.
- **Study notes:** Key insight is decoupling actor-content redraw from composited opacity/transforms; tests both visual output and internal repaint counts.

## FILE: `sources/desktop/mutter/src/tests/clutter/conform/actor-paint-opacity.c`
- **Purpose:** Checks distinction between intrinsic color alpha and effective paint opacity through actor/group hierarchy.
- **Important symbols/config:** text alpha (50%), actor opacity changes, parent group opacity multiplication, `clutter_actor_get_paint_opacity()`.
- **Dependencies:** Clutter text/pango APIs and actor background color APIs (with deprecation guards in some parts).
- **Integration role:** Guards blending/opacity propagation semantics for text and rectangle actors.
- **Risks:** Uses deprecated API blocks (`G_GNUC_BEGIN_IGNORE_DEPRECATIONS`) and assumptions about exact paint-opacity outcomes.
- **Study notes:** Confirms property alpha remains unchanged while paint opacity reflects composed ancestor opacity.

## FILE: `sources/desktop/mutter/src/tests/clutter/conform/actor-pick.c`
- **Purpose:** Validates stage picking across dense actor grid under overlays, clipping, invisibility, and stage blur effect.
- **Important symbols/config:** 12x16 grid, `clutter_stage_get_actor_at_pos()` with `CLUTTER_PICK_ALL`/`REACTIVE`, overlay actor with clip box.
- **Dependencies:** Clutter pick pipeline, effects (`clutter_blur_effect_new()`), idle-driven test execution.
- **Integration role:** Regression net for pick buffer correctness and actor hit testing with visual overlays/effects.
- **Risks:** Large nested loops and dynamic overlay states; failures can be noisy and expensive to debug.
- **Study notes:** Explicitly tests that invisible overlay does not affect picking, while clipped visible overlay does within clip region.

## FILE: `sources/desktop/mutter/src/tests/clutter/conform/actor-pivot-point.c`
- **Purpose:** Confirms implicit rotation and explicit transform matrix produce equivalent actor transform when pivot is set.
- **Important symbols/config:** `clutter_actor_set_pivot_point(0.5,0.5)`, `set_rotation_angle(Z,30)`, `set_transform(graphene_matrix_rotate)`.
- **Dependencies:** Graphene matrix math and Clutter transform APIs.
- **Integration role:** Ensures transform composition consistency between high-level and low-level APIs.
- **Risks:** Requires allocation before pivot effects apply; test already forces allocation.
- **Study notes:** Good reference for validating transform equivalence by comparing final matrices directly.

## FILE: `sources/desktop/mutter/src/tests/clutter/conform/actor-shader-effect.c`
- **Purpose:** Tests old/new `ClutterShaderEffect` source provisioning paths and per-class shader cache isolation.
- **Important symbols/config:** custom effect classes; old path uses `set_shader_source` in paint; new path overrides `get_static_shader_source`; static-source called-once assertion.
- **Dependencies:** Clutter offscreen/shader effects, Cogl framebuffer pixel reads, stage `"paint-view"` callback.
- **Integration role:** Protects shader effect API contracts and static shader source caching behavior.
- **Risks:** Pixel assertions assume stable shader compilation/output and exact color composition.
- **Study notes:** Two actors share one new-style effect class to prove static source callback is class-cached, not per-instance.

## FILE: `sources/desktop/mutter/src/tests/clutter/conform/actor-size.c`
- **Purpose:** Verifies preferred-size virtual methods, cache behavior, and fixed-size property semantics.
- **Important symbols/config:** `TestActor` overrides `get_preferred_width/height`; cache checks by repeated queries; fixed-size flags (`min-width-set`, etc.).
- **Dependencies:** GObject subclassing + Clutter size negotiation APIs.
- **Integration role:** Defines expected sizing pipeline behavior for custom actors and explicit size overrides.
- **Risks:** Cache behavior assertions are implementation-coupled; layout cache strategy changes may require updates.
- **Study notes:** Clear split between dynamic preferred size path and explicit fixed-size path (including reset via `-1`).

## FILE: `sources/desktop/mutter/src/tests/clutter/conform/binding-pool.c`
- **Purpose:** End-to-end test of `ClutterBindingPool` action dispatch with virtual keyboard input.
- **Important symbols/config:** custom `KeyGroup` actor, installed actions (`move-left`, `move-right`, `activate`), key wrapping logic, custom `"activate"` signal.
- **Dependencies:** `clutter-mutter` virtual keyboard device, binding pool APIs, custom paint routine with selection highlight.
- **Integration role:** Validates key binding lookup/activation path and interaction with actor focus/reactivity.
- **Risks:** Event waiting is serial-counter based; if key events stop arriving, loop blocks.
- **Study notes:** Good practical example of class-level binding pool installation and synthetic key event testing.

## FILE: `sources/desktop/mutter/src/tests/clutter/conform/cally-text.c`
- **Purpose:** Accessibility conformance checks for `ClutterText` via ATK text interface (content, character lookup, extents, run/default attributes).
- **Important symbols/config:** `CallbackData`, `check_result()`, `build_attribute_set()`, `atk_text_*` queries, expected attribute subsets.
- **Dependencies:** Clutter text/pango + ATK accessibility APIs + shared conform harness (`test-conform-common.h`).
- **Integration role:** Ensures Cally/ATK exposure for text actors remains consistent with rendered/model state.
- **Risks:** Hard-coded extents/attribute values can be font/rendering/locale sensitive; potential fragility across environments.
- **Study notes:** Compares expected attributes as subset, not strict equality, reducing brittleness for extra backend-provided attributes.

## FILE: `sources/desktop/mutter/src/tests/clutter/conform/color-state-transform.c`
- **Purpose:** Validates GPU color transforms against CPU reference across ICC/profile and parametric color states.
- **Important symbols/config:** test color table, `COLOR_TRANSFORM_EPSILON`, ICC loading via `mmap`, stage-view blending/output color state setup, `validate_transform()`.
- **Dependencies:** `clutter-mutter` color state APIs, framebuffer FP readback, test ICC files from `TEST_DATADIR`.
- **Integration role:** Core correctness test for color-management pipeline (source->blend->output and direct paths).
- **Risks:** Requires external ICC assets and floating-point tolerances; precision differences may affect pass/fail margins.
- **Study notes:** Handles premultiplication explicitly before comparing blend framebuffer output; alpha==1 fast path also checks direct source->output transform.

## FILE: `sources/desktop/mutter/src/tests/clutter/conform/event-delivery.c`
- **Purpose:** Exercises complex event routing semantics: propagation/stop, implicit grabs, grab cancellation, touch sequence handling, and interaction with actions.
- **Important symbols/config:** `TestAction` (`handle_event`, `sequence_cancelled`), many counters, virtual pointer/touch devices, `wait_stage_updated()`.
- **Dependencies:** `clutter-mutter` input/grab APIs, stage/actor event signals, synthetic input dispatch.
- **Integration role:** High-value regression net for input delivery correctness under competing grabs and handlers.
- **Risks:** Stateful global counters and asynchronous sequencing increase brittleness; failures can cascade between assertions if state cleanup breaks.
- **Study notes:** Key scenarios include existing `ClutterGrab` stack interactions and sequence cancellation side effects on action visibility.

## FILE: `sources/desktop/mutter/src/tests/clutter/conform/frame-clock-passive.c`
- **Purpose:** Verifies passive frame clock mode driven by external driver scheduling.
- **Important symbols/config:** custom `TestDriver` subclass of `ClutterFrameClockDriver`, state machine (`STATE_*`), `clutter_frame_clock_dispatch()`.
- **Dependencies:** Frame clock internals, GLib idle dispatch.
- **Integration role:** Confirms passive scheduling contract used when frame production is externally orchestrated.
- **Risks:** Simple state assertions; low flake risk, but depends on idle callback execution.
- **Study notes:** `schedule_update` should only transition INIT->PENDING_DISPATCH once before frame callback marks receipt.

## FILE: `sources/desktop/mutter/src/tests/clutter/conform/frame-clock-timeline.c`
- **Purpose:** Tests timeline progression on custom frame clocks, marker delivery, and runtime clock switching.
- **Important symbols/config:** listener that calls `notify_presented` then reschedules, marker callbacks (`marker1`, `switch`), lateness bounds relative to refresh interval.
- **Dependencies:** Clutter timeline + frame clock APIs, monotonic time measurements, main loop.
- **Integration role:** Ensures animation timelines remain stable and reasonably accurate with clock-driven updates and clock replacement.
- **Risks:** Time-based assertions can be sensitive under heavy load; thresholds are intentionally loose.
- **Study notes:** Switch test allows up to ~2 frame phase error because two clocks can introduce cumulative phase shift.

## FILE: `sources/desktop/mutter/src/tests/clutter/conform/frame-clock.c`
- **Purpose:** Broad conformance suite for frame clock scheduling, presentation, damage/no-damage behavior, inhibit/uninhibit, update-now, lifecycle signals.
- **Important symbols/config:** fake hardware clock `GSource` (`FakeHwClock`), multiple frame listeners, global counters (`test_frame_count`, `expected_frame_count`), destroy-signal checks.
- **Dependencies:** Clutter frame clock/frame APIs, GLib source/timer/idle mechanics.
- **Integration role:** Foundational coverage of frame pacing and scheduling semantics that upstream rendering and timelines depend on.
- **Risks:** Time-threshold assertions can be environment-sensitive; many subtests rely on strict sequencing and proper source cleanup.
- **Study notes:** Useful patterns: custom source simulating vblank; `schedule_update_now` preemption check; explicit destroy signal behavior with and without outstanding refs.

## FILE: `sources/desktop/mutter/src/tests/clutter/conform/gesture-relationship.c`
- **Purpose:** Validates gesture state-machine interactions, cancellation relationships, multi-sequence behavior, actor unmap edge cases, and recognition ordering.
- **Important symbols/config:** custom `TestGesture` and `TestRecognizeOnPressGesture`, relationship API `clutter_gesture_can_not_cancel()`, state probes (`POSSIBLE/RECOGNIZING/CANCELLED/WAITING/COMPLETED`).
- **Dependencies:** `clutter-mutter` gesture/input APIs, virtual pointer/touch devices, stage update synchronization.
- **Integration role:** Regression protection for gesture arbitration logic across actors and simultaneous sequences.
- **Risks:** Highly stateful async tests; global/static behavior and signal ordering assumptions may be brittle if gesture engine internals evolve.
- **Study notes:** Strong edge-case coverage: claiming new sequence while already recognizing, shared-cancel exceptions, and unmapping actors before `points_added()` paths complete.

