# Research: sources/graphics/wlroots/types/scene/subsurface_tree.c

Source group: `group-022319-a69473bb947e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/wlroots/types/scene/drag_icon.c`

- **Purpose:** Wraps a `wlr_drag_icon` into scene graph nodes, tracks drag icon surface commits, and keeps lifecycle tied to both scene node and drag icon object.
- **Important symbols/config:**
  - `struct wlr_scene_drag_icon` holds owning tree, subsurface tree, drag icon pointer, and three listeners.
  - `drag_icon_handle_surface_commit()` applies `surface->current.dx/dy` deltas to `surface_tree->node` position.
  - `wlr_scene_drag_icon_create()` builds tree + subsurface tree and wires listeners.
- **Dependencies:** `wlr_scene_tree_create`, `wlr_scene_subsurface_tree_create`, `wlr_scene_node_set_position`, `wlr_scene_node_destroy`, Wayland signals/listeners.
- **Integration role:** Adapter between data-device drag icon events and scene graph presentation.
- **Risks:** Position updates are delta-based (`node->x + dx`), so correctness depends on commit delta semantics; listener cleanup order must remain correct to avoid use-after-free.
- **Study notes:** Compare with xdg/layer wrappers: same lifetime pattern (`tree destroy` listener owns wrapper free).

## `sources/graphics/wlroots/types/scene/layer_shell_v1.c`

- **Purpose:** Scene wrapper for `wlr_layer_surface_v1`, including geometry configuration and usable-area reduction via exclusive zones.
- **Important symbols/config:**
  - `layer_surface_exclusive_zone()` mutates `usable_area` by edge/margins and clamps width/height to non-negative.
  - `wlr_scene_layer_surface_v1_configure()` computes box from anchors, desired size, margins, `exclusive_zone == -1` full-area rule, then configures scene node + protocol surface.
  - `wlr_scene_layer_surface_v1_create()` allocates wrapper, creates scene tree and subsurface tree, installs destroy listeners.
- **Dependencies:** layer-shell protocol state (`anchor`, margins, desired size, exclusive zone), scene node positioning APIs, subsurface tree creation.
- **Integration role:** Canonical placement logic for panels/overlays in scene coordinates and output usable-area accounting.
- **Risks:** Complex anchor logic can regress easily; exclusive-zone updates only applied when mapped and zone > 0.
- **Study notes:** Verify behavior against layer-shell spec edge cases (`width/height == 0`, dual-edge anchors).

## `sources/graphics/wlroots/types/scene/output_layout.c`

- **Purpose:** Binds `wlr_output_layout` geometry changes to `wlr_scene_output` positions.
- **Important symbols/config:**
  - `struct wlr_scene_output_layout` tracks layout, scene, list of per-output bindings, and listeners for layout/scene destroy + layout change.
  - `wlr_scene_output_layout_add_output()` asserts output identity match, deduplicates by scene output, hooks destroy listeners, sets initial position.
  - `scene_output_layout_handle_layout_change()` updates each mapped scene output position from layout output x/y.
- **Dependencies:** `wlr_output_layout`, `wlr_scene_output_set_position`, Wayland listener lifecycle.
- **Integration role:** Keeps compositor logical output arrangement synchronized with scene output origins.
- **Risks:** No explicit handling for re-binding same layout output to different scene output; relies on caller discipline.
- **Study notes:** Simple bridge module; useful entry point for understanding multi-output positioning flow.

## `sources/graphics/wlroots/types/scene/subsurface_tree.c`

- **Purpose:** Builds and maintains a scene subtree for a `wlr_surface` plus all child subsurfaces, including stacking, relative positions, clipping propagation, and map/unmap state.
- **Important symbols/config:**
  - `struct wlr_scene_subsurface_tree` stores tree/surface/scene_surface, parent link, clip box, addon handles, and listeners.
  - Addon interfaces: `subsurface_tree_addon_impl` (attached to scene node addons) and `subsurface_tree_surface_addon_impl` (maps subsurface surface back to child tree).
  - `subsurface_tree_reconfigure()` enforces below/main/above order and child node positions from `subsurface->current`.
  - `subsurface_tree_reconfigure_clip()` computes inherited clip, intersects with surface size, enables/disables buffer node, and applies scene-surface clip.
  - Public API: `wlr_scene_subsurface_tree_create()` and `wlr_scene_subsurface_tree_set_clip()`.
- **Dependencies:** compositor/subcompositor state lists (`subsurfaces_below/above`), scene surface APIs, addon framework, box/region helpers.
- **Integration role:** Core substrate used by higher-level wrappers (xdg/layer/drag icon) to mirror Wayland subsurface topology in scene graph.
- **Risks:** Frequent full reconfigure on every commit (`TODO` notes optimization gap); clipping/position math is subtle and sensitive to parent offsets.
- **Study notes:** Track addon ownership carefully; destruction is largely event-driven through node/surface/subsurface teardown.

## `sources/graphics/wlroots/types/scene/surface.c`

- **Purpose:** Implements `wlr_scene_surface` behavior: map a `wlr_surface` into a `wlr_scene_buffer`, propagate commit/output events, compute source/clip/opaque/color metadata, and manage frame pacing/presentation feedback.
- **Important symbols/config:**
  - Preferred output-derived settings: scale (`get_surface_preferred_buffer_scale`), frame pacing output (`get_surface_frame_pacing_output`), image description preference.
  - `handle_scene_buffer_outputs_update()` handles enter/leave policy across visibility transitions, fractional scale notifications, preferred image description updates.
  - `surface_reconfigure()` is central: applies clip to src box/opaque region, opacity from alpha modifier, color metadata, syncobj wait timelines, and updates scene buffer contents with damage.
  - Buffer lock optimization: `client_buffer_mark_next_can_damage` / `scene_buffer_unmark_client_buffer`.
  - Public APIs: `wlr_scene_surface_create`, `wlr_scene_surface_try_from_buffer`, `wlr_scene_surface_send_frame_done`, internal `scene_surface_set_clip`.
- **Dependencies:** scene buffer APIs, wl_surface lifecycle/events, presentation-time, fractional-scale, color-management, alpha-modifier, color-representation, DRM syncobj extensions.
- **Integration role:** Main translation layer from Wayland surface state to renderable scene buffer state.
- **Risks:** Many extension interactions in one path (color/sync/alpha/clip) increase regression surface; clip-transform math is complex.
- **Study notes:** Read alongside `wlr_scene_buffer_set_buffer_with_options` in `wlr_scene.c` to follow damage and timeline propagation end-to-end.

## `sources/graphics/wlroots/types/scene/wlr_scene.c`

- **Purpose:** Core scene graph implementation: node/tree/buffer/rect lifecycles, visibility and damage tracking, output integration, render list construction, rendering/scanout path, frame callbacks, and color/gamma/dmabuf feedback plumbing.
- **Important symbols/config:**
  - Environment switches in `wlr_scene_create()`:
    - `WLR_SCENE_DEBUG_DAMAGE` (`none`/`rerender`/`highlight`)
    - `WLR_SCENE_DISABLE_DIRECT_SCANOUT`
    - `WLR_SCENE_DISABLE_VISIBILITY`
    - `WLR_SCENE_HIGHLIGHT_TRANSPARENT_REGION`
  - Node core: `scene_node_init`, `wlr_scene_node_destroy`, `scene_node_update`, `scene_update_region`, `scene_damage_outputs`.
  - Buffer core: `wlr_scene_buffer_set_buffer_with_options()` (damage transform/scaling, culling, per-output damage), texture acquisition, opacity/transform/source/dst/color setters.
  - Output core: `wlr_scene_output_create/destroy`, geometry updates, commit/damage listeners, pending commit damage handling.
  - Render path: `wlr_scene_output_build_state()` constructs render list, optional direct scanout (`scene_entry_try_direct_scanout`), swapchain render pass fallback, timeline signaling, gamma/color transform composition.
  - Protocol integration hooks: linux-dmabuf feedback, gamma control manager, color manager.
- **Dependencies:** renderer/swapchain/output backends, pixman regions, color transform utilities, dmabuf/gamma/presentation protocols, optional Xwayland restacking.
- **Integration role:** Central orchestrator connecting scene graph mutations to output damage, rendering, and protocol feedback.
- **Risks:** High complexity and many stateful branches (scanout vs composition, fractional scale, timelines, gamma/color transforms); listener and resource teardown correctness is critical.
- **Study notes:** Good reading order: node update/damage flow -> output build state -> direct scanout gating -> protocol feedback paths.

## `sources/graphics/wlroots/types/scene/xdg_shell.c`

- **Purpose:** Scene wrapper for `wlr_xdg_surface`, including geometry-offset handling and popup positioning updates on commits.
- **Important symbols/config:**
  - `struct wlr_scene_xdg_surface` stores outer tree, inner surface tree, xdg surface, and destroy/commit listeners.
  - `scene_xdg_surface_update_position()` offsets `surface_tree` by `-xdg_surface->geometry.{x,y}` and, for popup role, sets outer tree position from popup current geometry.
  - `wlr_scene_xdg_surface_create()` builds tree + subsurface tree, wires listeners, seeds initial position.
- **Dependencies:** xdg-shell roles/state (`geometry`, popup geometry), scene tree/subsurface tree APIs, Wayland listeners.
- **Integration role:** Maps xdg toplevel/popup coordinate semantics into scene node transforms.
- **Risks:** Correctness depends on commit-time geometry updates; popup role path assumes `popup` is non-NULL when relevant.
- **Study notes:** Mirrors drag/layer wrapper lifecycle style; key distinct logic is geometry compensation for xdg surface-local coords.

