# Research: sources/desktop/mutter/src/compositor/meta-background-content-private.h

Source group: `group-011638-5998a959e48d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/mutter/src/compositor/README`
- Purpose: Documents compositor actor model: `MetaWindowActor` (window shell), `MetaSurfaceActor` (client surface), `MetaShapedTexture` (drawable content/shape).
- Important symbols/config: Client/session pairing rules (`MetaWindowActorX11` vs `MetaWindowActorWayland`, `MetaSurfaceActorX11` vs `MetaSurfaceActorWayland`), subsurface recursion model, `MUTTER_DISABLE_MIPMAPS`.
- Dependencies: Conceptually depends on X11/Wayland client types and compositor backend choice.
- Integration role: Serves as architecture map for how window/content/shape and subsurfaces are represented in scene graph.
- Risks: Easy to misread XWayland note (X11 client actor backed by Wayland surface actor) and create wrong assumptions in call sites.
- Study notes: Treat window actor type and surface actor type as orthogonal axes (client protocol vs rendering backend).

## FILE: `sources/desktop/mutter/src/compositor/clutter-utils.c`
- Purpose: Detects whether current paint transform is effectively integer-translation/no-scale/no-rotation, enabling pixel-aligned rendering decisions.
- Important symbols/config: `MetaTransforms`, `meta_actor_vertices_are_untransformed()`, `meta_actor_painting_untransformed()`, fixed-point tolerance via `FIXED_SHIFT=8`.
- Dependencies: Cogl framebuffer matrices/viewport, Graphene math types.
- Integration role: Used by rendering code (notably background/content paths) to choose filter quality (`NEAREST` vs mipmapped linear).
- Risks: Assumes pixel-grid alignment and non-rotated/no-scale geometry; preconditions like non-zero sample width/height matter for meaningful scale outputs.
- Study notes: The fixed-point rounding rule is strict by design; small transform drift can flip behavior.

## FILE: `sources/desktop/mutter/src/compositor/clutter-utils.h`
- Purpose: Public compositor-local declarations for transform detection helpers.
- Important symbols/config: `MetaTransforms` struct and two helper APIs.
- Dependencies: `clutter/clutter.h` for Cogl/Graphene types.
- Integration role: Shared contract used by paint code to query transform class.
- Risks: Header signature names (`sample_widthf`/`sample_heightf`) differ from implementation integer usage; mostly cosmetic but can confuse readers.
- Study notes: `out_transforms` is optional; callers can use boolean-only fast path.

## FILE: `sources/desktop/mutter/src/compositor/cogl-utils.c`
- Purpose: Utility constructors for Cogl pipelines/textures with compositor-friendly defaults.
- Important symbols/config: `meta_create_texture_pipeline()` template-copy strategy; `meta_create_texture()` with `META_TEXTURE_ALLOW_SLICING`.
- Dependencies: Cogl context/texture APIs, GLib error handling.
- Integration role: Centralized texture/pipeline creation reused by background and other compositor rendering code.
- Risks: Sliced texture fallback helps allocation limits but can break GLSL assumptions/perf; noted in comments.
- Study notes: Pipeline template ancestry is an intentional shader-cache optimization.

## FILE: `sources/desktop/mutter/src/compositor/cogl-utils.h`
- Purpose: Exposes Cogl utility APIs and `MetaTextureFlags`.
- Important symbols/config: `META_TEXTURE_ALLOW_SLICING`, `meta_create_texture_pipeline()`, `meta_create_texture()`.
- Dependencies: `cogl/cogl.h`.
- Integration role: Shared low-level rendering helper interface for compositor modules.
- Risks: Flag enum starts at `1 << 1` (not `1 << 0`); harmless but worth noticing for bitmask expectations.
- Study notes: Texture component choice is caller-owned and impacts alpha/compositing behavior downstream.

## FILE: `sources/desktop/mutter/src/compositor/compositor-private.h`
- Purpose: Internal compositor class contract and cross-module private API.
- Important symbols/config: `MetaCompositorClass` vfuncs (`manage`, paint hooks, view creation, time mapping), `META_SYNC_DELAY`, mapping enums, many control helpers.
- Dependencies: Backend/display/window actor/plugin/drag subsystems plus Graphene/Clutter.
- Integration role: Core internal boundary between abstract compositor and concrete subclasses (`server`, `native`).
- Risks: Wide API surface makes lifecycle/order assumptions critical; misuse of manage/unmanage or destroy paths can leak signal handlers/state.
- Study notes: `meta_translate_to_high_res_xserver_time()` is inline time-wrap helper preserving microseconds while clamping X server clock domain.

## FILE: `sources/desktop/mutter/src/compositor/compositor.c`
- Purpose: Main implementation of `MetaCompositor` lifecycle, window actor management, paint loop hooks, stacking, plugin delegation, drag/flash/a11y helpers.
- Important symbols/config: `MetaCompositorPrivate`, group actors (`window_group`, `top_window_group`, `feedback_group`), `switch_workspace_in_progress`, `disable_unredirect_count`, `top_window_actor`.
- Dependencies: Clutter stage/frame signals, Cogl reset status, plugin manager, window actor classes (Wayland/X11), backend/display/workspace.
- Integration role: Orchestrates scene graph and frame callbacks; bridge between core window state and rendered actor state.
- Risks: Stacking synchronization is complex (hidden/unmanaging/effects), easy source of ordering regressions; multiple signal hookups require strict dispose cleanup; unredirect counter underflow guarded but still warns.
- Study notes: Per-view top-window tracking is deferred via `needs_update_top_window_actors`; workspace switch completion gates visibility/stacks.

## FILE: `sources/desktop/mutter/src/compositor/edge-resistance.c`
- Purpose: Implements drag move/resize resistance and snapping against window/monitor/screen edges.
- Important symbols/config: `MetaEdgeResistanceData` cached on `MetaWindowDrag` qdata; thresholds (e.g. 16px window, 32px monitor/screen toward-edge); flags for snap/keyboard/windows.
- Dependencies: Window stack/workspace geometry, rectangle/edge utility helpers, compositor drag state.
- Integration role: Motion constraint layer used during interactive window operations.
- Risks: Algorithm/path is intricate; edge index helpers intentionally return out-of-range sentinels; many magic constants impact UX and can regress behavior subtly.
- Study notes: Cache is per-drag session and must be cleaned (`meta_window_drag_edge_resistance_cleanup`) to avoid stale edge data between drags.

## FILE: `sources/desktop/mutter/src/compositor/edge-resistance.h`
- Purpose: Declares move/resize edge resistance APIs for drag operations.
- Important symbols/config: `meta_window_drag_edge_resistance_for_move()`, `_for_resize()`, `_cleanup()`.
- Dependencies: `MetaWindowDrag`, window-private enums/flags.
- Integration role: Thin public interface for drag logic to apply resistance/snapping.
- Risks: Call-order contract is implicit: edge data must exist/cleanup must be paired with drag lifecycle.
- Study notes: Flags drive behavior mode; same API supports keyboard and pointer semantics.

## FILE: `sources/desktop/mutter/src/compositor/meta-background-actor.c`
- Purpose: `ClutterActor` wrapper for per-monitor background content with culling support.
- Important symbols/config: Construct-only properties `meta-display` and `monitor`; lazy `maybe_create_content()`; reacts to `notify::background` for color-state sync.
- Dependencies: `MetaBackgroundContent`, `MetaBackground`, `MetaCullable`.
- Integration role: Scene-graph actor node used by background group to render monitor backgrounds efficiently.
- Risks: Content exists only after both display and monitor set; callers assuming immediate content before construction completion can fail.
- Study notes: Color state is forwarded from background model to actor for color-management correctness.

## FILE: `sources/desktop/mutter/src/compositor/meta-background-content-private.h`
- Purpose: Private helper API for `MetaBackgroundContent` culling/clip/background access.
- Important symbols/config: clip-region getter and cull setters.
- Dependencies: Public `meta-background-content.h` type and `MtkRegion`.
- Integration role: Used by background actor/group internals to pass occlusion/redraw regions.
- Risks: Exposes internal mutable state conventions; external misuse could break clip/unobscured assumptions.
- Study notes: `get_clip_region()` returns owned internal pointer semantics (no copy).

## FILE: `sources/desktop/mutter/src/compositor/meta-background-content.c`
- Purpose: Core background rendering content object, including shader effects (vignette, gradient, rounded clip), clipping, and paint-node emission.
- Important symbols/config: `ChangedFlags`, `PipelineFlags`, GLSL snippet constants, cached pipeline templates, `MAX_RECTS=64` fallback.
- Dependencies: Clutter content API, Cogl pipeline/snippet/uniform APIs, background model texture provider, transform helper from `clutter-utils`.
- Integration role: Converts background model + effects + culling regions into actual textured draw commands.
- Risks: Shader uniform/state invalidation correctness is crucial; region complexity fallback can increase overdraw; transformed vs untransformed path changes clip coordinate space.
- Study notes: Pipeline caching is keyed by effect flag combo; texture filtering switches to nearest when paint is pixel-aligned.

## FILE: `sources/desktop/mutter/src/compositor/meta-background-group.c`
- Purpose: Background container actor with cullable propagation to children.
- Important symbols/config: `MetaCullable` implementation delegates to `meta_cullable_cull_*_children`.
- Dependencies: Clutter actor and cullable interface.
- Integration role: Structural grouping for multiple background actors while preserving occlusion culling behavior.
- Risks: Minimal logic; correctness depends on child cullable implementations.
- Study notes: Mirrors `MetaWindowGroup`-style motivation for paint optimization.

## FILE: `sources/desktop/mutter/src/compositor/meta-background-image-private.h`
- Purpose: Private accessor for background image color metadata.
- Important symbols/config: `meta_background_image_get_color_state()`.
- Dependencies: `MetaBackgroundImage`, `ClutterColorState`.
- Integration role: Lets higher layers propagate image-derived color state to rendering actors/content.
- Risks: Private header means ABI expectations are internal only.
- Study notes: Added copyright year indicates relatively recent color-state plumbing.

## FILE: `sources/desktop/mutter/src/compositor/meta-background-image.c`
- Purpose: Async background image loader/cache producing `CoglTexture` (+ optional color CICP mapping).
- Important symbols/config: `MetaBackgroundImageCache` global singleton; `loaded` signal; glycin format map (`gly_memory_format_to_cogl`); async `GTask` thread loader.
- Dependencies: `glycin`, GIO/GFile streams, Clutter backend Cogl context, `meta_create_texture()`.
- Integration role: Decouples disk decode from compositor render path; deduplicates loads by `GFile`.
- Risks: Cache keyed by file identity only; changed files need explicit purge; decode errors resolve as “loaded but unsuccessful” and callers must check success/texture.
- Study notes: Supports many pixel formats including float/HDR-like formats; also builds `ClutterColorState` from CICP when available.

## FILE: `sources/desktop/mutter/src/compositor/meta-background-private.h`
- Purpose: Private API from background model to background content/actor layers.
- Important symbols/config: `meta_background_get_texture()`, `meta_background_get_color_state()`.
- Dependencies: Cogl types and `MetaBackground`.
- Integration role: Encapsulates texture synthesis/caching policy behind simple fetch interface.
- Risks: Caller must pass valid monitor index semantics controlled by `MetaBackground`.
- Study notes: Wrap mode and texture area are output parameters that influence sampling in paint code.

## FILE: `sources/desktop/mutter/src/compositor/meta-background.c`
- Purpose: Background model/compositor-side texture generator supporting colors, gradients, image styles, blend transitions, per-monitor prerendered textures.
- Important symbols/config: `MetaBackgroundMonitor` (`dirty`, `texture`, `fbo`), style handling (`STRETCHED/WALLPAPER/CENTERED/SCALED/ZOOM/SPANNED/NONE`), `blend_factor`, `wallpaper_allocation_failed`.
- Dependencies: Display/monitor geometry & scale, image cache objects, Cogl pipelines/framebuffers, compositor utilities.
- Integration role: Produces final texture for `MetaBackgroundContent`, including fallback color fills and blended dual-image transitions.
- Risks: GPU memory purge requires full file reload path; offscreen/FBO allocation failures can leave missing background until retry; style math is monitor-scale sensitive.
- Study notes: Uses static pipeline templates for blend modes (`REPLACE/ADD/OVER_REVERSE`) and mipmap-level selection for sampling efficiency.

## FILE: `sources/desktop/mutter/src/compositor/meta-compositor-native.c`
- Purpose: Native compositor subclass adding scanout/fullscreen optimization hooks before paint.
- Important symbols/config: Overrides `before_paint` and `create_view`; uses `MetaCompositorViewNative`.
- Dependencies: `MetaCompositorServer` base and native view implementation.
- Integration role: Injects KMS/native-specific rendering decisions while reusing generic compositor flow.
- Risks: Behavior depends on view-native candidate detection quality; wrong candidate logic can affect frame path/perf.
- Study notes: Calls parent `before_paint` after native pre-work.

## FILE: `sources/desktop/mutter/src/compositor/meta-compositor-native.h`
- Purpose: Type/new-constructor declaration for `MetaCompositorNative`.
- Important symbols/config: `META_TYPE_COMPOSITOR_NATIVE`, `meta_compositor_native_new()`.
- Dependencies: `meta-compositor-server.h`.
- Integration role: Factory surface used by backend selection logic.
- Risks: None beyond normal GObject type wiring.
- Study notes: Declared final type, so extension point is intended at other hierarchy levels.

## FILE: `sources/desktop/mutter/src/compositor/meta-compositor-server.c`
- Purpose: Server-side compositor base subclass with default behavior for Wayland/server context.
- Important symbols/config: `manage` returns true, time conversion via `meta_translate_to_high_res_xserver_time()`, default view creation (`meta_compositor_view_new`).
- Dependencies: `MetaCompositor` base, view class, wayland/display internals.
- Integration role: Middle layer between abstract compositor and native specialization.
- Risks: Minimal manage path means setup assumptions are pushed to parent/other subsystems.
- Study notes: Time conversion override is key for frame timing protocols.

## FILE: `sources/desktop/mutter/src/compositor/meta-compositor-server.h`
- Purpose: Declares derivable `MetaCompositorServer` class and constructor.
- Important symbols/config: `G_DECLARE_DERIVABLE_TYPE`, empty class struct extension point.
- Dependencies: `compositor-private.h`.
- Integration role: Provides inheritance anchor for platform/server compositor variants.
- Risks: Private-header dependency ties it to compositor internals.
- Study notes: Keeps subclass surface intentionally small.

## FILE: `sources/desktop/mutter/src/compositor/meta-compositor-view-native.c`
- Purpose: Native per-stage-view optimization state: direct scanout candidacy and fullscreen actor tracking (including VRR enablement timing).
- Important symbols/config: `scanout_candidate` weak pointer, `fullscreen_actor`, candidate checks in `find_candidate()`/`find_scanout_candidate()`, `meta_compositor_view_native_maybe_assign_scanout()`.
- Dependencies: KMS CRTC/native onscreen, Wayland surface actor/surface APIs, cursor tracker/renderer, color-state mapping checks.
- Integration role: Per-view decision engine used from native compositor `before_paint`.
- Risks: Candidate rules are strict and multi-factor; regressions can silently disable scanout/VRR; signal lifecycle around fullscreen actor must stay clean.
- Study notes: Explicitly rejects scanout when cursor would overlap and require software composition, or when color-state mapping would be needed.

## FILE: `sources/desktop/mutter/src/compositor/meta-compositor-view-native.h`
- Purpose: Declarations for native view class and optimization entry points.
- Important symbols/config: constructor plus `maybe_assign_scanout` / `maybe_update_fullscreen_actor`.
- Dependencies: base view class, compositor types.
- Integration role: Public internal API between compositor-native and native view implementation.
- Risks: Call timing matters (intended around paint cycle).
- Study notes: Final type keeps optimization logic centralized.

## FILE: `sources/desktop/mutter/src/compositor/meta-compositor-view.c`
- Purpose: Generic per-stage-view state object tracking stage view and top visible window actor for that view.
- Important symbols/config: construct-only `stage-view` property, weak `top_window_actor`, `meta_compositor_view_update_top_window_actor()`.
- Dependencies: window actor/window geometry helpers, stage view layout.
- Integration role: Shared per-view context consumed by compositor and native optimizations.
- Risks: Top actor detection is overlap-based and only checks visibility + buffer rect intersection; unusual transforms/edge cases may affect selection.
- Study notes: Uses weak pointer semantics to avoid ownership cycles while tracking live actors.

