# Research: sources/desktop/gnome-shell/src/st/st-theme-node-transition.h

Source group: `group-010309-9416a4e3cc70`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-shell/src/st/st-theme-node-drawing.c`

- **Purpose:** Core renderer for `StThemeNode` visual layers (backgrounds, borders, rounded corners, border images, outlines, box-shadows), choosing between fast Cogl paths and Cairo prerender fallbacks.
- **Important symbols/configuration:**
  - Corner/caching: `StCornerSpec`, `create_corner_pipeline()`, `corner_to_string()`, `st_theme_node_lookup_corner()`.
  - CSS-like math/compositing: `st_theme_node_reduce_border_radius()` (corner-overlap scaling), `over()` + premultiply helpers for effective border/outline color blending.
  - Background image sizing/placement: `get_background_scale()`, `get_background_coordinates()`, `get_background_position()` (`AUTO/CONTAIN/COVER/FIXED`, repeat behavior).
  - Cairo fallback path: `st_theme_node_prerender_background()` for gradients, image+rounded/bordered combinations, inset shadows, large radii.
  - Shadow handling: `st_theme_node_prerender_shadow()`, `st_theme_node_paint_sliced_shadow()` (9-slice), inset/background-image shadow helpers.
  - Resource lifecycle/cache: `st_theme_node_render_resources()`, `st_theme_node_update_resources()`, `st_theme_node_*invalidate*()`, `st_theme_node_paint_state_*()`.
- **Dependencies:**
  - Rendering stack: Cairo, Cogl, Clutter paint nodes/framebuffers/pipelines.
  - Theme infra: `st-theme-node-private.h`, `st-texture-cache`, `st-shadow`, `st-theme-context`.
  - File-backed assets via `GFile` (`background_image`, `border_image`).
- **Integration role:** Called from widget paint paths to materialize node style into concrete GPU resources; bridges CSS-like style fields in `StThemeNode` to Clutter scene graph draw nodes.
- **Risks/quirks:**
  - Documented CSS deviations (e.g., background image above border color; border-image + radius not fully supported).
  - Non-uniform border colors are only partially supported (`get_arbitrary_border_color()` picks top side).
  - Heavy fallback path can be expensive (Cairo surfaces, offscreen textures, repeated uploads).
  - Subtle correctness risk in complex geometry/math paths (large radii, spread/blur scaling, resource scale transforms).
  - Notable suspicious code points worth verifying:
    - `corner_to_string()` first color serializes `R,B,G,A` (channel order differs from others).
    - In outline path construction, one `cairo_line_to(..., actor_box.x1)` appears where `y1` is likely intended.
- **Study notes:** Focus first on `st_theme_node_paint()` dispatch decisions, then trace either fast border/corner path or full Cairo prerender path; finally review paint-state caching/invalidation boundaries (`resource_scale`, size thresholds, file changes).

## `sources/desktop/gnome-shell/src/st/st-theme-node-private.h`

- **Purpose:** Private internal layout/state for `StThemeNode` and internal helper declarations for computed style/background/geometry.
- **Important symbols/configuration:**
  - Full node style payload: colors, borders/radii, padding/margins, sizing constraints, gradient/background config, shadows, icon/text style.
  - Computation flags: `*_computed` bitfields (`geometry`, `background`, `box_shadow`, etc.) for lazy resolution.
  - Rendering caches: `border_slices_texture/pipeline`, `background_texture/pipeline`, `background_shadow_pipeline`, `cached_state`, `cached_textures`, `rendered_once`, shadow minimum sizes.
  - Scale coupling: `cached_scale_factor` used for resource loading compatibility.
- **Dependencies:** GObject, Cogl types, Pango font description, libcroco declarations, ST theme/shadow/border-image abstractions.
- **Integration role:** Acts as shared contract between style resolution and renderer (`st-theme-node-drawing.c`), enabling lazy compute + cross-frame resource reuse.
- **Risks/quirks:**
  - High coupling: many subsystems mutate/consume this struct directly, increasing regression surface.
  - Cache invalidation complexity: multiple flags and cached GPU objects can drift if updates miss one path.
- **Study notes:** Map each `*_computed` flag to where it is set/cleared in implementation; track which fields are style inputs vs derived/runtime caches.

## `sources/desktop/gnome-shell/src/st/st-theme-node-transition.c`

- **Purpose:** Animated transition engine between two `StThemeNode` states for `StWidget`, rendering old/new styles offscreen and crossfading over a timeline.
- **Important symbols/configuration:**
  - Object state: old/new theme nodes, old/new `StThemeNodePaintState`, offscreen textures/framebuffers, blend pipeline, `ClutterTimeline`.
  - Signals: `completed`, `new-frame`.
  - Setup/render flow:
    - `calculate_offscreen_box()` + `st_theme_node_transition_get_paint_box()` unions old/new paint extents.
    - `setup_framebuffers()` renders old/new nodes into separate offscreens.
    - `st_theme_node_transition_paint()` mixes textures via Cogl layer combine interpolation.
  - Transition control: `st_theme_node_transition_update()` supports reversal if new target equals opposite endpoint; otherwise stops/restarts behavior.
- **Dependencies:** Clutter timeline/paint nodes, Cogl offscreen/framebuffer/pipeline APIs, `st_theme_node_paint()` and paint-state copy/invalidate helpers.
- **Integration role:** Provides temporal interpolation wrapper around the same static theme-node renderer, minimizing widget-side complexity.
- **Risks/quirks:**
  - `st_theme_node_transition_new()` ignores passed `duration` argument and always uses `to_node` duration.
  - Intermediate retargeting is intentionally simplified (often cancels transition instead of re-basing from exact in-flight visual state).
  - Offscreen allocation/setup can fail; paint silently skips when setup fails.
- **Study notes:** Verify lifecycle handling (`dispose`, signal disconnects, paint-state frees) and how `needs_setup` toggles on allocation changes/resource-scale changes upstream.

## `sources/desktop/gnome-shell/src/st/st-theme-node-transition.h`

- **Purpose:** Public interface for transition object creation, update, painting, paint-box query, and access to destination paint state.
- **Important symbols/configuration:**
  - `G_DECLARE_FINAL_TYPE` for `StThemeNodeTransition`.
  - API surface:
    - `st_theme_node_transition_new()`
    - `st_theme_node_transition_update()`
    - `st_theme_node_transition_paint()`
    - `st_theme_node_transition_get_paint_box()`
    - `st_theme_node_transition_get_new_paint_state()`
- **Dependencies:** Clutter types, `st-widget.h`, `st-theme-node.h`.
- **Integration role:** Contract used by widget code to drive style transitions per frame while delegating implementation details to `.c`.
- **Risks/quirks:** Header signature includes `duration`, but implementation currently overrides it from target node style; API expectation and behavior may diverge.
- **Study notes:** Cross-check callers’ assumptions about `duration` and `new_paint_state` ownership/lifetime against implementation behavior.

