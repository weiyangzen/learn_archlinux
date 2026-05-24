# Research: sources/desktop/gnome-control-center/panels/mouse/gnome-mouse-panel.desktop.in

Source group: `group-010041-e740fd1603fc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/gnome-control-center/panels/mouse/cc-mouse-panel.blp`
- **Purpose:** Blueprint UI template for `CcMousePanel`; defines Mouse, Touchpad, and Pointing Stick settings pages plus responsive behavior.
- **Important symbols/config:**
  - Template: `$CcMousePanel: $CcPanel`.
  - Adaptive layout: `Adw.Breakpoint` at `max-width: 500sp` toggles compact rows and bottom switcher bar.
  - Key widget IDs bound in C: `primary_toggle_group`, `mouse_speed_scale`, `touchpad_toggle_row`, `touchpad_scroll_method_row`, `touchpad_scroll_direction_row`, `pointingstick_speed_scale`, etc.
  - Callback hooks: `on_primary_button_changed_cb`, `on_touchpad_scroll_method_changed_cb`, `primary_toggle_right_click_pressed_cb`, `test_button_row_activated_cb`.
  - Uses custom rows: `$CcSplitRow`, `$CcIllustratedRow`, `$CcListRowInfoButton`.
- **Dependencies:** GTK4 + libadwaita + custom GNOME Control Center widgets/resources (`.webm` illustration assets).
- **Integration role:** Declarative front-end paired with `cc-mouse-panel.c` bindings and GSettings mappings.
- **Risks:** UI IDs/callback names must stay in sync with C template bindings; duplicated “Test Settings” rows all target same callback/window behavior.
- **Study notes:** Good example of Blueprint-driven settings UI with dense GSettings-backed controls and mobile-ish breakpoint tuning.

---

### FILE: `sources/desktop/gnome-control-center/panels/mouse/cc-mouse-panel.c`
- **Purpose:** Implements panel logic: device detection, visibility toggles, GSettings bindings, and settings/test-window interactions.
- **Important symbols/config:**
  - Type registration: `CC_PANEL_REGISTER (CcMousePanel, cc_mouse_panel)`.
  - Core setup: `setup_dialog()`, `setup_title_stack()`, `device_changed()`.
  - GSettings schemas:
    - `org.gnome.desktop.peripherals.mouse`
    - `org.gnome.desktop.peripherals.touchpad`
    - `org.gnome.desktop.peripherals.pointingstick`
  - Mapping helpers convert string enums to booleans (e.g., `send-events`, `accel-profile`, `click-method`).
  - Device presence probes: `mouse_is_present()`, `touchpad_is_present()`, `touchscreen_is_present()`, `pointingstick_is_present()`.
  - Test window: `cc_mouse_test_new()` shown via `test_button_row_activated_cb`.
- **Dependencies:** GTK, libadwaita, GSettings/gdesktop enums, gsd device manager/input helper, custom row widgets, mouse resource bundle.
- **Integration role:** Controller layer between UI template and backend settings/device state; dynamically adapts visible controls.
- **Risks:**
  - Multiple binds to touchpad scroll method (`two-finger-scrolling-enabled` and inverted `edge-scrolling-enabled`) can be fragile if schema semantics change.
  - `dispose` clears mouse/touchpad settings and test window, but pointingstick settings aren’t explicitly cleared here.
  - `setup_title_stack()` currently hardcodes `have_two_finger_scrolling`/`have_tap_to_click` as `TRUE`.
- **Study notes:** Strong reference for `g_settings_bind_with_mapping` patterns and runtime UI adaptation from hardware events.

---

### FILE: `sources/desktop/gnome-control-center/panels/mouse/cc-mouse-panel.h`
- **Purpose:** Public declaration of `CcMousePanel` final type.
- **Important symbols/config:** `CC_TYPE_MOUSE_PANEL`, `G_DECLARE_FINAL_TYPE(..., CcPanel)`.
- **Dependencies:** `shell/cc-panel.h`.
- **Integration role:** Type exposure for panel registration/instantiation in control-center.
- **Risks:** Minimal; header is intentionally thin.
- **Study notes:** Standard GObject header pattern for panel modules.

---

### FILE: `sources/desktop/gnome-control-center/panels/mouse/cc-mouse-test.blp`
- **Purpose:** Blueprint template for modal “Test Mouse & Touchpad” window.
- **Important symbols/config:**
  - `Adjustment scrolled_window_adjustment` with `value-changed` callback for arrow visibility.
  - Two stack pages: Clicking test and Scrolling test.
  - Clicking page: big `click_button` with `GestureClick` (`button: 0`) captures primary/secondary/double-click.
  - Scrolling page: `ScrolledWindow` using `scroll-test.svg`, with overlay up/down hint arrows.
- **Dependencies:** GTK4 + libadwaita + resource image `scroll-test.svg` + symbolic icons.
- **Integration role:** UI counterpart to `cc-mouse-test.c` behavior callbacks and CSS class toggling.
- **Risks:** Gesture behavior depends on event propagation/click semantics across input devices.
- **Study notes:** Clean split between declarative test UX and imperative indicator logic.

---

### FILE: `sources/desktop/gnome-control-center/panels/mouse/cc-mouse-test.c`
- **Purpose:** Implements mouse/touchpad test window behavior.
- **Important symbols/config:**
  - Final type: `G_DEFINE_FINAL_TYPE (CcMouseTest, ..., ADW_TYPE_WINDOW)`.
  - `on_test_button_clicked_cb`: marks primary/secondary/double click success CSS class.
  - `reset_indicators`: clears success states after timeout.
  - Timeout duration uses `double-click` GSettings value × 2.
  - `on_scroll_adjustment_changed_cb`: hides/shows overlay arrows at top/bottom extents.
  - ESC binding closes window (`window.close` action).
- **Dependencies:** GTK/libadwaita, GSettings (`org.gnome.desktop.peripherals.mouse`), template from resources.
- **Integration role:** Shared utility window launched from mouse/touchpad/pointing-stick panel rows.
- **Risks:**
  - Equality checks on adjustment values assume exact boundary values.
  - Double-click delay read once at init; runtime setting changes won’t refresh existing window instance.
- **Study notes:** Useful pattern for transient visual feedback with CSS classes + timeout lifecycle cleanup.

---

### FILE: `sources/desktop/gnome-control-center/panels/mouse/cc-mouse-test.h`
- **Purpose:** Public declaration for `CcMouseTest` and constructor.
- **Important symbols/config:** `CC_TYPE_MOUSE_TEST`, `cc_mouse_test_new()`.
- **Dependencies:** `adwaita.h`.
- **Integration role:** Allows panel code to instantiate test dialog.
- **Risks:** None notable.
- **Study notes:** Minimal, conventional final-type API surface.

---

### FILE: `sources/desktop/gnome-control-center/panels/mouse/gnome-mouse-panel.desktop.in`
- **Purpose:** Desktop entry metadata for the Mouse & Touchpad control-center panel launcher.
- **Important symbols/config:**
  - `Exec=gnome-control-center mouse`
  - `NoDisplay=true`, categorized under GNOME settings hardware/device categories.
  - Search `Keywords` include trackpad/pointer/click/tap/scroll terms.
- **Dependencies:** i18n merge in build converts `.in` to installable `.desktop`.
- **Integration role:** Panel discoverability in shell/search and settings integration.
- **Risks:** Keyword quality directly affects search discoverability; `OnlyShowIn` restricts desktop environments.
- **Study notes:** Standard GNOME panel entry with translator guidance comments.

---

### FILE: `sources/desktop/gnome-control-center/panels/mouse/meson.build`
- **Purpose:** Build orchestration for panel library, resources, UI compilation, and test executable.
- **Important symbols/config:**
  - Blueprint compilation: `.blp` → `.ui` via `blueprint_compiler batch-compile`.
  - `gnome.compile_resources` builds `cc-mouse-resources` from `mouse.gresource.xml`.
  - Main static lib target: `cappletname + '-properties'` with `cc-mouse-panel.c` + `cc-mouse-test.c`.
  - Test executable: `test-gnome-mouse-test`.
  - Installs merged desktop file and enters `subdir('icons')`.
- **Dependencies:** `common_deps`, `gnome_settings_dep`, `libdevice_dep`, blueprint compiler, gresource pipeline.
- **Integration role:** Connects source, UI assets, and runtime resources into panel deliverables.
- **Risks:** Build depends on blueprint tooling availability and correct resource/UI generation ordering.
- **Study notes:** Good example of modern GNOME Meson flow with Blueprint + GResource.

---

### FILE: `sources/desktop/gnome-control-center/panels/mouse/mouse.gresource.xml`
- **Purpose:** Declares embedded runtime resources for mouse panel and test window.
- **Important symbols/config:**
  - Prefix `/org/gnome/control-center/mouse`: compiled UI files, `scroll-test.svg`, and `.webm` illustrations.
  - Prefix `/org/gnome/Settings`: symbolic icons for test pages/pointing stick.
  - UI files preprocessed with `xml-stripblanks`.
- **Dependencies:** Must match files generated/available from Blueprint and icons/assets directories.
- **Integration role:** Enables `gtk_widget_class_set_template_from_resource` and asset loading via resource URIs.
- **Risks:** Missing or renamed files break template/resource lookup at runtime.
- **Study notes:** Central manifest for runtime asset contract.

---

### FILE: `sources/desktop/gnome-control-center/panels/mouse/scroll-test.svg`
- **Purpose:** Large visual asset for scrolling test page (`cc-mouse-test`), intended to provide vertical scrollable content and directional cues.
- **Important symbols/config:** Fixed canvas `640x1600`; dense vector artwork with many paths/groups; referenced as `resource:///org/gnome/control-center/mouse/scroll-test.svg`.
- **Dependencies:** Loaded by `Picture image` in `cc-mouse-test.blp`; bundled through `mouse.gresource.xml`.
- **Integration role:** Practical test substrate for scroll behavior UI, including enough height for noticeable scrolling.
- **Risks:** Asset complexity/size may affect rendering cost on low-end systems; edits are hard to review manually due to minified/compact XML style.
- **Study notes:** Treat as design asset; prefer graphical editor workflow over manual path editing.

---

### FILE: `sources/desktop/gnome-control-center/panels/mouse/test-gnome-mouse-test.c`
- **Purpose:** Small standalone harness to launch and manually exercise `CcMouseTest`.
- **Important symbols/config:**
  - Initializes GTK, creates `cc_mouse_test_new()`, parents it in a plain `GtkWindow`, presents window.
  - Main loop runs while toplevel windows exist.
- **Dependencies:** GTK, `cc-mouse-test.c`, compiled resources (`cc-mouse-resources.h` include present).
- **Integration role:** Developer/test target defined in Meson (`test-gnome-mouse-test`) for interactive verification.
- **Risks:** Not an automated assertion-based test; relies on manual observation.
- **Study notes:** Useful quick harness when iterating on test-window UI/gesture behavior.

