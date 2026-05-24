# Research: sources/multimedia/gstreamer/subprojects/gst-editing-services/tests/check/ges/effects.c

Source group: `group-023996-565d3ab91fd7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-editing-services/tests/check/ges/clip.c`

- **Purpose**: Exhaustive behavioral/regression test suite for `GESClip` lifecycle and invariants: property propagation, splitting, grouping, track assignment, effect ordering, timing constraints, control bindings, child-property plumbing, and time conversion APIs.
- **Important symbols/configuration**:
  - Local helpers/macros: `_assert_add`, `_assert_remove`, `_assert_higher_priority`, `_assert_regroup_fails`, many `_assert_*` conversion/binding helpers.
  - Signal-order scaffolding: `SplitOrderData`, `_duration_cb`, `_clip_added_cb`, `_track_selected_cb`.
  - Transition helper: `_find_auto_transition()` validates auto-transition identity and layer ownership.
  - Heavy use of constants like `MIN_NLE_PRIO`, `TRANSITIONS_HEIGHT`, `LAYER_HEIGHT`, `GST_SECOND`.
- **Key tested contracts**:
  - Clip/core child property sync (`start`, `duration`, `in-point`) and NLE object propagation.
  - `ges_clip_split()` behavior with direct/direct-absolute control bindings, interpolation at split point, metadata copy, child cloning, and ordering of emitted signals.
  - Auto-transitions survive split and cannot split inside transition overlap windows.
  - Group/ungroup eligibility and failure modes (layer mismatch, asset mismatch, track conflicts, timing mismatch).
  - Adding/removing children across tracks preserves priorities/bindings and enforces overlap rules.
  - Active-state propagation rules between core/non-core elements.
  - `max-duration`/`duration-limit` constraint algebra across active children, effects, rate effects, and in-point edits.
  - Child property cataloging, deep-notify behavior, add/remove propagation parent<->child, copy/paste preservation, and control binding cloning.
  - Timeline/internal time/frame conversion under layered rate effects and negative-time error handling.
- **Dependencies**:
  - GES core (`ges/ges.h`) and structured interface header.
  - GStreamer Check (`gst/check/gstcheck.h`) + control source/binding APIs (`GstInterpolationControlSource`, `GstTimedValueControlSource`).
  - Local `test-utils.h` assertion/inspection helpers (object props, refcounts, GESError checks, etc.).
- **Integration role**:
  - Acts as contract coverage for `GESClip` orchestration logic across timeline/layer/track/effect subsystems.
  - Guards against regressions in edit operations (`split`, `trim`, group/ungroup, add/remove child, track selection callbacks).
- **Risks / fragility areas**:
  - Strong reliance on exact priority arithmetic and child ordering may make refactors noisy.
  - Signal-order assertions are strict and can fail with async/event ordering changes.
  - Many overlap/duration-limit edge cases; easy to introduce regressions in validation paths.
  - Time-effect + binding clamping logic is complex; precision/interpolation corner cases are high risk.
- **Study notes**:
  - Read failures by subsystem: split/bindings, grouping, duration-limit, conversion.
  - Track these production APIs first when debugging: `ges_clip_split`, `ges_clip_add_child_to_track`, `ges_clip_set_top_effect_index`, duration-limit calculators, conversion helpers.
  - Keep mental model: clip duration-limit is effectively the minimum admissible output duration imposed by active track graph constraints.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-editing-services/tests/check/ges/effects.c`

- **Purpose**: Focused test suite for `GESEffect` and effect-centric clip behavior (adding effects, top-effect ordering, priorities, child properties/signals, split behavior, and time-effect movement constraints).
- **Important symbols/configuration**:
  - Utility callbacks: `effect_added_cb`, `deep_prop_changed_cb`.
  - Macro-driven operation checks with expected error paths: `_set_rate`, `_add_effect`, `_remove_effect`, `_move_effect`.
  - Uses `_NO_ERROR` sentinel for success/error table-style checks.
- **Key tested contracts**:
  - Basic creation (`ges_effect_new`) and attaching effects to clips/tracks.
  - Retrieval and ordering of top effects (`ges_clip_get_top_effects`, index APIs).
  - `GESEffectClip` semantics: core audio/video effects coexist at shared base priority; non-core effects stack above.
  - Priority reindexing behavior when moving top effects (only affected range should shift).
  - Child property set/get via names and `GParamSpec`; deep-notify signal behavior.
  - Split preserves effect/source priority expectations even with transitions enabled.
  - Time-effect (`videorate`) add/move/remove constraints against overlap and duration-limit validity.
- **Dependencies**:
  - GES API (`ges/ges.h`), gst-check, and local `test-utils.h`.
  - Runtime effect elements (e.g., `agingtv`, `videobalance`, `audioecho`, `textoverlay`, `videorate`).
- **Integration role**:
  - Regression coverage for effect pipeline semantics in clip composition and editor operations.
  - Validates that effect ordering APIs are safe under timeline-overlap constraints.
- **Risks / fragility areas**:
  - Plugin-dependent behavior (specific effect elements/properties must exist).
  - Priority expectations tied to fixed base constants can break with internals changes.
  - Error-path assertions depend on precise `GES_ERROR_*` mapping.
- **Study notes**:
  - For failures, isolate whether issue is ordering/index logic vs overlap validation vs property plumbing.
  - `test_move_time_effect` is the most behavior-dense case for real editing constraints with time-warp effects.

