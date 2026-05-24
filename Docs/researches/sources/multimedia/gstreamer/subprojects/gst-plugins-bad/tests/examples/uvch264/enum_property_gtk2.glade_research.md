# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/uvch264/enum_property_gtk2.glade

Source group: `group-024669-8d91b1834767`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [boolean_property.glade](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/uvch264/boolean_property.glade)
- **Purpose:** Reusable Glade row widget for boolean UVC H.264 controls.
- **Important symbols/config:** Root `GtkHBox` id `boolean-property`; widgets `label`, `value` (`GtkToggleButton`), `get`, `set`, `default` (`GtkToggleButton`, insensitive), and `on_button_toggled` / `on_get_button_clicked` / `on_set_button_clicked` signal hooks.
- **Dependencies:** GTK builder/runtime; callback symbols must exist in host C code.
- **Integration role:** Instantiated per `BOOL` entry in `properties[]`, packed into static/dynamic vboxes, used to read/set device boolean settings and display default.
- **Risks:** UI text uses fixed spacing in labels (`"  Disabled   "`), which is brittle for theme/font differences; signal wiring hard-fails behavior if handler names drift.
- **Study notes:** Confirms bool controls are modeled as toggle+Get/Set+readonly default mirror, not direct auto-binding.

## [enum_property.glade](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/uvch264/enum_property.glade)
- **Purpose:** GTK 2.24+ enum-property row using `GtkComboBoxText`.
- **Important symbols/config:** Root `GtkHBox` id `enum-property`; widgets `label`, `value` (`GtkComboBoxText`), `get`, `set`, `default` (`GtkEntry`, insensitive).
- **Dependencies:** GTK with `GtkComboBoxText`; same callback symbols as other property rows.
- **Integration role:** Used for `ENUM` properties when `GTK_CHECK_VERSION(2,24,0)` is true; combo options are populated dynamically from `GParamSpecEnum`.
- **Risks:** Default shown as plain text entry (not constrained), so it is display-only and potentially inconsistent with combo naming style.
- **Study notes:** Pairs with runtime logic that marks supported enum options via `"**name**"` decoration based on mask.

## [enum_property_gtk2.glade](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/uvch264/enum_property_gtk2.glade)
- **Purpose:** Legacy enum row variant for older GTK, using `GtkComboBox` (not `GtkComboBoxText`).
- **Important symbols/config:** Same object IDs/layout as modern enum template except `value` widget type.
- **Dependencies:** GTK builder plus C-side manual model/cell renderer setup (performed in `test-uvch264.c` for old GTK path).
- **Integration role:** Selected at compile-time when GTK < 2.24.
- **Risks:** Comment says `interface-requires gtk+ 3.0` despite filename/logic targeting GTK2 compatibility; this mismatch may confuse maintainers/tools.
- **Study notes:** Demonstrates explicit dual-UI compatibility strategy synchronized with `#if !GTK_CHECK_VERSION (2, 24, 0)` blocks.

## [int_property.glade](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/uvch264/int_property.glade)
- **Purpose:** Reusable integer-property row with value editing and probed range metadata.
- **Important symbols/config:** Root `GtkHBox` id `int-property`; editable `value`; buttons `get`/`set`; readonly metadata fields `minimum`, `default`, `maximum` with labels.
- **Dependencies:** GTK builder and C handlers for button events.
- **Integration role:** Created per `INT` property; runtime fills min/default/max via `get-int-setting` signal and current value via `g_object_get`.
- **Risks:** Input parsing uses `g_ascii_strtoll` without explicit validation feedback; invalid text can silently coerce to `0`.
- **Study notes:** Shows device capability probing is separate from generic GObject property system and exposed via custom element signals.

## [meson.build](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/uvch264/meson.build)
- **Purpose:** Conditional build recipe for `test-uvch264` example executable.
- **Important symbols/config:** Build gated on `gtk_dep.found()` and `gdk_x11_dep.found()`; adds `-DGST_USE_UNSTABLE_API` and default symbol visibility link arg; depends on `gmodule-export-2.0`.
- **Dependencies:** GTK, GDK X11 backend, GStreamer core/video, Meson C compiler checks.
- **Integration role:** Prevents building example where GUI/X11 prerequisites are missing; keeps it test/example-only (`install: false`).
- **Risks:** Hard X11 dependency excludes Wayland-only environments by design.
- **Study notes:** `GST_USE_UNSTABLE_API` signals reliance on non-stable interfaces in this example path.

## [test-uvch264.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/uvch264/test-uvch264.c)
- **Purpose:** Interactive GTK/GStreamer harness to test `uvch264src` controls, caps renegotiation, capture start/stop, and keyframe forcing.
- **Important symbols/config:**
- `Prop`/`Main` structs hold per-control builders and pipeline handles.
- `properties[]` defines tested UVC H.264 settings (type, name, readonly, dynamic/static classification).
- Pipeline: `uvch264src` with encoded (`src.vidsrc ... decodebin ... xvimagesink`) and preview (`src.vfsrc ... xvimagesink`) branches.
- Glade constants: `window.glade`, `int_property.glade`, `enum_property.glade`, `boolean_property.glade`.
- State/callback handlers: NULL/READY/PLAYING, renegotiate, keyframe request, capture controls.
- **Dependencies:** GStreamer, gst-video overlay, GTK, GDK X11 (`GDK_WINDOW_XID`), Glib/GObject property and signal APIs.
- **Integration role:** Binds Glade UI to runtime probing (`get-int-setting`, `get-enum-setting`, `get-boolean-setting`) and mutation (`g_object_set`) of source element properties; visual sink window handles are injected via bus `prepare-window-handle`.
- **Risks:**
- X11-only path (`GDK_BACKEND=x11`, XID usage); explicit FIXME for Wayland.
- Potential leaks from repeated `g_type_class_ref(...)` without unref in enum paths.
- Limited input validation for numeric/caps text; invalid values mainly logged via debug.
- Assumes Glade files are discoverable via current working directory.
- **Study notes:** Clear separation of static vs dynamic controls when pipeline is playing; dynamic probing logic is central to understanding runtime-changeable UVC controls.

## [window.glade](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/uvch264/window.glade)
- **Purpose:** Main test application window layout for controls and dual video previews.
- **Important symbols/config:** Top-level state/capture/renegotiate buttons; containers `static` and `dynamic` for injected property rows; fields `drop`, `pps_sps`, `h264_caps`, `preview_caps`; drawing areas `h264` and `preview`; `destroy` -> `on_window_destroyed`.
- **Dependencies:** GTK builder; C code must populate dynamic sections and connect all named callbacks.
- **Integration role:** Acts as shell UI; `test-uvch264.c` realizes drawing areas for XID extraction, populates rows from `properties[]`, and reads caps/drop/keyframe options from entries/buttons.
- **Risks:** Default caps strings are hardcoded and may not match every camera capability; UI has many fixed-width/legacy GTK layout choices.
- **Study notes:** Design intent is operator-driven experimentation: adjust caps/probability, trigger state transitions, then inspect property behavior live.

