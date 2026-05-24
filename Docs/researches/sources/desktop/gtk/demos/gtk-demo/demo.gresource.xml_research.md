# Research: sources/desktop/gtk/demos/gtk-demo/demo.gresource.xml

Source group: `group-010375-ae5995d08fe9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/demos/gtk-demo/cursors.ui`
- **Purpose:** Declarative GTK Builder UI for the cursors demo; defines many `GdkCursor` objects and a scrollable visual test matrix showing named/image/fallback cursor variants.
- **Important symbols/config:** Repeated cursor object pattern (`*_cursor`, `*_cursor_image`, `*_cursor_fallback`, `*_cursor_image_fallback`), `hotspot-x/y` for image cursors, and `GtkFrame:cursor` bindings for live hover previews.
- **Dependencies:** GTK Builder XML, `GdkCursor` property support, resources under `/org/gtk/libgdk/cursor/*` and `/cursors/images/*`, plus `cursors.css`.
- **Integration role:** Resource-loaded by gtk-demo (listed in `demo.gresource.xml` under `/cursors` and `/cursors/images`); likely paired with `cursors.c` for window wiring and callback behavior (`logo_callback` frame).
- **Risks:** Very high duplication (easy to drift/mis-edit), hotspot correctness is manual, resource-path typos fail at runtime, and one-off callback IDs can silently break if code/UI get out of sync.
- **Study notes:** Treat as data-driven test coverage for cursor backends and fallback logic; compare against `cursors.c` to see how custom/callback cursor cases are injected.

## FILE: `sources/desktop/gtk/demos/gtk-demo/decor1.png`
- **Purpose:** Binary PNG decorative asset used by an overlay demo.
- **Important symbols/config:** PNG header indicates fixed raster image (IHDR present; dimensions encoded in binary).
- **Dependencies:** Referenced via GResource (not source code directly).
- **Integration role:** Included in `demo.gresource.xml` under prefix `/overlay2`.
- **Risks:** Binary-only review surface (no semantic diff), larger VCS diffs on edits, and unknown visual intent without rendering.
- **Study notes:** Inspect consuming code/UI (likely overlay-related demo files) to understand placement, scaling, and alpha expectations.

## FILE: `sources/desktop/gtk/demos/gtk-demo/decor2.png`
- **Purpose:** Second binary PNG decorative asset for the same overlay path as `decor1.png`.
- **Important symbols/config:** Raster PNG payload only; no inspectable logic in this file itself.
- **Dependencies:** GResource loader/image paintable pipeline.
- **Integration role:** Also registered under `/overlay2` in `demo.gresource.xml`.
- **Risks:** Same as `decor1.png` (opaque binary changes, potential rendering regressions if replaced with mismatched size/alpha profile).
- **Study notes:** Review alongside `decor1.png` and the overlay demo implementation to verify intended layering/order.

## FILE: `sources/desktop/gtk/demos/gtk-demo/demo.gresource.xml`
- **Purpose:** Central resource manifest for gtk-demo; compiles UI/CSS/images/shaders/text/source snippets into embedded GResources.
- **Important symbols/config:** Many `<gresource prefix="...">` groups; `preprocess="xml-stripblanks"` for UI files; `compressed="true"` for large assets/text; `alias=` remapping; broad `/sources` index of demo C files.
- **Dependencies:** GLib resource compiler (`glib-compile-resources`) and all listed files existing at build time.
- **Integration role:** Resource backbone for nearly every demo (including cursor assets and `/overlay2` decor images); governs runtime resource URIs.
- **Risks:** Broken build/runtime if file paths drift, alias/prefix collisions, and maintenance overhead due to size. Duplicate prefix sections (for example `/tagged_entry`) require careful review when adding files.
- **Study notes:** Use as the authoritative map from runtime URI (`resource:///...`) to repo paths.

## FILE: `sources/desktop/gtk/demos/gtk-demo/demo.ui`
- **Purpose:** GTK Builder sample UI for the “Builder” demo window.
- **Important symbols/config:** `GtkListStore` with 4 columns and seeded rows; menu model (`win.*` actions); `GtkPopoverMenuBar`; toolbar buttons bound to same actions; `GtkTreeView` with three columns and tooltip column 3; `GtkAboutDialog`.
- **Dependencies:** Action handlers must be installed by consuming code (likely `builder.c` demo); icon names resolved via icon theme/resources.
- **Integration role:** Registered in GResource prefix `/builder` and loaded to showcase Builder-defined widgets, models, menu model, and action wiring.
- **Risks:** If actions are missing, UI appears but controls no-op; TreeView is legacy-style API in GTK4 demos; hardcoded sample data/localization strings may not reflect real-world model updates.
- **Study notes:** Good reference for Builder-driven action/menu wiring and model-backed `GtkTreeView` setup.

## FILE: `sources/desktop/gtk/demos/gtk-demo/demo2layout.c`
- **Purpose:** Custom `GtkLayoutManager` (`Demo2Layout`) that projects children onto a rotating spherical surface using perspective transforms.
- **Important symbols/config:**  
  - State: `position`, `offset` (rotation axes).  
  - Geometry macros: `SX/SY/SZ`, `RADIANS`, `map_offset`.  
  - `allocate`: assumes 36 children per latitude ring (`j=i/36`, `k=i%36`), 10° steps, radius/center hardcoded (`r=300`, `x0=y0=300`), culls children with positive Z (back side), computes matrix via `perspective_3d(...)`, allocates with `GskTransform`.
  - `measure`: max child min/nat, with natural multiplied by 3.
- **Dependencies:** GTK layout manager API, Graphene matrices/points, GSK transforms, and local `four_point_transform.h`.
- **Integration role:** Backing layout engine for `Demo2Widget` (`gtk_widget_class_set_layout_manager_type`).
- **Risks:** No null check before measuring first child in `allocate` (possible crash if empty), hardcoded radius/center ignore container size, uniform-child-size assumption, and magic angular constants.
- **Study notes:** Read with `four_point_transform.c` to validate matrix math and with `demo2widget.c` to see animation inputs.

## FILE: `sources/desktop/gtk/demos/gtk-demo/demo2layout.h`
- **Purpose:** Public type/API declaration for `Demo2Layout`.
- **Important symbols/config:** `DEMO2_TYPE_LAYOUT`, `G_DECLARE_FINAL_TYPE`, constructor `demo2_layout_new()`, setters/getters for `position` and `offset`.
- **Dependencies:** GTK type system and `GtkLayoutManager` base class.
- **Integration role:** Interface consumed by `demo2widget.c` and any demo code controlling spherical rotation.
- **Risks:** API exposes raw floats without validation/clamping; callers can set arbitrary values.
- **Study notes:** Small, clean API boundary; behavior semantics live entirely in `demo2layout.c`.

## FILE: `sources/desktop/gtk/demos/gtk-demo/demo2widget.c`
- **Purpose:** Custom widget driving animated interaction for the spherical layout.
- **Important symbols/config:**  
  - Animation state (`start_time/end_time`, start/end position+offset, `orientation`, `direction`, `tick_id`).  
  - Tick callback `update_position()` does linear interpolation and advances in 10° steps every 0.5s.  
  - Actions: `"rotate"` with `(ii)` params and `"stop"`; key bindings for arrows and Escape.  
  - Custom `snapshot` skips children marked not visible by layout.
- **Dependencies:** `Demo2Layout`, GTK action/binding system, frame clock timing.
- **Integration role:** Host widget for children that should be rendered on the demo sphere; translates keyboard/actions into layout parameter updates.
- **Risks:** Direction/orientation values are not validated (external action calls could pass odd values), animation timing is fixed, and behavior depends on widget focus for key-driven control.
- **Study notes:** Key coordination point between input handling and layout transform updates; inspect consumer demo file for how children are populated.

## FILE: `sources/desktop/gtk/demos/gtk-demo/demo2widget.h`
- **Purpose:** Public API for `Demo2Widget`.
- **Important symbols/config:** `DEMO2_TYPE_WIDGET`, constructor, `add_child`, orientation/direction getter-setter API.
- **Dependencies:** GTK type system and widget base class.
- **Integration role:** External entry point for creating and controlling the animated spherical widget from demo code.
- **Risks:** Minimal header-level safeguards; semantic constraints are implicit (e.g., direction expected as -1/0/1).
- **Study notes:** Pair with `demo2layout.h` as the high-level control surface for the layoutmanager2 demo pipeline.

