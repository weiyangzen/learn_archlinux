# Research: sources/desktop/mutter/clutter/clutter/clutter-brightness-contrast-effect.c

Source group: `group-011529-b2363625b9fe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/clutter/clutter/clutter-binding-pool.c`
- **Purpose:** Implements `ClutterBindingPool`, a keybinding registry mapping `(keyval, modifiers)` to named actions backed by `GClosure` callbacks.
- **Important symbols/config:** `BINDING_MOD_MASK`; global `clutter_binding_pools`; `key_class_bindings` quark; `ClutterBindingEntry`; APIs `install_*`, `override_*`, `activate`, `block/unblock`, `find/remove`.
- **Dependencies:** GLib/GObject (`GSList`, `GHashTable`, `GClosure`, datasets/quarks), Clutter modifier/event types, generated marshaller `_clutter_marshal_BOOLEAN__STRING_UINT_FLAGS`.
- **Integration role:** Class init code obtains per-class pools via `clutter_binding_pool_get_for_class()`, then key event handlers call `clutter_binding_pool_activate()` for dispatch.
- **Risks:** `clutter_binding_pool_remove_action()` loop uses `l = l->data` instead of `l = l->next` (looks like traversal bug); lookup/override paths do not consistently mask modifiers before hash lookup, so non-mask bits can cause misses/duplicates.
- **Study notes:** Pool identity is global-by-name and class-associated via dataset data; entry names are interned strings and not freed.

## `sources/desktop/mutter/clutter/clutter/clutter-binding-pool.h`
- **Purpose:** Public API for keybinding pool creation, lookup, installation, override, activation, and blocking.
- **Important symbols/config:** `CLUTTER_TYPE_BINDING_POOL`, final type declaration, callback-oriented and closure-oriented installation/override variants.
- **Dependencies:** `glib-object.h`, `clutter-event.h` (`ClutterModifierType`), Clutter visibility/export macros.
- **Integration role:** Primary header used by actors/widgets that define keyboard actions declaratively.
- **Risks:** API does not express modifier normalization requirements; callers may assume full modifier-state matching semantics.
- **Study notes:** Include guard enforces inclusion through `<clutter/clutter.h>` for API hygiene.

## `sources/desktop/mutter/clutter/clutter/clutter-blur-effect.c`
- **Purpose:** Offscreen actor effect implementing a simple box blur shader.
- **Important symbols/config:** `BLUR_PADDING=2`; GLSL snippet with `pixel_step`; class-level `base_pipeline`; per-instance uniform location `pixel_step_uniform`.
- **Dependencies:** `ClutterOffscreenEffect`, Cogl pipelines/snippets/textures, Clutter context/backend for obtaining `CoglContext`.
- **Integration role:** `create_pipeline()` binds actor offscreen texture and sets blur sampling step; `modify_paint_volume()` expands redraw volume for blur fringe.
- **Risks:** Fixed 3x3 box blur (quality/perf tradeoff, comment already flags shader as “lame”); no runtime radius parameter; class static pipeline lifetime is effectively process-long.
- **Study notes:** Uses snippet replacement at `COGL_SNIPPET_HOOK_TEXTURE_LOOKUP`, not a multipass Gaussian.

## `sources/desktop/mutter/clutter/clutter/clutter-blur-effect.h`
- **Purpose:** Public type/API for `ClutterBlurEffect`.
- **Important symbols/config:** Derivable type over `ClutterOffscreenEffect`; class struct carries `CoglPipeline *base_pipeline`; factory `clutter_blur_effect_new()`.
- **Dependencies:** `clutter-effect.h`, `clutter-offscreen-effect.h`.
- **Integration role:** Allows attaching blur via `clutter_actor_add_effect()` while enabling subclassing.
- **Risks:** Exposed class field (`base_pipeline`) is ABI-relevant and must remain stable.
- **Study notes:** Header is minimal; all blur behavior is in `.c`.

## `sources/desktop/mutter/clutter/clutter/clutter-blur-private.h`
- **Purpose:** Private utility API for texture blur operations independent of actor effect wrappers.
- **Important symbols/config:** Opaque `ClutterBlur`; lifecycle `new/apply/get_texture/free`.
- **Dependencies:** Cogl texture types, GObject headers.
- **Integration role:** Internal building block for components needing direct texture blur.
- **Risks:** Private API contract only; callers must honor apply-before-read semantics.
- **Study notes:** Radius argument exposed as `float`; implementation maps it to sigma.

## `sources/desktop/mutter/clutter/clutter/clutter-blur.c`
- **Purpose:** Implements optimized Gaussian blur on textures with two-pass separable filtering and adaptive downscaling.
- **Important symbols/config:** GLSL uniforms `sigma`, `pixel_step`, `direction`; `MIN_DOWNSCALE_SIZE=256`, `MAX_SIGMA=6`; `BlurPass` pipeline/FBO/texture; `calculate_downscale_factor()`.
- **Dependencies:** Cogl pipelines/snippets/framebuffers/textures; Clutter backend/context access.
- **Integration role:** Produces blurred offscreen texture for use by effects/compositor passes.
- **Risks:** Large radii on small textures may still yield high sampling cost; FBO/texture creation failures return `NULL`; blending/precision behavior depends on texture format and driver.
- **Study notes:** Named pipeline cache (`cogl_context_get/set_named_pipeline`) avoids rebuilding shader state across instances.

## `sources/desktop/mutter/clutter/clutter/clutter-box-layout.c`
- **Purpose:** Implements single-axis box layout manager with spacing, orientation, homogeneous mode, and expand-space distribution.
- **Important symbols/config:** Private state (`spacing`, `orientation`, `is_homogeneous`); sizing helpers `get_preferred_size_*`; distribution core `distribute_natural_allocation()` (GTK-derived); allocation path `clutter_box_layout_allocate()`.
- **Dependencies:** `ClutterLayoutManager`, actor preferred-size APIs, actor iteration, text direction (RTL), request mode switching.
- **Integration role:** Core layout primitive for container actors; sets container request mode to width-for-height or height-for-width based on orientation.
- **Risks:** Heavy use of float→int truncation can create pixel rounding artifacts; invalid child size contracts trigger `g_error()` (hard abort); behavior can be sensitive to custom actor preferred-size correctness.
- **Study notes:** Opposite-orientation preferred size performs a virtual allocation first, then queries size-for-size, which is key to understanding width-for-height behavior.

## `sources/desktop/mutter/clutter/clutter/clutter-box-layout.h`
- **Purpose:** Public API for box layout configuration and construction.
- **Important symbols/config:** Derivable `ClutterBoxLayout`; setters/getters for `orientation`, `spacing`, `homogeneous`; constructor `clutter_box_layout_new()`.
- **Dependencies:** `clutter-layout-manager.h` and Clutter enums.
- **Integration role:** External entry point for container layout setup.
- **Risks:** API is simple but caller expectations about expand/alignment behavior rely on actor-level properties, not obvious from this header alone.
- **Study notes:** Class struct is intentionally private beyond parent class.

## `sources/desktop/mutter/clutter/clutter/clutter-brightness-contrast-effect.c`
- **Purpose:** Offscreen effect that adjusts RGB brightness and contrast via fragment shader uniforms.
- **Important symbols/config:** Properties `brightness`/`contrast` as `CoglColor`; internal channel floats in `[-1,1]`; uniforms `brightness_multiplier`, `brightness_offset`, `contrast`; early-out `will_have_no_effect()`.
- **Dependencies:** `ClutterOffscreenEffect`, Cogl snippets/pipelines, GLib math (`tan`, `G_PI_4`), repaint queuing.
- **Integration role:** Actor effect used for visual adjustments while preserving premultiplied-alpha correctness.
- **Risks:** No explicit range clamp in setters; values near `+1` drive `tan((v+1)*π/4)` toward infinity; color property mapping via `127` introduces minor quantization/asymmetry.
- **Study notes:** Shader applies brightness before contrast, and brightness offset is alpha-scaled to keep premultiplied semantics.

## `sources/desktop/mutter/clutter/clutter/clutter-brightness-contrast-effect.h`
- **Purpose:** Public API for brightness/contrast effect construction and channel control.
- **Important symbols/config:** Derivable type; class-level `base_pipeline`; per-channel and uniform setters/getters.
- **Dependencies:** `clutter-effect.h`, `clutter-offscreen-effect.h`.
- **Integration role:** Used by UI code to tweak visuals without custom shader plumbing.
- **Risks:** API docs define expected range but enforcement is runtime-convention.
- **Study notes:** Supports both full RGB-channel controls and single-value convenience setters.

## `sources/desktop/mutter/clutter/clutter/clutter-click-gesture.c`
- **Purpose:** Implements click recognition on top of `ClutterPressGesture`, including multi-click and press-vs-release recognition modes.
- **Important symbols/config:** State `n_clicks_required`, `recognize_on_press`; handlers `press`, `release`, `should_influence`; properties `n-clicks-required`, `recognize-on-press`.
- **Dependencies:** Gesture framework (`ClutterGesture`, `ClutterPressGesture`), actor-meta ownership lookup for cross-gesture coordination.
- **Integration role:** Reusable input action for single-click/double-click semantics in actor interaction logic.
- **Risks:** Setter does not enforce `n_clicks_required >= 1` though property spec does; behavior interaction between `recognize_on_press` and release-path state transitions depends on parent gesture state machine details.
- **Study notes:** `should_influence()` explicitly allows single- and double-click gestures on the same actor to both work predictably.

## `sources/desktop/mutter/clutter/clutter/clutter-click-gesture.h`
- **Purpose:** Public API for click gesture creation and property accessors.
- **Important symbols/config:** Final type `ClutterClickGesture`; constructor `clutter_click_gesture_new()` returns `ClutterAction*`.
- **Dependencies:** `clutter-press-gesture.h`.
- **Integration role:** App/component-level entry point for attaching click gestures to actors.
- **Risks:** Type-safe API but logical constraints (valid click count semantics) are not hard-enforced in setter signature.
- **Study notes:** Clear separation between click count and recognize timing control.

## `sources/desktop/mutter/clutter/clutter/clutter-clone.c`
- **Purpose:** Implements `ClutterClone`, an actor that paints another actor’s content scaled to its own allocation.
- **Important symbols/config:** Private source pointer + scaling factors; source destroy signal handling; overridden actor vfuncs (`paint`, `allocate`, preferred size, paint volume, overlaps).
- **Dependencies:** Core actor internals (`_clutter_actor_*` clone/paint flags), Cogl framebuffer matrix scaling, paint context access.
- **Integration role:** Efficient visual duplication/mirroring without requiring FBO snapshotting of source actor.
- **Risks:** Requires source to be realized/ultimately parented to render; clone behavior depends on internal actor paint flags and may be fragile if source graph is unusual/cyclic.
- **Study notes:** Paint path temporarily overrides source opacity and disables source model-view transform to render in clone space.

## `sources/desktop/mutter/clutter/clutter/clutter-clone.h`
- **Purpose:** Public API/type for clone actors.
- **Important symbols/config:** Derivable `ClutterClone`; `source` getter/setter; constructor `clutter_clone_new(source)`.
- **Dependencies:** `clutter-actor.h`.
- **Integration role:** Used where mirrored/previews/thumbnails of existing actors are needed.
- **Risks:** API surface is small but lifecycle coupling to source actor is significant.
- **Study notes:** Source can be `NULL`, yielding an effectively empty clone.

## `sources/desktop/mutter/clutter/clutter/clutter-color-manager-private.h`
- **Purpose:** Private helpers for `ClutterColorManager` internals.
- **Important symbols/config:** ID generation, snippet lookup/add keyed by `ClutterColorTransformKey`.
- **Dependencies:** `clutter-color-manager.h`, `clutter-private.h`, Cogl snippets.
- **Integration role:** Shared internal cache API for color transform shader snippet reuse.
- **Risks:** Private contract only; key semantics must match hash/equality functions exactly.
- **Study notes:** Indicates caching strategy is transform-key driven rather than pipeline-instance driven.

## `sources/desktop/mutter/clutter/clutter/clutter-color-manager.c`
- **Purpose:** Implements color manager object owning transform-snippet cache and default color state.
- **Important symbols/config:** Construct-only `context` property; `snippet_cache` hash table; monotonic `id_counter`; lazy `default_color_state` initialized as sRGB + gamma 2.2.
- **Dependencies:** Clutter context/color-state modules, transform-key hash/equality helpers, GLib hash/object lifecycle.
- **Integration role:** Central coordination point for color-state IDs and shader snippet deduplication.
- **Risks:** `id_counter` is non-atomic (thread-safety assumptions); cache has no eviction policy; default state lifetime tied to manager.
- **Study notes:** `clutter_color_manager_add_snippet()` duplicates key bytes (`g_memdup2`) and refs snippet, so ownership is explicit.

## `sources/desktop/mutter/clutter/clutter/clutter-color-manager.h`
- **Purpose:** Public-facing type declaration for color manager with minimal exported API.
- **Important symbols/config:** Final `ClutterColorManager`; exported `clutter_color_manager_get_default_color_state()`.
- **Dependencies:** `clutter-types.h`.
- **Integration role:** Public accessor for baseline color-state behavior while keeping cache internals private.
- **Risks:** Narrow public API means most behavior is implicit/indirect through other color-state APIs.
- **Study notes:** Annotation `(skip)` suggests introspection bindings may hide default-state accessor details.

## `sources/desktop/mutter/clutter/clutter/clutter-color-state-icc.c`
- **Purpose:** Implements ICC-profile-backed `ClutterColorState` using LittleCMS transforms, including optional linearized variant for blending.
- **Important symbols/config:** `ClutterColorStateIcc` fields (`icc_profile`, `to_XYZ`, `from_XYZ`, `checksum`, `is_linear`); checksum size 16; transform construction pipeline (`get_icc_profile`, `get_transforms`, `get_checksum`); class virtuals for mapping/snippet/uniform/update/equality.
- **Dependencies:** LittleCMS (`lcms2`), GLib/GIO errors, anonymous-file helper (`MtkAnonymousFile`), Clutter color-state private 3D-LUT helpers.
- **Integration role:** Bridges ICC input profiles to GPU color mapping path (key/snippet/uniform hooks) and CPU-side sample transforms.
- **Risks:** Supports only RGB profiles with XYZ PCS; EOTF estimation path for non-matrix-shaper profiles is heuristic and may be imperfect; profile parsing/transform creation can fail at runtime; `get_blending()` may create additional states on demand.
- **Study notes:** `do_transform()` clamps transformed samples to `[0,1]`; equality is checksum+linear-flag, not deep profile semantic comparison.

## `sources/desktop/mutter/clutter/clutter/clutter-color-state-icc.h`
- **Purpose:** Public API/type for creating ICC-based color states and exposing the backing anonymous file.
- **Important symbols/config:** Final `ClutterColorStateIcc`; constructor `clutter_color_state_icc_new(context, bytes, length, error)`.
- **Dependencies:** `clutter-color-state.h`, `MtkAnonymousFile` (via return type in getter).
- **Integration role:** Entry point for compositor/components that ingest external ICC blobs.
- **Risks:** Caller must provide valid ICC payload and handle `GError` failures robustly.
- **Study notes:** Getter for anonymous file implies downstream integration with mechanisms expecting fd-backed ICC data.

