# Research: sources/desktop/gtk/demos/gtk-demo/listview_minesweeper_cell.ui

Source group: `group-010380-67c0ebd6d08d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/demos/gtk-demo/large-image-thumbnail.png`
- **Purpose:** Binary PNG asset used as a thumbnail/preview image in gtk-demo resources.
- **Important config/symbols:** PNG metadata shows `Software=gnome-screenshot` and creation timestamp (`Fri 06 Sep 2024 03:05:53 PM EDT`); dimensions are embedded in `IHDR`.
- **Dependencies/integration:** Not code-linked here, but intended to be loaded via GTK resource/image APIs.
- **Risks/study notes:** Binary asset cannot be semantically reviewed from this dump; check resource manifest (`.gresource.xml`) to confirm where it is referenced and whether size/compression is appropriate.

## `sources/desktop/gtk/demos/gtk-demo/layoutmanager.c`
- **Purpose:** Demo entrypoint for a custom layout manager transition widget (grid ↔ circle animation).
- **Important symbols/config:** `do_layoutmanager()`, static `window`, `demo_widget_new()`, `demo_child_new(color)`, 16 fixed color names, per-child 4px margins.
- **Dependencies/integration:** Depends on local demo types (`demowidget.h`, `demochild.h`); follows gtk-demo pattern (toggle show/destroy on repeated activation).
- **Risks/study notes:** Static singleton window is simple but stateful; duplicated `"yellow"` in color array is likely intentional but worth noting if palette uniqueness matters.

## `sources/desktop/gtk/demos/gtk-demo/layoutmanager2.c`
- **Purpose:** Benchmark/demo of transform-heavy custom layout (“rotating sphere”) with multiple content modes.
- **Important symbols/config:** `do_layoutmanager2()`, `repopulate(window, kind)`, `N_KINDS=4`, `kind` global, `prev_cb/next_cb`, `update_fps()` via `g_timeout_add_full(..., 500, ...)`; creates `18*36` children per mode.
- **Dependencies/integration:** Uses `demo2widget.h`, `demo2layout.h`, `demochild.h`; external hooks `color_paintable_new()` and `create_squiggle()`; headerbar controls change dataset type while preserving orientation/direction state.
- **Risks/study notes:** Very high child count stresses rendering/layout; random label/color generation is non-deterministic; trailing stray line `GtkWidget *child;` at file end appears accidental and should be validated against actual build state.

## `sources/desktop/gtk/demos/gtk-demo/links.c`
- **Purpose:** Demonstrates `GtkLabel` hyperlink markup and custom `activate-link` handling.
- **Important symbols/config:** `activate_link()` intercepts URI `"keynav"` and shows `GtkAlertDialog`; other links fall back to default URI behavior by returning `FALSE`.
- **Dependencies/integration:** Pure GTK/Pango markup demo; window lifecycle follows static toggle pattern.
- **Risks/study notes:** Uses HTTP URLs in sample markup; if clicked, external URI handling depends on host environment and policies.

## `sources/desktop/gtk/demos/gtk-demo/list_store.c`
- **Purpose:** Classic `GtkListStore` + `GtkTreeView` demo with editable toggle, sorting columns, spinner, and icon column.
- **Important symbols/config:** `Bug` dataset, `NUM_COLUMNS` enum, `create_model()`, `add_columns()`, `fixed_toggled()`, periodic `spinner_timeout()` (`g_timeout_add(80, ...)`).
- **Dependencies/integration:** Uses deprecated tree APIs (`G_GNUC_BEGIN_IGNORE_DEPRECATIONS`); integrated as a self-contained demo window.
- **Risks/study notes:** Global `model/window/timeout` state requires careful teardown; timeout cleanup is handled, but any future refactor should preserve `g_clear_handle_id()` logic.

## `sources/desktop/gtk/demos/gtk-demo/listbox.c`
- **Purpose:** Complex `GtkListBox` example modeling social-message rows with expansion/actions.
- **Important symbols/config:** Custom GObject `GtkMessage`; custom widget `GtkMessageRow` with private template-bound children; parse format is pipe-delimited message records; sorting by message time.
- **Dependencies/integration:** Depends on resource files `/listbox/listbox.ui`, `/listbox/messages.txt`, `/listbox/apple-red.png`; row behaviors wired through template callbacks (`expand`, `reshare`, `favorite`).
- **Risks/study notes:** Parsing assumes field order and partial optional fields; `time` subtraction in sorter returns `int` and may overflow for wide ranges; template/resource coupling is strong.

## `sources/desktop/gtk/demos/gtk-demo/listbox.ui`
- **Purpose:** UI template for `GtkMessageRow` used by `listbox.c`.
- **Important symbols/config:** `<template class="GtkMessageRow">` with IDs matching C private bindings (`content_label`, `details_revealer`, `expand_button`, etc.); includes menu model `menu1`.
- **Dependencies/integration:** Signal handlers `expand_clicked`, `reshare_clicked`, `favorite_clicked` must exist in class init binding.
- **Risks/study notes:** Any ID rename breaks `gtk_widget_class_bind_template_child_private`; text/case inconsistencies (e.g., “FAVORITES”) are cosmetic but visible.

## `sources/desktop/gtk/demos/gtk-demo/listbox_controls.c`
- **Purpose:** Demonstrates listbox rows as control rows (“rich-list” settings style) with row activation driving contained widgets.
- **Important symbols/config:** `row_activated()` toggles `GtkSwitch`, `GtkCheckButton`, and `GtkImage` opacity based on ancestor checks.
- **Dependencies/integration:** Loads `/listbox_controls/listbox_controls.ui` via builder C scope callbacks.
- **Risks/study notes:** Relies on global widget pointers (`switch_widget`, `check`, `image`); only safe for single demo window instance.

## `sources/desktop/gtk/demos/gtk-demo/listbox_controls.ui`
- **Purpose:** Declarative UI for control-list demo with grouped boxed/rich list styling.
- **Important symbols/config:** Two groups, row activation on first listbox only; `GtkSizeGroup` aligns labels across all rows; mixed activatable/non-activatable row behavior.
- **Dependencies/integration:** IDs (`switch`, `check`, `image`) are retrieved by `listbox_controls.c`.
- **Risks/study notes:** Large fixed margins may look cramped on small displays; accessible-role on image (`status`) is good but other controls rely on label/mnemonic correctness.

## `sources/desktop/gtk/demos/gtk-demo/listview_applauncher.c`
- **Purpose:** Introductory `GtkListView` app launcher using `GAppInfo` model.
- **Important symbols/config:** `create_application_list()`, setup/bind factory callbacks, `activate_cb()` launching selected app with `GdkAppLaunchContext`.
- **Dependencies/integration:** Uses system app registry (`g_app_info_get_all()`); embeds list in scrolled window; error path shows `GtkAlertDialog`.
- **Risks/study notes:** Launch side effects are real (opens apps); list may be large and unsorted by default.

## `sources/desktop/gtk/demos/gtk-demo/listview_clocks.c`
- **Purpose:** Demonstrates expressions/bindings and custom `GdkPaintable` through live-updating clocks in a `GtkGridView`.
- **Important symbols/config:** Custom `GtkClock` object with properties (`location`, `time`, `timezone`); global ticking list and one-second timeout; snapshot draws analog clock via transforms.
- **Dependencies/integration:** Uses `GtkExpression` chains in `setup_listitem_cb()` to bind location, paintable, and formatted time.
- **Risks/study notes:** Global ticking registry requires correct finalize path (implemented); per-clock notify/paint invalidation each second can be costly at scale.

## `sources/desktop/gtk/demos/gtk-demo/listview_colors.c`
- **Purpose:** Large-scale color-grid demo and performance stress test for list/sort/selection models.
- **Important symbols/config:** Custom `GtkColor` (`GdkPaintable`) and lazy `GtkColorList` implementing `GListModel`; supports up to `N_COLORS = 16,777,216`; dynamic fill, sorters (name/RGB/HSV), selection analytics.
- **Dependencies/integration:** Uses resource `color.names.txt` and CSS; heavy use of `GtkSortListModel`, `GtkMultiSelection`, factories, expressions, and dropdowns.
- **Risks/study notes:** Huge memory/CPU pressure in large limits and incremental sorting; `update_selection_average()` divides by `n` without guard (can hit divide-by-zero when selection empties).

## `sources/desktop/gtk/demos/gtk-demo/listview_colors.css`
- **Purpose:** Minimal style tweak for compact selection preview grid.
- **Important symbols/config:** `.view.compact > child { padding: 1px; }`.
- **Dependencies/integration:** Loaded in `do_listview_colors()` as display-wide provider.
- **Risks/study notes:** Global provider priority can affect other widgets sharing class names if not scoped carefully.

## `sources/desktop/gtk/demos/gtk-demo/listview_filebrowser.c`
- **Purpose:** File browser demo showing rapid view switching (list/grid/paged) using factories bound from model objects.
- **Important symbols/config:** Custom `FileBrowserView` object (factory/icon/title/orientation); exported closure callbacks for builder bindings (`filebrowser_get_*`, activation/up handlers).
- **Dependencies/integration:** UI+CSS resources drive most behavior; model is `GtkDirectoryList` seeded with current working directory.
- **Risks/study notes:** `file_browser_view_finalize()` unrefs `factory` directly (assumes non-NULL); display-wide CSS provider loaded each open path (removed only on process exit unless window cleanup handles it elsewhere).

## `sources/desktop/gtk/demos/gtk-demo/listview_filebrowser.css`
- **Purpose:** Styles the titlebar view switcher list.
- **Important symbols/config:** Adds border/padding and selected-row gray background for `listview.viewswitcher`.
- **Dependencies/integration:** Used by file browser demo.
- **Risks/study notes:** Hardcoded gray colors may conflict with theme contrast expectations.

## `sources/desktop/gtk/demos/gtk-demo/listview_filebrowser.ui`
- **Purpose:** Builder-driven composition of file browser window, view switcher, and per-view item factories.
- **Important symbols/config:** `GListStore viewlist` of `FileBrowserView` objects; embedded `GtkBuilderListItemFactory` XML snippets for each view; bindings from selected view to main `GtkGridView` `factory` and `orientation`.
- **Dependencies/integration:** Requires exported C closures (`filebrowser_get_icon`, `filebrowser_get_display_name`, etc.) and callbacks (`filebrowser_up_clicked_cb`, `filebrowser_view_activated_cb`).
- **Risks/study notes:** Inline XML-in-XML increases maintenance complexity; binding failure is runtime and can be subtle.

## `sources/desktop/gtk/demos/gtk-demo/listview_minesweeper.c`
- **Purpose:** GridView-based Minesweeper UI/game-state demo.
- **Important symbols/config:** `SweeperCell` object exposes computed `label`; `SweeperGame` object implements `GListModel`; board reset/place/count/reveal logic; `playing`/`win` properties for UI state.
- **Dependencies/integration:** Builder UI resources wire activate and new-game callbacks; sound feedback via `GtkMediaFile` from `GTK_DATADIR` sound theme.
- **Risks/study notes:** `sweeper_game_list_model_get_item_type()` currently returns `SWEEPER_TYPE_GAME` but items are `SweeperCell`; that type mismatch is a likely bug and can break assumptions/introspection.

## `sources/desktop/gtk/demos/gtk-demo/listview_minesweeper.ui`
- **Purpose:** Window and main `GtkGridView` declaration for minesweeper.
- **Important symbols/config:** `SweeperGame` object id `game`; `GtkNoSelection` model wrapper; binds grid columns to `game.width`; activates cells on single click.
- **Dependencies/integration:** Requires custom type registration and callback symbols from C file.
- **Risks/study notes:** UI correctness depends on `SweeperGame` list model contract (item type issue above).

## `sources/desktop/gtk/demos/gtk-demo/listview_minesweeper_cell.ui`
- **Purpose:** Cell template for minesweeper grid items.
- **Important symbols/config:** `GtkLabel` bound to `SweeperCell.label`.
- **Dependencies/integration:** Used as factory resource by minesweeper grid view.
- **Risks/study notes:** Emoji bomb rendering depends on font support.

## `sources/desktop/gtk/demos/gtk-demo/listview_selections.c`
- **Purpose:** Demonstrates modern selection widgets (`GtkDropDown`) and custom suggestion-entry patterns.
- **Important symbols/config:** `StringHolder` model object; reusable factory/model builders; custom dropdown rows with checkmarks; suggestion examples with `suggestionentry.h`, match/highlight logic.
- **Dependencies/integration:** Depends on non-core local widget/APIs (`SuggestionEntry`, `MatchObject`); uses directory listing and font family models.
- **Risks/study notes:** Validation bug in `drop_down_new_from_strings()` compares descriptions length against icons length instead of titles; can mis-handle NULL icons with non-NULL descriptions.

## `sources/desktop/gtk/demos/gtk-demo/listview_settings.c`
- **Purpose:** Tree + table GSettings browser/editor with sorting/filtering and column visibility actions.
- **Important symbols/config:** `transform_settings_to_keys()` maps selected schema node to key list; `item_value_changed()` parses/validates `GVariant` edits; `current_filter` global drives search.
- **Dependencies/integration:** Relies on local `settings-key.h` abstraction and builder UI resource with many embedded factory templates.
- **Risks/study notes:** `current_filter` is global mutable state tied to currently selected schema; selection changes replace filter object, so search behavior is context-sensitive and easy to misread during debugging.

## `sources/desktop/gtk/demos/gtk-demo/listview_settings.ui`
- **Purpose:** Declarative split-pane settings viewer UI.
- **Important symbols/config:** Left `GtkListView` uses `GtkTreeExpander` for schema hierarchy; right `GtkColumnView` defines key/value/type/default/summary/description columns; header menu toggles column visibility via actions.
- **Dependencies/integration:** Requires callbacks (`search_enabled`, `search_changed`, `stop_search`, `item_value_changed`) and `SettingsKey` properties.
- **Risks/study notes:** Multiple inline BuilderListItemFactory byte blobs increase coupling to exact property names/types.

## `sources/desktop/gtk/demos/gtk-demo/listview_settings2.c`
- **Purpose:** Alternative settings viewer using flattened tree + section headers + filter.
- **Important symbols/config:** `map_settings_to_keys()` maps each schema to key list; pipeline: `GtkTreeListModel` → `GtkMapListModel` → `GtkFlattenListModel` → `GtkFilterListModel`; value edits parsed as `GVariant`.
- **Dependencies/integration:** Uses `settings-key.h` and resource UI with `GtkStringFilter`.
- **Risks/study notes:** `item_value_changed()` on `notify::text` can be noisy (fires on each change); unlike settings.c it does not gate on editing end.

## `sources/desktop/gtk/demos/gtk-demo/listview_settings2.ui`
- **Purpose:** UI for flattened settings list with search and section headers.
- **Important symbols/config:** `GtkStringFilter` with closure `settings_key_get_search_string`; list row factory shows name/summary + editable value entry; header factory groups by schema.
- **Dependencies/integration:** Requires C callbacks and `SettingsKey` typed lookups.
- **Risks/study notes:** Live text binding/editing can overwrite user input if backend updates concurrently.

## `sources/desktop/gtk/demos/gtk-demo/listview_ucd.c`
- **Purpose:** Unicode Character Database browser using `GtkColumnView` with section headers by script.
- **Important symbols/config:** `UcdItem` object (`codepoint`, `name`, `script`); data load from resource variant `a(us)`; sort by codepoint and section-sort by script; many binders for type/break/combining class.
- **Dependencies/integration:** Depends on `script-names.h`, `unicode-names.h`, and `/listview_ucd_data/ucdnames.data`.
- **Risks/study notes:** `selection_changed()` assumes selected item non-NULL; usually safe due to autoselect, but defensive NULL checks would harden it.

## `sources/desktop/gtk/demos/gtk-demo/listview_weather.c`
- **Purpose:** Horizontal weather list demo with separators and no-selection model.
- **Important symbols/config:** `GtkWeatherInfo` object; parser for timestamp/temperature/weather codes; fills gaps hourly by cloning last known state.
- **Dependencies/integration:** Loads `/listview_weather/listview_weather.txt`; icon mapping uses symbolic weather icons.
- **Risks/study notes:** `parse_weather_type()` has duplicated `BKN` checks in adjacent branches (likely harmless but slightly inconsistent classification logic).

## `sources/desktop/gtk/demos/gtk-demo/listview_words.c`
- **Purpose:** Incremental filtering demo over a large word list with progress UI.
- **Important symbols/config:** Async file read pipeline (`g_file_read_async` + buffered fill loop), incremental `GtkFilterListModel`, dynamic window title/progress by pending count.
- **Dependencies/integration:** Prefers `/usr/share/dict/words`; falls back to lorem word list; list item factory defined as inline XML string (`factory_text`).
- **Risks/study notes:** Global `progress` widget and static `window` couple lifecycle; async callbacks must outlive model/window correctly (refs are managed, but this path is worth stress-testing).

## `sources/desktop/gtk/demos/gtk-demo/main-listitem.ui`
- **Purpose:** Reusable list-item template for main demo tree navigation.
- **Important symbols/config:** `GtkTreeExpander` bound to `GtkListItem.item`; child `GtkInscription` binds to `GtkDemo.title`, with ellipsizing and width hints.
- **Dependencies/integration:** Used by main demo list/tree model infrastructure.
- **Risks/study notes:** Pure template, low risk; correctness depends on presence of `GtkDemo` type/property names.

