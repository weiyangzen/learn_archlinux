# Research: sources/desktop/gnome-control-center/panels/search/gnome-search-panel.desktop.in

Source group: `group-010088-862442413571`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gnome-control-center/panels/search/cc-search-locations-page.blp`
- Purpose: Blueprint UI template for the “Search Locations” subpage, split into Default, Bookmarked, and Custom locations.
- Important symbols/configuration: `places_list`, `bookmarks_list`, `others_list`; `_Add Location` `Adw.ButtonRow` bound to `add_button_clicked`; keynav fallback via `cc_util_keynav_propagate_vertical`.
- Dependencies: GTK4 + libadwaita template system, gettext `_()`, template callbacks from C class.
- Integration role: Defines widget IDs/groups that `cc-search-locations-page.c` binds and populates from Tracker/GSettings and bookmarks.
- Risks: UI assumes callback wiring is correct; “Add Location” row ordering depends on C-side sort/refresh behavior.
- Study notes: Read with `create_row_for_place()`, `populate_list_boxes()`, and `other_places_refresh()` to understand dynamic row lifecycle.

## FILE: `sources/desktop/gnome-control-center/panels/search/cc-search-locations-page.c`
- Purpose: Implements location indexing controls for Tracker-backed search, including defaults, bookmarks, custom locations, add/remove/open actions.
- Important symbols/configuration:  
  `TRACKER_SCHEMA`/`TRACKER3_SCHEMA`; keys `index-recursive-directories`, `index-single-directories`; `Place` model (`location`, `display_name`, `place_type`, `settings_key`); `path_to_tracker_dir()` and `path_from_tracker_dir()` token mapping (`$HOME`, `&DOCUMENTS`, etc.).
- Dependencies: GSettings schema availability, GIO `GFile`/async query, GTK list rows/switch binding, libadwaita rows, user bookmarks file `~/.config/gtk-3.0/bookmarks`.
- Integration role: Used as subpage from main search panel; writes Tracker directory lists and reflects changes live via `changed::...` signals.
- Risks:  
  Non-`NOT_FOUND` async file errors are effectively ignored in UI; bookmark parsing is simple space-split (legacy-compatible but lossy for unusual labels); special dirs resolving to home may be skipped by design (can surprise users); add operation always forces recursive indexing key.
- Study notes: Focus on merge/dedup path in `get_places_list()` and mapping logic in `switch_tracker_*` + `place_get_new_settings_values()`.

## FILE: `sources/desktop/gnome-control-center/panels/search/cc-search-locations-page.h`
- Purpose: Public type declaration for `CcSearchLocationsPage`.
- Important symbols/configuration: `CC_TYPE_SEARCH_LOCATIONS_PAGE`; `cc_search_locations_page_is_available()`.
- Dependencies: libadwaita type system.
- Integration role: Lets search panel conditionally expose Locations subpage based on Tracker schema presence.
- Risks: Minimal; correctness depends on `.c` schema detection.
- Study notes: Pair with `cc_search_locations_page_is_available()` callsite in `cc-search-panel.c`.

## FILE: `sources/desktop/gnome-control-center/panels/search/cc-search-panel-row.blp`
- Purpose: Template for one provider row in Search Results list.
- Important symbols/configuration: prefix app icon + drag handle, suffix switch, vertical separator, overflow menu with `row.move-up` / `row.move-down`.
- Dependencies: GTK4/libadwaita action rows and menu model.
- Integration role: Visual/action scaffold for drag/drop + move commands implemented in `cc-search-panel-row.c`.
- Risks: Menu/action UX correctness depends on runtime action enablement updates.
- Study notes: Match template action names to `row_entries` in C.

## FILE: `sources/desktop/gnome-control-center/panels/search/cc-search-panel-row.c`
- Purpose: Row widget behavior for provider enable toggle, drag-and-drop reorder, and move-up/down actions.
- Important symbols/configuration: `move-row` signal, action group `row` with `move-up`/`move-down`, drag source/target (`CC_TYPE_SEARCH_PANEL_ROW` payload), helpers updating action enablement after moves.
- Dependencies: GTK DnD controllers, GAction/GSimpleActionGroup, `GAppInfo`.
- Integration role: Emits move intent to parent panel (`row_moved_cb` in `cc-search-panel.c`) while owning per-row UI state.
- Risks:  
  Move-action state logic is index/sibling-sensitive and easy to regress; `drop_cb` emits source->dest move directly without extra validation; debug `g_message("Drop")` may create log noise.
- Study notes: Trace event flow: menu/drag -> `move-row` signal -> panel sort-order rewrite.

## FILE: `sources/desktop/gnome-control-center/panels/search/cc-search-panel-row.h`
- Purpose: Public API for search provider row widget.
- Important symbols/configuration: constructor `cc_search_panel_row_new()`, accessors `cc_search_panel_row_get_app_info()`, `cc_search_panel_row_get_switch()`.
- Dependencies: libadwaita + `gio/gdesktopappinfo.h`.
- Integration role: Used by panel to create/bind rows and inspect app identity.
- Risks: Minimal; API is intentionally small.
- Study notes: Accessors are central to panel sort/toggle mapping functions.

## FILE: `sources/desktop/gnome-control-center/panels/search/cc-search-panel.blp`
- Purpose: Main Search panel UI: global app-search toggle, navigation row to locations subpage, ordered providers list.
- Important symbols/configuration: `app_search_row`, `settings_row` with `action-name: "navigation.push"` target `'locations'`, `search_group` + `list_box` placeholder “No Apps Found”.
- Dependencies: GTK4/libadwaita, `CcListRow`, keynav callback.
- Integration role: Template shell bound by `cc-search-panel.c`.
- Risks: Locations row sensitivity depends on runtime schema availability; otherwise static UI could suggest unavailable functionality.
- Study notes: `settings_row` action target must match `SEARCH_LOCATIONS_PAGE_PARAM`.

## FILE: `sources/desktop/gnome-control-center/panels/search/cc-search-panel.c`
- Purpose: Core controller for search providers list: discovery, enable/disable mapping to GSettings, and persisted ordering.
- Important symbols/configuration:  
  `org.gnome.desktop.search-providers` keys: `disable-external`, `enabled`, `disabled`, `sort-order`; provider group `Shell Search Provider`; subpage param `"locations"`; `sort_order` hash table cache.
- Dependencies: panel framework (`CcPanel`), row widgets, locations page, GSettings, GDesktopAppInfo, filesystem discovery under `*/gnome-shell/search-providers`.
- Integration role: Registers resources, binds template widgets, discovers providers in background thread, populates rows, persists reorder and switch state.
- Risks:  
  Complex reorder algorithm (`search_panel_move_selected`) is fragile; provider discovery from multiple system dirs can introduce duplicate/ambiguous entries depending on desktop IDs; failure paths mostly warn/log and continue, so incomplete lists may be silent to users.
- Study notes: Key control flow is `populate_search_providers()` -> `search_providers_discover_thread()` -> `search_providers_discover_ready()` -> row creation/bindings.

## FILE: `sources/desktop/gnome-control-center/panels/search/cc-search-panel.h`
- Purpose: Declares `CcSearchPanel` final type.
- Important symbols/configuration: `CC_TYPE_SEARCH_PANEL`.
- Dependencies: `shell/cc-panel.h`.
- Integration role: Entry type for panel registration macro and shell loading.
- Risks: None notable.
- Study notes: Behavior lives almost entirely in `.c` + templates/resources.

## FILE: `sources/desktop/gnome-control-center/panels/search/gnome-search-panel.desktop.in`
- Purpose: Desktop metadata for exposing the Search panel entry in control center.
- Important symbols/configuration: `Exec=gnome-control-center search`, icon `org.gnome.Settings-search-symbolic`, `OnlyShowIn=GNOME;Unity;`, search `Keywords`.
- Dependencies: i18n merge during build, desktop environment menu/indexing behavior.
- Integration role: Launch/discovery metadata for the panel.
- Risks: Keyword/localization quality impacts findability; environment filter limits visibility outside GNOME/Unity.
- Study notes: Keep `Name`/`Keywords` translator notes intact to preserve UX intent.

## FILE: `sources/desktop/gnome-control-center/panels/search/meson.build`
- Purpose: Build wiring for search panel assets, sources, resources, and installable desktop file.
- Important symbols/configuration: blueprint compile batch for `.blp` -> `.ui`; `gnome.compile_resources()` for `search.gresource.xml`; static library inclusion into panel set.
- Dependencies: Meson, blueprint compiler, GNOME resource toolchain, shared deps/includes.
- Integration role: Ensures UI templates become compiled resources consumed by runtime `gtk_widget_class_set_template_from_resource()`.
- Risks: Build breaks if blueprint compiler or resource filenames drift; template/resource name mismatch causes runtime template load failures.
- Study notes: Cross-check generated `.ui` names with `search.gresource.xml` and C resource paths.

## FILE: `sources/desktop/gnome-control-center/panels/search/search.gresource.xml`
- Purpose: Resource manifest bundling compiled `.ui` templates under `/org/gnome/control-center/search`.
- Important symbols/configuration: includes `cc-search-locations-page.ui`, `cc-search-panel.ui`, `cc-search-panel-row.ui` with `xml-stripblanks`.
- Dependencies: Generated `.ui` outputs from blueprint compilation.
- Integration role: Backing store for all `gtk_widget_class_set_template_from_resource()` calls in this panel.
- Risks: Any missing/renamed `.ui` file breaks widget class initialization at runtime.
- Study notes: Resource prefix must stay aligned with C template resource paths.

