# Research: sources/desktop/gtk/gtk/deprecated/gtkcellrendererprogress.c

Source group: `group-010573-fd0d6d2b4994`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gtk/deprecated/gtkcellrendererprogress.c`
- **Purpose:** Implements `GtkCellRendererProgress`, a deprecated cell renderer that paints a progress bar (determinate or pulsing) plus optional overlay text.
- **Important symbols/config:** Properties `value`, `text`, `pulse`, `text-xalign`, `text-yalign`, `orientation` (`GtkOrientable`), `inverted`; helpers `recompute_label()`, `get_bar_size()`, `get_bar_position()`.
- **Dependencies:** GObject property system, Pango layout measurement, `GtkSnapshot` rendering, `GtkStyleContext` classes (`trough`, `progressbar`), RTL direction handling.
- **Integration role:** Used by tree/list cell infrastructure; computes preferred size from text and snapshots themed bar/text with clipping so label is drawn differently inside/outside filled region.
- **Risks/study notes:** Height request uses `MIN (priv->min_h, h)` which may under-report height for taller custom labels; pulse/offset semantics are stateful and easy to misuse; all APIs are deprecated since 4.10 in favor of widget-based list content.

## `sources/desktop/gtk/gtk/deprecated/gtkcellrendererprogress.h`
- **Purpose:** Public type/macro/API declaration for `GtkCellRendererProgress`.
- **Important symbols/config:** `GTK_TYPE_CELL_RENDERER_PROGRESS`, cast/check macros, `gtk_cell_renderer_progress_new()`, autoptr cleanup macro.
- **Dependencies:** Includes deprecated `gtkcellrenderer.h`; inclusion gated to `<gtk/gtk.h>`.
- **Integration role:** ABI surface for code still using legacy cell renderers.
- **Risks/study notes:** Constructor is `GDK_DEPRECATED_IN_4_10`; migration target is `GtkProgressBar` in widget-based list views.

## `sources/desktop/gtk/gtk/deprecated/gtkcellrendererspin.c`
- **Purpose:** Implements `GtkCellRendererSpin` (subclass of `GtkCellRendererText`) to edit numeric text with a `GtkSpinButton`.
- **Important symbols/config:** Properties `adjustment`, `climb-rate`, `digits`; editing path key `GTK_CELL_RENDERER_SPIN_PATH`; overrides `start_editing`.
- **Dependencies:** `GtkAdjustment`, `GtkSpinButton`, `GtkEditable`, key controller (`GtkEventControllerKey`), parent text renderer `"edited"` contract.
- **Integration role:** Provides in-cell numeric editing where model mapping supplies both text and adjustment/range.
- **Risks/study notes:** Editing requires both `editable=TRUE` and non-NULL `adjustment`; string-to-double parse uses `g_strtod`; lifecycle relies on focus/editing-done callbacks and stored path data.

## `sources/desktop/gtk/gtk/deprecated/gtkcellrendererspin.h`
- **Purpose:** Public declaration for `GtkCellRendererSpin`.
- **Important symbols/config:** Type macros, `gtk_cell_renderer_spin_get_type()`, deprecated constructor, autoptr cleanup.
- **Dependencies:** Includes deprecated `gtkcellrenderertext.h`.
- **Integration role:** Exposes numeric cell editor renderer to GTK apps using legacy tree views.
- **Risks/study notes:** Deprecated in 4.10; replacement is direct widget usage (`GtkSpinButton`) in list item factories.

## `sources/desktop/gtk/gtk/deprecated/gtkcellrendererspinner.c`
- **Purpose:** Implements `GtkCellRendererSpinner`, a non-text activity indicator renderer.
- **Important symbols/config:** Properties `active`, `pulse`, `size` (`GtkIconSize`); custom draw helper `gtk_paint_spinner()` with 12-frame animation.
- **Dependencies:** `GtkSnapshot` + Cairo interop (`gtk_snapshot_append_cairo`), style/CSS icon sizing internals, math (`sin/cos`), widget direction/alignment.
- **Integration role:** Used for indefinite activity in tree/list cells by incrementing `pulse` on a timer.
- **Risks/study notes:** Animation advances only if caller updates `pulse`; relies on Cairo path drawing per frame (legacy path, not modern widget spinner); deprecated in 4.10.

## `sources/desktop/gtk/gtk/deprecated/gtkcellrendererspinner.h`
- **Purpose:** Public declaration for spinner cell renderer type.
- **Important symbols/config:** Type/cast macros, `gtk_cell_renderer_spinner_new()`, autoptr macro.
- **Dependencies:** Deprecated cell renderer base header.
- **Integration role:** Compatibility API for existing model/view code.
- **Risks/study notes:** Deprecated in 4.10; migrate to `GtkSpinner` widgets in list rows.

## `sources/desktop/gtk/gtk/deprecated/gtkcellrenderertext.c`
- **Purpose:** Core implementation of `GtkCellRendererText` (rendering/editing text plus extensive typography/style controls).  
  *Note: provided chunk is partial but includes major property/layout/editing paths.*
- **Important symbols/config:** Large property matrix (`text`, `markup`, attrs, font family/style/weight/size, foreground/background RGBA, `editable`, `ellipsize`, wrapping, alignment, placeholder, `*_set` flags); signal `edited`; helpers `get_layout()`, `get_size()`, fixed-height logic.
- **Dependencies:** Pango (layout/attrs/font metrics), GObject notify semantics, GTK snapshot/style contexts, `GtkEntry` as editor, deprecated tree internals for path metadata.
- **Integration role:** Base class for many specialized renderers; bridges model values -> styled text rendering and optional in-cell edit workflow.
- **Risks/study notes:** Very stateful property bookkeeping (`*_set`, notify ordering, markup vs text attr precedence) is fragile; editing lifecycle depends on focus/menu timing IDs; review underline/prelight and language ownership paths carefully in full source because this area is error-prone.

## `sources/desktop/gtk/gtk/deprecated/gtkcellrenderertext.h`
- **Purpose:** Public class definition/API for text cell renderer.
- **Important symbols/config:** Full class struct with `edited` virtual method, constructor, `gtk_cell_renderer_text_set_fixed_height_from_font()`.
- **Dependencies:** Deprecated `GtkCellRenderer` base.
- **Integration role:** Primary legacy text renderer API used by tree/list column bindings.
- **Risks/study notes:** Deprecated in 4.10; fixed-height API is performance-oriented but inflexible and easy to desync from font changes.

## `sources/desktop/gtk/gtk/deprecated/gtkcellrenderertoggle.c`
- **Purpose:** Implements `GtkCellRendererToggle` for checkbox/radio-like cells with activation signal.
- **Important symbols/config:** Properties `active`, `activatable`, `radio`, `inconsistent`; signal `toggled(path)`; snapshot builds transient CSS node named `check` or `radio`.
- **Dependencies:** GTK CSS/style internals (`GtkCssTransientNode`, icon snapshot), cell renderer state flags, deprecated tree path signal contract.
- **Integration role:** Standard boolean renderer in tree models; activation emits signal and application updates model state.
- **Risks/study notes:** API/function/property interactions can diverge (e.g., direct setters vs property notify expectations); rendering depends heavily on theme CSS metrics/padding; deprecated in 4.10.

## `sources/desktop/gtk/gtk/deprecated/gtkcellrenderertoggle.h`
- **Purpose:** Public API for toggle cell renderer.
- **Important symbols/config:** Constructor and getters/setters for `radio`, `active`, `activatable`; type macros and autoptr.
- **Dependencies:** Deprecated cell renderer header.
- **Integration role:** ABI surface for legacy check/radio cells in model-view UIs.
- **Risks/study notes:** Deprecated in 4.10; migration is widget-based toggle controls.

## `sources/desktop/gtk/gtk/deprecated/gtkcellview.c`
- **Purpose:** Implements `GtkCellView`, a widget that renders one model row via `GtkCellArea`/`GtkCellAreaContext`.
- **Important symbols/config:** Properties `model`, `cell-area`, `cell-area-context`, `draw-sensitive`, `fit-model`, `orientation`; interfaces `GtkCellLayout`, `GtkBuildable`, `GtkOrientable`.
- **Dependencies:** Tree model APIs (`GtkTreeRowReference`, row-changed signal), cell area measurement/snapshot APIs, orientation-aware context allocation, builder helpers.
- **Integration role:** Used by components like combo boxes to show a single selected row while reusing cell renderer pipelines and shared alignment contexts.
- **Risks/study notes:** `fit-model` can recurse entire model and be expensive; context-sharing/allocation rules are subtle; if model exists but no displayed row, snapshot intentionally draws nothing; deprecated in 4.10.

## `sources/desktop/gtk/gtk/deprecated/gtkcellview.h`
- **Purpose:** Public declarations for `GtkCellView`.
- **Important symbols/config:** Constructors (`new`, `new_with_context`, convenience text/markup/texture), model/displayed-row getters/setters, draw-sensitive/fit-model controls.
- **Dependencies:** Widget base + deprecated cell area/model headers.
- **Integration role:** Legacy single-row renderer widget API.
- **Risks/study notes:** Entire API marked deprecated in 4.10; modern UIs should use standard widget composition (e.g., `GtkBox` + regular widgets).

## `sources/desktop/gtk/gtk/deprecated/gtkcolorbutton.c`
- **Purpose:** Implements `GtkColorButton`, a button + swatch that opens a color chooser dialog.
- **Important symbols/config:** Properties `rgba`, `use-alpha` (from `GtkColorChooser`), plus `title`, `show-editor`, `modal`; signals `color-set` and action `activate`.
- **Dependencies:** Internal child `GtkButton` + `GtkColorSwatch`, `GtkColorChooserDialog`, drag-and-drop (`GtkDragSource`/`GtkDropTarget` with `GDK_TYPE_RGBA`), accessibility label updates.
- **Integration role:** Legacy preference-style color picker widget implementing `GtkColorChooser` interface and relaying chosen color.
- **Risks/study notes:** Dialog is lazily created/reused and parent-transient handling depends on root window state; `color-set` only fires on user confirmation (programmatic updates require `notify::rgba`); deprecated in 4.10 in favor of `GtkColorDialogButton`.

## `sources/desktop/gtk/gtk/deprecated/gtkcolorbutton.h`
- **Purpose:** Public API for `GtkColorButton`.
- **Important symbols/config:** Constructors, title getter/setter, modal getter/setter, type macros, autoptr.
- **Dependencies:** Includes `gtkbutton.h` and uses `GdkRGBA`.
- **Integration role:** Compatibility API for legacy color-picking button usage.
- **Risks/study notes:** Deprecated in 4.10; modern replacement is `GtkColorDialogButton`.

## `sources/desktop/gtk/gtk/deprecated/gtkcolorchooser.c`
- **Purpose:** Defines `GtkColorChooser` interface defaults and wrapper API.
- **Important symbols/config:** Interface properties `rgba`, `use-alpha`; signal `color-activated`; wrappers `get/set_rgba`, `get/set_use_alpha`, `add_palette`; private helper for checkerboard alpha pattern snapshot.
- **Dependencies:** GObject interface machinery, `GdkRGBA`, `GtkSnapshot`.
- **Integration role:** Shared contract implemented by color chooser widgets/dialog/button.
- **Risks/study notes:** `add_palette` is optional and guarded by iface method presence; behavior consistency depends on each implementation; interface is deprecated in 4.10 in favor of dialog-based API.

## `sources/desktop/gtk/gtk/deprecated/gtkcolorchooser.h`
- **Purpose:** Public interface declaration for `GtkColorChooser`.
- **Important symbols/config:** `GtkColorChooserInterface` methods (`get_rgba`, `set_rgba`, `add_palette`) and `color_activated` signal slot; public wrapper function declarations.
- **Dependencies:** GTK widget types, `GdkRGBA`, orientation enum.
- **Integration role:** ABI contract for all legacy color chooser implementations.
- **Risks/study notes:** Deprecated surface; new code should avoid implementing/consuming this interface directly.

## `sources/desktop/gtk/gtk/deprecated/gtkcolorchooserdialog.h`
- **Purpose:** Public declaration for `GtkColorChooserDialog`.
- **Important symbols/config:** Type macros, `gtk_color_chooser_dialog_new(title, parent)`.
- **Dependencies:** Deprecated `GtkDialog`.
- **Integration role:** Modal dialog implementation of the chooser interface used by `GtkColorButton`.
- **Risks/study notes:** Deprecated in 4.10; migrate to `GtkColorDialog`.

## `sources/desktop/gtk/gtk/deprecated/gtkcolorchooserprivate.h`
- **Purpose:** Private helper declarations for chooser internals.
- **Important symbols/config:** `_gtk_color_chooser_color_activated()` signal helper; `_gtk_color_chooser_snapshot_checkered_pattern()` drawing helper.
- **Dependencies:** Internal inclusion of chooser interface and snapshot.
- **Integration role:** Shared internal utilities across chooser-related widgets.
- **Risks/study notes:** Private header, not stable API; ties consumers to GTK internals.

## `sources/desktop/gtk/gtk/deprecated/gtkcolorchooserwidget.h`
- **Purpose:** Public declaration for `GtkColorChooserWidget` type and constructor.
- **Important symbols/config:** Type macros and `gtk_color_chooser_widget_new()`.
- **Dependencies:** Base widget header.
- **Integration role:** Standalone chooser widget variant in legacy API family.
- **Risks/study notes:** Deprecated in 4.10; replacement flow is dialog-based (`GtkColorDialog`).

