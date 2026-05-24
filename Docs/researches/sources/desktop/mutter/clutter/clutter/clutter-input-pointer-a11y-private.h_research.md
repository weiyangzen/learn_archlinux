# Research: sources/desktop/mutter/clutter/clutter/clutter-input-pointer-a11y-private.h

Source group: `group-011533-f2ed340679bb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/mutter/clutter/clutter/clutter-input-focus.c`
- **Purpose**: Abstract focus-side adapter for text input; bridges focused widget/actor behavior with `ClutterInputMethod`.
- **Important symbols/config**: `ClutterInputFocusPrivate { im, preedit, mode }`, virtual dispatch (`commit_text`, `delete_surrounding`, `request_surrounding`, `set_preedit_text`), focus lifecycle (`focus_in/out`), IM event handlers in `clutter_input_focus_process_event()`.
- **Dependencies**: `ClutterInputMethod` private API (`reset`, `set_surrounding`, `filter_key_event`, etc.), Clutter IM event types (`CLUTTER_IM_*`).
- **Integration role**: Receives key/IM events from key controller path; forwards state updates to IM and converts IM events back to actor-facing virtual callbacks.
- **Risks / study notes**: Preedit reset semantics are stateful (`ClutterPreeditResetMode`); wrong ordering can cause duplicate commit or stale preedit. Most APIs require active focus (`priv->im`), guarded by `g_return_*`.

### FILE: `sources/desktop/mutter/clutter/clutter/clutter-input-focus.h`
- **Purpose**: Public derivable API contract for focus-side IM handling.
- **Important symbols/config**: `ClutterInputFocusClass` vfuncs (`focus_in/out`, `request_surrounding`, `delete_surrounding`, `commit_text`, `set_preedit_text`); exported helpers for reset/surrounding/content hints/event filtering.
- **Dependencies**: Core `clutter.h` types and enums (`ClutterInputContentHintFlags`, `ClutterInputPanelState`, etc.).
- **Integration role**: Implemented by text-capable actors/components; consumed by key controller and input method.
- **Risks / study notes**: Header is API surface; vfunc implementations must be complete for editable text behavior.

### FILE: `sources/desktop/mutter/clutter/clutter/clutter-input-method-private.h`
- **Purpose**: Internal-only wrappers to drive input method backend behavior.
- **Important symbols/config**: Private entry points like `clutter_input_method_reset()`, `...set_cursor_location()`, `...filter_key_event()`.
- **Dependencies**: `ClutterInputMethod`, `graphene_rect_t`, `ClutterKeyEvent`.
- **Integration role**: Lets `ClutterInputFocus` call IM internals without exposing these methods publicly.
- **Risks / study notes**: Private ABI; cross-file coupling is intentional but sensitive to refactors.

### FILE: `sources/desktop/mutter/clutter/clutter/clutter-input-method.c`
- **Purpose**: Abstract IM object implementation; owns focus binding, IM->event emission, and content/preedit state properties.
- **Important symbols/config**: private state (`focus`, `content_hints`, `content_purpose`, `can_show_preedit`), signals (`commit`, `delete-surrounding`, `request-surrounding`, `input-panel-state`, `cursor-location-changed`), property set/get handlers.
- **Dependencies**: Clutter event construction/queue (`clutter_event_im_new`, `clutter_event_put`), seat/backend/context internals, `ClutterInputFocus`.
- **Integration role**: Central bridge between platform IM implementation (subclass vfuncs) and Clutter event pipeline.
- **Risks / study notes**: Relies on strict event ordering in `clutter_input_method_notify_key_event()` comment; mismatched IM callbacks can desync key stream. `forward_key()` applies XKB offset (`keycode - 8`), backend assumptions matter.

### FILE: `sources/desktop/mutter/clutter/clutter/clutter-input-method.h`
- **Purpose**: Public derivable API for IM backends.
- **Important symbols/config**: class vfuncs (`focus_in/out`, `reset`, `set_cursor_location`, `set_surrounding`, `update_content_*`, `filter_key_event`), exported methods for commit/delete/preedit/key forwarding.
- **Dependencies**: `ClutterInputFocus`, `ClutterEvent`, Graphene types.
- **Integration role**: Subclassed per backend (Wayland/X11/etc.) to implement actual IM protocol behavior.
- **Risks / study notes**: `set_can_show_preedit` exists in implementation/private API path but not as class vfunc; behavior is property-driven.

### FILE: `sources/desktop/mutter/clutter/clutter/clutter-input-only-action.c`
- **Purpose**: Minimal `ClutterAction` wrapper that only runs a caller-provided event callback.
- **Important symbols/config**: struct stores `handle_event` callback + `user_data` + destroy notify; forced to `CLUTTER_PHASE_CAPTURE`.
- **Dependencies**: `ClutterAction` lifecycle/event handling.
- **Integration role**: Utility for lightweight input interception without custom action subclassing.
- **Risks / study notes**: No NULL-check before invoking callback in `handle_event`; constructor callers must provide valid function.

### FILE: `sources/desktop/mutter/clutter/clutter/clutter-input-only-action.h`
- **Purpose**: Public constructor and callback typedef for input-only action.
- **Important symbols/config**: `ClutterInputOnlyHandleEvent`, `clutter_input_only_action_new()`.
- **Dependencies**: `clutter.h` event types.
- **Integration role**: Used by input-only actor helper and any actor action stack.
- **Risks / study notes**: API is intentionally tiny; behavior controlled entirely by callback.

### FILE: `sources/desktop/mutter/clutter/clutter/clutter-input-only-actor.c`
- **Purpose**: Convenience actor that is reactive and pre-wired with `ClutterInputOnlyAction`.
- **Important symbols/config**: `clutter_input_only_actor_new()` builds action and creates actor with `"reactive", TRUE` and `"actions", input_only_action`.
- **Dependencies**: `ClutterActor`, `ClutterInputOnlyAction`.
- **Integration role**: Fast path for creating non-visual input catcher actors.
- **Risks / study notes**: Ownership/property semantics of `"actions"` are relied upon; constructor does not manually unref local action.

### FILE: `sources/desktop/mutter/clutter/clutter/clutter-input-only-actor.h`
- **Purpose**: Public type and constructor declaration for input-only actor.
- **Important symbols/config**: `clutter_input_only_actor_new (ClutterEventHandler ...)`.
- **Dependencies**: `clutter-stage-private.h` + `clutter.h`.
- **Integration role**: External entrypoint for creating event-capturing actor.
- **Risks / study notes**: Signature uses `ClutterEventHandler`, while `.c` uses `ClutterInputOnlyHandleEvent`; verify typedef compatibility to avoid ABI/API mismatch.

### FILE: `sources/desktop/mutter/clutter/clutter/clutter-input-pointer-a11y-private.h`
- **Purpose**: Internal seat-level pointer accessibility API.
- **Important symbols/config**: init/shutdown hooks, motion/button hooks, enable check, event update helper.
- **Dependencies**: `ClutterSeat`, `ClutterEvent`, pointer a11y enums.
- **Integration role**: Called by seat/input backend to inject dwell/secondary-click behavior.
- **Risks / study notes**: Private header; contract stability only within Clutter internals.

### FILE: `sources/desktop/mutter/clutter/clutter/clutter-input-pointer-a11y.c`
- **Purpose**: Implements pointer accessibility features (secondary click hold, dwell click, dwell gesture/drag) using timers and virtual pointer events.
- **Important symbols/config**: `ClutterPtrA11yData`, qdata keys on seat, timer state machine (`secondary_click_timer`, `dwell_timer`, `dwell_position_timer`), dwell mode/type/direction helpers, emits `"ptr-a11y-timeout-*"` and click-type change signals.
- **Dependencies**: `ClutterSeat` pointer a11y settings API, `ClutterVirtualInputDevice`, event flags/types, backend display-server checks.
- **Integration role**: Converts physical pointer inactivity/gestures into synthetic button/motion events at seat level.
- **Risks / study notes**: Timer-heavy state machine is race-prone; correctness depends on careful cancellation paths. Gesture direction naming may look inverted at first glance; validate with actual coordinate conventions.

### FILE: `sources/desktop/mutter/clutter/clutter/clutter-interval-progress.c`
- **Purpose**: Registers interpolation functions for non-primitive value types.
- **Important symbols/config**: progress funcs for Graphene (`matrix`, `point`, `point3d`, `rect`, `size`) and Cogl color interpolation.
- **Dependencies**: Graphene interpolate APIs, Cogl color value helpers, `clutter_interval_register_progress_func()`.
- **Integration role**: Extends `ClutterInterval` compute path so animations can interpolate complex boxed/color types.
- **Risks / study notes**: Color interpolation is linear in channel space with byte truncation; no gamma-aware blending.

### FILE: `sources/desktop/mutter/clutter/clutter/clutter-interval.c`
- **Purpose**: Generic typed interval object for animation value interpolation and validation.
- **Important symbols/config**: private `value_type` + `values[INITIAL,FINAL,RESULT]`, `validate` and `compute_value` virtuals, variadic convenience APIs, transform/compatibility handling in `set_value_internal`.
- **Dependencies**: GObject `GValue`, param specs, registered progress functions (`_clutter_has_progress_function`).
- **Integration role**: Core primitive used by transitions/timelines for computing intermediate property values.
- **Risks / study notes**: Variadic collection/copy paths can fail at runtime with type mismatch. Unsupported boxed types warn and return failure unless progress func is registered.

### FILE: `sources/desktop/mutter/clutter/clutter/clutter-interval.h`
- **Purpose**: Public API for `ClutterInterval`.
- **Important symbols/config**: constructors, getters/setters (value/variadic), validation and compute methods, derivable class hooks.
- **Dependencies**: GObject type system, `clutter-types.h`.
- **Integration role**: Consumed broadly by transition/animation APIs.
- **Risks / study notes**: API allows mutable internals via `peek_*`; callers must not mutate returned `GValue*`.

### FILE: `sources/desktop/mutter/clutter/clutter/clutter-key-controller.c`
- **Purpose**: Keyboard-focused `ClutterAction` that handles key events, optional binding activation, and IM focus integration.
- **Important symbols/config**: properties `im-focus` (construct-only) and `trigger-keybindings`; signals `key-press`, `key-release`, `modifier-change`; contextual getters (`get_key`, `get_state`) valid only during signal handling.
- **Dependencies**: `ClutterInputFocus`, `ClutterBindingPool`, actor meta/action plumbing, event flags/types.
- **Integration role**: Main actor-level key event dispatcher in action phase; mediates between raw key events, keybindings, and IM composition events.
- **Risks / study notes**: Processing order matters: IM filter runs before keybindings/signals unless event flagged as IM-generated. Signal handlers depend on transient `event` pointer lifetime.

### FILE: `sources/desktop/mutter/clutter/clutter/clutter-key-controller.h`
- **Purpose**: Public type/API for key controller action.
- **Important symbols/config**: constructor, key/state query helpers, trigger-keybindings setter/getter.
- **Dependencies**: `ClutterAction`, `ClutterInputFocus`, modifier enums.
- **Integration role**: Actor consumers attach this action to opt into standardized keyboard handling.
- **Risks / study notes**: `clutter_key_controller_new()` returns `ClutterAction*`, so callers may miss type-specific APIs unless cast/store appropriately.

### FILE: `sources/desktop/mutter/clutter/clutter/clutter-key-focus.c`
- **Purpose**: `ClutterFocus` implementation for key focus ownership and key event propagation along actor/action chains.
- **Important symbols/config**: private `key_focused_actor` vs `effective_focused_actor`, dynamic event emission chain (`EventReceiver` array), grab-aware focus switching, capture+bubble action/actor dispatch.
- **Dependencies**: stage/grab APIs, actor private focus flag setters, action meta APIs, focus base class.
- **Integration role**: Central key routing policy: determines who is focused and how key events traverse action/actor tree under grabs.
- **Risks / study notes**: Complex reentrancy potential in focus-out/focus-in signal paths is explicitly noted in comments. `event_emission_chain` is allocated but not used in shown code (likely vestigial or reserved).

### FILE: `sources/desktop/mutter/clutter/clutter/clutter-key-focus.h`
- **Purpose**: Public derivable declaration for key focus object.
- **Important symbols/config**: type declaration only; no extra public methods beyond base `ClutterFocus` API.
- **Dependencies**: `ClutterFocus`, `ClutterGrab`, actor types.
- **Integration role**: Exposes key focus object type to internals/subclasses.
- **Risks / study notes**: Minimal header reflects policy logic living entirely in `.c` and base-class interfaces.

### FILE: `sources/desktop/mutter/clutter/clutter/clutter-keyframe-transition.c`
- **Purpose**: Property transition subclass supporting multi-keyframe animation with per-segment easing.
- **Important symbols/config**: `KeyFrame { key,start,end,mode,interval }`, implicit terminal keyframe at `1.0`, sorting/updating frame intervals on start, direction-aware current-frame advancement in `compute_value`.
- **Dependencies**: `ClutterTransition`, `ClutterTimeline`, `ClutterInterval`, easing functions, `GValue` vararg collectors.
- **Integration role**: Higher-level animation primitive for non-linear staged transitions between from/to values.
- **Risks / study notes**: Assumes valid key ordering after sort; equal/near-equal keys can create near-zero segment width. `set_key_frame()` expects interval already present; caller must initialize frames/values first.

### FILE: `sources/desktop/mutter/clutter/clutter/clutter-keyframe-transition.h`
- **Purpose**: Public API for defining/inspecting keyframe transitions.
- **Important symbols/config**: constructors; bulk setters (`set_key_frames`, `set_values`, `set_modes`, variadic `set`); per-index set/get; clear/count.
- **Dependencies**: `ClutterPropertyTransition`, `ClutterAnimationMode`, `GValue`.
- **Integration role**: User-facing interface for complex property animation authoring.
- **Risks / study notes**: Bulk setter counts must match existing frame count once initialized; enforced by runtime `g_return_if_fail`.

### FILE: `sources/desktop/mutter/clutter/clutter/clutter-keymap-private.h`
- **Purpose**: Internal keymap state mutation API.
- **Important symbols/config**: `clutter_keymap_update_state()` and `clutter_keymap_update_keymap_names()`.
- **Dependencies**: `xkbcommon` modifier/layout types, `ClutterKeymap`.
- **Integration role**: Backend updates keyboard lock/modifier/layout metadata through this private interface.
- **Risks / study notes**: `emit_signal` flag in update path allows batching/deferred notifications; callers must choose correctly.

### FILE: `sources/desktop/mutter/clutter/clutter/clutter-keymap.c`
- **Purpose**: Abstract keymap state container and notifier (caps/num lock, modifiers, layout names/index).
- **Important symbols/config**: private state fields for lock/mod masks/layout group/name arrays; readable properties `caps-lock-state` and `num-lock-state`; `state-changed` signal.
- **Dependencies**: `xkbcommon` types, subclass vfunc `get_direction`.
- **Integration role**: Backend-facing state sink and frontend-facing query object for keyboard layout/modifier status.
- **Risks / study notes**: `clutter_keymap_get_current_short_name()` checks `g_strv_length(priv->display_names)` instead of `short_names`; also dereferences `display_names` after only checking `short_names`. Potential NULL/length mismatch bug.

### FILE: `sources/desktop/mutter/clutter/clutter/clutter-keymap.h`
- **Purpose**: Public keymap API and derivable class definition.
- **Important symbols/config**: vfunc `get_direction`, getters for lock state/modifier state/layout index/current layout names.
- **Dependencies**: `glib-object`, `xkbcommon`, Clutter enums/macros.
- **Integration role**: Public read interface for keyboard layout/lock metadata from Clutter.
- **Risks / study notes**: Some APIs marked `(skip)` for bindings; consumers in C can still use them directly.

