# Research: sources/desktop/mutter/clutter/clutter/clutter-color-state-private.h

Source group: `group-011530-446daff8737b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/mutter/clutter/clutter/clutter-color-state-params.c`
- **Purpose:** Concrete `ClutterColorState` implementation carrying colorimetry (colorspace/primaries), transfer function (EOTF), and luminance metadata; builds both CPU and GLSL color transforms.
- **Important symbols/config:** `ClutterColorStateParams`; EOTF handlers (`clutter_eotf_apply*`); default luminance presets (`sdr_default_luminance`, `pq_default_luminance`); transform key bits (`get_eotf_key`, `needs_tone_mapping`, `needs_lum_mapping`); shader uniforms (`gamma_exp`, `color_transformation_matrix`, tone-mapping uniforms).
- **Dependencies:** GLib/GObject, Graphene matrices/vectors, Cogl pipeline uniforms/snippets, `clutter-color-state-private.h` snippet/key helpers, `ClutterContext`.
- **Integration role:** Supplies vfuncs for snippet generation, uniform updates, equality/mapping checks, XYZ conversion, required framebuffer format, and blending-state derivation; also provides CICP-to-state constructor.
- **Risks / study notes:** Precision thresholds are approximate (`0.0001`, `0.1` ratio eps); several “Unhandled …” paths warn/assert; tone mapping currently disabled for HDR target mastering headroom case; PQ and adaptation math is complex and should be validated with test vectors when modified.

### `sources/desktop/mutter/clutter/clutter/clutter-color-state-params.h`
- **Purpose:** Public API/types for parameterized color state objects.
- **Important symbols/config:** enums for colorspace/transfer/luminance/CICP; structs `ClutterPrimaries`, `ClutterColorimetry`, `ClutterEOTF`, `ClutterLuminance`, `ClutterCicp`; constructors (`_new`, `_new_full`, `_new_from_primitives`, `_new_from_cicp`).
- **Dependencies:** `clutter-color-state.h`, GLib type system.
- **Integration role:** Contract used by actors/pipelines and external callers to create/query color states.
- **Risks / study notes:** Bitfield-based tagged unions require correct `type` setting before reading union members.

### `sources/desktop/mutter/clutter/clutter/clutter-color-state-private.h`
- **Purpose:** Internal interfaces for color-transform keying and shader snippet assembly.
- **Important symbols/config:** `ClutterColorTransformKey` bit layout (eotf/luminance/color/tone/3D LUT/opaque); `ClutterColorOpSnippet`; internal helper prototypes.
- **Dependencies:** `clutter-color-state.h`, Cogl pipeline/GString types.
- **Integration role:** Shared bridge between generic color-state logic and specific implementations (`params` and 3D LUT path).
- **Risks / study notes:** Key bit schema must stay stable with hash/equality logic or snippet cache correctness breaks.

### `sources/desktop/mutter/clutter/clutter/clutter-color-state.c`
- **Purpose:** Base class orchestration for color-state transforms, snippet caching, uniform updates, and cross-type fallback via 3D LUT.
- **Important symbols/config:** `clutter_color_transform_key_hash/equal`; `clutter_color_state_add_pipeline_transform`; 3D LUT generation (`lut_size=33`, tetrahedral GLSL sampler, layer index 10).
- **Dependencies:** `ClutterColorManager`, `ClutterContext`, Cogl snippets/textures/pipelines, half-float support.
- **Integration role:** Central runtime path used when mapping content between source and target color states during rendering.
- **Risks / study notes:** Cross-type transforms can be expensive (CPU LUT build + texture upload); fallback to 8-bit LUT if half-float unsupported reduces precision.

### `sources/desktop/mutter/clutter/clutter/clutter-color-state.h`
- **Purpose:** Public base class definition and transform API for color states.
- **Important symbols/config:** `ClutterColorStateClass` vfuncs (transform key/snippet/uniforms/XYZ conversion/equality/format/blending); `CLUTTER_COLOR_STATE_TRANSFORM_OPAQUE`.
- **Dependencies:** Clutter core types and Cogl.
- **Integration role:** Extensibility point for color-management backends.
- **Risks / study notes:** Subclasses must implement vfunc contract consistently with pipeline and CPU transform semantics.

### `sources/desktop/mutter/clutter/clutter/clutter-colorize-effect.c`
- **Purpose:** Offscreen fragment effect that recolors actor output with a tint multiplied by grayscale luminance.
- **Important symbols/config:** GLSL uses NTSC weights `(0.299,0.587,0.114)`; property `tint`; cached class `base_pipeline`.
- **Dependencies:** `ClutterOffscreenEffect`, Cogl pipeline/snippets.
- **Integration role:** Reusable visual effect attachable to actors.
- **Risks / study notes:** Operates in current render color space without explicit linearization, so perceptual result may vary by pipeline color handling.

### `sources/desktop/mutter/clutter/clutter/clutter-colorize-effect.h`
- **Purpose:** Public type/API for colorize effect.
- **Important symbols/config:** `ClutterColorizeEffectClass` with shared `base_pipeline`; `new/set_tint/get_tint`.
- **Dependencies:** `ClutterEffect`, `ClutterOffscreenEffect`, `CoglColor`.
- **Integration role:** User-facing interface for color tint effects.
- **Risks / study notes:** Class-level `base_pipeline` implies shared shader template across instances.

### `sources/desktop/mutter/clutter/clutter/clutter-constraint-private.h`
- **Purpose:** Internal declaration for allocation-update helper.
- **Important symbols/config:** `clutter_constraint_update_allocation(...)`.
- **Dependencies:** `clutter-constraint.h`.
- **Integration role:** Used by actor layout internals when applying constraints.
- **Risks / study notes:** None beyond caller ordering/loop hazards handled at higher level.

### `sources/desktop/mutter/clutter/clutter/clutter-constraint.c`
- **Purpose:** Abstract base implementation for actor constraints.
- **Important symbols/config:** vfunc defaults (`update_allocation`, `update_preferred_size`); relayout trigger in overridden `set_enabled`.
- **Dependencies:** `ClutterActorMeta`, `ClutterActor`, actor box comparison.
- **Integration role:** Framework for concrete constraints (align/bind/snap etc.) to alter allocation/preferred size.
- **Risks / study notes:** No loop/conflict detection; competing constraints remain undefined behavior.

### `sources/desktop/mutter/clutter/clutter/clutter-constraint.h`
- **Purpose:** Public API for constraint base class and actor constraint management methods.
- **Important symbols/config:** `ClutterConstraintClass` vfuncs; actor APIs (`add/remove/get/clear constraints`).
- **Dependencies:** `clutter-actor-meta.h`.
- **Integration role:** Declares contract for custom constraint subclasses and actor integration.
- **Risks / study notes:** Subclasses should queue relayout when param changes affect allocation.

### `sources/desktop/mutter/clutter/clutter/clutter-content-private.h`
- **Purpose:** Internal hooks for content attach/detach/paint lifecycle.
- **Important symbols/config:** `_clutter_content_attached`, `_detached`, `_paint_content`.
- **Dependencies:** `clutter-content.h`.
- **Integration role:** Actor internals call these when content association changes and during paint.
- **Risks / study notes:** Private API; misuse can desync actor↔content bookkeeping.

### `sources/desktop/mutter/clutter/clutter/clutter-content.c`
- **Purpose:** Implements `ClutterContent` interface defaults plus attachment tracking and invalidation propagation.
- **Important symbols/config:** quark-backed `GHashTable` of attached actors; signals `attached`/`detached`; `invalidate` queues redraw; `invalidate_size` queues relayout for `CLUTTER_REQUEST_CONTENT_SIZE`.
- **Dependencies:** Clutter actor internals, GLib signals/qdata/hash tables.
- **Integration role:** Shared behavior for all content providers (image/canvas/custom).
- **Risks / study notes:** Lifetime assumptions rely on attach/detach correctness; missed detach could retain stale actor pointers.

### `sources/desktop/mutter/clutter/clutter/clutter-content.h`
- **Purpose:** Public `ClutterContent` interface API.
- **Important symbols/config:** interface vfuncs `get_preferred_size`, `paint_content`, `attached/detached`, `invalidate`, `invalidate_size`.
- **Dependencies:** Clutter core types.
- **Integration role:** Contract for content implementations drawn by actors.
- **Risks / study notes:** Implementations should keep paint and invalidation behavior coherent to avoid unnecessary redraw/relayout.

### `sources/desktop/mutter/clutter/clutter/clutter-context-private.h`
- **Purpose:** Private struct layout and internal getters for `ClutterContext`.
- **Important symbols/config:** fields for backend, stage manager, event queue/filters, repaint funcs, settings, FPS flag; optional Pango font state under `HAVE_FONTS`.
- **Dependencies:** backend/stage-manager/settings internals, optional Pango.
- **Integration role:** Internal shared state hub for runtime.
- **Risks / study notes:** Not ABI-stable; compile-time feature flags (`HAVE_FONTS`) change struct contents.

### `sources/desktop/mutter/clutter/clutter/clutter-context.c`
- **Purpose:** Creates/destroys global runtime context; initializes backend, color manager, pipeline cache, debug flags, accessibility, text direction.
- **Important symbols/config:** env parsing (`CLUTTER_DEBUG`, `CLUTTER_PICK`, `CLUTTER_PAINT`, `CLUTTER_SHOW_FPS`, `CLUTTER_DISABLE_ACCESSIBILITY`, `CLUTTER_TEXT_DIRECTION`); `clutter_context_new`; getters for backend/settings/color manager/pipeline cache.
- **Dependencies:** backend creation, paint-node type init, accessibility, optional Pango/HarfBuzz.
- **Integration role:** Core bootstrap object for almost all Clutter subsystems.
- **Risks / study notes:** Initialization order is critical; debug flags intentionally alter rendering behavior (e.g., clipped redraw/culling toggles).

### `sources/desktop/mutter/clutter/clutter/clutter-context.h`
- **Purpose:** Public context type and key accessors.
- **Important symbols/config:** `ClutterBackendConstructor`; `clutter_context_new/destroy`; getters for backend/pipeline cache/color manager/settings/text direction.
- **Dependencies:** backend/settings headers.
- **Integration role:** Entry point for embedding/initializing Clutter runtime.
- **Risks / study notes:** Some APIs marked `(skip)` indicate introspection/internal orientation.

### `sources/desktop/mutter/clutter/clutter/clutter-cursor-private.h`
- **Purpose:** Internal cursor control API beyond public class vfuncs.
- **Important symbols/config:** prepare/invalidate/realize; texture scale/transform; viewport src/dst overrides; animation frame helpers; color-state getter; texture-changed emitter.
- **Dependencies:** `ClutterCursor`, Cogl texture, Graphene rect, monitor transform enum.
- **Integration role:** Backend/compositor cursor pipeline control.
- **Risks / study notes:** Correct invalidation/emission sequencing needed to avoid stale cursor textures.

### `sources/desktop/mutter/clutter/clutter/clutter-cursor.c`
- **Purpose:** Abstract cursor base implementation with shared state (scale, transform, viewport crop/scale, hotspot, optional color state).
- **Important symbols/config:** construct-only writable `color-state` property; `texture-changed` signal; delegated vfuncs (`get_texture`, `realize_texture`, animation hooks).
- **Dependencies:** GObject private data, Cogl, color-state type.
- **Integration role:** Common cursor object used by concrete cursor implementations.
- **Risks / study notes:** Many operations no-op unless subclass vfuncs implemented; precision compares use `FLT_EPSILON`.

### `sources/desktop/mutter/clutter/clutter/clutter-cursor.h`
- **Purpose:** Public abstract cursor class declaration.
- **Important symbols/config:** `ClutterCursorClass` vfunc set for texture supply/invalidation/animation/frame prep.
- **Dependencies:** Clutter types, Cogl.
- **Integration role:** API contract for backend-specific cursor implementations.
- **Risks / study notes:** Missing vfuncs in subclass can lead to unimplemented behavior at runtime.

### `sources/desktop/mutter/clutter/clutter/clutter-damage-history.c`
- **Purpose:** Ring buffer of past damage regions for buffer-age based partial redraw.
- **Important symbols/config:** fixed history length `0x10`; index stepping via bitmask (`length` power-of-two assumption); `record/step/lookup/is_age_valid`.
- **Dependencies:** `MtkRegion` copy/ref/unref.
- **Integration role:** Helps compute accumulated damage for swapchain buffer age workflows.
- **Risks / study notes:** `step_damage_index` depends on power-of-two length; changing length without adjusting logic breaks wraparound.

### `sources/desktop/mutter/clutter/clutter/clutter-damage-history.h`
- **Purpose:** Public API for damage history utility.
- **Important symbols/config:** opaque `ClutterDamageHistory`; lifecycle and query/update functions.
- **Dependencies:** GLib, MTK region API.
- **Integration role:** Exposes damage tracking to rendering components.
- **Risks / study notes:** Caller must call `step` per frame to keep age semantics meaningful.

### `sources/desktop/mutter/clutter/clutter/clutter-debug.h`
- **Purpose:** Debug logging macros/flags declarations for Clutter subsystems.
- **Important symbols/config:** `CLUTTER_NOTE(type, ...)`; global flags (`clutter_debug_flags`, `clutter_pick_debug_flags`, `clutter_paint_debug_flags`).
- **Dependencies:** GLib, `clutter-main.h`.
- **Integration role:** Lightweight conditional debug tracing across codebase.
- **Risks / study notes:** Macro behavior differs for GNU varargs vs fallback branch; debug logging cost gated by flag checks.

### `sources/desktop/mutter/clutter/clutter/clutter-deform-effect.c`
- **Purpose:** Abstract offscreen effect framework for mesh-based geometry deformation.
- **Important symbols/config:** default tiling `32x32`; dynamic VBO (`ClutterVertexP3T2C4`); triangle-strip index generation; optional back-face pipeline and debug line primitive.
- **Dependencies:** Cogl buffers/attributes/primitives/pipelines, Clutter offscreen paint nodes, actor allocation notifications.
- **Integration role:** Base class for wave/page-curl-like effects by overriding `deform_vertex`.
- **Risks / study notes:** High tile counts increase CPU/GPU cost; remaps/reuploads vertex data when dirty; subclass must provide stable deformation math.

### `sources/desktop/mutter/clutter/clutter/clutter-deform-effect.h`
- **Purpose:** Public API for deform effect base class.
- **Important symbols/config:** `ClutterTextureVertex`; vfunc `deform_vertex`; APIs for back pipeline, tile counts, invalidation.
- **Dependencies:** Cogl, `ClutterOffscreenEffect`.
- **Integration role:** Extension API for custom geometry effects.
- **Risks / study notes:** `deform_vertex` is required in practice; default implementation only warns.

### `sources/desktop/mutter/clutter/clutter/clutter-desaturate-effect.c`
- **Purpose:** Offscreen fragment effect that mixes color toward grayscale by factor.
- **Important symbols/config:** GLSL helper `desaturate`; property `factor` in `[0,1]`; shared class `base_pipeline`; uniform update path.
- **Dependencies:** `ClutterOffscreenEffect`, Cogl.
- **Integration role:** Standard visual effect for dimming/deemphasizing actors.
- **Risks / study notes:** Similar to colorize, grayscale in shader-space may not be perceptually uniform if pipeline color space differs from assumed gamma.

### `sources/desktop/mutter/clutter/clutter/clutter-desaturate-effect.h`
- **Purpose:** Public type/API for desaturate effect.
- **Important symbols/config:** class contains shared `base_pipeline`; `new`, `set_factor`, `get_factor`.
- **Dependencies:** `ClutterEffect`, `ClutterOffscreenEffect`.
- **Integration role:** Consumer API for configurable desaturation.
- **Risks / study notes:** Factor validation is strict; callers should clamp before setting.

### `sources/desktop/mutter/clutter/clutter/clutter-easing.c`
- **Purpose:** Implements easing functions and maps `ClutterAnimationMode` to easing callbacks/names.
- **Important symbols/config:** broad easing set (linear, quad..bounce, elastic, steps, cubic-bezier); `_clutter_animation_modes` lookup table; `clutter_easing_for_mode`.
- **Dependencies:** math library, GLib constants/asserts, animation mode enums.
- **Integration role:** Core interpolation backend for Clutter animations/transitions.
- **Risks / study notes:** Table assumes enum ordering/index identity (`g_assert` checks); cubic-bezier `t_for_x` uses fixed-iteration binary search (deterministic but approximate).

