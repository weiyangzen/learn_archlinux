# Research: sources/desktop/gnome-control-center/panels/universal-access/gnome-universal-access-panel.desktop.in

Source group: `group-010138-4be047f117aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gnome-control-center/panels/universal-access/cc-cursor-size-page.blp`
- **Purpose:** Blueprint UI template for a dedicated cursor-size subpage.
- **Important symbols/config:** `CcCursorSizePage` (`Adw.NavigationPage`), `FlowBox cursor_box` with non-selectable, homogeneous grid layout.
- **Dependencies:** GTK4, libadwaita, gettext `_()` strings.
- **Integration role:** Defines widget IDs consumed by `cc-cursor-size-page.c` template binding; loaded from compiled `.ui` resource.
- **Risks/study notes:** Very thin declarative layer; behavior entirely in C.

## FILE: `sources/desktop/gnome-control-center/panels/universal-access/cc-cursor-size-page.c`
- **Purpose:** Implements cursor size picker page and writes selected value to GNOME interface settings.
- **Important symbols/config:**  
  - GSettings schema/key: `org.gnome.desktop.interface` / `cursor-size`.  
  - `cursor_data[]` fixed options: `24, 32, 48, 64, 96`.  
  - `cursor_size_toggled()` persists selection.
- **Dependencies:** GTK (`GtkToggleButton`, `GtkFlowBox`), libadwaita page type, GLib/GSettings, embedded PNG resources (`left_ptr_*px.png`).
- **Integration role:** Opened from Seeing page; reflects and updates global cursor size setting.
- **Risks/study notes:**  
  - Assumes only listed sizes are first-class UI choices (other existing values not preselected in loop).  
  - Relies on resource image availability/path consistency.

## FILE: `sources/desktop/gnome-control-center/panels/universal-access/cc-cursor-size-page.h`
- **Purpose:** Public type declaration for cursor size page.
- **Important symbols/config:** `CC_TYPE_CURSOR_SIZE_PAGE`, `CcCursorSizePage`, `cc_cursor_size_page_new()`.
- **Dependencies:** libadwaita `AdwNavigationPage`.
- **Integration role:** Allows other pages (notably Seeing page) to instantiate/push this subpage.
- **Risks/study notes:** Minimal, standard GObject header.

## FILE: `sources/desktop/gnome-control-center/panels/universal-access/cc-ua-hearing-page.blp`
- **Purpose:** UI layout for Hearing accessibility settings.
- **Important symbols/config:** `overamplification_row`, `visual_alerts_row`, `flash_type_row`, test flash button; link label activating Sound panel callback.
- **Dependencies:** GTK4/libadwaita, `notify::selected` and action callbacks.
- **Integration role:** Declares controls bound in C to sound/wm settings and shell navigation.
- **Risks/study notes:** `flash_type_row` model order must stay aligned with enum mapping in C.

## FILE: `sources/desktop/gnome-control-center/panels/universal-access/cc-ua-hearing-page.c`
- **Purpose:** Binds hearing-related controls to GSettings and provides navigation/test actions.
- **Important symbols/config:**  
  - Settings: `SOUND_SETTINGS` (`allow-volume-above-100-percent`), `WM_SETTINGS` (`visual-bell`, `visual-bell-type`).  
  - Callbacks: sound panel link (`cc_shell_set_active_panel_from_id("sound")`), flash type changed, test flash (`gdk_surface_beep`).
- **Dependencies:** libadwaita rows, GSettings, GDesktop enums, control-center shell/panel APIs.
- **Integration role:** Hearing subpage under UA panel; bridges settings and UI state.
- **Risks/study notes:**  
  - Assumes `visual-bell-type` enum values match combo indices.  
  - Navigation requires panel ancestry/shell availability; error path only logs warning.

## FILE: `sources/desktop/gnome-control-center/panels/universal-access/cc-ua-hearing-page.h`
- **Purpose:** Final type declaration for Hearing page.
- **Important symbols/config:** `CC_TYPE_UA_HEARING_PAGE`.
- **Dependencies:** libadwaita.
- **Integration role:** Type ensured/instantiated by UA panel template/system.
- **Risks/study notes:** None beyond normal GObject registration.

## FILE: `sources/desktop/gnome-control-center/panels/universal-access/cc-ua-macros.h`
- **Purpose:** Central constant/key registry for universal-access panel settings.
- **Important symbols/config:** Schema IDs and keys across a11y/interface/app/sound/wm/keyboard/mouse domains (e.g., `KEY_MOUSE_CURSOR_SIZE`, `KEY_REDUCED_MOTION`, `KEY_VISUAL_BELL_TYPE`).
- **Dependencies:** Used by multiple C units in this panel.
- **Integration role:** Prevents string duplication and schema/key drift across pages.
- **Risks/study notes:** Single-source-of-truth file; key typo/regression here has broad impact.

## FILE: `sources/desktop/gnome-control-center/panels/universal-access/cc-ua-mouse-page.blp`
- **Purpose:** UI definition for Pointing & Clicking accessibility options.
- **Important symbols/config:** Rows/scales for mouse keys, locate pointer, hover-activate windows, double-click delay, simulated secondary click, hover click delay/threshold.
- **Dependencies:** GTK scales/adjustments, libadwaita rows/expanders.
- **Integration role:** Template side of settings bindings implemented in C.
- **Risks/study notes:** Scale ranges/units must match schema expectations (seconds vs milliseconds semantics set in C bindings).

## FILE: `sources/desktop/gnome-control-center/panels/universal-access/cc-ua-mouse-page.c`
- **Purpose:** Binds mouse accessibility UI to multiple settings schemas, including mapped WM focus mode.
- **Important symbols/config:**  
  - Mapping funcs: `focus_mode_get_mapping` / `focus_mode_set_mapping` (`click` vs `sloppy`).  
  - Schemas: peripheral mouse, interface, a11y mouse, a11y keyboard, wm preferences.
- **Dependencies:** GSettings binding APIs, GTK adjustments, libadwaita rows.
- **Integration role:** Implements Pointing & Clicking subpage behavior.
- **Risks/study notes:**  
  - Custom focus-mode mapping treats non-`click`/`mouse` as enabled; schema value expansion may alter semantics.  
  - Mixed unit keys rely on schema-defined types; no validation in UI layer.

## FILE: `sources/desktop/gnome-control-center/panels/universal-access/cc-ua-mouse-page.h`
- **Purpose:** Final type declaration for mouse subpage.
- **Important symbols/config:** `CC_TYPE_UA_MOUSE_PAGE`.
- **Dependencies:** libadwaita.
- **Integration role:** Used by panel type ensure/template.
- **Risks/study notes:** Minimal.

## FILE: `sources/desktop/gnome-control-center/panels/universal-access/cc-ua-panel.blp`
- **Purpose:** Top-level Accessibility panel UI and navigation hub.
- **Important symbols/config:** Main page with `show_ua_menu_row`; list rows navigating to tags: `seeing`, `hearing`, `typing`, `mouse`, `zoom`; subpage declarations for each module.
- **Dependencies:** `CcPanel`, `CcListRow`, Adw navigation.
- **Integration role:** Entry point wiring panel overview to all specialized subpages.
- **Risks/study notes:** Navigation tags/targets must match subpage tags.

## FILE: `sources/desktop/gnome-control-center/panels/universal-access/cc-ua-panel.c`
- **Purpose:** Panel bootstrap: resource registration, icon path registration, top-level setting binding, help URI.
- **Important symbols/config:**  
  - `cc_ua_panel_get_help_uri()` returns `help:gnome-help/a11y`.  
  - Binds `A11Y_SETTINGS` / `always-show-universal-access-status` to overview switch.
- **Dependencies:** control-center panel framework, GSettings, resource bundle (`cc-ua-resources`), GTK icon theme.
- **Integration role:** Runtime anchor for all UA pages and assets.
- **Risks/study notes:** Must register resources before template/icon consumption; type ensures force subpage type registration.

## FILE: `sources/desktop/gnome-control-center/panels/universal-access/cc-ua-panel.h`
- **Purpose:** Type declaration for `CcUaPanel` (panel class).
- **Important symbols/config:** `CC_TYPE_UA_PANEL`.
- **Dependencies:** `CcPanel`.
- **Integration role:** Declares panel type used by module registration macros/build.
- **Risks/study notes:** None notable.

## FILE: `sources/desktop/gnome-control-center/panels/universal-access/cc-ua-seeing-page.blp`
- **Purpose:** UI for vision-related accessibility features plus text-size dialog.
- **Important symbols/config:** Switches for high contrast/status shapes/reduced motion/sound keys/scrollbars/screen reader; rows for text size and cursor size; dialog with slider and preview.
- **Dependencies:** GTK4/libadwaita, `CcListRow`, callbacks for cursor/text-size/screen-reader config actions.
- **Integration role:** Declarative front-end for substantial logic in `cc-ua-seeing-page.c`.
- **Risks/study notes:** Dialog interactions depend on callback correctness; row labels rely on runtime updates.

## FILE: `sources/desktop/gnome-control-center/panels/universal-access/cc-ua-seeing-page.c`
- **Purpose:** Implements vision settings behavior, including custom text scaling preview/dialog and cursor-size sub-navigation.
- **Important symbols/config:**  
  - Settings domains: keyboard, interface, applications, a11y interface.  
  - Reduced-motion custom mapping (`no-preference`/`reduce`).  
  - Cursor size label mapping with fallback pluralized pixel text.  
  - Orca DBus proxy (`org.gnome.Orca.Service`) and `ShowPreferences` call.
- **Dependencies:** GSettings, GTK/Pango text attributes, Adw dialog/nav APIs, GDBus.
- **Integration role:** Main “Seeing” orchestration; pushes `CcCursorSizePage`, controls textual/visual a11y toggles.
- **Risks/study notes:**  
  - DBus proxy lifecycle: proxy creation failure hides configure row; call path assumes proxy exists when activated.  
  - Text size preview computes font size with assumptions (96 DPI, fallback 11pt).  
  - `KEY_OVERLAY_SCROLLING` invert-binding semantics can be non-obvious (“show scrollbars” vs overlay behavior).

## FILE: `sources/desktop/gnome-control-center/panels/universal-access/cc-ua-seeing-page.h`
- **Purpose:** Type/new-constructor declaration for Seeing page.
- **Important symbols/config:** `CC_TYPE_UA_SEEING_PAGE`, `cc_ua_seeing_page_new()`.
- **Dependencies:** libadwaita.
- **Integration role:** Instantiated from UA panel and possibly tests.
- **Risks/study notes:** Standard.

## FILE: `sources/desktop/gnome-control-center/panels/universal-access/cc-ua-typing-page.blp`
- **Purpose:** UI for typing accessibility: screen keyboard, cursor blinking, repeat/sticky/slow/bounce keys.
- **Important symbols/config:** Multiple expanders with scales and switches; negative-scale convention comments for blink/repeat speed inversion.
- **Dependencies:** GTK adjustments/scales, libadwaita rows, `hidden` callback.
- **Integration role:** Template for comprehensive keyboard-accessibility settings page.
- **Risks/study notes:** UI numeric ranges are tightly coupled to custom mapping logic in C.

## FILE: `sources/desktop/gnome-control-center/panels/universal-access/cc-ua-typing-page.c`
- **Purpose:** Binds typing controls to settings with custom inverted mappings for duration-vs-speed UI.
- **Important symbols/config:**  
  - `get_inverted_mapping` / `set_inverted_mapping` handle int32/uint32.  
  - `bind_scale_with_mapping()` helper for negative-value UI representation.  
  - `page_hidden_cb()` clears test entry text when page hidden.
- **Dependencies:** GSettings, GTK adjustments, libadwaita expanders/switches.
- **Integration role:** Behavior layer for Typing subpage.
- **Risks/study notes:**  
  - Inverted mapping depends on expected variant type correctness.  
  - Some binds use `G_SETTINGS_BIND_NO_SENSITIVITY`, meaning UI remains interactive even when feature disabled (intentional but subtle UX choice).

## FILE: `sources/desktop/gnome-control-center/panels/universal-access/cc-ua-typing-page.h`
- **Purpose:** Final type declaration for Typing page.
- **Important symbols/config:** `CC_TYPE_UA_TYPING_PAGE`.
- **Dependencies:** libadwaita.
- **Integration role:** Panel template/type system hookup.
- **Risks/study notes:** None notable.

## FILE: `sources/desktop/gnome-control-center/panels/universal-access/cc-ua-zoom-page.blp`
- **Purpose:** UI for magnifier/zoom accessibility, including view behavior, crosshairs, and color filters.
- **Important symbols/config:**  
  - Controls for `desktop_zoom_row`, magnification factor, lens/screen mode, screen area, follow behavior.  
  - Crosshair thickness/length/color; brightness/contrast/grayscale sliders; size group for aligned scales.
- **Dependencies:** GTK/libadwaita plus callback hooks for combo changes, color set, adjustment value changes.
- **Integration role:** Declarative side of magnifier settings synchronization logic.
- **Risks/study notes:** Crosshair length note explicitly says nonlinear mapping requires C coordination.

## FILE: `sources/desktop/gnome-control-center/panels/universal-access/cc-ua-zoom-page.c`
- **Purpose:** Implements zoom/magnifier settings sync, bidirectional mapping, and self-update guarding.
- **Important symbols/config:**  
  - `ua_zoom_magnifier_settings_changed_cb()` central fan-in from settings changes.  
  - `is_self_update` guard avoids recursive update loops.  
  - Nonlinear crosshair length mapping (`crosshair_adj_to_len`, log/exponential conversion).  
  - Brightness/contrast collapse RGB triples to single slider value using NTSC weights.
- **Dependencies:** GSettings (`org.gnome.desktop.a11y.magnifier` + application settings), GTK color chooser/range, math (`log2`, `pow`).
- **Integration role:** Full behavior engine for Zoom subpage and magnifier schema bridge.
- **Risks/study notes:**  
  - Assumes string enums for `mouse-tracking`/`screen-position` values; unknown values fall back to defaults.  
  - Duplicate `gtk_widget_class_bind_template_child(... crosshair_length_scale)` appears in `class_init` (likely harmless copy-paste but worth cleanup).  
  - Brightness/contrast UI writes equal RGB values, potentially overwriting intentionally channel-specific configs.

## FILE: `sources/desktop/gnome-control-center/panels/universal-access/cc-ua-zoom-page.h`
- **Purpose:** Final type declaration for Zoom page.
- **Important symbols/config:** `CC_TYPE_UA_ZOOM_PAGE`.
- **Dependencies:** libadwaita.
- **Integration role:** Used by panel type ensure/template linkage.
- **Risks/study notes:** Minimal.

## FILE: `sources/desktop/gnome-control-center/panels/universal-access/gnome-universal-access-panel.desktop.in`
- **Purpose:** Desktop entry metadata for launching/accessing the Accessibility panel.
- **Important symbols/config:** `Exec=gnome-control-center universal-access`, symbolic icon name, hidden from normal app list (`NoDisplay=true`), search `Keywords`.
- **Dependencies:** i18n merge in Meson, GNOME shell/control-center desktop integration.
- **Integration role:** Enables panel discoverability and invocation from system settings/search.
- **Risks/study notes:** Keyword quality impacts search UX; category/OnlyShowIn limits environment visibility.

## FILE: `sources/desktop/gnome-control-center/panels/universal-access/left_ptr_24px.png`
- **Purpose:** Cursor preview asset for 24px option.
- **Important symbols/config:** Resource filename encodes logical cursor size; binary PNG with metadata.
- **Dependencies:** Loaded by `cc-cursor-size-page.c` via resource URI.
- **Integration role:** Visual representation in cursor-size picker.
- **Risks/study notes:** Asset-name/path mismatch would break image loading silently at runtime UI level.

## FILE: `sources/desktop/gnome-control-center/panels/universal-access/left_ptr_32px.png`
- **Purpose:** Cursor preview asset for 32px option.
- **Important symbols/config:** Same naming convention as other cursor assets.
- **Dependencies:** GResource bundle and `gtk_picture_new_for_resource`.
- **Integration role:** Option thumbnail for medium cursor size.
- **Risks/study notes:** Keep synchronized with `cursor_data[]` values.

## FILE: `sources/desktop/gnome-control-center/panels/universal-access/left_ptr_48px.png`
- **Purpose:** Cursor preview asset for 48px option.
- **Important symbols/config:** Binary PNG, resource-managed.
- **Dependencies:** Included in `universal-access.gresource.xml`.
- **Integration role:** Option thumbnail for large cursor size.
- **Risks/study notes:** Same resource path coupling considerations.

## FILE: `sources/desktop/gnome-control-center/panels/universal-access/left_ptr_64px.png`
- **Purpose:** Cursor preview asset for 64px option.
- **Important symbols/config:** Binary PNG in panel resource prefix.
- **Dependencies:** Same as other `left_ptr_*`.
- **Integration role:** Option thumbnail for extra-large cursor.
- **Risks/study notes:** No code-level fallback image; missing asset degrades UI.

## FILE: `sources/desktop/gnome-control-center/panels/universal-access/left_ptr_96px.png`
- **Purpose:** Cursor preview asset for 96px option.
- **Important symbols/config:** Largest predefined preview in picker.
- **Dependencies:** Resource lookup by generated path.
- **Integration role:** Thumbnail for largest cursor size.
- **Risks/study notes:** Must remain listed in gresource and aligned with UI option table.

## FILE: `sources/desktop/gnome-control-center/panels/universal-access/meson.build`
- **Purpose:** Build script for universal-access panel sources, UI compilation, resources, desktop file install.
- **Important symbols/config:**  
  - Blueprint batch compile to `.ui`.  
  - `gnome.compile_resources` for `.ui` + cursor PNGs.  
  - Static library target added to panel libs.
- **Dependencies:** Meson, blueprint compiler, GNOME resource tooling, common deps + `m_dep`.
- **Integration role:** Converts declarative assets to runtime resources and compiles panel code into control-center.
- **Risks/study notes:** UI/resource file list is explicit; adding/removing files requires updates here and in gresource XML.

## FILE: `sources/desktop/gnome-control-center/panels/universal-access/universal-access.gresource.xml`
- **Purpose:** Declares runtime resource manifest for UA panel.
- **Important symbols/config:** Prefix `/org/gnome/control-center/universal-access`; includes compiled `.ui` files and `left_ptr_*` PNG assets.
- **Dependencies:** Consumed by `gnome.compile_resources`; registered at runtime in `cc_ua_panel_init`.
- **Integration role:** Resource backbone enabling template loading and cursor preview images.
- **Risks/study notes:** Missing/renamed entries cause template/image load failures; must stay aligned with source names and C resource paths.

