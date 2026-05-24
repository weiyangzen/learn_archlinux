# Research: sources/desktop/gnome-control-center/panels/system/region/gnome-region-panel.desktop.in

Source group: `group-010125-1828debcf4a8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-control-center/panels/system/region/cc-format-chooser.blp`
- **Purpose:** Defines the Region/Formats picker dialog UI (`CcFormatChooser`) with searchable locale lists and a preview sidebar.
- **Important symbols/config:** `Adw.OverlaySplitView split_view`, `SearchEntry region_filter_entry`, `Stack region_list_stack` (list vs empty-results), `CcFormatPreview format_preview`, mobile breakpoint (`max-width: 550sp`) collapsing sidebar.
- **Dependencies:** GTK4 + libadwaita blueprint widgets; callback hooks expected in C (`filter_changed`, `row_activated`, `collapsed_cb`, etc.).
- **Integration role:** Serves as template resource loaded by `cc-format-chooser.c`; emits UI events that drive locale selection and preview updates.
- **Risks:** Sidebar/preview behavior diverges between collapsed and expanded modes; list UX depends heavily on callback correctness; empty-state only useful if filter logic in C is accurate.
- **Study notes:** The dialog is action-driven (`_Cancel` closes, `_Select` confirms); preview close button is only visible when split view is collapsed.

## `sources/desktop/gnome-control-center/panels/system/region/cc-format-chooser.c`
- **Purpose:** Implements locale-format selection dialog logic: populate lists, filter/sort locales, update selected region, and emit confirmation signal.
- **Important symbols/config:**  
  - Type: `CcFormatChooser : AdwDialog` (`G_DEFINE_FINAL_TYPE`)  
  - Signal: `language-selected`  
  - Core methods: `set_locale_id()`, `add_all_regions()`, `filter_changed()`, `region_visible()`, `row_activated()`.
- **Dependencies:** `libgnome-desktop` locale helpers, `cc-common-language` font availability, `cc-util` normalize/casefold/unaccent, `CcFormatPreview` for sample rendering.
- **Integration role:** Used by `CcRegionPage` for both user and system format selection; returns selected locale via `cc_format_chooser_get_region()`.
- **Risks:**  
  - Header declares parent as `GtkDialog` but implementation subclasses `AdwDialog` (type-declaration mismatch risk).  
  - Search filter applies to `region_listbox`; “common” group is hidden during search (intended but easy to misread as missing filter path).  
  - Locale rows rely on per-row `g_object_set_data` keys; key/name drift would silently break behavior.
- **Study notes:** Selection of current locale immediately emits `language-selected`; selecting a different row first updates preview/checkmark, then requires explicit `_Select`.

## `sources/desktop/gnome-control-center/panels/system/region/cc-format-chooser.h`
- **Purpose:** Public API for creating and controlling format chooser dialog.
- **Important symbols/config:** `cc_format_chooser_new`, `cc_format_chooser_clear_filter`, `cc_format_chooser_get_region`, `cc_format_chooser_set_region`.
- **Dependencies:** GTK type system macros, forward declaration via `G_DECLARE_FINAL_TYPE`.
- **Integration role:** Consumed by region page to present dialog and read chosen locale.
- **Risks:** Declares base type as `GtkDialog`, conflicting with C implementation’s `AdwDialog`; this can cause type confusion and compile/runtime issues depending on include/use paths.
- **Study notes:** Minimal API surface; selection confirmation exposed indirectly through `"language-selected"` signal in C file, not declared here.

## `sources/desktop/gnome-control-center/panels/system/region/cc-format-preview.blp`
- **Purpose:** UI template for showing examples of how a locale formats dates/times/numbers/measurement/paper.
- **Important symbols/config:** Six `Adw.ActionRow` entries (`date_format_row`, `time_format_row`, etc.) styled as `"property"`.
- **Dependencies:** GTK4 + libadwaita blueprint.
- **Integration role:** Embedded in format chooser sidebar and updated by `cc-format-preview.c`.
- **Risks:** Pure structure file; correctness depends entirely on C-side row binding names.
- **Study notes:** Titles are translatable and intentionally generic; subtitles are runtime-generated from locale data.

## `sources/desktop/gnome-control-center/panels/system/region/cc-format-preview.c`
- **Purpose:** Computes and displays locale-specific format examples for preview widget.
- **Important symbols/config:**  
  - Type: `CcFormatPreview : AdwPreferencesGroup`  
  - Property: `"region"` (`PROP_REGION`)  
  - Core: `update_format_examples()` using `newlocale()`/`uselocale()` per LC category.
- **Dependencies:** libc locale APIs (`newlocale`, `nl_langinfo`), GTK paper size APIs, adwaita action rows.
- **Integration role:** Called from format chooser whenever highlighted/selected locale changes.
- **Risks:**  
  - Locale creation failures only warn; UI may show stale/default values.  
  - Uses process-thread locale switching (`uselocale`), so correctness assumes careful category-scoped use.  
  - Currency preview block is disabled (`#if 0`), so monetary formatting is not surfaced despite region semantics.
- **Study notes:** Measurement logic interprets `_NL_MEASUREMENT_MEASUREMENT == 2` as US Customary; paper format derives from locale-dependent default paper size.

## `sources/desktop/gnome-control-center/panels/system/region/cc-format-preview.h`
- **Purpose:** Public declaration for preview widget type and setter.
- **Important symbols/config:** `CC_TYPE_FORMAT_PREVIEW`, `cc_format_preview_set_region`.
- **Dependencies:** libadwaita type base.
- **Integration role:** Used by chooser implementation and template type ensure in class init.
- **Risks:** No getter/property helper API besides generic GObject property path; external code must track region state itself.
- **Study notes:** Very narrow interface by design; rendering is fully internal.

## `sources/desktop/gnome-control-center/panels/system/region/cc-region-page.blp`
- **Purpose:** Defines main “Region & Language” settings page UI with user/account section, login-screen section, and restart banner.
- **Important symbols/config:** `Adw.Banner banner` with logout button, rows for user/login language and formats, callbacks for row activation and restart.
- **Dependencies:** Custom `CcListRow`, libadwaita navigation/toolbar layout.
- **Integration role:** Template for `CcRegionPage` controller logic.
- **Risks:** Visibility/sensitivity of login section depends on runtime permission/user-count logic; banner persistence depends on runtime marker file handling.
- **Study notes:** Copy text clarifies separation: interface language vs numeric/date format behavior.

## `sources/desktop/gnome-control-center/panels/system/region/cc-region-page.c`
- **Purpose:** Controller for account language/format and login-screen locale settings, including policy/DBus integration and restart notification workflow.
- **Important symbols/config:**  
  - Type: `CcRegionPage : AdwNavigationPage`  
  - Targets: `USER` vs `SYSTEM` (`CcLocaleTarget`)  
  - Settings key: `org.gnome.system.locale` / `region`  
  - DBus: `org.freedesktop.locale1` (`SetLocale`), `org.gnome.SessionManager` (`GetLocale`, `Logout`)  
  - Permission: `org.freedesktop.locale1.set-locale`.
- **Dependencies:** AccountsService (`ActUser`), Polkit permission, GSettings, GNOME locale helpers.
- **Integration role:** Central orchestrator connecting chooser dialogs (`CcLanguageChooser`, `CcFormatChooser`) to persistent user/system locale backends.
- **Risks:**  
  - Multiple async channels (user manager, DBus proxies, permission acquisition) can create timing-sensitive UI states.  
  - Restart notification logic compares parsed language+country only; locale variants beyond those fields may not trigger banner changes.  
  - If `region` is empty, behavior intentionally falls back to language locale, which may surprise users expecting independent format persistence.
- **Study notes:**  
  - `login_auto_apply` hides login section when single-user + permission allowed (auto-sync user changes to system).  
  - “needs restart” file in runtime dir persists banner across panel reopen until logout action or clearing condition.

## `sources/desktop/gnome-control-center/panels/system/region/cc-region-page.h`
- **Purpose:** Public type declaration for region page.
- **Important symbols/config:** `CC_TYPE_REGION_PAGE`, final type declaration only.
- **Dependencies:** libadwaita navigation page base.
- **Integration role:** Page registration/instantiation within control-center panel system.
- **Risks:** None evident; intentionally thin header.
- **Study notes:** All behavior is internal to `.c`; no public mutator/accessor API exposed.

## `sources/desktop/gnome-control-center/panels/system/region/gnome-region-panel.desktop.in`
- **Purpose:** Desktop metadata for the Region & Language control-center panel entry.
- **Important symbols/config:** `Exec=gnome-control-center system region`, panel icon, searchable `Keywords`, `NoDisplay=true`.
- **Dependencies:** Built/localized through Meson `i18n.merge_file`.
- **Integration role:** Enables shell/search discovery and panel launch routing.
- **Risks:** Keyword set is limited; discoverability depends on translations and shell indexing behavior.
- **Study notes:** `OnlyShowIn=GNOME;Unity;` constrains environments where entry is visible.

## `sources/desktop/gnome-control-center/panels/system/region/meson.build`
- **Purpose:** Build rules for desktop file localization and Blueprint-to-UI compilation.
- **Important symbols/config:** `i18n.merge_file` for `.desktop`, `ui_sources` list, `blueprint_compiler batch-compile`, `blueprints += custom_target(...)`.
- **Dependencies:** Meson `i18n`, `fs` helpers, `blueprint_compiler`, shared vars (`po_dir`, `control_center_desktopdir`, `blueprints`).
- **Integration role:** Converts `.blp` templates into `.ui` resources consumed by class template loaders in C files.
- **Risks:** Missing/incorrect blueprint compiler setup breaks UI generation for entire region panel; output filename mapping relies on suffix replacement convention.
- **Study notes:** Manifest of UI files here is the authoritative build inclusion point for these templates.

