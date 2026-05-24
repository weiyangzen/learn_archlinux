# Research: sources/desktop/gnome-control-center/panels/wacom/cc-wacom-stylus-action-dialog.blp

Source group: `group-010141-5a1406682f09`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-control-center/panels/wacom/button-mapping.blp`
- **Purpose:** Blueprint UI for the fallback “Map Buttons” dialog (list of pad-button mappings + help text + close button).
- **Key symbols/config:** `Dialog button-mapping-dialog`, `ListBox shortcuts_list`, instructional `Label`, fixed size (`600x450`), modal, non-resizable.
- **Dependencies:** GTK4 Blueprint; translated strings via `_()`.
- **Integration role:** Loaded by `cc-wacom-page.c` from `/org/gnome/control-center/wacom/button-mapping.ui` when OSD mapping is unavailable or fails.
- **Risks/study notes:** Hardcoded dimensions may not scale well for localization/accessibility text expansion.

## `sources/desktop/gnome-control-center/panels/wacom/cc-drawing-area.c`
- **Purpose:** Custom `GtkDrawingArea` that captures stylus input and renders pressure-sensitive strokes for “Test Settings”.
- **Key symbols/config:** `CcDrawingArea`, `ensure_drawing_surface()`, stylus callbacks (`stylus_down_cb`, `stylus_motion_cb`), `apply_stroke()` with eraser vs pen operators.
- **Dependencies:** GTK4 gestures (`GtkGestureStylus`), GDK device tool APIs, Cairo surface/context drawing.
- **Integration role:** Instantiated in panel popover (`test_draw_area`) via template type `$CcDrawingArea`.
- **Risks/study notes:** Pressure value is used directly for width/alpha; unusual drivers could produce weak/noisy rendering. Backlog replay improves stroke continuity.

## `sources/desktop/gnome-control-center/panels/wacom/cc-drawing-area.h`
- **Purpose:** Public type/API declaration for `CcDrawingArea`.
- **Key symbols/config:** `CC_TYPE_DRAWING_AREA`, `G_DECLARE_FINAL_TYPE`, `cc_drawing_area_new()`.
- **Dependencies:** GTK/GObject type system.
- **Integration role:** Used by panel code and UI type registration.
- **Risks/study notes:** Minimal API surface; behavior is entirely in `.c`.

## `sources/desktop/gnome-control-center/panels/wacom/cc-tablet-tool-map.c`
- **Purpose:** Persists and resolves tablet↔stylus relationships across sessions (including serial-less/generic tools).
- **Key symbols/config:** cache files under `~/.cache/gnome-control-center/wacom/{devices,tools}`, keys `ID`, `Styli`, `generic`; hash tables `tool_map`, `tablet_map`, `no_serial_tool_map`.
- **Dependencies:** GLib `GKeyFile`, hash tables/lists, `CcWacomDevice`, `CcWacomTool`, `GsdDevice`.
- **Integration role:** Core mapping service used by panel to list known tools and attach live-proximity stylus events to persistent stylus pages/settings.
- **Risks/study notes:** Duplicate relation entries are possible if equivalent tools are represented by different object instances. Cache corruption is tolerated with warnings, but stale mappings can survive.

## `sources/desktop/gnome-control-center/panels/wacom/cc-tablet-tool-map.h`
- **Purpose:** Public API for stylus mapping store/lookup.
- **Key symbols/config:** `cc_tablet_tool_map_new`, `cc_tablet_tool_map_list_tools`, `cc_tablet_tool_map_lookup_tool`, `cc_tablet_tool_map_add_relation`.
- **Dependencies:** `CcWacomDevice`, `CcWacomTool`, GObject.
- **Integration role:** Consumed by `cc-wacom-panel.c`.
- **Risks/study notes:** Returns `GList*` copies for callers to manage correctly.

## `sources/desktop/gnome-control-center/panels/wacom/cc-wacom-button-row.c`
- **Purpose:** One list row for pad button action mapping (action combo + shortcut editor).
- **Key symbols/config:** GSettings keys `action`, `keybinding`; combo model from `action_table`; handlers for combo changes and shortcut edited/cleared.
- **Dependencies:** GTK list/grid/combo widgets, `GsdWacomKeyShortcutButton`, `gdesktop-enums`.
- **Integration role:** Rows are created by `cc_wacom_page` in the mapping dialog per pad button.
- **Risks/study notes:** Uses row selection side effects for UX consistency. Action validity relies on enum compatibility with shipped table.

## `sources/desktop/gnome-control-center/panels/wacom/cc-wacom-button-row.h`
- **Purpose:** Type declaration plus static action table for pad button actions.
- **Key symbols/config:** `action_table[]` maps `GDesktopPadButtonAction` to translated labels.
- **Dependencies:** GTK, `gdesktop-enums`.
- **Integration role:** Included by row implementation and page code for action bounds checks.
- **Risks/study notes:** `static` table in header creates per-TU copies; intentional but easy to overlook.

## `sources/desktop/gnome-control-center/panels/wacom/cc-wacom-device.c`
- **Purpose:** Wraps `GsdDevice` + libwacom metadata; exposes tablet capabilities, settings, and output mapping helpers.
- **Key symbols/config:** `CcWacomDevice` as `GInitable`; fallback handling (`WFALLBACK_GENERIC`), output EDID strv setting (`output`), calibration area setting (`area`), per-pad-button settings path logic.
- **Dependencies:** libwacom, gnome-settings-daemon device APIs, display config APIs, GSettings.
- **Integration role:** Fundamental model object for tablet pages, calibration, button mapping, icon/description selection.
- **Risks/study notes:** If `output` key schema/value shape changes, `find_output()` can hard-fail with critical logs. Fallback description uses markup link string.

## `sources/desktop/gnome-control-center/panels/wacom/cc-wacom-device.h`
- **Purpose:** Public API for tablet model/capabilities/settings/output mapping.
- **Key symbols/config:** constructors (`new`, `new_fake`), getters for capabilities/integration, output APIs, button settings APIs.
- **Dependencies:** libwacom, `GsdDevice`, display config types.
- **Integration role:** Shared contract across panel/page/tool code and tests.
- **Risks/study notes:** Caller must validate nullable returns (e.g., missing output or settings).

## `sources/desktop/gnome-control-center/panels/wacom/cc-wacom-ekr-page.blp`
- **Purpose:** UI for external pad remote (ExpressKey Remote-style) page.
- **Key symbols/config:** preferences group with device icon and `Map Buttons` row callback.
- **Dependencies:** GTK4 + libadwaita Blueprint, `CcListRow`.
- **Integration role:** Used for `WCLASS_REMOTE` devices in panel list.
- **Risks/study notes:** Very minimal UX; depends on OSD availability for meaningful action.

## `sources/desktop/gnome-control-center/panels/wacom/cc-wacom-ekr-page.c`
- **Purpose:** Controller for EKR page; triggers Shell OSD “Show” call for pad button mapping.
- **Key symbols/config:** construct-only props `panel`, `device`; `set_osd_visibility()` via `org.gnome.Shell.Wacom.PadOsd`.
- **Dependencies:** `CcWacomPanel`, `CcWacomDevice`, GDBusProxy.
- **Integration role:** Remote-pad path distinct from full tablet page.
- **Risks/study notes:** If proxy missing/unavailable, only warning is shown; no local fallback dialog here.

## `sources/desktop/gnome-control-center/panels/wacom/cc-wacom-ekr-page.h`
- **Purpose:** Type/API declaration for EKR page widget.
- **Key symbols/config:** `cc_wacom_ekr_page_new(panel, ekr)`.
- **Dependencies:** panel/device types, GTK.
- **Integration role:** Instantiated by panel device-add flow.
- **Risks/study notes:** API assumes valid remote `CcWacomDevice`.

## `sources/desktop/gnome-control-center/panels/wacom/cc-wacom-page.blp`
- **Purpose:** Main tablet (stylus+pad) settings UI.
- **Key symbols/config:** tablet mode switch, handedness toggle group, map buttons row, monitor mapping combo, aspect ratio switch, calibrate row.
- **Dependencies:** GTK4/libadwaita Blueprint, `CcMaskPaintable`, `CcListRow`.
- **Integration role:** Template backing `CcWacomPage`.
- **Risks/study notes:** Behavior depends heavily on runtime visibility/sensitivity logic from `.c`.

## `sources/desktop/gnome-control-center/panels/wacom/cc-wacom-page.c`
- **Purpose:** Main tablet-page logic: calibration flow, display mapping model, button mapping dialog/OSD fallback, paired pad discovery, settings bindings.
- **Key symbols/config:** layout modes (`NORMAL/REVERSIBLE/SCREEN`), calibration thresholds, GSettings bindings for `mapping`, `left-handed`, `keep-aspect`, button dialog builder and callbacks.
- **Dependencies:** display config manager, calibrator UI, panel DBus proxies, GSD device manager, button-row widget.
- **Integration role:** Primary behavior layer for each non-remote tablet page in Wacom panel.
- **Risks/study notes:** `page->cancellable` is used/disposed but not initialized in shown code path; potential critical warnings in dispose. Calibration/output code is sensitive to monitor mapping consistency.

## `sources/desktop/gnome-control-center/panels/wacom/cc-wacom-page.h`
- **Purpose:** Public API for page creation and calibration/mouse-link visibility actions.
- **Key symbols/config:** `cc_wacom_page_new`, `cc_wacom_page_calibrate`, `cc_wacom_page_can_calibrate`, `cc_wacom_page_set_mouse_config_visible`.
- **Dependencies:** panel/device types.
- **Integration role:** Used by panel orchestration code.
- **Risks/study notes:** Functions assume object/type validity; panel decides when to call.

## `sources/desktop/gnome-control-center/panels/wacom/cc-wacom-panel.blp`
- **Purpose:** Top-level Wacom panel UI with header, test popover, tablet/stylus lists, empty state.
- **Key symbols/config:** `initial_state_stack`, `tablets` and `styli` boxes, `test_popover` containing `$CcDrawingArea`.
- **Dependencies:** GTK4/libadwaita Blueprint, `CcPanel` template inheritance.
- **Integration role:** Container template for `CcWacomPanel`.
- **Risks/study notes:** Scroll/highlight behavior relies on code-side adjustment manipulations.

## `sources/desktop/gnome-control-center/panels/wacom/cc-wacom-panel.c`
- **Purpose:** Panel orchestrator: device discovery lifecycle, page creation/removal, stylus proximity highlighting, DBus proxy setup, command-parameter operations.
- **Key symbols/config:** hash tables (`devices/pages/stylus_pages`), `CcTabletToolMap`, stylus proximity `GtkGestureStylus`, DBus proxies for pad OSD and input mapping.
- **Dependencies:** GSD device manager, tablet/page/tool types, display/input DBus services, shell APIs.
- **Integration role:** Central coordinator connecting UI templates, device models, and runtime events.
- **Risks/study notes:** Multiple async/runtime dependencies (Shell DBus, device manager, libwacom data). Missing/late proxies degrade behavior; fallback paths exist only for some flows.

## `sources/desktop/gnome-control-center/panels/wacom/cc-wacom-panel.h`
- **Purpose:** Public panel API and helper exports.
- **Key symbols/config:** static init hook, panel switching helper, DBus proxy getters, stylus-action label function declaration.
- **Dependencies:** `CcPanel`, `GDesktopStylusButtonAction`.
- **Integration role:** Cross-file contract (`cc_wacom_panel_get_stylus_button_action_label` implemented in stylus page C).
- **Risks/study notes:** Function implementation split across files can surprise maintainers.

## `sources/desktop/gnome-control-center/panels/wacom/cc-wacom-stylus-action-dialog.blp`
- **Purpose:** Dialog UI for mapping one stylus button action, including a nested shortcut-capture dialog.
- **Key symbols/config:** rows for left/middle/right/back/forward/keybinding/switch-monitor; `shortcut_window` with capture-phase `EventControllerKey`.
- **Dependencies:** libadwaita dialog/navigation components.
- **Integration role:** Presented from stylus page button rows.
- **Risks/study notes:** String placeholders in template are overwritten at runtime; callback signatures must stay aligned with generated template bindings.

## `sources/desktop/gnome-control-center/panels/wacom/cc-wacom-stylus-action-dialog.c`
- **Purpose:** Behavior for stylus action dialog and keystroke assignment.
- **Key symbols/config:** action setters to GSettings enum, `keybinding_edited()` normalization via `normalize_keyval_and_mask`, cleanup on dialog close.
- **Dependencies:** GSettings, libadwaita, keyboard shortcut helper.
- **Integration role:** Implements per-button action selection UX for stylus settings.
- **Risks/study notes:** `self->key`/`self->keybinding_button` are freed with `free` though allocated via GLib (`g_strdup`); typically works on glibc but non-idiomatic and fragile.

## `sources/desktop/gnome-control-center/panels/wacom/cc-wacom-stylus-action-dialog.h`
- **Purpose:** Type/API for creating stylus action dialog.
- **Key symbols/config:** `cc_wacom_stylus_action_dialog_new(settings, stylus_name, button, key, keybinding_key)`.
- **Dependencies:** libadwaita.
- **Integration role:** Used by stylus page action-row handlers.
- **Risks/study notes:** Caller must pass valid GSettings keys for each button slot.

## `sources/desktop/gnome-control-center/panels/wacom/cc-wacom-stylus-page.blp`
- **Purpose:** UI for one stylus tool: pressure feel sliders and up to 3 button action rows.
- **Key symbols/config:** tip/eraser scales (0..200), action rows callbacks, paintable icon, size group for slider alignment.
- **Dependencies:** GTK4/libadwaita Blueprint, `CcListRow`, `CcMaskPaintable`.
- **Integration role:** Template for per-tool stylus pages added dynamically.
- **Risks/study notes:** Scale semantics are transformed into pressure curves in code; labels/marks are conceptual rather than linear pressure units.

## `sources/desktop/gnome-control-center/panels/wacom/cc-wacom-stylus-page.c`
- **Purpose:** Stylus page logic: pressure-curve mapping, action dialog launch, icon tint/highlight updates, row subtitle updates from settings.
- **Key symbols/config:** `map_pressurecurve()`, `set_pressurecurve()`, `set_feel_from_gsettings()`, `cc_wacom_stylus_page_set_highlight()`.
- **Dependencies:** `CcWacomTool`, `CcWacomPanel`, stylus-action dialog, GSettings.
- **Integration role:** User-facing control surface per stylus object in panel.
- **Risks/study notes:** Pressure-curve reverse-mapping is approximate/lossy by design; some existing curves may not map cleanly back to slider value.

## `sources/desktop/gnome-control-center/panels/wacom/cc-wacom-stylus-page.h`
- **Purpose:** Public stylus-page API.
- **Key symbols/config:** constructor, `get_tool`, `set_highlight`.
- **Dependencies:** panel/tool types.
- **Integration role:** Panel uses it for adding pages and highlighting active stylus.
- **Risks/study notes:** Highlight state is visual-only but tied to panel timeout logic.

## `sources/desktop/gnome-control-center/panels/wacom/cc-wacom-tool.c`
- **Purpose:** Stylus model object resolving stylus identity/capabilities/settings path from serial+id+device.
- **Key symbols/config:** `CcWacomTool` as `GInitable`; `find_stylus_for_id()`, settings path strategy (`default-vendor:product` for serial=0, otherwise serial path), icon/description mapping helpers.
- **Dependencies:** libwacom stylus APIs, `CcWacomDevice`, GSettings.
- **Integration role:** Backing object for stylus pages, persistent mapping, and runtime stylus detection/highlighting.
- **Risks/study notes:** Serial-less tools rely on device context and first supported stylus fallback, which may be imprecise on unusual hardware.

## `sources/desktop/gnome-control-center/panels/wacom/cc-wacom-tool.h`
- **Purpose:** Public tool model API.
- **Key symbols/config:** constructors/getters for ids, names, icon, settings, capabilities, description, puck detection.
- **Dependencies:** device manager + device wrappers.
- **Integration role:** Used across panel, tool-map, and stylus page modules.
- **Risks/study notes:** `cc_wacom_tool_new` enforces `serial==0` requires a valid device.

## `sources/desktop/gnome-control-center/panels/wacom/gnome-wacom-panel.desktop.in`
- **Purpose:** Desktop entry metadata for invoking Wacom panel.
- **Key symbols/config:** `Exec=gnome-control-center wacom`, icon, keywords for search/discovery, `NoDisplay=true`.
- **Dependencies:** Installed/merged by Meson i18n pipeline.
- **Integration role:** Enables shell search routing and panel identity.
- **Risks/study notes:** Keywords impact discoverability; localization quality matters.

## `sources/desktop/gnome-control-center/panels/wacom/gsd-enums.h`
- **Purpose:** Compatibility include shim to gnome-settings-daemon enums.
- **Key symbols/config:** Single include of `<gnome-settings-daemon/gsd-enums.h>`.
- **Dependencies:** gnome-settings-daemon development headers.
- **Integration role:** Prevents include-path mismatch across copied/embedded code.
- **Risks/study notes:** Build breaks if external include path/package contract changes.

## `sources/desktop/gnome-control-center/panels/wacom/gsd-wacom-key-shortcut-button.c`
- **Purpose:** Custom GTK button widget for capturing and displaying keyboard shortcuts.
- **Key symbols/config:** signals `key-shortcut-edited/cleared`; properties `key-value`, `key-mods`, mode, cancel/clear keys; modifier-only shortcut handling via temporary state.
- **Dependencies:** GTK event controllers/gestures, accelerator parsing/labeling.
- **Integration role:** Reused by pad button mapping rows for keystroke assignment.
- **Risks/study notes:** Shortcut semantics are nuanced (modifier-only, cancel/clear behavior); regression risk is high if event handling order changes.

## `sources/desktop/gnome-control-center/panels/wacom/gsd-wacom-key-shortcut-button.h`
- **Purpose:** Public type declaration and mode enum for shortcut capture button.
- **Key symbols/config:** `GsdWacomKeyShortcutButtonMode` (`OTHER`, `ALL`) and constructor.
- **Dependencies:** GTK/GObject.
- **Integration role:** Consumed by mapping row implementation.
- **Risks/study notes:** `MODE_ALL` behavior (modifier-only support) is important for parity with prior UX.

## `sources/desktop/gnome-control-center/panels/wacom/meson.build`
- **Purpose:** Build graph for Wacom panel sources, resources, UI compilation, desktop file install, and test executable.
- **Key symbols/config:** Blueprint batch compile, `gnome.compile_resources` with `wacom.gresource.xml`, static panel lib, `test-wacom` target, dependencies (`keyboard_shortcuts_dep`, `libdevice_dep`, etc.).
- **Dependencies:** Meson, Blueprint compiler, GNOME build deps, calibrator subdir/library.
- **Integration role:** Defines what ships in control-center and what is test-only.
- **Risks/study notes:** Resource/UI filenames must stay consistent across `.blp`, `.ui`, and gresource declarations.

## `sources/desktop/gnome-control-center/panels/wacom/test-wacom.c`
- **Purpose:** Standalone harness to render sample Wacom pages with fake devices.
- **Key symbols/config:** stubbed panel/shell functions, fake devices via `cc_wacom_device_new_fake`, notebook with multiple scenarios.
- **Dependencies:** GTK, wacom page/device code, test build flags (`FAKE_AREA`).
- **Integration role:** Developer smoke test for UI layout/behavior outside full shell environment.
- **Risks/study notes:** Stubs bypass real DBus/shell behavior; useful for UI sanity, not integration correctness.

## `sources/desktop/gnome-control-center/panels/wacom/wacom-panel-scenario-tester.py`
- **Purpose:** Launches real panel under `umockdev` with synthetic tablet/pad devices.
- **Key symbols/config:** `setup_devices()`, environment (`GSETTINGS_BACKEND=memory`, `UMOCKDEV_DIR`), optional `WRAPPER` for gdb/custom command.
- **Dependencies:** Python GI (`UMockdev`), `umockdev-wrapper`, system `gnome-control-center`.
- **Integration role:** Repro tool for scenario testing and debugging device-detection flows.
- **Risks/study notes:** Assumes specific device/env setup; brittle if udev attributes or wrapped command expectations change.

## `sources/desktop/gnome-control-center/panels/wacom/wacom-stylus-3btn-no-eraser.svg`
- **Purpose:** Icon asset for 3-button stylus without eraser.
- **Key symbols/config:** main `<path id="stylus" class="stylus" fill="#d3d7cf">`.
- **Dependencies:** Packed via gresource and rendered through mask paintable logic.
- **Integration role:** Chosen by `cc_wacom_tool_get_icon_name()` for matching stylus type/capabilities.
- **Risks/study notes:** Keep geometry IDs/classes stable if code/tooling depends on mask extraction.

## `sources/desktop/gnome-control-center/panels/wacom/wacom-stylus-3btn.svg`
- **Purpose:** Icon for 3-button stylus with eraser shape.
- **Key symbols/config:** stylus body path with 3 side-button features.
- **Dependencies:** gresource packaging.
- **Integration role:** Used for `>=3` buttons with eraser-capable stylus path.
- **Risks/study notes:** Fixed fill color is later theme-tinted via mask paintable flow.

## `sources/desktop/gnome-control-center/panels/wacom/wacom-stylus-airbrush.svg`
- **Purpose:** Icon for airbrush stylus type.
- **Key symbols/config:** wide horizontal stylus silhouette path (`id="stylus"`).
- **Dependencies:** gresource.
- **Integration role:** Returned for `WSTYLUS_AIRBRUSH`.
- **Risks/study notes:** Non-standard dimensions vs other stylus icons; verify scaling consistency in UI.

## `sources/desktop/gnome-control-center/panels/wacom/wacom-stylus-art-pen.svg`
- **Purpose:** Icon for art pen stylus type.
- **Key symbols/config:** stylus path with distinct profile.
- **Dependencies:** gresource.
- **Integration role:** Returned for `WSTYLUS_MARKER`.
- **Risks/study notes:** Contains Inkscape metadata/path effects; runtime uses final path only.

## `sources/desktop/gnome-control-center/panels/wacom/wacom-stylus-classic.svg`
- **Purpose:** Icon for classic stylus type.
- **Key symbols/config:** elongated horizontal stylus body path.
- **Dependencies:** gresource.
- **Integration role:** Returned for `WSTYLUS_CLASSIC`.
- **Risks/study notes:** Path class differs (`class="button"`); harmless unless style tooling expects `stylus`.

## `sources/desktop/gnome-control-center/panels/wacom/wacom-stylus-inking.svg`
- **Purpose:** Icon for inking/stroke stylus.
- **Key symbols/config:** horizontal silhouette with central bulge.
- **Dependencies:** gresource.
- **Integration role:** Returned for `WSTYLUS_INKING` and `WSTYLUS_STROKE`.
- **Risks/study notes:** Ensure icon sizing aligns with other stylus assets to avoid row height jitter.

## `sources/desktop/gnome-control-center/panels/wacom/wacom-stylus-mobile.svg`
- **Purpose:** Icon for mobile stylus type.
- **Key symbols/config:** compact horizontal shape, single path (`rect10526`) transformed.
- **Dependencies:** gresource.
- **Integration role:** Returned for `WSTYLUS_MOBILE`.
- **Risks/study notes:** Different viewbox/transform style than peers; scaling tests are worthwhile.

## `sources/desktop/gnome-control-center/panels/wacom/wacom-stylus-no-eraser.svg`
- **Purpose:** Icon for regular stylus without eraser.
- **Key symbols/config:** vertical-rotated stylus path lacking eraser features.
- **Dependencies:** gresource.
- **Integration role:** Default fallback when stylus has fewer buttons and no eraser.
- **Risks/study notes:** Similar to other variants; accidental swap can be hard to notice in code review.

## `sources/desktop/gnome-control-center/panels/wacom/wacom-stylus.svg`
- **Purpose:** Default stylus icon (with eraser).
- **Key symbols/config:** canonical stylus path/class.
- **Dependencies:** gresource.
- **Integration role:** Main fallback icon for many stylus types.
- **Risks/study notes:** Most visible stylus asset; visual regressions here have broad UI impact.

## `sources/desktop/gnome-control-center/panels/wacom/wacom-tablet-cintiq.svg`
- **Purpose:** Icon for integrated-display tablets (Cintiq-like).
- **Key symbols/config:** tablet-with-display frame silhouette path.
- **Dependencies:** gresource.
- **Integration role:** Used when `WACOM_DEVICE_INTEGRATED_DISPLAY` flag is set.
- **Risks/study notes:** Complex geometry; preserve aspect ratio expectations in mask rendering.

## `sources/desktop/gnome-control-center/panels/wacom/wacom-tablet-pc.svg`
- **Purpose:** Icon for integrated-system tablet (tablet PC/laptop panel).
- **Key symbols/config:** screen + base form factor path.
- **Dependencies:** gresource.
- **Integration role:** Used when `WACOM_DEVICE_INTEGRATED_SYSTEM` flag is set.
- **Risks/study notes:** Distinct dimensions from external tablet icon; ensure clamped resource scaling handles it.

## `sources/desktop/gnome-control-center/panels/wacom/wacom-tablet.svg`
- **Purpose:** Generic external tablet icon.
- **Key symbols/config:** tablet slab path with active surface inset.
- **Dependencies:** gresource.
- **Integration role:** Default tablet icon for non-integrated devices and EKR page suffix icon.
- **Risks/study notes:** Shared asset across multiple pages, so any edit has wide UX footprint.

## `sources/desktop/gnome-control-center/panels/wacom/wacom.gresource.xml`
- **Purpose:** Resource manifest bundling compiled UI and SVG assets.
- **Key symbols/config:** prefix `/org/gnome/control-center/wacom`, includes all `.ui` and icon files plus calibrator assets.
- **Dependencies:** Meson `gnome.compile_resources`, blueprint-generated `.ui` outputs.
- **Integration role:** Runtime lookup backbone for templates and icons referenced by resource URI.
- **Risks/study notes:** Missing/renamed entries cause runtime template/resource load failures that are only caught when code path is exercised.

