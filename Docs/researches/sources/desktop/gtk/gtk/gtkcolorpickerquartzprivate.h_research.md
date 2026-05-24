# Research: sources/desktop/gtk/gtk/gtkcolorpickerquartzprivate.h

Source group: `group-010512-358526e027e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/gtk/gtkcolordialog.c`
- **Purpose:** Implements `GtkColorDialog` (since 4.10), a small GObject configuration holder plus async API to present a color chooser and return a `GdkRGBA`.
- **Important symbols/config:** `GtkColorDialog` fields (`title`, `modal`, `with_alpha`), properties (`title`, `modal`, `with-alpha`), async entrypoints `gtk_color_dialog_choose_rgba()` / `_finish()`.
- **Dependencies:** GObject/GTask/GCancellable, `GtkDialogError`, deprecated `GtkColorChooserDialog` + `GtkColorChooser` backend, i18n `_()`.
- **Integration role:** Used by higher-level controls (notably `GtkColorDialogButton`) to centralize chooser options and produce async result/error semantics.
- **Risks:** Implementation relies on deprecated chooser APIs (wrapped in deprecation suppression); cancellation/error mapping is response-code based and could drift if dialog response behavior changes.
- **Study notes:** Lifecycle detail is important: task owns window via task data destroy notify, then `_finish()` clears task data to decouple destruction timing.

### `sources/desktop/gtk/gtk/gtkcolordialog.h`
- **Purpose:** Public API declaration for `GtkColorDialog`.
- **Important symbols/config:** Final type declaration, property getter/setters, async choose/finish functions; availability markers `GDK_AVAILABLE_IN_4_10`.
- **Dependencies:** `gdk/gdk.h`, `gtkwindow.h`, async GLib types via included headers.
- **Integration role:** Stable app-facing contract for color dialog configuration and async selection.
- **Risks:** `set_title()` in impl rejects `NULL`, while property spec default is `NULL`; callers should treat title as required when setting.
- **Study notes:** Keep ABI/version guards in mind when targeting pre-4.10 GTK.

### `sources/desktop/gtk/gtk/gtkcolordialogbutton.c`
- **Purpose:** Implements `GtkColorDialogButton`, a widget wrapping a button + swatch that launches `GtkColorDialog`.
- **Important symbols/config:** Internal members (`button`, `swatch`, `dialog`, `cancellable`, `color`), properties `dialog` and `rgba`, action signal `activate` (since 4.14), DnD handlers (`drop`, `drag_prepare`).
- **Dependencies:** `GtkColorDialog`, `GtkColorSwatch`, drag/drop controllers, accessibility APIs, async callback from `gtk_color_dialog_choose_rgba_finish()`.
- **Integration role:** Main convenience UI control linking color dialog async flow to persistent button state (`notify::rgba` updates).
- **Risks:** Requires non-`NULL` dialog for sensitivity; if dialog unset, button is intentionally insensitive. Async callback ignores error details (passes `NULL` error ptr), so failures are silently dropped.
- **Study notes:** Unroot cancels in-flight request and restores sensitivity, avoiding orphaned dialogs/tasks.

### `sources/desktop/gtk/gtk/gtkcolordialogbutton.h`
- **Purpose:** Public API for `GtkColorDialogButton`.
- **Important symbols/config:** Final type, constructor, dialog getter/setter, RGBA getter/setter; availability `GDK_AVAILABLE_IN_4_10`.
- **Dependencies:** `gtkbutton.h`, `gtkcolordialog.h`.
- **Integration role:** App-facing control API for dialog-backed color picking.
- **Risks:** Constructor consumes full transfer of `dialog`; ownership expectations matter.
- **Study notes:** `gtk_color_dialog_button_get_rgba()` returns internal pointer; treat as borrowed.

### `sources/desktop/gtk/gtk/gtkcoloreditor.c`
- **Purpose:** Internal editor widget implementing `GtkColorChooser` UI (HSV plane/sliders, hex entry, alpha, popups, eyedropper).
- **Important symbols/config:** `GtkColorEditor` state (template children + adjustments + popup state), chooser iface methods `get_rgba/set_rgba`, popup action `"color.edit"`, `use_alpha` handling.
- **Dependencies:** Internal widgets (`GtkColorPlane`, `GtkColorScale`, `GtkColorSwatch`), `gtkcolorutils`, `GtkColorPicker`, template resource `/org/gtk/libgtk/ui/gtkcoloreditor.ui`.
- **Integration role:** Core embedded color editing surface used by chooser widgets/dialogs.
- **Risks:** Complex bidirectional adjustment synchronization (scaled popup adjustments) can be fragile; text entry parse only applies on focus loss/apply path; deprecation-suppressed chooser interface usage remains.
- **Study notes:** Good file to trace keyboard/popup behavior and accessibility labeling updates for selected color.

### `sources/desktop/gtk/gtk/gtkcoloreditorprivate.h`
- **Purpose:** Private type declarations/macros for `GtkColorEditor`.
- **Important symbols/config:** Manual type macros + `gtk_color_editor_new()`.
- **Dependencies:** `gtkbox.h`.
- **Integration role:** Internal-only header for other GTK compilation units.
- **Risks:** Uses legacy macro style rather than newer `G_DECLARE_*`; maintainers must keep macros consistent manually.
- **Study notes:** Confirms editor is not public API.

### `sources/desktop/gtk/gtk/gtkcolorpicker.c`
- **Purpose:** Defines `GtkColorPicker` interface and platform backend selection factory.
- **Important symbols/config:** Interface methods `pick` / `pick_finish`, `gtk_color_picker_new()` selection order by platform.
- **Dependencies:** Backend constructors: portal/shell/kwin (Unix), quartz (macOS), win32.
- **Integration role:** Abstraction layer so color editor can request screen color sampling uniformly.
- **Risks:** Backend selection order impacts behavior/capabilities; if none initialize, returns `NULL`.
- **Study notes:** On Unix non-Apple, portal is preferred before compositor-specific DBus APIs.

### `sources/desktop/gtk/gtk/gtkcolorpickerkwin.c`
- **Purpose:** KWin DBus backend for `GtkColorPicker`.
- **Important symbols/config:** `GtkColorPickerKwin` with `kwin_proxy` and single active `task`; calls `org.kde.kwin.ColorPicker` `/ColorPicker` method `pick`.
- **Dependencies:** `GInitable`, `GDBusProxy`, `GTask`.
- **Integration role:** Fallback Linux backend when portal/gnome-shell path unavailable.
- **Risks:** Only one in-flight pick allowed (`if (picker->task) return` silently); assumes returned uint32 channel packing order.
- **Study notes:** Initable init validates name owner presence, not just interface creation.

### `sources/desktop/gtk/gtk/gtkcolorpickerkwinprivate.h`
- **Purpose:** Private declaration for KWin picker type and constructor.
- **Important symbols/config:** `GTK_TYPE_COLOR_PICKER_KWIN`, `gtk_color_picker_kwin_new()`.
- **Dependencies:** `gtkcolorpickerprivate.h`.
- **Integration role:** Internal backend wiring.
- **Risks:** Header marked includable only in GTK build context.
- **Study notes:** Availability macro is `GDK_AVAILABLE_IN_ALL` here.

### `sources/desktop/gtk/gtk/gtkcolorpickerportal.c`
- **Purpose:** XDG portal-based color picker backend via screenshot portal `PickColor`.
- **Important symbols/config:** Validates portal suitability/version (`2`), subscribes to request `Response` signal, parses `"color"` tuple `(ddd)`.
- **Dependencies:** `gdk_display_should_use_portal`, portal constants/utilities from `gtkprivate.h`, DBus.
- **Integration role:** Primary Unix backend for sandbox/portal-friendly environments.
- **Risks:** Strict version check (`version != 2` fails) may reject future-compatible versions; one active task constraint; generic error strings.
- **Study notes:** Asynchronous flow is split: method call returns immediately, result arrives on separate response signal path.

### `sources/desktop/gtk/gtk/gtkcolorpickerportalprivate.h`
- **Purpose:** Private portal backend declarations.
- **Important symbols/config:** final type + constructor.
- **Dependencies:** `gtkcolorpickerprivate.h`.
- **Integration role:** Internal compile-time glue for picker factory.
- **Risks:** No API availability annotation on constructor (internal-only anyway).
- **Study notes:** Mirrors structure of other backend private headers.

### `sources/desktop/gtk/gtk/gtkcolorpickerprivate.h`
- **Purpose:** Private interface contract for color picking abstraction.
- **Important symbols/config:** `GtkColorPickerInterface` vfuncs `pick/pick_finish`; wrapper functions.
- **Dependencies:** GLib async types, `gtkwindow.h` (indirect GTK/GDK types).
- **Integration role:** Shared contract implemented by all platform-specific pickers and consumed by color editor.
- **Risks:** Legacy interface macros (`G_TYPE_INSTANCE_GET_INTERFACE`) are older style.
- **Study notes:** Interface has `G_TYPE_INITABLE` prerequisite (enforced in implementation file).

### `sources/desktop/gtk/gtk/gtkcolorpickerquartz.c`
- **Purpose:** macOS Quartz backend using `NSColorSampler`.
- **Important symbols/config:** `GtkColorPickerQuartz` with Objective-C sampler; async callback bridges to `GTask`.
- **Dependencies:** AppKit (`NSColorSampler`, `NSColor`), GObject/GTask.
- **Integration role:** Apple-specific implementation selected by `gtk_color_picker_new()`.
- **Risks:** One-task-at-a-time limitation; cancellation path not exposed; assumes color components directly readable from selected color.
- **Study notes:** File is Objective-C-flavored C; ownership cleanup releases Objective-C object manually in finalize.

### `sources/desktop/gtk/gtk/gtkcolorpickerquartzprivate.h`
- **Purpose:** Private declarations for Quartz picker backend.
- **Important symbols/config:** final type + constructor.
- **Dependencies:** `gtkcolorpickerprivate.h`.
- **Integration role:** Internal backend registration.
- **Risks:** Build guarded by `__APPLE__` in caller, not here.
- **Study notes:** Standard internal header pattern.

### `sources/desktop/gtk/gtk/gtkcolorpickershell.c`
- **Purpose:** GNOME Shell DBus backend for screen color picking.
- **Important symbols/config:** Proxy to `org.gnome.Shell.Screenshot`, method `PickColor`, parses returned dict key `"color"`.
- **Dependencies:** DBus/GTask/GInitable.
- **Integration role:** Unix fallback after portal; before KWin in factory order.
- **Risks:** One active task only; silent early return on concurrent pick request; API depends on shell service availability.
- **Study notes:** init checks DBus name owner to ensure service is actually present.

### `sources/desktop/gtk/gtk/gtkcolorpickershellprivate.h`
- **Purpose:** Private declarations for Shell backend.
- **Important symbols/config:** final type + constructor.
- **Dependencies:** `gtkcolorpickerprivate.h`.
- **Integration role:** Internal picker backend wiring.
- **Risks:** Internal-only include guards enforced.
- **Study notes:** Same shape as KWin/Portal private headers.

### `sources/desktop/gtk/gtk/gtkcolorpickerwin32.c`
- **Purpose:** Windows backend using low-level mouse hook + desktop pixel sampling (`GetPixel`).
- **Important symbols/config:** Global hook state (`pickers`, `hook`), async `GTask` per picker, hook callback `mouse_proc`, thread worker `pick_color`.
- **Dependencies:** Win32 APIs (`SetWindowsHookEx`, `GetDC`, `GetPixel`, `UnhookWindowsHookEx`), GTask.
- **Integration role:** Windows implementation selected by picker factory.
- **Risks:** Global mutable hook/list state introduces concurrency/lifetime complexity; concurrent picks queued via global list; failure path returns generic I/O error.
- **Study notes:** Uses per-monitor DPI-aware screen coordinates note; hook removed when last picker completes.

### `sources/desktop/gtk/gtk/gtkcolorpickerwin32private.h`
- **Purpose:** Private declarations for Win32 picker backend.
- **Important symbols/config:** final type + constructor.
- **Dependencies:** `gtkcolorpickerprivate.h`.
- **Integration role:** Internal backend exposure.
- **Risks:** Internal-only guard.
- **Study notes:** Follows same backend header template.

### `sources/desktop/gtk/gtk/gtkcolorplane.c`
- **Purpose:** Implements 2D saturation/value plane widget for HSV color editing.
- **Important symbols/config:** Construct-only adjustments (`h_adj`, `s_adj`, `v_adj`), generated `GdkTexture`, gesture/key handlers, action `"color.edit"` trigger.
- **Dependencies:** `gtkcolorutils` (`gtk_hsv_to_rgb`), gestures, shortcuts, snapshot API, adjustments.
- **Integration role:** Core sub-widget used by `GtkColorEditor` to manipulate S/V visually.
- **Risks:** Texture regeneration on size/hue changes may be expensive for large sizes; bounds and keyboard stepping logic must stay consistent with adjustment ranges.
- **Study notes:** Crosshair rendering differs when focused vs unfocused; right-click/long-press opens edit popup via action.

### `sources/desktop/gtk/gtk/gtkcolorplaneprivate.h`
- **Purpose:** Private declaration for `GtkColorPlane`.
- **Important symbols/config:** type macros + constructor requiring three adjustments.
- **Dependencies:** `gtktypes.h`.
- **Integration role:** Internal API for color editor template/component construction.
- **Risks:** No public stability guarantees.
- **Study notes:** Constructor-only adjustment injection is key for editor wiring.

### `sources/desktop/gtk/gtk/gtkcolorscale.c`
- **Purpose:** Implements specialized `GtkScale` for hue and alpha channels with custom trough rendering.
- **Important symbols/config:** `GtkColorScaleType` (`HUE`/`ALPHA`), cached `hue_texture`, `gtk_color_scale_snapshot_trough()`, long-press/right-click opens `"color.edit"`.
- **Dependencies:** `gtkcolorutils`, range internals, snapshot gradients/checker pattern helper.
- **Integration role:** Slider components in `GtkColorEditor` for hue/alpha editing.
- **Risks:** Texture cache invalidation tied to dimensions only; correctness depends on type/size changes being handled; custom rendering relies on private range trough integration.
- **Study notes:** Alpha mode handles RTL horizontal direction when computing gradient endpoints.

### `sources/desktop/gtk/gtk/gtkcolorscaleprivate.h`
- **Purpose:** Private API for color scale widget/type.
- **Important symbols/config:** enum `GtkColorScaleType`, constructor, `set_rgba`, and custom trough snapshot hook.
- **Dependencies:** `gtkscale.h`.
- **Integration role:** Internal contract between color scale class and GTK rendering paths.
- **Risks:** Private snapshot hook coupling can break if range internals change.
- **Study notes:** Not public despite generic-looking API names.

### `sources/desktop/gtk/gtk/gtkcolorswatch.c`
- **Purpose:** Implements interactive color swatch widget with selection, popup menu, drag/drop, and accessibility state.
- **Important symbols/config:** properties (`rgba`, `selectable`, `has-menu`, `can-drop`, `can-drag`), actions (`color.select`, `color.customize`, `menu.popup`), style classes (`light`/`dark`, `activatable`).
- **Dependencies:** drag/drop controllers, gesture/key input, popover menu, snapshot + checker pattern helper.
- **Integration role:** Reusable color chip component used by button/editor and potentially palettes.
- **Risks:** Selection semantics combine state flags and custom actions; easy to regress keyboard/gesture parity. `set_icon` overwrites pointer without freeing old icon (potential leak pattern to verify in broader code style).
- **Study notes:** Preview color during drag-over uses drop target preloaded value for immediate visual feedback.

### `sources/desktop/gtk/gtk/gtkcolorswatchprivate.h`
- **Purpose:** Private header for swatch type and operations.
- **Important symbols/config:** constructors, RGBA/DnD/selectability APIs, action helpers (`select/activate/customize`).
- **Dependencies:** `gtkdrawingarea.h`.
- **Integration role:** Internal reuse across GTK color-related widgets.
- **Risks:** Internal API breadth implies many callsites; behavior changes ripple.
- **Study notes:** Exposes enough to treat swatch as shared primitive in color UI stack.

### `sources/desktop/gtk/gtk/gtkcolorutils.c`
- **Purpose:** Core color-space conversion utility implementation (HSV/HSL/HWB, Oklab/Oklch, sRGB-linear, XYZ, P3, Rec2020/Rec2100 PQ).
- **Important symbols/config:** public `gtk_hsv_to_rgb`/`gtk_rgb_to_hsv`; many private conversions declared in `gtkcolorutilsprivate.h`; gamma helpers; matrix-based transforms.
- **Dependencies:** math library, private GDK HSLA/RGBA conversion helpers.
- **Integration role:** Foundational math used by color widgets and potentially broader rendering/color pipelines.
- **Risks:** Numerical stability/precision and range assumptions are critical; several transforms accept unbounded intermediates and rely on caller discipline.
- **Study notes:** Public header exposes only HSV/RGB; broader gamut/HDR conversions are internal.

### `sources/desktop/gtk/gtk/gtkcolorutils.h`
- **Purpose:** Public color utility API.
- **Important symbols/config:** two exported conversions: `gtk_hsv_to_rgb`, `gtk_rgb_to_hsv`.
- **Dependencies:** GLib/GDK base types.
- **Integration role:** Stable external contract for common HSV<->RGB conversions.
- **Risks:** Limited API surface means callers needing advanced spaces must use other layers, not this public header.
- **Study notes:** Guarded as public GTK header inclusion only.

### `sources/desktop/gtk/gtk/gtkcolorutilsprivate.h`
- **Purpose:** Internal declarations for extended color conversions.
- **Important symbols/config:** APIs for HSL/HWB/Oklab/XYZ/P3/Rec2020/Rec2100 and linearization functions.
- **Dependencies:** includes public `gtkcolorutils.h`.
- **Integration role:** Internal math interface for advanced color workflows in GTK internals.
- **Risks:** Large surface area raises maintenance burden; consistency with implementation matrices/constants is crucial.
- **Study notes:** Useful map of available internal color transforms without scanning full `.c`.

### `sources/desktop/gtk/gtk/gtkcolumnview.c`
- **Purpose:** Main implementation of `GtkColumnView` and internal `GtkColumnListView` subclass for multi-column list presentation, sizing, sorting, selection, and interactive column resize/reorder.
- **Important symbols/config:** `GtkColumnView` state (`columns`, `header`, `listview`, `sorter`, `hadjustment`, drag/autoscroll flags), properties (model, separators, reorderable, factories, tab behavior, sorter, scrollability), signal `activate`.
- **Dependencies:** many internal list/column classes (`GtkColumnViewColumn`, row/cell widgets, sorter), `GtkScrollable`, gestures/controllers, adjustments, CSS/accessibility.
- **Integration role:** High-level public widget orchestrating header row + list view with per-column factories and user interactions.
- **Risks:** Complex drag/resize/autoscroll state machine is sensitive to edge cases; header interaction code has a suspicious unref-before-use pattern in `header_pressed` (needs careful audit). Factory inert/active transitions depend on root/visibility lifecycle correctness.
- **Study notes:** Key architectural split: header and body are separate child widgets but share column allocation logic via `gtk_column_view_allocate_columns()`.

### `sources/desktop/gtk/gtk/gtkcolumnview.h`
- **Purpose:** Public API for `GtkColumnView`.
- **Important symbols/config:** column management APIs, model binding, sorter access, UI behavior toggles, row/header factories, scroll-to API (since 4.12 additions).
- **Dependencies:** selection/sorting model headers.
- **Integration role:** App-facing contract for table-like list UIs.
- **Risks:** Correct use requires pairing `get_sorter()` with sort model and per-column sorters; API doesn’t enforce that wiring.
- **Study notes:** Versioned additions (`4.12`) indicate evolving list framework capabilities.

### `sources/desktop/gtk/gtk/gtkcolumnviewcell.c`
- **Purpose:** Implements `GtkColumnViewCell` list item object for per-cell factory population in `GtkColumnView`.
- **Important symbols/config:** properties (`child`, `focusable`, read-only `item/position/selected`), internal link to `GtkColumnViewCellWidget`, helper `gtk_column_view_cell_do_notify()`.
- **Dependencies:** `GtkListItem` base + internal `GtkListItemBase` accessors.
- **Integration role:** Bridge between app factory code and internal cell widget binding lifecycle.
- **Risks:** Bound/unbound state requires null checks everywhere; child ownership and synchronization with `self->cell` must stay consistent.
- **Study notes:** `focusable` defaults to `FALSE` in init; API docs mention focusability semantics are important for keyboard activation.

### `sources/desktop/gtk/gtk/gtkcolumnviewcell.h`
- **Purpose:** Public/internal-exported header for `GtkColumnViewCell` (since 4.12).
- **Important symbols/config:** getters for item/position/selected/focusable; child setter/getter; internal type declaration macro `GDK_DECLARE_INTERNAL_TYPE`.
- **Dependencies:** `gtklistitem.h`.
- **Integration role:** Used by list item factories when populating column cells.
- **Risks:** Mixed “internal type declaration” with documented API may confuse consumers about intended stability scope.
- **Study notes:** `get_item()` returns `gpointer`/`GObject` typed item; casting is caller responsibility.

### `sources/desktop/gtk/gtk/gtkcolumnviewcellprivate.h`
- **Purpose:** Private structure definition and internals for `GtkColumnViewCell`.
- **Important symbols/config:** struct fields (`cell`, `child`, `focusable`), internal constructor and notify helper.
- **Dependencies:** private cell widget/list item headers.
- **Integration role:** Enables tight coupling between public cell object and internal rendering widget.
- **Risks:** Direct struct exposure means internal layout changes require coordinated rebuild across GTK internals.
- **Study notes:** Confirms ownership comment: `cell` “has a reference”, so dispose asserts are intentional guardrails.

