# Research: sources/desktop/gnome-shell/src/st/st-scroll-view-private.h

Source group: `group-010308-fd531eb496d1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-shell/src/st/st-scroll-bar.c`
- **Purpose:** Implements `StScrollBar` behavior (layout, pointer/touch gestures, wheel scrolling, paging, and adjustment synchronization).
- **Important symbols/config:**  
  - Private state: `StAdjustment *adjustment`, `trough`, `handle`, pan gestures, paging state (`paging_source_id`, `paging_direction`).  
  - Properties: `adjustment`, `orientation`.  
  - Signals: `scroll-start`, `scroll-stop`.  
  - Repeat timing: `PAGING_INITIAL_REPEAT_TIMEOUT` (500ms), `PAGING_SUBSEQUENT_REPEAT_TIMEOUT` (200ms).
- **Dependencies:** `Clutter` actor/gesture/event APIs, `StAdjustment`, `StWidget` theme APIs, `StSettings` (`slow-down-factor`) for paging animation duration.
- **Integration role:** UI control layer between user input and `StAdjustment`; emits start/stop signals for higher-level UX reactions.
- **Risks:**  
  - Complex RTL + orientation logic in wheel and drag paths is correctness-sensitive.  
  - Repeated paging creates new transitions each tick (comment already flags this as potentially suboptimal).  
  - Adjustment lifecycle/signal disconnects are careful but must remain symmetric.
- **Study notes:** Focus on `scroll_bar_allocate_children()`, `move_slider()`, and `trough_paging_cb()` to understand geometry/value mapping and animated page stepping.

## `sources/desktop/gnome-shell/src/st/st-scroll-bar.h`
- **Purpose:** Public API and type declaration for `StScrollBar`.
- **Important symbols:** `StScrollBar` derivable type, `scroll_start`/`scroll_stop` class signal slots, adjustment/orientation getters/setters.
- **Dependencies:** `st-adjustment.h`, `st-widget.h`, `ClutterOrientation`.
- **Integration role:** Contract used by `StScrollView` and other widgets needing standalone scrollbars.
- **Risks:** Minimal; ABI surface is straightforward.

## `sources/desktop/gnome-shell/src/st/st-scroll-view-fade.c`
- **Purpose:** Shader-based edge fade effect (`StScrollViewFade`) for scroll views.
- **Important symbols/config:**  
  - Properties: `fade-margins`, `fade-edges`, `extend-fade-area`.  
  - Default margin: `DEFAULT_FADE_OFFSET` = `68.0f`.  
  - Uniform setup in `st_scroll_view_fade_paint_target()`.
- **Dependencies:** `ClutterShaderEffect`/`ClutterOffscreenEffect`, `StScrollView` adjustments and private bar-offset helper.
- **Integration role:** Visual affordance layer; computes fade region from content box, paint box, scrollbar offsets, and current scroll position.
- **Risks:**  
  - Division by `(upper - page_size - lower)` assumes valid adjustment ranges.  
  - Correctness depends on precise coordinate transforms (allocation vs paint-volume offsets).  
  - Must keep signal connections in sync when actor changes.
- **Study notes:** Read with GLSL file side-by-side; C code drives all shader uniforms and edge-enable conditions.

## `sources/desktop/gnome-shell/src/st/st-scroll-view-fade.glsl`
- **Purpose:** Fragment shader that attenuates alpha near scroll edges.
- **Important symbols:** `fade_offset_*`, `fade_edges_*`, `extend_fade_area`, `fade_area_topleft/bottomright`.
- **Dependencies:** Cogl shader inputs (`cogl_color_in`, `cogl_tex_coord_in`, `cogl_color_out`) and uniforms set from `st-scroll-view-fade.c`.
- **Integration role:** Runtime pixel-level fade for scrollable content.
- **Risks:**  
  - Fade behavior depends on offset values being nonzero/meaningful.  
  - `extend_fade_area` branch hard-zeros outside region edges; visual clipping can look abrupt if margins are misconfigured.
- **Study notes:** The multiplicative `ratio` model means multiple active edges compound opacity.

## `sources/desktop/gnome-shell/src/st/st-scroll-view-fade.h`
- **Purpose:** Public API for fade effect object.
- **Important symbols:** `StScrollViewFade` final type, setters/getters for margins/edge behavior.
- **Dependencies:** `ClutterShaderEffect`, `ClutterMargin`.
- **Integration role:** Used by `StScrollView` styling path (`st_scroll_view_update_fade_effect`).
- **Risks:** Getter returns internal `ClutterMargin*`; callers should treat as non-owning mutable state.

## `sources/desktop/gnome-shell/src/st/st-scroll-view-private.h`
- **Purpose:** Private header exposing `st_scroll_view_get_bar_offsets()`.
- **Important symbols:** `st_scroll_view_get_bar_offsets (scroll_view, hoffset, voffset)`.
- **Dependencies:** `StScrollView`.
- **Integration role:** Enables fade-effect code to account for occupied scrollbar space without public API expansion.
- **Risks:** Private coupling between fade and scroll-view internals.

## `sources/desktop/gnome-shell/src/st/st-scroll-view.c`
- **Purpose:** Implements `StScrollView` container: child management, scrollbar visibility policy, allocation negotiation, mouse/touch scrolling, fade style hookup.
- **Important symbols/config:**  
  - Private members: child + `hadjustment`/`vadjustment`, two `StScrollBar` actors, `pan_gesture`, policy flags, overlay/mouse/touch toggles.  
  - Properties include child, adjustments (read-only), policy, scrollbar-visible, enable-mouse-scrolling, enable-touch-scrolling, overlay-scrollbars.  
  - `st_scroll_view_update_fade_effect()` toggles named `"fade"` effect.
- **Dependencies:** `StScrollable`, `StScrollBar`, `StAdjustment`, `StScrollViewFade`, Clutter layout/event/gesture APIs, theme node style keys (`-st-vfade-offset`, `-st-hfade-offset`).
- **Integration role:** Central scroll container in ST toolkit; owns adjustments and wires them to both child and scrollbar actors.
- **Risks:**  
  - Allocation/policy logic is intricate; small dimension mixups can cause wrong scrollbar visibility.  
  - **Suspicious expression:** in automatic horizontal check under non-automatic vertical path, compares `child_min_width` against `avail_height - ...`; this looks width/height swapped and merits verification.  
  - Overlay scrollbars alter geometry assumptions for child/fade consumers.
- **Study notes:** Understand in this order: `init` -> policies/properties -> preferred size functions -> `allocate` decision passes -> input event handlers.

## `sources/desktop/gnome-shell/src/st/st-scroll-view.h`
- **Purpose:** Public API for `StScrollView`.
- **Important symbols:** `StPolicyType` (`ALWAYS`, `AUTOMATIC`, `NEVER`, `EXTERNAL`), adjustment accessors, row/column step APIs, mouse/touch/overlay toggles, fade update API.
- **Dependencies:** `StWidget`, `StScrollable`, `StAdjustment`.
- **Integration role:** External contract for shell components embedding scrollable content.
- **Risks:** API exposes several interacting flags/policies; behavior depends on allocation-time auto-policy heuristics.

## `sources/desktop/gnome-shell/src/st/st-scrollable.c`
- **Purpose:** Defines `StScrollable` interface runtime behavior and default property installation.
- **Important symbols:** Interface properties `hadjustment`/`vadjustment`; vfunc dispatchers `st_scrollable_set_adjustments()` and `st_scrollable_get_adjustments()`.
- **Dependencies:** GObject interface machinery, `StAdjustment`.
- **Integration role:** Contract bridging scroll containers (`StScrollView`) and content actors.
- **Risks:** Assumes implementers provide both interface vfuncs; no defensive null-vfunc checks before dispatch.

## `sources/desktop/gnome-shell/src/st/st-scrollable.h`
- **Purpose:** Interface declaration for scrollable actors.
- **Important symbols:** `StScrollableInterface` with `set_adjustments` and `get_adjustments`.
- **Dependencies:** `glib-object.h`, `st-adjustment.h`.
- **Integration role:** Compile-time and ABI contract for any actor used inside `StScrollView`.
- **Risks:** Incorrect implementer behavior can desync adjustments and UI state.

## `sources/desktop/gnome-shell/src/st/st-settings.c`
- **Purpose:** Global `StSettings` object reflecting desktop/system settings and shell-level animation controls.
- **Important symbols/config:**  
  - GSettings schemas: desktop interface, mouse, a11y applications/interface, lockdown.  
  - Properties include animation toggle, drag threshold, font/icon theme, color scheme/accent, magnifier, `slow-down-factor`, disable-show-password.  
  - Animation inhibition counter overlays base setting (`inhibit_animations_count`).
- **Dependencies:** `GSettings`/GIO, `st-enum-types`, `gdesktop-enums`.
- **Integration role:** Shared singleton consumed by other ST components (e.g., scroll-bar paging duration scaling, theme context font/accent updates).
- **Risks:**  
  - Singleton lifetime is process-wide; no explicit teardown semantics.  
  - `uninhibit_animations` assumes balanced calls; misuse can underflow logic.
- **Study notes:** Track how each settings callback maps key -> cached field -> property notify; that is the reactive dataflow.

## `sources/desktop/gnome-shell/src/st/st-settings.h`
- **Purpose:** Public API and enums for `StSettings`.
- **Important symbols:** `StSystemColorScheme`, `StSystemAccentColor`, singleton getter, animation inhibit/uninhibit, typed getters/setter for `slow-down-factor`.
- **Dependencies:** `gdesktop-enums`, GObject type system.
- **Integration role:** Central read API for ST-wide behavior and theming responses.
- **Risks:** Accent/color enums mirror desktop enums; changes upstream require parity maintenance.

## `sources/desktop/gnome-shell/src/st/st-shadow.c`
- **Purpose:** Boxed shadow value type plus `StShadowHelper` for rendering/caching shadow pipelines.
- **Important symbols:**  
  - Boxed types: `StShadow`, `StShadowHelper`.  
  - Core ops: `st_shadow_new/ref/unref/equal/get_box`.  
  - Helper ops: `new/update/copy/free/paint`.
- **Dependencies:** Cogl color/pipeline, Clutter paint context, internal helpers from `st-private.h` (`_st_create_shadow_pipeline_from_actor`, `_st_paint_shadow_with_opacity`).
- **Integration role:** Reusable shadow representation and draw helper used by styled actors.
- **Risks:**  
  - Equality is strict floating-point equality; semantically equivalent values may compare unequal.  
  - Helper pipeline refresh currently keyed by actor size change (content changes require caller discipline to recreate/update helper).
- **Study notes:** `st_shadow_get_box()` defines how much extra paint space shadows require.

## `sources/desktop/gnome-shell/src/st/st-shadow.h`
- **Purpose:** Public declarations for shadow boxed type and helper.
- **Important symbols:** `StShadow` struct layout, helper APIs, autoptr cleanup.
- **Dependencies:** `clutter/clutter.h` (Cogl/Clutter types).
- **Integration role:** External interface for theme/shadow consumers.
- **Risks:**  
  - `#define ST_TYPE_SHADOW_HELPER (st_shadow_get_type ())` appears inconsistent with declared `st_shadow_helper_get_type()`; likely macro typo worth checking.

## `sources/desktop/gnome-shell/src/st/st-spinner-content.c`
- **Purpose:** Implements `ClutterContent` that renders and animates a spinner via Cairo into a Cogl texture.
- **Important symbols/config:**  
  - Animation constants (duration, arc lengths/distances, `N_CYCLES`).  
  - Timeline starts/stops on actor map state.  
  - Draw pipeline: redraw to bitmap buffer -> lazily create/update texture -> paint node.
- **Dependencies:** Clutter content/timeline APIs, Cairo drawing, Cogl bitmap/texture, optional `StWidget` theme foreground color.
- **Integration role:** Reusable loading indicator content object attachable to arbitrary actors.
- **Risks:**  
  - Buffer/texture lifecycle is manual; stale dimensions or mapping failures can silently skip updates.  
  - Data copy path when buffer mapping fails uses `height` in byte size calculation despite real pixel size being `real_height`; this is suspicious for HiDPI correctness.
- **Study notes:** Arc motion is generated analytically (`get_arc_start/end`) rather than sprite frames; useful reference for low-overhead procedural indicators.

## `sources/desktop/gnome-shell/src/st/st-spinner-content.h`
- **Purpose:** Public constructor/type declaration for spinner content.
- **Important symbols:** `StSpinnerContent` final type, `st_spinner_content_new()`.
- **Dependencies:** GObject + Clutter content interfaces.
- **Integration role:** Entry point for consumers needing loading spinner visuals.
- **Risks:** Minimal surface; behavior mostly in `.c`.

## `sources/desktop/gnome-shell/src/st/st-texture-cache.c`
- **Purpose:** Global texture/image loading and caching subsystem (icons, files, async actors, sync Cogl/cairo outputs, invalidation on file/icon-theme changes).
- **Important symbols/config:**  
  - Caches: `keyed_cache` (content), `keyed_surface_cache` (cairo), `outstanding_requests`, `used_scales`, `file_monitors`.  
  - Key prefixes: `"icon:"`, `"file:"`, `"file-for-cairo:"`.  
  - Async request struct `AsyncTextureLoadData`; dedup via `ensure_request()`.
- **Dependencies:** `StIconTheme`/`StIconInfo`, `StImageContent`, GdkPixbuf loader, GTask threads, GFile monitor, Cogl/Clutter/Cairo.
- **Integration role:** Shared image/icon backend for ST widgets; supports theme-aware symbolic icons and scale-aware loading.
- **Risks:**  
  - Caching key composition is string-based and somewhat ad hoc; collisions/format drift are maintenance hazards.  
  - Async dedup and actor fan-out require careful lifetime handling; request bookkeeping is nontrivial.  
  - Orientation handling reload path is clever but increases complexity.
- **Study notes:** Start with `st_texture_cache_load_gicon()` and `st_texture_cache_load_file_async()` then trace `ensure_request()` -> `load_texture_async()` -> `finish_texture_load()`.

## `sources/desktop/gnome-shell/src/st/st-texture-cache.h`
- **Purpose:** Public API for texture cache service.
- **Important symbols:** `StTextureCachePolicy` (`NONE`, `FOREVER`), async actor loaders, sync texture/surface loaders, generic `st_texture_cache_load`.
- **Dependencies:** Clutter/Cogl/Cairo/GIO, ST theme/widget types.
- **Integration role:** Primary loading interface used by icon/image-using widgets.
- **Risks:** Mix of async actor-returning and sync raw-resource APIs can be misused if callers ignore threading/perf expectations.

## `sources/desktop/gnome-shell/src/st/st-theme-context.c`
- **Purpose:** Manages stage-scoped styling context: theme, font, accent colors, scale factor, interned theme nodes, and change propagation.
- **Important symbols/config:**  
  - Singleton-per-stage via `st_theme_context_get_for_stage()`.  
  - Signals: `changed`; property: `scale-factor`.  
  - Accent color mapping constants to hardcoded hex colors + white foreground.
- **Dependencies:** `StSettings` (font/accent), `StTextureCache` (icon-theme changes), `StTheme`, `StThemeNode`, Clutter backend resolution signals, Pango font descriptions.
- **Integration role:** Core style invalidation hub; notifies widgets/themes when global style inputs change.
- **Risks:**  
  - Change handling intentionally disposes old nodes after signal emission; consumers holding stale refs can still exist (comment notes buggy code path).  
  - Hardcoded accent palette must stay aligned with system enum semantics.
- **Study notes:** `st_theme_context_changed()` is key: resets root/node intern table and emits update signal, driving broad style recomputation.

## `sources/desktop/gnome-shell/src/st/st-theme-context.h`
- **Purpose:** Public API for theme context operations.
- **Important symbols:** stage getter, theme/font/accent APIs, root node access, node interning, scale factor and resolution APIs.
- **Dependencies:** Clutter, Pango, `StThemeNode`/`StTheme`.
- **Integration role:** External access point for style-tree and global UI style factors.
- **Risks:** Consumers must treat returned pointers (theme/node/font) with correct ownership/lifetime assumptions.

