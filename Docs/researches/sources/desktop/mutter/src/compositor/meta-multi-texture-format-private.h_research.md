# Research: sources/desktop/mutter/src/compositor/meta-multi-texture-format-private.h

Source group: `group-011639-33db5b117d66`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/src/compositor/meta-compositor-view.h`
- Purpose: Declares `MetaCompositorView`, a `GObject` wrapper around a `ClutterStageView`, with tracking for the top `MetaWindowActor`.
- Important symbols/config: `META_TYPE_COMPOSITOR_VIEW`, `meta_compositor_view_new()`, `meta_compositor_view_update_top_window_actor()`, getters for top window actor and stage view.
- Dependencies: `glib-object`, `clutter-mutter`, `meta-window-actor`.
- Integration role: Per-view compositor bookkeeping (multi-monitor / multi-view rendering paths likely consume it).
- Risks/study notes: Header-only view here; behavior depends entirely on implementation not included in this item.

## `sources/desktop/mutter/src/compositor/meta-cullable.c`
- Purpose: Implements `MetaCullable` interface helpers for CPU-side culling to reduce overdraw.
- Important symbols/config: `G_DEFINE_INTERFACE`; core helper `cull_out_children_common()`; public recursion helpers `meta_cullable_cull_unobscured_children()` / `meta_cullable_cull_redraw_clip_children()`.
- Dependencies: Clutter actor tree iteration, `MtkRegion`, `graphene_matrix` transforms, actor effects API.
- Integration role: Central culling traversal logic used by actors implementing `MetaCullable` (e.g., surface/window actors).
- Risks/study notes: Culling is disabled for invisible/effected/non-2D-transformed actors, trading correctness for performance; transformed-region expansion may over-approximate and reduce culling efficiency.

## `sources/desktop/mutter/src/compositor/meta-cullable.h`
- Purpose: Defines `MetaCullable` interface contract.
- Important symbols/config: Vfuncs `cull_unobscured` and `cull_redraw_clip`; utility child-recursion helpers.
- Dependencies: Clutter (`ClutterActor` base), `MtkRegion`.
- Integration role: Standard interface all cull-aware compositor actors implement/use.
- Risks/study notes: Implementers must mutate regions carefully; bad region math propagates to repaint and occlusion bugs.

## `sources/desktop/mutter/src/compositor/meta-dnd-actor-private.h`
- Purpose: Declares `MetaDnDActor`, a feedback actor for drag-and-drop surface rendering.
- Important symbols/config: `meta_dnd_actor_new()`, `meta_dnd_actor_drag_finish()`.
- Dependencies: Inherits `MetaFeedbackActor`.
- Integration role: Visual DnD feedback object under compositor control.
- Risks/study notes: Private header; lifecycle semantics are defined in `.c` (not obvious from declarations alone).

## `sources/desktop/mutter/src/compositor/meta-dnd-actor.c`
- Purpose: Implements DnD visual actor creation and drag-finish behavior.
- Important symbols/config: Construct-only props `drag-origin`, `drag-start-x/y`; `DRAG_FAILED_DURATION=500ms`; success path destroys immediately, failure path animates fade/return.
- Dependencies: `MetaFeedbackActor`, `MetaSurfaceActor`, `MetaWindowActor`, Clutter easing/transition APIs.
- Integration role: Handles end-of-drag UX, including geometry-scale-aware animation back to origin.
- Risks/study notes: Assumes first child is a `MetaSurfaceActor` (guarded by `g_return_if_fail`); if transition lookup by `"opacity"` fails unexpectedly, completion cleanup hookup could break.

## `sources/desktop/mutter/src/compositor/meta-dnd-private.h`
- Purpose: Private constructor declaration for `MetaDnd`.
- Important symbols/config: `meta_dnd_new(MetaBackend*)`.
- Dependencies: backend type definitions + public `meta-dnd.h`.
- Integration role: Backend-owned DnD state object instantiation.
- Risks/study notes: Thin API surface; semantics are in implementation.

## `sources/desktop/mutter/src/compositor/meta-dnd.c`
- Purpose: Implements backend DnD state/signals, especially Wayland modal interaction.
- Important symbols/config: Signals `dnd-enter`, `dnd-position-change(int,int)`, `dnd-leave`; private flag `dnd_during_modal`.
- Dependencies: compositor/display/context chain, backend DnD getter, Wayland data device/grab state, Clutter events.
- Integration role: Bridges Wayland grab/motion + modal transitions into compositor-level DnD notifications.
- Risks/study notes: Coordinates are cast float→int (precision loss by design); modal state handling depends on accurate begin/end modal pairing.

## `sources/desktop/mutter/src/compositor/meta-feedback-actor-private.h`
- Purpose: Declares `MetaFeedbackActor` base class for pointer/interaction feedback visuals.
- Important symbols/config: Anchor API, logical-position API, geometry-scale API.
- Dependencies: Clutter actor base, compositor types.
- Integration role: Shared transform/placement utility base for DnD and similar feedback actors.
- Risks/study notes: API implies separate “anchor” and “position” model; consumers must keep geometry scale in sync.

## `sources/desktop/mutter/src/compositor/meta-feedback-actor.c`
- Purpose: Implements feedback actor lifecycle and anchor/scale-aware positioning.
- Important symbols/config: Construct-only `compositor` property; auto-add to compositor feedback group in `constructed`; unredirect disable/enable pair.
- Dependencies: compositor private APIs (`get_feedback_group`, unredirect toggles), Clutter transforms.
- Integration role: Ensures feedback actors render in dedicated group and control compositor unredirect behavior during overlays.
- Risks/study notes: `set_property` reads `anchor-x/y` via `g_value_get_int` while properties are float; likely truncation/type bug path if set via GObject properties.

## `sources/desktop/mutter/src/compositor/meta-later-private.h`
- Purpose: Private constructor declaration for `MetaLaters`.
- Important symbols/config: `meta_laters_new(MetaCompositor*)`.
- Dependencies: compositor type defs.
- Integration role: Internal scheduling subsystem bootstrap.
- Risks/study notes: No behavioral detail in header.

## `sources/desktop/mutter/src/compositor/meta-later.c`
- Purpose: Implements deferred callback scheduler with multiple compositor phases (`MetaLaterType`).
- Important symbols/config: `MetaLater` refcounted entries, per-phase GSLists, `before-update` stage hook, `meta_laters_add/remove`.
- Dependencies: Clutter stage update loop, GLib main loop idle sources, COGL tracing macros.
- Integration role: Ordered execution of compositor tasks at specific frame lifecycle points.
- Risks/study notes: Dual scheduling model (frame-driven vs idle) is subtle; callbacks returning `FALSE` self-remove; misuse can create persistent per-frame work.

## `sources/desktop/mutter/src/compositor/meta-module.c`
- Purpose: Dynamic plugin module loader as a `GTypeModule`.
- Important symbols/config: `path` construct-only property; expects symbol `meta_plugin_register_type`; stores resolved plugin `GType`.
- Dependencies: `gmodule`, GType module system.
- Integration role: Loads `.so` plugin and registers concrete `MetaPlugin` subclass type.
- Risks/study notes: Hard failure path delegated to caller; symbol contract is strict (broken plugin warning if missing).

## `sources/desktop/mutter/src/compositor/meta-module.h`
- Purpose: Public type declaration for `MetaModule`.
- Important symbols/config: `meta_module_get_plugin_type()`.
- Dependencies: GLib object/type module.
- Integration role: Exposes plugin-type retrieval after load.
- Risks/study notes: Minimal wrapper; lifecycle/use managed by plugin manager.

## `sources/desktop/mutter/src/compositor/meta-multi-texture-format-private.h`
- Purpose: Declares format metadata and shader-snippet factory API for multi-plane textures.
- Important symbols/config: `MetaMultiTextureFormatInfo` (`n_planes`, per-plane subformat/index/subsampling), `meta_multi_texture_format_get_snippet()`.
- Dependencies: Cogl, public multi-texture enums.
- Integration role: Central format-to-sampling/convert mapping used by rendering pipeline assembly.
- Risks/study notes: Table-indexed enum coupling is critical; enum/table drift would break sampling correctness.

## `sources/desktop/mutter/src/compositor/meta-multi-texture-format.c`
- Purpose: Implements format tables and GLSL snippet composition for sampling + YUV→RGB + alpha mode.
- Important symbols/config: `multi_format_table`, `coeffs_table`, `premult_table`, `perfect_hash()` + snippet cache (`GHashTable`).
- Dependencies: Cogl snippets/pipelines, GLib strings/hash tables.
- Integration role: Generates reusable fragment shader snippets per `(format, coeffs, alpha_mode)` for `MetaMultiTexture` consumers.
- Risks/study notes: `coeffs_identity_limited_shader` string appears to have unbalanced parentheses in three lines; if executed, shader compile would fail. Static cache lifetime is process-long (intentional).

## `sources/desktop/mutter/src/compositor/meta-multi-texture.c`
- Purpose: `MetaMultiTexture` object managing one or more `CoglTexture` planes.
- Important symbols/config: constructors `meta_multi_texture_new[_simple]`, plane accessors, dimension helpers, debug `to_string`, `meta_multi_texture_add_pipeline_sampling()`.
- Dependencies: Cogl textures, format/snippet helper module, enum introspection.
- Integration role: Uniform abstraction for simple RGB and multi-plane YUV/etc textures across compositor rendering paths.
- Risks/study notes: `meta_multi_texture_new()` trusts caller-owned plane array consistency (`format` vs `n_planes` not validated here).

## `sources/desktop/mutter/src/compositor/meta-plugin-manager.c`
- Purpose: Runtime plugin orchestration for compositor effects and UI hooks.
- Important symbols/config: global `plugin_type`; state machine (`STARTING/RUNNING/STOPPING`); dispatch methods for minimize/map/destroy/size/workspace/tile/menu/dialog/pointer.
- Dependencies: `MetaModule` loader, `MetaPlugin` vfuncs, monitor-manager/context signals, compositor/window actor APIs.
- Integration role: Mediates compositor events into plugin callbacks while enforcing lifecycle gating and cleanup semantics.
- Risks/study notes: `meta_plugin_manager_load()` exits process on load failure; plugin code quality directly impacts compositor behavior.

## `sources/desktop/mutter/src/compositor/meta-plugin-manager.h`
- Purpose: Public manager API for plugin loading and event dispatch.
- Important symbols/config: `MetaPluginEffect` enum; creation/start/event and utility entrypoints.
- Dependencies: meta plugin/window/core types.
- Integration role: Contract between compositor core and plugin manager.
- Risks/study notes: Some functions exported for tests; callers must honor which events expect completion callbacks.

## `sources/desktop/mutter/src/compositor/meta-plugin.c`
- Purpose: Implements `MetaPlugin` base helpers and completion signaling back into compositor.
- Important symbols/config: completion helpers (`*_completed`), `_meta_plugin_set_compositor()`, display accessor, display-change confirmation.
- Dependencies: compositor/backend/monitor manager internals, window actor effect completion.
- Integration role: Shared glue so plugin subclasses call standardized completion paths.
- Risks/study notes: Private compositor pointer must be set by manager before plugin operations; missing completion calls in plugins can stall effect workflows.

## `sources/desktop/mutter/src/compositor/meta-shaped-texture-private.h`
- Purpose: Private API for `MetaShapedTexture`, a transform/crop/mask aware texture content object.
- Important symbols/config: setters for texture, color state, transforms, viewport crop/scale, clip/opaque regions, buffer scale, color representation; query/update helpers.
- Dependencies: monitor transforms, multi-texture formats, Cogl snippet, regions.
- Integration role: Core rendering primitive used by `MetaSurfaceActor`.
- Risks/study notes: Large mutable state surface; ordering of setter calls can impact size/pipeline invalidation behavior.

## `sources/desktop/mutter/src/compositor/meta-shaped-texture.c`
- Purpose: Implements complex texture content painting: multi-plane sampling, color conversion, clipping, opaque-region split rendering, mipmap usage, transforms.
- Important symbols/config: pipeline cache slots, `size-changed` signal, viewport/transform state, `do_paint_content()`, offscreen-readback heuristics, mipmap integration.
- Dependencies: Clutter content/pipeline cache, Cogl pipelines/snippets/framebuffers, `MetaTextureMipmap`, `MetaMultiTexture`, MTK geometry/regions.
- Integration role: High-impact rendering path for client surfaces, balancing quality/perf and correctness across transforms/scales/color spaces.
- Risks/study notes: `get_property` for `PROP_COLOR_STATE` returns `clutter_context` instead of `color_state` (likely bug); many invalidation paths require strict consistency or stale pipeline/size artifacts can appear.

## `sources/desktop/mutter/src/compositor/meta-surface-actor-wayland.c`
- Purpose: Wayland-specific `MetaSurfaceActor` subclass behavior (damage, opacity, transforms, cursor sprite mapping, primary-view decision).
- Important symbols/config: `meta_surface_actor_wayland_is_view_primary()`, transform snapping to monitor scale, weak-ref surface lifetime handling.
- Dependencies: Wayland surface/compositor types, window actor state, logical monitor scale, shaped texture.
- Integration role: Adapts generic surface actor to Wayland protocol semantics and multi-view output routing.
- Risks/study notes: Primary-view heuristic combines obscuration, stream/clone state, and view priority; edge cases may affect capture/scanout decisions.

## `sources/desktop/mutter/src/compositor/meta-surface-actor-wayland.h`
- Purpose: Type/API declarations for Wayland surface actor.
- Important symbols/config: constructor, surface getter, `is_view_primary`.
- Dependencies: Wayland and monitor/private compositor headers.
- Integration role: External entry points for Wayland compositor code to instantiate/query actors.
- Risks/study notes: Public surface pointer access assumes caller handles disposed/null cases.

## `sources/desktop/mutter/src/compositor/meta-surface-actor.c`
- Purpose: Abstract actor for drawable client surface with culling, input region picking, damage handling, freeze/thaw support.
- Important symbols/config: properties `is-obscured`/`is-frozen`; signals `repaint-scheduled`, `update-scheduled`, `size-changed`; cullable interface implementation.
- Dependencies: Clutter actor/content, `MetaShapedTexture`, `MetaCullable`, MTK regions/rectangles.
- Integration role: Core bridge between compositor scene graph and shaped texture rendering/update logic.
- Risks/study notes: Freeze path intentionally defers damage and may still race against zero-copy paths (commented in code); obscuration math depends on transform/region correctness.

## `sources/desktop/mutter/src/compositor/meta-surface-actor.h`
- Purpose: Public abstract API for surface actors.
- Important symbols/config: virtuals `process_damage`/`is_opaque`; region setters/getters; obscuration and freeze APIs.
- Dependencies: backend/meta shaped texture/window types.
- Integration role: Common contract for protocol-specific surface actor subclasses.
- Risks/study notes: Callers should prefer provided APIs over directly touching content/regions to preserve invariants.

## `sources/desktop/mutter/src/compositor/meta-texture-mipmap.c`
- Purpose: Manual mipmap manager that renders downscaled texture tower level into offscreen texture.
- Important symbols/config: `MetaTextureMipmap` with `base_texture`, cached mipmap texture/fb/pipeline, invalidation flags, coeffs handling.
- Dependencies: Cogl texture/offscreen/framebuffer/pipeline, multi-texture sampling snippets.
- Integration role: Used by shaped texture when downscaling strongly to reduce aliasing without relying on driver-side TFP mipmap behavior.
- Risks/study notes: Only creates half-resolution top of tower (memory optimization); pipeline recreation tied to texture size and invalidation flags.

## `sources/desktop/mutter/src/compositor/meta-texture-mipmap.h`
- Purpose: API declarations for mipmap helper.
- Important symbols/config: create/free, set base texture/coeffs, invalidate/clear, get paint texture.
- Dependencies: Clutter/Cogl and `MetaMultiTexture`.
- Integration role: Utility consumed by rendering components needing mipmapped sampling.
- Risks/study notes: Caller must manage lifetime and call invalidation when source content changes.

## `sources/desktop/mutter/src/compositor/meta-window-actor-private.h`
- Purpose: Private class/vfunc contract for `MetaWindowActor`.
- Important symbols/config: vfuncs for frame lifecycle, surface assignment, freezing, geometry sync, scanout candidate, single-surface query; helpers for effects and region updates.
- Dependencies: plugin manager effect enums, surface actor types.
- Integration role: Internal extension points for backend/protocol-specific window actor implementations.
- Risks/study notes: Many compositor invariants are enforced through these hooks; subclass omissions can silently disable features.

## `sources/desktop/mutter/src/compositor/meta-window-actor-wayland.c`
- Purpose: Wayland `MetaWindowActor` implementation with subsurface tree management, culling, geometry sync, fullscreen background handling, scanout candidate selection.
- Important symbols/config: `MetaSurfaceContainerActorWayland`; `meta_window_actor_wayland_rebuild_surface_tree()`; `maybe_configure_black_background()`; `get_scanout_candidate()`.
- Dependencies: Wayland surface tree/roles/buffers, single-pixel buffer checks, cullable interface, logical monitor scaling, window actor core.
- Integration role: Owns Wayland window composition subtree and protocol-specific rendering/scanout decisions.
- Risks/study notes: Several vfuncs are currently no-op (`frame_complete`, `before_paint`, etc.); scanout heuristics are strict and can reject candidates if any geometry/opacity constraint fails.

## `sources/desktop/mutter/src/compositor/meta-window-actor-wayland.h`
- Purpose: Type declarations for Wayland window actor and its surface container actor.
- Important symbols/config: `meta_window_actor_wayland_rebuild_surface_tree()`.
- Dependencies: private window actor interface.
- Integration role: Minimal public-private bridge for Wayland compositor code.
- Risks/study notes: Surface tree rebuild is a key maintenance operation after role/subsurface changes; missing calls can desync scene graph.

