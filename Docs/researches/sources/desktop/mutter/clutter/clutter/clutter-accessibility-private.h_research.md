# Research: sources/desktop/mutter/clutter/clutter/clutter-accessibility-private.h

Source group: `group-011528-ccefad8afbf8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-accessibility-private.h`
- **Purpose:** Private entry points for Clutter’s ATK integration.
- **Important symbols/config:** `_clutter_accessibility_override_atk_util()`, `clutter_accessibility_snoop_key_event()`.
- **Dependencies:** `atk/atk.h`, `ClutterStage`, `ClutterKeyEvent`.
- **Integration role:** Called during runtime setup and stage key event handling to bridge Clutter events into ATK.
- **Risks/study notes:** Private header, not stable API; consumers must include through Clutter internals only.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-accessibility.c`
- **Purpose:** Implements Clutter-side `AtkUtil` behavior (root object, toolkit metadata, global key snooping).
- **Important symbols/config:**
  - Static globals: `root`, `key_listener_list`.
  - Key conversion: `atk_key_event_from_clutter_event_key()`.
  - Password masking path via `check_key_visibility()` and `DEFAULT_PASSWORD_CHAR`.
  - Hook install: `_clutter_accessibility_override_atk_util()`.
- **Dependencies:** ATK (`AtkUtilClass`, `AtkKeyEventStruct`), `ClutterContext`, stage manager accessible, optional `ClutterText` (`HAVE_FONTS`).
- **Integration role:** Central adapter between Clutter input events and assistive technology listeners; initializes toolkit identity/version and root accessibility object.
- **Risks:**
  - Global state is process-wide; not obviously thread-safe.
  - Listener IDs monotonically increase without wrap handling (`XXX` comment).
  - Keyvals are Clutter key symbols (not GDK-translated), pushing translation burden to AT clients.
- **Study notes:** Read together with stage manager accessible and stage key event dispatch path to see where snooping is invoked.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-action-private.h`
- **Purpose:** Private helpers for `ClutterAction` event-phase and sequence management.
- **Important symbols/config:** `clutter_action_set_phase()`, `clutter_action_handle_event()`, sequence methods (`register`, `cancelled`, `setup_sequence_relationship`).
- **Dependencies:** `ClutterAction`, `ClutterEvent`, `ClutterSprite`, `ClutterEventPhase`.
- **Integration role:** Internal action dispatch API used by actor event pipeline.
- **Risks/study notes:** Sequence relationship API returns `int` (semantic contract likely defined in call sites, not here).

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-action.c`
- **Purpose:** Base abstract implementation of event-related actor meta (`ClutterAction`).
- **Important symbols/config:**
  - Private field: `phase`.
  - Default virtual `handle_event` returns `FALSE`/propagate.
  - Wrapper keeps object alive during dispatch (`g_object_ref/unref`).
- **Dependencies:** `ClutterActorMeta`, private action header, event types.
- **Integration role:** Common superclass for concrete input behaviors (drag, pan, click-like actions).
- **Risks:** `phase` default relies on zero-init matching enum expectations; verify enum ordering.
- **Study notes:** Pair with actor action list management (`clutter_actor_add_action_*`) for lifecycle/ordering.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-action.h`
- **Purpose:** Public API/type declaration for action metas and actor action management.
- **Important symbols/config:**
  - `ClutterActionClass` vfuncs: `handle_event`, `sequence_cancelled`, `register_sequence`, `setup_sequence_relationship`.
  - Actor API: add/remove/get/clear actions; add with name/phase.
- **Dependencies:** `ClutterActorMeta`, `ClutterActor`, `ClutterEvent`, `ClutterSprite`.
- **Integration role:** Public contract for extending actor input behavior and attaching behaviors to actors.
- **Risks/study notes:** Action phase getter is public but setter is private; phase typically controlled via actor add APIs.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-actor-accessible.c`
- **Purpose:** ATK accessible implementation for `ClutterActor`, including hierarchy, states, component geometry, and focus.
- **Important symbols/config:**
  - `ClutterActorAccessiblePrivate::children` cache.
  - Child sync handlers: `child-added` / `child-removed`.
  - ATK overrides: name, role, parent/index, state set, child count/ref.
  - `AtkComponent` methods: extents, z-order, alpha, `grab_focus`.
- **Dependencies:** `AtkObject`, `AtkComponent`, actor private macro `CLUTTER_ACTOR_FROM_ACCESSIBLE`, stage focus APIs.
- **Integration role:** Core accessibility bridge for every actor; emits ATK structure-change/property-change signals.
- **Risks:**
  - Cached child lists are refreshed via full list replacement; correctness depends on signal ordering and ownership conventions.
  - Focus model maps Clutter key focus to accessibility focus; behavior differs from GTK widget focus semantics.
- **Study notes:** Implementation notes at top explain design tradeoffs; worth aligning with stage accessible code for focus event timing.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-actor-accessible.h`
- **Purpose:** Public type declaration for `ClutterActorAccessible`.
- **Important symbols/config:** `CLUTTER_TYPE_ACTOR_ACCESSIBLE`, derivable type from `AtkGObjectAccessible`.
- **Dependencies:** ATK and Clutter macros.
- **Integration role:** Lets actor classes expose/override accessible type.
- **Risks/study notes:** Mostly type boilerplate; behavior is all in `.c`.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-actor-box-private.h`
- **Purpose:** Private geometry helper declaration.
- **Important symbols/config:** `_clutter_actor_box_enlarge_for_effects()`.
- **Dependencies:** `ClutterActorBox` type.
- **Integration role:** Used by effect/render code to stabilize offscreen buffer sizing.
- **Risks/study notes:** Private utility with rendering-performance implications.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-actor-box.c`
- **Purpose:** Full utility implementation for `ClutterActorBox` geometry operations and boxed type registration.
- **Important symbols/config:**
  - Constructors/copy/free, accessors, union/interpolation/scale/clamp helpers.
  - Vertex bounding (`clutter_actor_box_from_vertices`).
  - Effect-specific quantization: `_clutter_actor_box_enlarge_for_effects()`.
  - Interval progress registration via `CLUTTER_REGISTER_INTERVAL_PROGRESS`.
- **Dependencies:** GLib boxed types, Graphene points, Clutter interval system, math functions.
- **Integration role:** Fundamental geometry primitive for layout, paint volumes, transitions, and constraints.
- **Risks:**
  - Float equality in `clutter_actor_box_equal()` may be brittle for transformed values.
  - `clutter_actor_box_contains()` excludes borders (strict `>`/`<`).
  - `clutter_actor_box_is_initialized()` logic/name/docs appear potentially inconsistent; verify call sites before relying on semantics.
- **Study notes:** The enlarge-for-effects comments are key to understanding stable FBO sizing and anti-jitter strategy.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-actor-meta-private.h`
- **Purpose:** Private declarations for actor meta internals and `ClutterMetaGroup`.
- **Important symbols/config:**
  - `ClutterMetaGroup` storage (`actor`, `meta` list).
  - Priority constants including reserved internal range.
  - Internal APIs for add/remove/get/clear/filter metas.
- **Dependencies:** `ClutterActorMeta`, `GList`, `GObject`.
- **Integration role:** Backbone for how actors store ordered metas (actions, constraints, effects-like modifiers).
- **Risks/study notes:** Priority contract is critical; higher priority at list head, internal range hidden from apps.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-actor-meta.c`
- **Purpose:** Implements abstract `ClutterActorMeta` and `ClutterMetaGroup` container behavior.
- **Important symbols/config:**
  - Properties: `actor` (read-only), `name`, `enabled`.
  - Lifecycle hooks: virtual `set_actor`, `set_enabled`.
  - Priority handling via `_clutter_actor_meta_set_priority()` (must be detached).
  - Group operations preserve priority ordering and manage ownership/ref sinks.
- **Dependencies:** GLib object system, actor internals (`CLUTTER_ACTOR_IN_PAINT` checks), list utilities.
- **Integration role:** Core infra shared by actions/constraints/etc.; enforces “one owner actor at a time”.
- **Risks:**
  - Priority changes after attach are forbidden and not auto-resorted.
  - Warnings instead of hard failures on invalid attach/remove operations can hide logic errors in callers.
- **Study notes:** `_clutter_actor_meta_is_internal()` drives filtering for public-facing meta lists.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-actor-meta.h`
- **Purpose:** Public API for actor meta base type.
- **Important symbols/config:** `set_actor`/`set_enabled` vfuncs in class; getters/setters for `name`, `enabled`, and owner actor.
- **Dependencies:** `GInitiallyUnowned`, `ClutterActor`.
- **Integration role:** Extension point for behavior/layout modifiers attached to actors.
- **Risks/study notes:** Consumers should check `enabled` before applying meta behavior (documented contract).

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-actor-private.h`
- **Purpose:** Internal actor definitions, helper types, and private utility API.
- **Important symbols/config:**
  - Internal flags/enums for actor state and traversal.
  - Internal structs: layout info, transform info, animation info.
  - Broad internal API surface for traversal, transforms, redraw, focus/pointer state, grabs, actions, accessibility state, resource scale.
- **Dependencies:** Actor core, ATK, Graphene, transitions, grabs, paint volume/effects.
- **Integration role:** Central private contract used across Clutter internals.
- **Risks:** Large private surface increases coupling; changes can cascade widely.
- **Study notes:** `CLUTTER_ACTOR_FROM_ACCESSIBLE` macro is a key bridge used in accessibility code.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-actor.h`
- **Purpose:** Public core Actor API and class virtual function surface.
- **Important symbols/config:**
  - `ClutterActor` struct exposes `flags` and `accessible_role`.
  - `ClutterActorClass` includes rendering, allocation, event handling, accessibility, and transform vfuncs.
  - Extensive APIs for geometry/layout/paint/events/hierarchy/animation/content/cursor/accessibility.
- **Dependencies:** ATK, GIO, Cogl, Graphene/MTK, many Clutter subsystems.
- **Integration role:** Primary object model of Clutter scene graph and event/render pipeline.
- **Risks:** Very broad API; behavior depends heavily on subclass vfunc chaining and proper relayout/redraw invalidation.
- **Study notes:** Useful to map this header into domains (layout, paint, events, hierarchy) before deep diving into implementation.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-align-constraint.c`
- **Purpose:** Constraint that aligns an actor against a source actor using normalized factor and optional pivot.
- **Important symbols/config:**
  - State: `source`, `align_axis`, `pivot`, `factor`, attached `actor`.
  - Vfuncs: overrides `set_actor`, `update_allocation`.
  - Properties: `source`, `align-axis`, `pivot-point`, `factor` (`0..1`).
- **Dependencies:** `ClutterConstraint`, actor meta/private APIs, Graphene point.
- **Integration role:** Layout-time position adjustment tied to source actor size and relayout signals.
- **Risks:**
  - Explicit guard against cyclic containment (`actor` containing `source`), but failures are warnings/early return.
  - Pixel clamping can produce visible snapping in animated cases.
- **Study notes:** Pivot `(-1,-1)` sentinel means “no custom pivot”; then factor doubles as pivot basis.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-align-constraint.h`
- **Purpose:** Public API for align constraint.
- **Important symbols/config:** constructor and source/axis/pivot/factor getters/setters.
- **Dependencies:** `ClutterConstraint`, `ClutterAlignAxis`, Graphene point.
- **Integration role:** App-facing way to express relative alignment without custom layout manager.
- **Risks/study notes:** Semantic details (containment prohibition, pivot sentinel) come from `.c` behavior, not obvious from header alone.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-animatable.c`
- **Purpose:** Default interface glue for animatable objects/properties.
- **Important symbols/config:**
  - Delegation wrappers: `find_property`, `get_initial_state`, `set_final_state`, `interpolate_value`, `get_actor`.
  - Fallback interpolation via `clutter_interval_compute_value()`.
- **Dependencies:** GObject interface system, `ClutterInterval`.
- **Integration role:** Unifies property animation behavior across animatable classes.
- **Risks:** `get_actor` is required in practice (`g_return_val_if_fail (iface->get_actor, NULL)`), so incomplete implementations fail at runtime.
- **Study notes:** Debug logging (`CLUTTER_NOTE(ANIMATION, ...)`) helps trace animation property resolution.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-animatable.h`
- **Purpose:** Public `ClutterAnimatable` interface declaration.
- **Important symbols/config:** interface vfunc contract for property lookup/state/interpolation and associated actor retrieval.
- **Dependencies:** `GObject`, `ClutterInterval`, `ClutterActor`.
- **Integration role:** Base contract for classes participating in Clutter’s animation system.
- **Risks/study notes:** Implementers can customize interpolation per property; mismatch with property types can cause runtime errors.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-backend-private.h`
- **Purpose:** Internal backend object/class definitions for platform/render/input integration.
- **Important symbols/config:**
  - Backend instance holds `ClutterContext`, Cogl renderer/display/context/source, stage window, input method, fallback scale.
  - Backend class vfuncs for stage creation, context creation, seat/sprite/focus/cursor handling.
- **Dependencies:** Cogl, stage window/stage/seat/input method types, optional Cairo font options.
- **Integration role:** Internal abstraction layer between Clutter core and platform-specific backend implementation.
- **Risks/study notes:** Class vfunc completeness is critical; missing implementations can cause null dereferences at call sites expecting non-null vfuncs.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-backend.c`
- **Purpose:** Implements abstract backend lifecycle, Cogl context bootstrapping, backend signals, and public backend utility API.
- **Important symbols/config:**
  - Signals: `resolution-changed`, `font-changed`, `settings-changed`.
  - Context creation path honoring `CLUTTER_DRIVER` (`gl3`, `gles2`, `any`, `*` list parsing).
  - Resource cleanup in `dispose`, including queued event clearing.
  - Input method and sprite/key-focus helper wrappers delegating to backend vfuncs.
- **Dependencies:** Cogl, Clutter context/settings/stage manager, event queue internals, optional Pango/Cairo.
- **Integration role:** Runtime bootstrap and global backend services for rendering/input/font resolution.
- **Risks:**
  - Driver selection fallback behavior depends on env string quality.
  - Several methods call backend vfuncs directly; subclass must define required hooks robustly.
- **Study notes:** Follow `_clutter_backend_create_context()` + backend subclass implementation to understand actual platform startup.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-backend.h`
- **Purpose:** Public backend API declaration.
- **Important symbols/config:** get default backend, resolution, Cogl context, input method, default seat, sprite/pointer sprite/key focus.
- **Dependencies:** Cogl + core Clutter types.
- **Integration role:** Limited app-facing access to backend services (mostly advanced use).
- **Risks/study notes:** Many deeper backend operations are private; public API intentionally narrower than internal class capabilities.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-base-types.c`
- **Purpose:** Implements boxed type utilities for `ClutterMargin`.
- **Important symbols/config:** `clutter_margin_new/copy/free`, `G_DEFINE_BOXED_TYPE`.
- **Dependencies:** GLib memory + boxed-type registration.
- **Integration role:** Shared value-type plumbing used by actor layout/margin properties.
- **Risks/study notes:** Straightforward; no complex logic beyond ownership conventions.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-bin-layout.c`
- **Purpose:** Implements a simple layered layout manager: container preferred size is max child size; children allocated over same area with alignment/fill policy.
- **Important symbols/config:**
  - Preferred size scans visible children and takes `MAX(min/nat)`.
  - Allocation uses `clutter_actor_allocate_align_fill()` and per-child expand/alignment.
  - Fixed-position children are anchored differently from non-fixed children.
- **Dependencies:** `ClutterLayoutManager`, actor iterators, actor alignment/expand APIs.
- **Integration role:** Default simple layout for stacking/overlay scenarios.
- **Risks:**
  - Visible-only sizing/allocation can surprise when toggling visibility.
  - Redundant inner `if (is_fixed_position_set)` branches suggest historical cleanup debt.
- **Study notes:** Compare with box/grid layouts to understand when this manager is appropriate.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-bin-layout.h`
- **Purpose:** Public type and constructor for bin layout manager.
- **Important symbols/config:** `CLUTTER_TYPE_BIN_LAYOUT`, `clutter_bin_layout_new()`.
- **Dependencies:** `ClutterLayoutManager`.
- **Integration role:** App-facing entry to layered “single-bin” layout behavior.
- **Risks/study notes:** Behavior specifics (fixed position handling, alignment logic) are implementation-defined in `.c`.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-bind-constraint.c`
- **Purpose:** Constraint binding actor position/size coordinates to a source actor, with numeric offset.
- **Important symbols/config:**
  - State: `source`, `coordinate`, `offset`, attached `actor`.
  - Vfuncs: `update_allocation`, `update_preferred_size`, `set_actor`.
  - Coordinates include `X`, `Y`, `POSITION`, `WIDTH`, `HEIGHT`, `SIZE`, `ALL`.
- **Dependencies:** `ClutterConstraint`, actor meta/private APIs.
- **Integration role:** Declarative relative geometry coupling between actors, including animatable offset use cases.
- **Risks:**
  - Same containment-cycle guard pattern (warning and no-op).
  - Preferred-size binding intentionally only affects size-related coordinates; callers may expect more.
  - Pixel clamping may induce minor snapping.
- **Study notes:** Good companion to align constraint; bind is direct coordinate coupling, align is factor/pivot-based.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-bind-constraint.h`
- **Purpose:** Public API for bind constraint.
- **Important symbols/config:** constructor and getters/setters for `source`, `coordinate`, `offset`.
- **Dependencies:** `ClutterConstraint`, bind coordinate enum.
- **Integration role:** App-facing way to keep actors synchronized in position/size dimensions.
- **Risks/study notes:** Header does not surface containment restrictions; behavior enforced in implementation.

