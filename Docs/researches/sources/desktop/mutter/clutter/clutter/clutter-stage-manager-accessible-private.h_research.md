# Research: sources/desktop/mutter/clutter/clutter/clutter-stage-manager-accessible-private.h

Source group: `group-011537-c582b8eedbdd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/clutter/clutter/clutter-seat.c`
- **Purpose:** Abstract `ClutterSeat` implementation (input seat lifecycle, device events, a11y state, virtual devices, focus-unset inhibition).
- **Important symbols/config:** private state (`context`, `name`, `pointer_a11y_settings`, `inhibit_unfocus_count`), properties (`context`, `name`, readonly `touch-mode`), signals for device add/remove, keyboard/pointer a11y, and `is-unfocus-inhibited-changed`.
- **Dependencies:** `ClutterContext`, `ClutterSettings`, `ClutterInputDevice`, `ClutterVirtualInputDevice`, pointer-a11y private helpers, GLib GObject/signal system.
- **Integration role:** Base vfunc dispatcher for backend-specific seat subclasses (`peek_devices`, `warp_pointer`, `query_state`, virtual device creation, etc.); syncs pointer a11y from settings at construction.
- **Risks:** base `touch-mode` getter always returns `FALSE` unless subclass behavior/property notifications are implemented; pointer-a11y change detection uses full `memcmp` on struct (sensitive to padding/uninitialized bytes); timeout signal docs vs parameter declarations look inconsistent and should be re-checked.
- **Study notes:** follow event path through `clutter_seat_handle_event_post()` (emits add/remove, disposes removed device) and focus inhibition reference-count semantics (`inhibit`/`uninhibit` symmetry).

## `sources/desktop/mutter/clutter/clutter/clutter-seat.h`
- **Purpose:** Public seat API/type contract.
- **Important symbols/config:** `ClutterPointerA11ySettings`, `ClutterVirtualDeviceType` bitmask enum, `ClutterSeatClass` vfunc table.
- **Dependencies:** `clutter-types.h`, `ClutterKeymap`, `ClutterOffscreen` ecosystem via device/actor types.
- **Integration role:** Defines what backend seat implementations must provide and what upper layers can call.
- **Risks:** ABI-sensitive struct (`ClutterPointerA11ySettings`) used by value; changes require care.
- **Study notes:** map each public call to corresponding vfunc in `ClutterSeatClass` before modifying seat behavior.

## `sources/desktop/mutter/clutter/clutter/clutter-settings-private.h`
- **Purpose:** Private hooks for settings/backend wiring and seat pointer-a11y sync.
- **Important symbols/config:** `_clutter_settings_set_backend()`, `clutter_settings_ensure_pointer_a11y_settings()`.
- **Dependencies:** `ClutterBackend`, `ClutterSeat`, `ClutterSettings`.
- **Integration role:** Internal bridge between backend initialization and runtime seat accessibility state.
- **Risks:** private header; call ordering is important (backend must exist before sync paths relying on it).
- **Study notes:** read with `clutter-settings.c` and seat constructor path.

## `sources/desktop/mutter/clutter/clutter/clutter-settings.c`
- **Purpose:** `ClutterSettings` singleton implementation; reads system settings (GSettings), exposes normalized runtime settings, emits backend change notifications.
- **Important symbols/config:** properties for click thresholds, drag threshold, font name/DPI, long-press duration, password hint time; GSettings schemas `org.gnome.desktop.interface`, `org.gnome.desktop.peripherals.mouse`, `org.gnome.desktop.a11y.mouse`.
- **Dependencies:** GSettings, optional Cairo font options (`HAVE_FONTS`), backend signals (`font-changed`, `resolution-changed`, `settings-changed`), seat pointer-a11y APIs.
- **Integration role:** central configuration fan-out into rendering/input behavior and a11y controls.
- **Risks:** missing schema for mouse a11y logs wrong schema name string (likely typo); many backend notifications are signal-name based (`emit_by_name`) so refactors are brittle; pointer-a11y depends on default seat availability.
- **Study notes:** trace `load_initial_settings()` and `sync_pointer_a11y_settings()` for runtime updates and conversion logic (seconds→ms, enum mapping).

## `sources/desktop/mutter/clutter/clutter/clutter-settings.h`
- **Purpose:** Public declaration for `ClutterSettings` type and deprecated global getter.
- **Important symbols/config:** `clutter_settings_get_default()` deprecated in favor of `clutter_context_get_settings`.
- **Dependencies:** `clutter-types.h`, GObject.
- **Integration role:** compatibility API surface.
- **Risks:** continued use of deprecated singleton API can hide context-specific settings assumptions.
- **Study notes:** prefer context-scoped settings in new code paths.

## `sources/desktop/mutter/clutter/clutter/clutter-shader-effect.c`
- **Purpose:** Base offscreen shader effect engine (GLSL source/program handling + uniform upload + paint integration).
- **Important symbols/config:** private `shader/program/uniforms`, per-class cached static shader/program, `shader-type` construct property, uniform setters (`set_uniform`, `set_uniform_value`).
- **Dependencies:** Cogl shader/program/pipeline APIs, `ClutterOffscreenEffect`, custom shader value types (`CLUTTER_TYPE_SHADER_*`).
- **Integration role:** shared plumbing for effect subclasses; subclasses provide source and set uniforms, base class applies program during offscreen paint.
- **Risks:** no explicit shader compile/link error inspection here (depends on Cogl behavior); vfunc/static-source lifecycle can hide failures until paint; varargs uniform API is type-fragile.
- **Study notes:** inspect `clutter_shader_effect_try_static_source()` and `clutter_shader_effect_update_uniforms()` first when debugging custom effects.

## `sources/desktop/mutter/clutter/clutter/clutter-shader-effect.h`
- **Purpose:** Public shader effect API and subclass extension point.
- **Important symbols/config:** `get_static_shader_source` class vfunc, APIs for source/uniform/program access.
- **Dependencies:** `ClutterOffscreenEffect`, Cogl shader types.
- **Integration role:** contract for reusable GLSL-based effects.
- **Risks:** `set_shader_source()` documented as subclass-only usage; misuse by app code can cause hard-to-debug lifecycle issues.
- **Study notes:** subclass should typically override static source and rely on base paint path.

## `sources/desktop/mutter/clutter/clutter/clutter-shader-types.c`
- **Purpose:** Registers fundamental GTypes for shader uniform payloads (float/int/matrix vectors) and provides set/get helpers.
- **Important symbols/config:** `CLUTTER_TYPE_SHADER_FLOAT/INT/MATRIX`, custom `GTypeValueTable` collectors/lcopiers, fixed-size storage (`4` for vectors, `16` for matrix backing).
- **Dependencies:** GObject type system internals (`g_type_register_fundamental`, value collectors).
- **Integration role:** enables generic `GValue` transport of uniform arrays into shader effect API.
- **Risks:** matrix lcopy path uses `ClutterShaderFloat *` typed pointer for matrix storage (layout-dependent and suspicious); size constraints are hardcoded (`<=4`).
- **Study notes:** this is low-level ABI-ish code; changes require careful review of collector/lcopy formats (`"ip"`, `"pp"`).

## `sources/desktop/mutter/clutter/clutter/clutter-shader-types.h`
- **Purpose:** Public declarations/macros for shader uniform custom value types.
- **Important symbols/config:** type macros and `CLUTTER_VALUE_HOLDS_SHADER_*` checks; set/get APIs.
- **Dependencies:** GValue and Clutter base types.
- **Integration role:** used by shader-effect uniform code and any API path moving vector/matrix uniforms through `GValue`.
- **Risks:** callers must initialize `GValue` with matching custom type before set calls.
- **Study notes:** use hold-check macros aggressively in debug paths.

## `sources/desktop/mutter/clutter/clutter/clutter-snap-constraint.c`
- **Purpose:** Constraint that aligns one actor edge to another actor edge with optional offset.
- **Important symbols/config:** properties `source`, `from-edge`, `to-edge`, `offset`; allocation update logic in `update_allocation`.
- **Dependencies:** `ClutterConstraint`, actor geometry APIs, actor relayout signals.
- **Integration role:** layout relationship primitive in actor scene graphs.
- **Risks:** invalid edge-axis combinations only warn at runtime; can produce confusing layout if misconfigured; one redundant `break` is harmless but noisy.
- **Study notes:** focus on edge-pair logic and how relayout is triggered on source changes/destruction.

## `sources/desktop/mutter/clutter/clutter/clutter-snap-constraint.h`
- **Purpose:** Public API for snap constraint creation/configuration.
- **Important symbols/config:** constructor and source/edge/offset getters/setters.
- **Dependencies:** `ClutterConstraint`, `ClutterActor`, `ClutterSnapEdge`.
- **Integration role:** consumable layout constraint API.
- **Risks:** API is permissive; semantic validity (horizontal vs vertical matching) enforced only at runtime warnings.
- **Study notes:** pair with `.c` warnings to validate caller usage.

## `sources/desktop/mutter/clutter/clutter/clutter-sprite-private.h`
- **Purpose:** Private sprite internals exposed across clutter internals.
- **Important symbols/config:** sequence/device accessors, update/coords/clear-area helpers, implicit-grab management helpers, cursor invalidation/getter.
- **Dependencies:** `ClutterSprite`, `ClutterCursor`, `MtkRegion`, actor/input types.
- **Integration role:** shared internal touch/pointer focus/event-routing utilities.
- **Risks:** private APIs assume strict lifecycle/state invariants from `clutter-sprite.c`.
- **Study notes:** treat as internal contract with stage/input subsystems.

## `sources/desktop/mutter/clutter/clutter/clutter-sprite.c`
- **Purpose:** Core pointer/touch “sprite” focus object: event propagation chain, implicit grabs, crossing events, cursor selection/update.
- **Important symbols/config:** `ClutterSpritePrivate` state (`current_actor`, `press_count`, `implicit_grab_actor`, emission chains, `role`, `cursor`), `EventReceiver` chain model, `PROP_SPRITE_DEVICE/SEQUENCE/ROLE`.
- **Dependencies:** `ClutterFocus`, stage/grab APIs, actor actions/meta, event filtering, seat unfocus inhibition.
- **Integration role:** central dispatcher between raw input events and actor/action delivery phases (capture/target/bubble), while enforcing grab semantics.
- **Risks:** high-complexity state machine; reentrancy during event emission handled manually and easy to regress; heavy use of asserts/invariants around grab lifecycle.
- **Study notes:** debug path in order: `propagate_event()` → implicit grab setup/release → chain creation → `emit_event()`; cursor issues often originate in `clutter_sprite_invalidate_cursor()` + seat grab/focus rules.

## `sources/desktop/mutter/clutter/clutter/clutter-sprite.h`
- **Purpose:** Public base type for sprite/focus cursor role and coordinates.
- **Important symbols/config:** class vfunc `update_cursor`, APIs `clutter_sprite_get_coords`, `clutter_sprite_get_role`.
- **Dependencies:** `ClutterFocus`, `ClutterCursor`, `graphene_point_t`.
- **Integration role:** lets backend/platform sprite subclasses react to cursor updates.
- **Risks:** cursor update behavior depends on subclass implementing `update_cursor`.
- **Study notes:** behavior-critical logic still lives in private implementation.

## `sources/desktop/mutter/clutter/clutter/clutter-stage-accessible-private.h`
- **Purpose:** Private type declaration for stage accessibility object.
- **Important symbols/config:** `ClutterStageAccessible` final type definition.
- **Dependencies:** `ClutterActorAccessible`, ATK.
- **Integration role:** type visibility for internal accessibility wiring.
- **Risks:** minimal; mostly declaration-only.
- **Study notes:** implementation is intentionally thin.

## `sources/desktop/mutter/clutter/clutter/clutter-stage-accessible.c`
- **Purpose:** ATK wrapper for `ClutterStage`; implements `AtkWindow` interface marker.
- **Important symbols/config:** final type with `ATK_TYPE_WINDOW` interface; no custom methods beyond registration.
- **Dependencies:** ATK, actor/stage accessibility stack.
- **Integration role:** exposes stage as window-like a11y node/signals.
- **Risks:** currently passive implementation; richer window semantics may require additional interface behavior elsewhere.
- **Study notes:** mostly scaffolding; inspect stage-manager accessibility for tree relationships.

## `sources/desktop/mutter/clutter/clutter/clutter-stage-manager-accessible-private.h`
- **Purpose:** Private declaration for stage-manager a11y root object.
- **Important symbols/config:** `ClutterStageManagerAccessible` type and factory `clutter_stage_manager_accessible_new()`.
- **Dependencies:** ATK, `ClutterStageManager`.
- **Integration role:** root of Clutter accessibility tree.
- **Risks:** none apparent in header.
- **Study notes:** behavior sits in `.c` (child enumeration/ref).

## `sources/desktop/mutter/clutter/clutter/clutter-stage-manager-accessible.c`
- **Purpose:** Implements application-level ATK object exposing managed stages as children.
- **Important symbols/config:** `initialize` sets role `ATK_ROLE_APPLICATION`, sets each stage accessible parent, child count/ref APIs from stage list, name from `g_get_prgname()`.
- **Dependencies:** ATK, stage manager stage list, stage actor accessibility.
- **Integration role:** bridges scene-stage lifecycle to accessibility tree updates.
- **Risks:** repeated `g_slist_length`/`g_slist_nth_data` is O(n); acceptable for small stage counts but not scalable; assumes stage list consistency during calls.
- **Study notes:** aligns with runtime add/remove signals emitted by `clutter-stage-manager.c`.

## `sources/desktop/mutter/clutter/clutter/clutter-stage-manager-private.h`
- **Purpose:** Private API for singleton stage list manager.
- **Important symbols/config:** type declaration + peek/add/remove stage internals.
- **Dependencies:** `ClutterStage`, GObject.
- **Integration role:** internal stage registry used by core and accessibility layers.
- **Risks:** exposes mutable lifecycle hooks; callers must avoid duplicate add/remove mismatches.
- **Study notes:** list ownership semantics are defined in `.c`.

## `sources/desktop/mutter/clutter/clutter/clutter-stage-manager.c`
- **Purpose:** Maintains current stage list and synchronizes accessibility notifications on add/remove.
- **Important symbols/config:** `GSList *stages`, dispose destroys all stages, `_add_stage` ref-sinks and appends, `_remove_stage` detaches and unrefs.
- **Dependencies:** stage actor APIs, ATK (`children_changed`, `create`, `destroy` signals).
- **Integration role:** singleton bookkeeping for all active stages.
- **Risks:** dispose destroys all stages via `clutter_actor_destroy`, so teardown order is sensitive; duplicate add guarded with warning.
- **Study notes:** follow a11y updates here when stage tree notifications seem wrong.

## `sources/desktop/mutter/clutter/clutter/clutter-stage-private.h`
- **Purpose:** Internal stage subsystem surface: rendering phases, frame/event queueing, relayout, focus/grab management, device/view updates.
- **Important symbols/config:** large set of internal function declarations and `ClutterEventHandler`, `ClutterDeviceUpdateFlags`.
- **Dependencies:** stage window/view/frame/grab/input types, Cogl, mtk.
- **Integration role:** central private contract between stage core and backend/view/input modules.
- **Risks:** broad internal API increases coupling; call-order invariants are likely critical.
- **Study notes:** use as roadmap header; actual semantics are distributed across stage/view/window implementations.

## `sources/desktop/mutter/clutter/clutter/clutter-stage-view-private.h`
- **Purpose:** Private APIs for stage view redraw lifecycle, viewport/projection invalidation, scanout, color state, and device invalidation.
- **Important symbols/config:** `after_paint`, `before_swap_buffer`, redraw-clip accumulation/take, schedule/update/present/ready hooks.
- **Dependencies:** `ClutterStageView`, `CoglScanout`, `MtkRegion`, color state.
- **Integration role:** cross-module internal hooks around frame pipeline.
- **Risks:** private calls rely on strict frame lifecycle ordering.
- **Study notes:** pair with `clutter-stage-view.c` for concrete behavior.

## `sources/desktop/mutter/clutter/clutter/clutter-stage-view.c`
- **Purpose:** Concrete `ClutterStageView` implementation for per-view framebuffer management, redraw tracking, frame-clock driven rendering, transform/color conversion/offscreen paths.
- **Important symbols/config:** properties (`layout`, `framebuffer`, `scale`, `refresh-rate`, `transform`, color states, shadowfb), `DESTROY` signal, frame clock listener callbacks.
- **Dependencies:** Cogl framebuffer/pipeline/offscreen/scanout, frame clock, stage/window internals, color manager/state, mtk regions/transforms.
- **Integration role:** key execution unit for each rendered output view; drives queued-event processing and paint scheduling.
- **Risks:** offscreen allocation failure calls `g_error` (fatal); asynchronous idle offscreen setup requires careful sequencing (`ensure_offscreen_idle_id` checks); `PROP_STAGE` getter uses boxed setter for an object property (looks suspicious and worth verification).
- **Study notes:** inspect flow `constructed()` → frame clock callbacks (`before_frame`, `frame`) → `after_paint`/`before_swap_buffer` for timing/perf/damage issues.

## `sources/desktop/mutter/clutter/clutter/clutter-stage-view.h`
- **Purpose:** Public/semipublic API for stage view querying and scheduling.
- **Important symbols/config:** class vfuncs `new_frame`, `get_default_paint_flags`, `schedule_update`; getters for framebuffer/layout/scale/clock/transform/color states; `schedule_update_now`.
- **Dependencies:** GObject, Cogl, frame clock, mtk types.
- **Integration role:** extension point and consumer interface for backend-specific stage-view behavior.
- **Risks:** consumers must respect lifecycle (e.g., framebuffer may represent offscreen/shadow indirection).
- **Study notes:** use alongside private header to distinguish stable API vs internal utilities.

## `sources/desktop/mutter/clutter/clutter/clutter-stage-window.c`
- **Purpose:** Abstract stage-window base wrapper; forwards operations to subclass vfuncs.
- **Important symbols/config:** wrappers for realize/show/hide/resize/geometry, redraw, frame prepare/finish, view enumeration, frame counter.
- **Dependencies:** `ClutterStageWindowClass`, stage view/frame types.
- **Integration role:** backend abstraction boundary between stage logic and window-system implementation.
- **Risks:** many wrappers assume vfunc presence (required subclass contract); missing implementations can crash if contract violated.
- **Study notes:** `finish_frame` provides fallback to `CLUTTER_FRAME_RESULT_IDLE` when subclass doesn’t set result.

## `sources/desktop/mutter/clutter/clutter/clutter-stage-window.h`
- **Purpose:** `ClutterStageWindow` class contract for backend implementations.
- **Important symbols/config:** vfunc table (realize/unrealize/show/hide/resize/get_geometry/redraw/can_clip/get_views/frame_counter/prepare/finish).
- **Dependencies:** GObject, stage view/frame/cogl types.
- **Integration role:** defines everything stage core expects from a platform stage window.
- **Risks:** contract is strict; backend subclasses must provide coherent frame lifecycle and view ownership semantics.
- **Study notes:** start here when implementing new backend stage-window support or debugging backend-frame integration.

