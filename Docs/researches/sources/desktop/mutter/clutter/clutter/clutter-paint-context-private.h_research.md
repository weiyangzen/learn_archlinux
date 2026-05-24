# Research: sources/desktop/mutter/clutter/clutter/clutter-paint-context-private.h

Source group: `group-011535-56683ce26d66`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-keysyms.h`
- **Purpose:** Auto-generated key symbol constant table (`CLUTTER_KEY_*`) used across input/event code.
- **Important symbols/config:** Thousands of `#define` mappings from X11/XF86 keysyms, including aliases (`Henkan_Mode`/`Henkan`, `Greek_lamda`/`Greek_lambda`, etc.) and extended hardware/media keys.
- **Dependencies/integration:** Generated from Xorg proto headers; consumed by keyval conversion, event decoding, shortcut matching.
- **Risks/study notes:** File is generated, so manual edits are fragile. Alias duplicates share numeric values; lookup code must handle first-match/duplicate-name behavior deterministically.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-keyval.c`
- **Purpose:** Keyval utilities: case conversion and symbolic name lookup.
- **Important symbols/config:** `clutter_keyval_convert_case()`, `clutter_keyval_name()`, `clutter_keys_by_keyval` binary search (`bsearch`), UCS direct encoding check (`0x01000000` prefix).
- **Dependencies/integration:** Uses GLib Unicode casing (`g_unichar_tolower/toupper`), keysyms header, generated keyname table.
- **Risks/study notes:** Script/locale blocks are hand-coded range logic and easy to regress for edge symbols; `clutter_keyval_name()` uses static buffer (not thread-safe for concurrent callers).

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-keyval.h`
- **Purpose:** Public keyval API declaration.
- **Important symbols/config:** `clutter_keyval_convert_case()`, `clutter_keyval_name()`, include-guard policy requiring umbrella headers.
- **Dependencies/integration:** Exposes low-level key symbol helpers used by input handling and bindings.
- **Risks/study notes:** Small surface; main risk is callers assuming ownership/thread-safety of returned name strings.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-layout-manager.c`
- **Purpose:** Abstract base implementation for layout managers (size request, allocation, per-child layout metadata, change signaling).
- **Important symbols/config:** `ClutterLayoutManager` type, `layout-changed` signal, freeze/thaw mechanism via object data (`"freeze-change"`), child-meta qdata keyed by quark.
- **Dependencies/integration:** Built on GObject vfuncs and `ClutterLayoutMeta`; called by container actors to compute preferred sizes and allocate children.
- **Risks/study notes:** Varargs child property APIs can fail at runtime on type mismatch/property name errors; stale qdata meta is replaced opportunistically, so manager/container/actor identity must stay consistent.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-layout-manager.h`
- **Purpose:** Public contract for layout manager subclasses and consumers.
- **Important symbols/config:** `ClutterLayoutManagerClass` vfuncs (`get_preferred_*`, `allocate`, `get_child_meta_type`, etc.), child property/meta accessors.
- **Dependencies/integration:** Core interface layer for custom layouts (Flow/Bin/custom containers).
- **Risks/study notes:** Subclasses that omit required vfuncs get fallback warnings/zero sizes, which can hide layout bugs until runtime.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-layout-meta.c`
- **Purpose:** Abstract wrapper object carrying `(manager, container, actor)` linkage plus layout-specific properties in subclasses.
- **Important symbols/config:** Construct-only object properties, weak-pointer storage, `clutter_layout_meta_is_for()` identity check.
- **Dependencies/integration:** Instantiated by layout managers; attached to child actors as qdata.
- **Risks/study notes:** Weak pointers avoid cycles but allow references to go `NULL` if peers die; callers must tolerate disappearing links.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-layout-meta.h`
- **Purpose:** Public type/API for layout metadata objects.
- **Important symbols/config:** `ClutterLayoutMeta` derivable type; getters for manager/container/actor and identity predicate.
- **Dependencies/integration:** Used by layout manager property plumbing and subclassed meta types.
- **Risks/study notes:** API is simple; correctness depends on manager code creating/maintaining the right meta instance.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-long-press-gesture.c`
- **Purpose:** Implements long-press gesture behavior as a `ClutterPressGesture` subclass.
- **Important symbols/config:** `long_press` handler sets state to `RECOGNIZING`; `release` transitions to `COMPLETED` or `CANCELLED`.
- **Dependencies/integration:** Uses generic gesture state machine; exposed as `ClutterAction`.
- **Risks/study notes:** Behavior is state-driven and minimal; gesture timing/threshold policy is inherited from press-gesture base, not here.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-long-press-gesture.h`
- **Purpose:** Public declaration for long-press gesture type and constructor.
- **Important symbols/config:** `CLUTTER_TYPE_LONG_PRESS_GESTURE`, `clutter_long_press_gesture_new()`.
- **Dependencies/integration:** Enables attaching long-press gesture actions to actors.
- **Risks/study notes:** Low-risk header; semantics come from `.c` and parent class.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-macros.h`
- **Purpose:** Core public macro definitions for symbol visibility, deprecation, and private-field obfuscation.
- **Important symbols/config:** `CLUTTER_EXPORT`, `CLUTTER_PRIVATE_FIELD`, deprecation macros conditioned on compiler/version and `CLUTTER_DISABLE_DEPRECATION_WARNINGS`.
- **Dependencies/integration:** Included by many public headers; controls ABI visibility and warning behavior.
- **Risks/study notes:** Misconfigured compiler feature checks can silently disable deprecation warnings or alter symbol export behavior.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-main.c`
- **Purpose:** Central runtime glue: context creation, event dispatch pipeline, repaint callback scheduling, debug/diagnostic helpers.
- **Important symbols/config:** Global `ClutterCntx`; event flow (`clutter_stage_handle_event` -> queue/filter -> `clutter_stage_process_event`); repaint func list (`clutter_threads_add/remove_repaint_func`); debug flags and timestamped logging.
- **Dependencies/integration:** Ties together stage, backend, seat, accessibility, filters, and frame-loop hooks.
- **Risks/study notes:** Global singleton context limits multi-context use; repaint callbacks run in frame loop and can stall rendering if slow; event filtering path has subtle implicit-grab recovery logic.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-main.h`
- **Purpose:** Public declarations for event handling, debug flag enums, repaint hooks, and direction/debug APIs.
- **Important symbols/config:** `ClutterDebugFlag`, `ClutterDrawDebugFlag`, `ClutterPickDebugFlag`, `CLUTTER_PRIORITY_REDRAW`, repaint API prototypes.
- **Dependencies/integration:** Exposes control knobs used by diagnostics, embedding, and render scheduling.
- **Risks/study notes:** Debug flags are global and bitmask-based; mixed use in shared process can produce non-local behavior changes.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-marshal.list`
- **Purpose:** Signature list used to generate GLib signal marshaller code.
- **Important symbols/config:** Lines like `BOOLEAN:OBJECT,BOXED,DOUBLE`, `VOID:OBJECT,FLAGS,UINT`, etc.
- **Dependencies/integration:** Build-time input for marshaller generation consumed by signal definitions across Clutter.
- **Risks/study notes:** Signature drift between this list and actual signal declarations can cause runtime warnings/crashes.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-motion-controller.c`
- **Purpose:** `ClutterAction` for pointer-motion tracking within actor bounds.
- **Important symbols/config:** Emits `enter`, `motion`, `leave`; transforms stage coordinates into actor-relative coordinates; includes `ClutterSprite` in signals.
- **Dependencies/integration:** Depends on event stream, backend sprite lookup, actor meta attachment.
- **Risks/study notes:** Assumes actor/stage/context availability during events; coordinate transform failure paths are not explicitly checked here.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-motion-controller.h`
- **Purpose:** Public type and constructor for motion controller action.
- **Important symbols/config:** `CLUTTER_TYPE_MOTION_CONTROLLER`, `clutter_motion_controller_new()`.
- **Dependencies/integration:** Consumer attaches action to actors and listens to signals.
- **Risks/study notes:** API is straightforward; behavioral complexity is in event handling implementation.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-mutter.h`
- **Purpose:** Mutter-internal umbrella exposing private Clutter/Mutter APIs and helpers not meant for normal public consumption.
- **Important symbols/config:** Includes many `*-private.h`; exports internals like `clutter_create_context()`, stage-view/frame/sprite helpers, coordinate epsilon constant.
- **Dependencies/integration:** Bridge header for mutter compositor internals and Clutter private subsystems.
- **Risks/study notes:** High coupling to private ABI; changes here can ripple widely across mutter internals.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-offscreen-effect.c`
- **Purpose:** Abstract base for effects that render actor content to an offscreen framebuffer/texture, then paint the result.
- **Important symbols/config:** FBO/texture/pipeline lifecycle in private struct; vfuncs `create_texture`, `create_pipeline`, `paint_target`; pre/post-paint hooks; stage purge handling.
- **Dependencies/integration:** Uses Cogl framebuffer/pipeline/texture APIs, paint nodes, stage projection/modelview, resource scaling.
- **Risks/study notes:** Offscreen allocation failures disable effect gracefully but can be performance-sensitive; size/scale math and transform stacking are easy regression points; cache invalidation depends on dirty flags and resource-scale changes.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-offscreen-effect.h`
- **Purpose:** Public offscreen-effect class contract and helper API.
- **Important symbols/config:** Derivable type with vfuncs for texture/pipeline creation and target painting; getters for current texture/pipeline/target size.
- **Dependencies/integration:** Base for shader/deform/post-processing effect subclasses.
- **Risks/study notes:** Subclasses must respect frame-to-frame volatility of texture/pipeline objects and only use them during paint phases.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-page-turn-effect.c`
- **Purpose:** Concrete deform effect implementing page-curl/page-turn geometry.
- **Important symbols/config:** Properties `period` (0..1), `angle` (0..360), `radius`; `deform_vertex` math rotates into curl space, computes cylindrical fold and shading.
- **Dependencies/integration:** Extends `ClutterDeformEffect`, invalidates mesh on property changes.
- **Risks/study notes:** Heavy trigonometric per-vertex work can be expensive at high tessellation; visual stability depends on radius/period combinations and z displacement.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-page-turn-effect.h`
- **Purpose:** Public API for page-turn effect construction and property access.
- **Important symbols/config:** Constructor plus set/get for `period`, `angle`, `radius`.
- **Dependencies/integration:** Consumer-facing wrapper over deform-effect implementation.
- **Risks/study notes:** Property ranges enforced at runtime; invalid values are rejected via guard macros.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-paint-context-private.h`
- **Purpose:** Private paint-context helpers used by renderer internals.
- **Important symbols/config:** Internal constructor for stage views, off-stage check, base framebuffer getter, frame assignment, target color-state stack ops.
- **Dependencies/integration:** Complements public paint-context API for compositor paint pipeline internals.
- **Risks/study notes:** Private header indicates non-stable API; misuse can break framebuffer/color-state stack invariants.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-paint-context.c`
- **Purpose:** Implements `ClutterPaintContext` boxed/refcounted object managing framebuffer stack, clip regions/frusta, color-state stacks, and optional frame association.
- **Important symbols/config:** Constructors for stage-view/framebuffer modes; push/pop framebuffer and color state; `is_drawing_off_stage`; explicit `destroy` and ref/unref lifecycle.
- **Dependencies/integration:** Core plumbing passed through paint-node/effect/render code paths.
- **Risks/study notes:** Stack discipline is critical (push/pop symmetry); `destroy()` force-disposes and should be used carefully if references are shared; repeated `g_list_length()` in hot paths can be non-trivial if abused.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-paint-context.h`
- **Purpose:** Public paint-context API and paint flags.
- **Important symbols/config:** `ClutterPaintFlag` (`NO_CURSORS`, `FORCE_CURSORS`, `CLEAR`), framebuffer accessors, clip/frame/color-state APIs, autoptr cleanup macro.
- **Dependencies/integration:** Used by painting/effects code and potentially embedding/internal callers.
- **Risks/study notes:** Callers must treat context as mutable stacked state; ordering mistakes (e.g., pop without push) will trigger runtime failures.

