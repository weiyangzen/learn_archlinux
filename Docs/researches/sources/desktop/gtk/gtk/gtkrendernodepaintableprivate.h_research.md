# Research: sources/desktop/gtk/gtk/gtkrendernodepaintableprivate.h

Source group: `group-010548-c1dc30e9e47e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/gtk/gtk/gtkrecentmanager.c`
- **Purpose:** Implements `GtkRecentManager` and boxed `GtkRecentInfo` for per-user recent resources persisted as XBEL (`recently-used.xbel`).
- **Important symbols/config:** `GTK_RECENTLY_USED_FILE`, `MAX_LIST_SIZE`, `GTK_RECENT_DEFAULT_MIME`, singleton `recent_manager_singleton`, signal `changed`, properties `filename`/`size`, delayed coalesced writes via `gtk_recent_manager_changed()`.
- **Dependencies:** GLib/GObject, GIO (`GFile`, async info query, file monitor), `GBookmarkFile` as backing store, GTK settings (`gtk-recent-files-enabled`, `gtk-recent-files-max-age`).
- **Integration role:** Central recent-file DB for GTK apps; reads/writes bookmark file, monitors external file edits, exposes add/remove/move/lookup/list APIs and URI/display/icon helpers.
- **Risks:** Heavy statefulness (dirty bit + timeout + monitor) makes lifecycle/order bugs possible; strong assumptions about metadata availability (`modified` timestamps, settings existence); async `add_item` always returns `TRUE` before actual add completes.
- **Study notes:** Track flow `add_item -> async query -> add_full -> changed signal -> real_changed write`; compare `is_dirty` write path vs non-dirty reload path; inspect `_gtk_recent_manager_sync()` for forced flush semantics.

### FILE: `sources/desktop/gtk/gtk/gtkrecentmanager.h`
- **Purpose:** Public API for recent manager and recent info.
- **Important symbols/config:** `GtkRecentData`, `GtkRecentManagerError`, `GTK_RECENT_MANAGER_ERROR` domain, full accessor set on `GtkRecentInfo`.
- **Dependencies:** GDK/GTK type system, `GAppInfo`, `GDateTime`, `GIcon`.
- **Integration role:** Contract used by applications and widgets that show/manage recent resources.
- **Risks:** API is broad and mostly runtime-validated; callers must manage ownership conventions carefully (`transfer full/none` mix).
- **Study notes:** Keep error enum and docs aligned with implementation branches in `.c`.

### FILE: `sources/desktop/gtk/gtk/gtkrecentmanagerprivate.h`
- **Purpose:** Private hook declaration.
- **Important symbols/config:** `_gtk_recent_manager_sync()`.
- **Dependencies:** Includes public recent manager header.
- **Integration role:** Internal forced sync point for singleton flush.
- **Risks:** Private API misuse could force unexpected disk writes.
- **Study notes:** Used to guarantee persistence at controlled times.

### FILE: `sources/desktop/gtk/gtk/gtkrenderbackground.c`
- **Purpose:** CSS background renderer to `GtkSnapshot` (color, image layers, repeat modes, blend modes, shadows).
- **Important symbols/config:** `gtk_css_style_snapshot_background()`, layer renderer `gtk_theming_background_snapshot_layer()`, clip/origin/size/repeat calculations, round/space repeat handling.
- **Dependencies:** Internal CSS value types, `GtkCssBoxes`, `GtkSnapshot`, GSK rounded rect and blend APIs, `GtkCssImage`.
- **Integration role:** Core paint pipeline stage for widget backgrounds.
- **Risks:** Complex push/pop snapshot stack discipline; geometry rounding and repeat math can cause subtle visual seams.
- **Study notes:** Read from top-level snapshot function down to per-layer logic; verify CSS-spec mapping for `round`/`space`.

### FILE: `sources/desktop/gtk/gtk/gtkrenderbackgroundprivate.h`
- **Purpose:** Private declaration of background snapshot entrypoint.
- **Important symbols/config:** `gtk_css_style_snapshot_background()`.
- **Dependencies:** CSS box/style internal types and snapshot types.
- **Integration role:** Internal renderer interface between style engine and paint code.
- **Risks:** None beyond signature drift.
- **Study notes:** Thin header; behavior lives entirely in `.c`.

### FILE: `sources/desktop/gtk/gtk/gtkrenderborder.c`
- **Purpose:** Renders CSS borders/outlines including `border-image`.
- **Important symbols/config:** `GtkBorderImage`, `gtk_border_image_render()`, `snapshot_border()`, handling of styles (`solid/dashed/dotted/double/groove/ridge/inset/outset`), outline renderer.
- **Dependencies:** Cairo, internal CSS value helpers, GDK color/HSL conversions, GSK rounded rect helpers, `GtkSnapshot`.
- **Integration role:** Border/outline paint stage in widget rendering.
- **Risks:** High branch complexity and per-style math; many floating-point transforms/dash patterns can produce edge artifacts; center border-image tile intentionally skipped.
- **Study notes:** Separate mental model into two paths: border-image path vs normal style/color path.

### FILE: `sources/desktop/gtk/gtk/gtkrenderborderprivate.h`
- **Purpose:** Private declarations for border and outline snapshot functions.
- **Important symbols/config:** `gtk_css_style_snapshot_border()`, `gtk_css_style_snapshot_outline()`.
- **Dependencies:** CSS boxes + snapshot.
- **Integration role:** Internal paint pipeline linkage.
- **Risks:** Minimal.
- **Study notes:** Signature-only file.

### FILE: `sources/desktop/gtk/gtk/gtkrendericon.c`
- **Purpose:** Renders CSS icons from style image source or arbitrary `GdkPaintable`.
- **Important symbols/config:** `gtk_css_style_snapshot_icon()`, `gtk_css_style_snapshot_icon_paintable()`, icon filter/shadow/transform pipeline, symbolic paintable color+weight handling.
- **Dependencies:** Internal CSS filter/transform/shadow/color code, `GtkSymbolicPaintable`, `GskTransform`.
- **Integration role:** Used by controls/themes that style iconography via CSS properties.
- **Risks:** Transform origin is hardcoded to center (`TODO` comment), so custom origin behavior is unavailable.
- **Study notes:** Snapshot order matters: filter push, shadow push, draw, shadow pop, filter pop.

### FILE: `sources/desktop/gtk/gtk/gtkrendericonprivate.h`
- **Purpose:** Private icon snapshot API declarations.
- **Important symbols/config:** two snapshot functions (style image and paintable).
- **Dependencies:** GTK/GSK/GDK paintable types.
- **Integration role:** Internal icon renderer contract.
- **Risks:** Minimal.
- **Study notes:** Thin header.

### FILE: `sources/desktop/gtk/gtk/gtkrenderlayout.c`
- **Purpose:** Renders text layouts and insertion caret with CSS text color/shadow/caret settings.
- **Important symbols/config:** `gtk_css_style_snapshot_layout()`, `gtk_css_style_snapshot_caret()`, shadow loop, color-glyph masking path, caret geometry in `draw_insertion_cursor()`.
- **Dependencies:** Pango, Cairo, GTK snapshot, GTK settings (`gtk-split-cursor`, `gtk-cursor-aspect-ratio`), GDK seat/keyboard direction.
- **Integration role:** Text paint/cursor logic for editable and display widgets.
- **Risks:** Caret math is sensitive to rounding and bidi direction; split-cursor behavior depends on input device direction availability.
- **Study notes:** Follow caret flow: settings + layout caret positions -> choose primary/secondary cursor -> snapshot insertion cursor.

### FILE: `sources/desktop/gtk/gtk/gtkrenderlayoutprivate.h`
- **Purpose:** Private declarations for layout and caret snapshot functions.
- **Important symbols/config:** `gtk_css_style_snapshot_layout()`, `gtk_css_style_snapshot_caret()`.
- **Dependencies:** CSS boxes, display, layout types.
- **Integration role:** Connects style/text rendering modules.
- **Risks:** Minimal.
- **Study notes:** Header is straightforward API surface.

### FILE: `sources/desktop/gtk/gtk/gtkrendernodepaintable.c`
- **Purpose:** Implements `GtkRenderNodePaintable`, a `GdkPaintable` wrapper around a `GskRenderNode`.
- **Important symbols/config:** paintable interface `snapshot/get_flags/get_intrinsic_width/get_intrinsic_height`, static flags (`STATIC_CONTENTS|STATIC_SIZE`), ctor `gtk_render_node_paintable_new()`.
- **Dependencies:** GObject, GDK paintable API, GTK snapshot, GSK render nodes, graphene rects.
- **Integration role:** Bridges render nodes into paintable-based APIs.
- **Risks:** Scaling uses `ceilf` intrinsic size and clip bounds; can subtly alter pixel alignment.
- **Study notes:** Lifecycle is simple: hold node ref, unref in `dispose`.

### FILE: `sources/desktop/gtk/gtk/gtkrendernodepaintableprivate.h`
- **Purpose:** Private type declaration and accessors for render-node paintable.
- **Important symbols/config:** `GTK_TYPE_RENDER_NODE_PAINTABLE`, ctor/getter declarations.
- **Dependencies:** GSK, GDK paintable.
- **Integration role:** Internal reusable wrapper interface.
- **Risks:** Minimal.
- **Study notes:** Keep type macro and implementation class in sync.

### FILE: `sources/desktop/gtk/gtk/gtkrevealer.c`
- **Purpose:** Implements `GtkRevealer` widget (animated show/hide child with multiple transition types).
- **Important symbols/config:** properties (`transition-type`, `transition-duration`, `reveal-child`, `child-revealed`, `child`), `GtkProgressTracker` tick animation, RTL transition remapping, fade/slide/swing and new fade-slide variants.
- **Dependencies:** GtkWidget lifecycle/measure/allocate/snapshot APIs, GSK transforms (including 3D perspective/rotation), GTK settings animation flag, buildable interface.
- **Integration role:** General-purpose container for animated disclosure in GTK UI.
- **Risks:** Size scaling and reverse-allocation logic is numerically delicate (explicitly documented in comments); animation state (`current_pos/target_pos/tick_id`) must stay consistent across map/unmap.
- **Study notes:** Core control path is `set_reveal_child -> start_animation -> tick callback -> set_position`; measure/allocate behavior changes per transition.

### FILE: `sources/desktop/gtk/gtk/gtkrevealer.h`
- **Purpose:** Public API and enum for `GtkRevealer`.
- **Important symbols/config:** `GtkRevealerTransitionType` includes fade-slide variants (since 4.22), setters/getters for child/transition/reveal state.
- **Dependencies:** GtkWidget API.
- **Integration role:** App-facing contract for animated child visibility.
- **Risks:** Callers may misread `reveal-child` vs `child-revealed` semantics during animation.
- **Study notes:** Enum docs map directly to runtime behavior in `.c` (including RTL inversion logic).

### FILE: `sources/desktop/gtk/gtk/gtkroot.c`
- **Purpose:** Implements `GtkRoot` interface defaults and wrappers.
- **Important symbols/config:** interface methods `get_display`, `get_constraint_solver`, `get_focus`, `set_focus`; layout hooks `gtk_root_start_layout/stop_layout/queue_restyle`.
- **Dependencies:** `GtkNative` prerequisite, widget/native private internals, GDK display.
- **Integration role:** Defines root-level responsibilities for widget trees (display/focus/layout trigger).
- **Risks:** Default methods mostly no-op/NULL; implementations must override appropriately.
- **Study notes:** `queue_restyle()` currently delegates to layout queueing, not a separate restyle scheduler.

### FILE: `sources/desktop/gtk/gtk/gtkroot.h`
- **Purpose:** Public `GtkRoot` interface declaration.
- **Important symbols/config:** `G_DECLARE_INTERFACE(GtkRoot, ...)`, public display/focus getters/setters.
- **Dependencies:** GDK + GtkWidget.
- **Integration role:** Public abstraction for root widgets like `GtkWindow`.
- **Risks:** Limited API surface; advanced behavior is private/internal.
- **Study notes:** Pair with `gtkrootprivate.h` for full internal contract.

### FILE: `sources/desktop/gtk/gtk/gtkrootprivate.h`
- **Purpose:** Private extension of `GtkRootInterface`.
- **Important symbols/config:** adds constraint solver getter and layout/restyle internal hooks.
- **Dependencies:** `GtkConstraintSolver` private API.
- **Integration role:** Internal root orchestration (constraints/layout pipeline).
- **Risks:** Internal ABI can shift; implementations must match function table shape.
- **Study notes:** Key for understanding GTK’s constraint-layout integration point.

### FILE: `sources/desktop/gtk/gtk/gtkroundedbox.c`
- **Purpose:** Geometry/path helpers for rounded rectangles used by border rendering.
- **Important symbols/config:** arc path cache (`append_arc` with hash table), `_gtk_rounded_box_guess_length()`, per-side path builders and ring-segment path builders (`_path_top/right/bottom/left`).
- **Dependencies:** Cairo path APIs, GSK rounded rect geometry, GTK CSS side enums.
- **Integration role:** Shared low-level primitive for dashed/dotted/complex border drawing.
- **Risks:** Static arc cache is process-global and never freed (intentional cache, but permanent memory footprint); precision-sensitive arc/path math.
- **Study notes:** Understand this file before modifying border stroke logic in `gtkrenderborder.c`.

### FILE: `sources/desktop/gtk/gtk/gtkroundedboxprivate.h`
- **Purpose:** Private declarations for rounded-box geometry helpers.
- **Important symbols/config:** length estimator and side/path constructors.
- **Dependencies:** Cairo, GSK, GTK enums/types.
- **Integration role:** Exposes shared geometry utility API to renderers.
- **Risks:** Signature mismatches would impact multiple render modules.
- **Study notes:** Functions map 1:1 to implementations in `gtkroundedbox.c`.

