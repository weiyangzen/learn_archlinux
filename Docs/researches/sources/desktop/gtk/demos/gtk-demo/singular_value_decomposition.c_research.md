# Research: sources/desktop/gtk/demos/gtk-demo/singular_value_decomposition.c

Source group: `group-010383-911f36ba8cd7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/demos/gtk-demo/script-names.c`
- **Purpose:** Static lookup table mapping `GUnicodeScript` and HarfBuzz `hb_script_t` to translatable script names.
- **Important symbols/config:** `scripts[]`, `get_script_name()`, `get_script_name_for_tag()`, `HB_VERSION_ATLEAST` guards with `HB_SCRIPT_INVALID` fallback.
- **Dependencies/integration:** GLib i18n (`g_dpgettext2`, `NC_`), HarfBuzz (`hb_script_from_iso15924_tag`); supports script labeling in demo text/font features.
- **Risks/study notes:** Table must stay aligned with GLib/HarfBuzz enums; mismatch or missing entries yields `NULL`/unknown labels.

### `sources/desktop/gtk/demos/gtk-demo/script-names.h`
- **Purpose:** Public interface for script-name lookups.
- **Important symbols/config:** `get_script_name(GUnicodeScript)`, `get_script_name_for_tag(guint32)`, `G_BEGIN_DECLS`.
- **Dependencies/integration:** Included where script display from Unicode/script tags is needed.
- **Risks/study notes:** API assumes caller handles possible `NULL` returns.

### `sources/desktop/gtk/demos/gtk-demo/search_entry.c`
- **Purpose:** Demo of `GtkSearchEntry` + `GtkSearchBar` delayed search behavior.
- **Important symbols/config:** `search_changed_cb`, property binding `active <-> search-mode-enabled`, key capture via `gtk_search_bar_set_key_capture_widget`.
- **Dependencies/integration:** GTK widgets/signals; demo toggles one static window instance.
- **Risks/study notes:** Very simple “echo” search; no async/cancellation patterns shown.

### `sources/desktop/gtk/demos/gtk-demo/settings-key.c`
- **Purpose:** Wraps boxed `GSettingsSchemaKey` in a `GObject` for property binding/list usage.
- **Important symbols/config:** `SettingsKey` type, readable props (`name`, `summary`, `value`, `type`, `default-value`), `settings_key_get_search_string()`.
- **Dependencies/integration:** GSettings/GVariant APIs; likely used by settings browser/list demos.
- **Risks/study notes:** `PROP_VALUE` and defaults serialize variants as strings (display-oriented, not type-safe editing).

### `sources/desktop/gtk/demos/gtk-demo/settings-key.h`
- **Purpose:** Type declaration and utility API for `SettingsKey`.
- **Important symbols/config:** `G_DECLARE_FINAL_TYPE`, constructors/getters/search-string helper.
- **Dependencies/integration:** Included by code that needs schema-key objects in model/view.
- **Risks/study notes:** Ownership of returned raw pointers (`GSettingsSchemaKey*`, `GSettings*`) should be respected by callers.

### `sources/desktop/gtk/demos/gtk-demo/shadertoy.c`
- **Purpose:** Interactive fragment-shader demo with editable shader text and preset thumbnails.
- **Important symbols/config:** Global `demo_window/shadertoy/textbuffer`, `run()`, `new_shadertoy()`, resource shaders (`/shadertoy/*.glsl`).
- **Dependencies/integration:** `GtkGLArea` via custom `GtkShadertoy`, resource system, `gtk_graphics_offload_new`.
- **Risks/study notes:** No compile/error feedback path in UI; bad shader input likely fails silently or via internal widget handling.

### `sources/desktop/gtk/demos/gtk-demo/shortcut_triggers.c`
- **Purpose:** Minimal demo for `GtkShortcutController` and custom trigger creation.
- **Important symbols/config:** `create_ctrl_g()`, `create_x()`, `shortcuts[]` descriptor table, callback action printing activation.
- **Dependencies/integration:** GTK shortcut APIs, global-scope shortcut controllers per row.
- **Risks/study notes:** Global shortcut scope in demo can capture keys broadly; real apps may prefer local/managed scope.

### `sources/desktop/gtk/demos/gtk-demo/shortcuts-boxes.ui`
- **Purpose:** Declarative `GtkShortcutsWindow` content for a “Boxes” style app.
- **Important symbols/config:** Section `shortcuts`; groups `Overview`, `Box Creation and Properties`, `Box Display`; LTR/RTL-specific rows.
- **Dependencies/integration:** Loaded by `shortcuts.c` using object id `shortcuts-boxes`.
- **Risks/study notes:** Static accelerator docs can drift from actual app bindings if not kept synchronized.

### `sources/desktop/gtk/demos/gtk-demo/shortcuts-builder.ui`
- **Purpose:** Large multi-section shortcut overlay for an editor/terminal scenario.
- **Important symbols/config:** Sections `editor` and `terminal`, gesture-based `shortcut-type`, special accelerator examples.
- **Dependencies/integration:** Loaded by `show_shortcuts(window, "shortcuts-builder", ...)`.
- **Risks/study notes:** Some entries are illustrative/weird (“tea”, control combos); not all are practical defaults.

### `sources/desktop/gtk/demos/gtk-demo/shortcuts-clocks.ui`
- **Purpose:** Shortcut overlay content for “Clocks” app views.
- **Important symbols/config:** Group `General` plus per-view groups (`world`, `alarm`, `stopwatch`, `timer`); view filtering via `view` property.
- **Dependencies/integration:** Reused with optional `view-name` in `shortcuts.c`.
- **Risks/study notes:** View-specific subsets rely on exact `view-name` strings.

### `sources/desktop/gtk/demos/gtk-demo/shortcuts-gedit.ui`
- **Purpose:** Shortcut overlay modeled after gedit.
- **Important symbols/config:** Groups for gestures, documents, find/replace, tools, misc.
- **Dependencies/integration:** Loaded by `shortcuts_gedit_shortcuts`.
- **Risks/study notes:** Pure documentation UI; does not enforce actual accelerators.

### `sources/desktop/gtk/demos/gtk-demo/shortcuts.c`
- **Purpose:** Controller code that opens different `GtkShortcutsWindow` resources and main launcher window.
- **Important symbols/config:** `show_shortcuts()`, exported handlers (`shortcuts_*`), icon resource path setup, builder load `/shortcuts/shortcuts.ui`.
- **Dependencies/integration:** GTK Builder + resource bundle; handlers referenced by signals in UI XML.
- **Risks/study notes:** Assumes resource ids match object ids exactly; broken id/path fails at runtime.

### `sources/desktop/gtk/demos/gtk-demo/shortcuts.ui`
- **Purpose:** Main launcher window with buttons opening different shortcut overlays.
- **Important symbols/config:** Buttons wired to exported handlers with `swapped="1"` and object `window1`.
- **Dependencies/integration:** Consumed by `do_shortcuts()`.
- **Risks/study notes:** Static menu; adding/removing overlays requires editing both XML and C handlers.

### `sources/desktop/gtk/demos/gtk-demo/sidebar.c`
- **Purpose:** Demonstrates `GtkStackSidebar` auto-navigation over a `GtkStack`.
- **Important symbols/config:** Page titles array, `gtk_stack_add_named`, page `"title"` child property, slide transition.
- **Dependencies/integration:** GTK stack/sidebar APIs and icon `org.gtk.Demo4`.
- **Risks/study notes:** Uses titles as both names and labels; localization/name uniqueness can matter in larger apps.

### `sources/desktop/gtk/demos/gtk-demo/singular_value_decomposition.c`
- **Purpose:** In-repo numerical SVD implementation (Householder + Givens + sorting) and solver.
- **Important symbols/config:** `householder_reduction`, `givens_reduction`, `MAX_ITERATION_COUNT`, `singular_value_decomposition_solve`.
- **Dependencies/integration:** `<math.h>`, `DBL_EPSILON`, GLib `g_alloca`; likely used by demos needing least-squares fitting.
- **Risks/study notes:** Manual numeric code is sensitive to conditioning and bounds (`nrows >= ncols` enforced); returns `-1` on non-convergence.

### `sources/desktop/gtk/demos/gtk-demo/singular_value_decomposition.h`
- **Purpose:** API for SVD decomposition and linear solve.
- **Important symbols/config:** Two exported functions with raw `double*` matrix/vector buffers.
- **Dependencies/integration:** Callers must provide correctly sized contiguous arrays.
- **Risks/study notes:** No stride abstraction; misuse of dimensions can corrupt memory.

### `sources/desktop/gtk/demos/gtk-demo/sizegroup.c`
- **Purpose:** Demo for `GtkSizeGroup` equalizing requested widths across dropdowns in separate frames.
- **Important symbols/config:** `add_row()`, `toggle_grouping()`, horizontal group mode vs `GTK_SIZE_GROUP_NONE`.
- **Dependencies/integration:** GTK grid/dropdown/checkbutton layout APIs.
- **Risks/study notes:** Demonstrates requested-size coupling only; final allocated size still depends on container behavior.

### `sources/desktop/gtk/demos/gtk-demo/sliding_puzzle.c`
- **Purpose:** Full mini-game demo using paintables, gestures, keyboard shortcuts, and media feedback.
- **Important symbols/config:** Puzzle state globals (`width/height/pos_x/pos_y/solved`), `move_puzzle`, `shuffle_puzzle`, `check_solved`, `start_puzzle`.
- **Dependencies/integration:** Custom `GtkPuzzlePiece`, `paintable.h` animations, `GtkShortcutController`, `GtkGestureClick`, media files/resources.
- **Risks/study notes:** Global mutable state limits reentrancy; there is a typo comment (“lsiding”); solved check depends on piece metadata consistency.

### `sources/desktop/gtk/demos/gtk-demo/spinbutton.c`
- **Purpose:** Custom `GtkSpinButton` input/output handlers for numeric, hex, time, and month formats.
- **Important symbols/config:** exported callbacks `spinbutton_*_spin_input/output`, `month[]`, `value_to_label` binding transform.
- **Dependencies/integration:** Builder C scope callback registration and resource UI.
- **Risks/study notes:** Parsing is permissive/simple (`strtol`, prefix month matching); locale/time formatting behavior is fixed and English month names only.

### `sources/desktop/gtk/demos/gtk-demo/spinbutton.ui`
- **Purpose:** Declarative layout and adjustments for spinbutton demo variants.
- **Important symbols/config:** Four `GtkAdjustment`s and signal hookups to input/output handlers.
- **Dependencies/integration:** Loaded by `do_spinbutton()` with registered builder callbacks.
- **Risks/study notes:** Callback names must match C exports exactly; month logic depends on `update-policy=if-valid`.

### `sources/desktop/gtk/demos/gtk-demo/spinner.c`
- **Purpose:** Demo of starting/stopping `GtkSpinner`, including behavior inside insensitive container.
- **Important symbols/config:** Global spinner pointers, play/stop callbacks, starts spinning by default.
- **Dependencies/integration:** Basic GTK widgets/signals.
- **Risks/study notes:** Uses globals for two spinners; intended as behavior showcase, not reusable component pattern.

### `sources/desktop/gtk/demos/gtk-demo/spinning-circle.svg`
- **Purpose:** GPA-annotated SVG asset for animated spinner-like circle.
- **Important symbols/config:** `gpa:*` metadata (`animation-type`, `transition-type`, durations, segment animation).
- **Dependencies/integration:** Requires GTK/Grappa-aware SVG rendering path, not plain static SVG interpretation.
- **Risks/study notes:** Tooling that strips unknown XML attrs can break animation semantics.

### `sources/desktop/gtk/demos/gtk-demo/stack.c`
- **Purpose:** Thin loader/toggler for stack demo window defined in UI resource.
- **Important symbols/config:** Loads `/stack/stack.ui`, caches `window1`.
- **Dependencies/integration:** GTK Builder resource pipeline.
- **Risks/study notes:** Logic assumes resource exists and builder ids are stable.

### `sources/desktop/gtk/demos/gtk-demo/stack.ui`
- **Purpose:** Demonstrates `GtkStack` + `GtkStackSwitcher` with three pages and crossfade transition.
- **Important symbols/config:** `GtkStackPage` metadata (`name`, `title`, `icon-name`), spinner page spins by default.
- **Dependencies/integration:** Instantiated by `stack.c`.
- **Risks/study notes:** Mostly static showcase; no dynamic page management.

### `sources/desktop/gtk/demos/gtk-demo/stateful.gpa`
- **Purpose:** Stateful GPA vector asset with transitions between `plus`, `check`, and `empty`.
- **Important symbols/config:** `gpa:state-names`, per-path `gpa:states`, transition/animation timing and easing.
- **Dependencies/integration:** Consumed by GTK path-animation capable renderer.
- **Risks/study notes:** State naming contract must match runtime state selection logic elsewhere.

### `sources/desktop/gtk/demos/gtk-demo/suggestionentry.c`
- **Purpose:** Custom composite widget `SuggestionEntry` implementing editable text with popup suggestions, matching, filtering, sorting, and keyboard navigation.
- **Important symbols/config:** Internal `MatchObject` GObject, properties (`model`, `factory`, `expression`, `popup-visible`, etc.), `GtkMapListModel` + `GtkFilterListModel` + `GtkSortListModel` + `GtkSingleSelection`.
- **Dependencies/integration:** GtkEditable delegation, list view/popover controllers, default CSS resource, optional custom match func.
- **Risks/study notes:** Complex lifecycle/state interactions (idle update, signal blocking, popup visibility, focus handling); `measure()` computes arrow sizes but does not currently add to requested size outputs.

### `sources/desktop/gtk/demos/gtk-demo/suggestionentry.css`
- **Purpose:** Styling for custom suggestion-entry popup/list and arrow.
- **Important symbols/config:** Selector namespace `entry.suggestion`, menu popover spacing, selected-row colors.
- **Dependencies/integration:** Loaded once per display in `suggestion_entry_init`.
- **Risks/study notes:** Theme-specific color assumptions (`shade(#f6f5f4, ...)`) may not match all themes.

### `sources/desktop/gtk/demos/gtk-demo/suggestionentry.h`
- **Purpose:** Public API/types for `MatchObject` and `SuggestionEntry`.
- **Important symbols/config:** type macros, getters/setters, `SuggestionEntryMatchFunc`.
- **Dependencies/integration:** Enables external demo code to provide models, expressions, factories, and matching policy.
- **Risks/study notes:** `MatchObject` exposed but constructor private in `.c`; intended mostly for callback interaction.

### `sources/desktop/gtk/demos/gtk-demo/svg_widget.c`
- **Purpose:** Demo for `GtkSvgWidget`: load resource SVG, open local files, activate links.
- **Important symbols/config:** async file dialog (`gtk_file_dialog_open`), file filter for SVG/GPA, `activate_cb` launching `http://` URLs.
- **Dependencies/integration:** `GtkSvgWidget`, `GtkUriLauncher`, async callbacks/error dialog path.
- **Risks/study notes:** Only allows `http://` in activation callback (not `https://`), which is intentionally restrictive but surprising.

### `sources/desktop/gtk/demos/gtk-demo/tabs.c`
- **Purpose:** `GtkTextView` tab-stop demo including decimal alignment.
- **Important symbols/config:** `PangoTabArray` with left/decimal/right tabs, decimal point set to `'.'`.
- **Dependencies/integration:** GTK text view + Pango tab APIs.
- **Risks/study notes:** Decimal alignment uses literal dot, so locale-specific decimal separators are not demonstrated.

### `sources/desktop/gtk/demos/gtk-demo/tagged_entry.c`
- **Purpose:** Demo for custom `DemoTaggedEntry` supporting embedded removable tags/spinner.
- **Important symbols/config:** `add_tag`, `toggle_spinner`, close callback removing tags.
- **Dependencies/integration:** `demotaggedentry.h` custom widget APIs; integrates with `tagstyle.css`.
- **Risks/study notes:** Uses file-static `spinner` pointer shared across window lifecycle; not multi-instance safe.

### `sources/desktop/gtk/demos/gtk-demo/tagstyle.css`
- **Purpose:** CSS for visual styling of tag widgets inside tagged entry.
- **Important symbols/config:** `tag` element styling, tag button compact border, `entry.tagged` spacing.
- **Dependencies/integration:** Applies to custom tag widget CSS node names.
- **Risks/study notes:** Hardcoded `lightskyblue`/white can clash with dark themes.

### `sources/desktop/gtk/demos/gtk-demo/textmask.c`
- **Purpose:** Drawing-area demo using PangoCairo text paths filled with multicolor gradient and stroke.
- **Important symbols/config:** `draw_text()` creates layout path then fills with linear rainbow stops.
- **Dependencies/integration:** Cairo + Pango via GTK drawing area callback.
- **Risks/study notes:** Fixed font string (`sans bold 34`) and coordinates; not adaptive layout.

### `sources/desktop/gtk/demos/gtk-demo/textscroll.c`
- **Purpose:** Demonstrates two auto-scroll strategies in `GtkTextView` using text marks and gravity.
- **Important symbols/config:** `scroll_to_end` (right-gravity mark), `scroll_to_bottom` (explicit left-gravity mark), timed updates.
- **Dependencies/integration:** GtkTextBuffer marks, periodic `g_timeout_add`, destroy cleanup.
- **Risks/study notes:** High-frequency timers and growing text can impact performance over long runs.

### `sources/desktop/gtk/demos/gtk-demo/textundo.c`
- **Purpose:** Minimal undo/redo demo for `GtkTextBuffer`.
- **Important symbols/config:** `gtk_text_buffer_set_enable_undo(TRUE)`, irreversible initial seed text block.
- **Dependencies/integration:** Standard text view/scrolled window.
- **Risks/study notes:** No explicit undo UI; relies on keybindings and user knowledge.

### `sources/desktop/gtk/demos/gtk-demo/textview.c`
- **Purpose:** Large feature demo for `GtkTextView`/`GtkTextBuffer`: tags, images, child widgets, i18n, multiple views, anchors, and shared-buffer behaviors.
- **Important symbols/config:** `create_tags`, `insert_text`, `attach_widgets`, easter-egg nested views via `recursive_attach_view`.
- **Dependencies/integration:** Pango tags, icon theme lookups, custom `gtk_nuclear_animation_new`, child anchors/widgets.
- **Risks/study notes:** Very dense “kitchen sink” sample; good API coverage but not a production architecture template.

### `sources/desktop/gtk/demos/gtk-demo/themes.c`
- **Purpose:** Benchmark-like demo that cycles GTK themes every frame and shows FPS.
- **Important symbols/config:** `themes[]`, tick callback `change_theme`, warning dialog gate before enabling cycle.
- **Dependencies/integration:** `GtkSettings` theme properties, frame clock, builder UI resources.
- **Risks/study notes:** Intentionally flashing/high frequency updates; global theme mutation affects entire app session.

### `sources/desktop/gtk/demos/gtk-demo/themes.ui`
- **Purpose:** UI for theme-cycling demo including warning dialog and sample controls to visualize theme changes.
- **Important symbols/config:** `GtkMessageDialog` id `warning`, toggle button id `toggle`, fps label id `fps`.
- **Dependencies/integration:** Loaded by `themes.c`; signal wiring performed in C.
- **Risks/study notes:** Warning text is critical for safety; should remain prominent if reused.

### `sources/desktop/gtk/demos/gtk-demo/theming.ui`
- **Purpose:** Reusable sample widget grid showing linked/suggested/destructive button style classes.
- **Important symbols/config:** Linked button group, class assignments `destructive-action` and `suggested-action`.
- **Dependencies/integration:** Loaded by `theming_style_classes.c`.
- **Risks/study notes:** Purely visual showcase; behavior semantics come from app logic, not classes.

### `sources/desktop/gtk/demos/gtk-demo/theming_style_classes.c`
- **Purpose:** Loader window for style-class theming demo.
- **Important symbols/config:** Builds window manually, injects `grid` from `/theming_style_classes/theming.ui`.
- **Dependencies/integration:** GTK Builder resource and static window toggle pattern.
- **Risks/study notes:** Straightforward wrapper; main value is demonstrating theme class effects from the UI file.

