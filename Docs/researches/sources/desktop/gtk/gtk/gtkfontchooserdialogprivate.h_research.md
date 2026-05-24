# Research: sources/desktop/gtk/gtk/gtkfontchooserdialogprivate.h

Source group: `group-010528-e24ef02212ce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gtk/gtkflattenlistmodel.c`
- **Purpose:** Implements `GtkFlattenListModel`, a `GListModel` adapter that flattens a model-of-models into one linear item stream, while exposing section boundaries via `GtkSectionModel`.
- **Important symbols/config:** `FlattenNode` (per child model), `FlattenAugment` (`n_items`, `n_models` subtree aggregates), `self->items` (`GtkRbTree`), properties `item-type`, `model`, `n-items`; callbacks `gtk_flatten_list_model_items_changed_cb` (inner model updates) and `gtk_flatten_list_model_model_items_changed_cb` (outer model updates).
- **Dependencies:** `GObject`, `GListModel`, `GtkSectionModel`, private `gtkrbtreeprivate.h` for augmented tree indexing.
- **Integration role:** Used where UI/data code needs cheap global index lookup across many child models and section-aware views. Emits `g_list_model_items_changed()` and `notify::n-items` to keep bindings in sync.
- **Risks/study notes:** Assumes outer model items are `GListModel` instances (no explicit type guard in `add_items`); misuse can fail at runtime. Correctness depends on RB-tree augment maintenance and dirty-marking on child changes. `item-type` is always `G_TYPE_OBJECT`, so consumers needing stricter item typing must validate separately.

## `sources/desktop/gtk/gtk/gtkflattenlistmodel.h`
- **Purpose:** Public API declaration for `GtkFlattenListModel`.
- **Important symbols/config:** `G_DECLARE_FINAL_TYPE`, ctor `gtk_flatten_list_model_new()`, mutator/accessors for source model, and `gtk_flatten_list_model_get_model_for_item()`.
- **Dependencies:** `gdk/gdk.h` + `GListModel` types via GTK headers.
- **Integration role:** Entry point for apps/internal GTK code to flatten nested list models without manual index mapping.
- **Risks/study notes:** API contracts imply nullable model support; callers should handle `NULL` returns from lookup/getters for out-of-range and unset-model cases.

## `sources/desktop/gtk/gtk/gtkflowbox.c`
- **Purpose:** Full implementation of `GtkFlowBox` and `GtkFlowBoxChild`: reflow layout container with selection, keyboard navigation, filtering/sorting, model binding, and rubberband selection/autoscroll.
- **Important symbols/config:**  
  - Child state: `GtkFlowBoxChildPrivate` (`iter`, `selected`, wrapped `child`).  
  - Box state: `GtkFlowBoxPrivate` (orientation, spacing, homogeneous mode, min/max children per line, `GSequence *children`, selection state, filter/sort callbacks, gesture/autoscroll state, optional `bound_model`).  
  - Properties: orientation, homogeneous, row/column spacing, min/max children per line, selection mode, activate-on-single-click, accept-unpaired-release.  
  - Signals: `child-activated`, `selected-children-changed`, keybinding action signals (`move-cursor`, `select-all`, etc.).
- **Dependencies:** Core GTK widget system, `GtkBuildable`, `GtkOrientable`, event controllers/gestures, `GtkAdjustment`, CSS/snapshot rendering, `GSequence`, `GListModel`.
- **Integration role:** High-level grid-like selectable container used in app UIs; supports both manual child management and `bind_model()`-driven population.
- **Risks/study notes:**  
  - Complex measure/allocate paths (homogeneous vs aligned modes, both orientations) are regression-prone.  
  - Model binding is intentionally incompatible with in-widget sort/filter functions (warns, but behavior surprises are possible).  
  - Selection/rubberband behavior depends on gesture sequencing and viewport adjustments; edge cases around unpaired release and autoscroll are subtle.  
  - Uses deprecated allocation getters in some navigation/drawing paths (guarded with deprecation ignores), so future refactors should revisit.

## `sources/desktop/gtk/gtk/gtkflowbox.h`
- **Purpose:** Public API surface for `GtkFlowBox` and `GtkFlowBoxChild`.
- **Important symbols/config:** Type macros, child/widget creation and insertion/removal APIs, selection APIs, adjustment hooks, sort/filter callback typedefs, model binding API.
- **Dependencies:** `gtkwidget.h` and GTK core types (`GtkAdjustment`, `GtkSelectionMode`, `GListModel`).
- **Integration role:** Contract used by application code and bindings for flow layouts with selection.
- **Risks/study notes:** `GTK_FLOW_BOX_CHILD_GET_CLASS` uses `EG_TYPE_FLOW_BOX_CHILD` in this snippet, which appears inconsistent with `GTK_TYPE_FLOW_BOX_CHILD`; verify header source because this would be a macro-level break if literal.

## `sources/desktop/gtk/gtk/gtkflowboxprivate.h`
- **Purpose:** Private header exposing internal helper `gtk_flow_box_disable_move_cursor()`.
- **Important symbols/config:** Single internal function declaration.
- **Dependencies:** Includes public `gtkflowbox.h`.
- **Integration role:** Lets other GTK internals temporarily disable cursor-move key handling in `GtkFlowBox`.
- **Risks/study notes:** Private API only; external consumers should not rely on it.

## `sources/desktop/gtk/gtk/gtkfontchooserdialog.c`
- **Purpose:** Implements deprecated `GtkFontChooserDialog` wrapper around `GtkFontChooserWidget`, forwarding `GtkFontChooser` interface behavior to embedded chooser.
- **Important symbols/config:**  
  - Struct holds `fontchooser`, `select_button`, `cancel_button`, optional `tweak_button`.  
  - Uses `_gtk_font_chooser_install_properties()` and `_gtk_font_chooser_set_delegate()`.  
  - Template resource `/org/gtk/libgtk/ui/gtkfontchooserdialog.ui`.  
  - `setup_tweak_button()` creates headerbar toggle bound to widget tweak action (`font.tweak`).
- **Dependencies:** Deprecated font chooser interfaces/widgets, `GtkDialog`, `GtkBuildable`, header bar/actions, key controller forwarding, accessibility, SVG/image helpers.
- **Integration role:** Legacy dialog API compatibility layer; still exposes internal children via `GtkBuildable`.
- **Risks/study notes:** Deprecated since 4.10; migration target is `GtkFontDialog`. Property forwarding means behavior depends heavily on embedded chooser implementation.

## `sources/desktop/gtk/gtk/gtkfontchooserdialogprivate.h`
- **Purpose:** Private extension for dialog internals.
- **Important symbols/config:** Declares `gtk_font_chooser_dialog_set_filter(GtkFilter*)`.
- **Dependencies:** Deprecated dialog header plus `GtkFilter`.
- **Integration role:** Internal bridge so other GTK components can apply filtering to the embedded chooser widget.
- **Risks/study notes:** Not stable API; tied to deprecated dialog stack.

## `sources/desktop/gtk/gtk/gtkfontchooserutils.c`
- **Purpose:** Shared utility for implementing `GtkFontChooser` by delegation rather than reimplementing interface logic.
- **Important symbols/config:**  
  - Quark-based delegate storage: `GTK_FONT_CHOOSER_DELEGATE_QUARK`, `_gtk_font_chooser_delegate_get_quark()`.  
  - Interface method forwarders (`delegate_get_font_family/face/size`, filter/map methods).  
  - Signal/property forwarding: `delegate_notify`, `delegate_font_activated`.  
  - `_gtk_font_chooser_install_properties()` overrides chooser properties onto host class.
- **Dependencies:** `GObject` qdata/signals, deprecated font chooser interface/private headers, Pango font types.
- **Integration role:** Core plumbing used by `GtkFontChooserDialog` (and similar wrappers) to transparently proxy chooser API.
- **Risks/study notes:** Lifetime assumptions are implicit: delegate is stored as qdata without refcount management here, so owner objects must keep delegate alive correctly. Property forwarding only notifies properties present on chooser interface.

## `sources/desktop/gtk/gtk/gtkfontchooserutils.h`
- **Purpose:** Private declarations/constants for font chooser delegation utilities.
- **Important symbols/config:** `GtkFontChooserProp` enum starts at `0x4000` to avoid property ID collisions; declarations for property install, iface init, delegate set, and quark getter.
- **Dependencies:** `deprecated/gtkfontchooserprivate.h`.
- **Integration role:** Header contract for internal modules implementing chooser delegation.
- **Risks/study notes:** Property ID offset strategy is critical; reusing overlapping IDs in consumer classes would corrupt property dispatch.

