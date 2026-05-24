# Research: sources/desktop/gnome-control-center/panels/sound/gnome-sound-panel.desktop.in

Source group: `group-010094-76137afff436`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gnome-control-center/panels/sound/cc-alert-chooser-page.blp`
- **Purpose/Integration:** UI template for alert sound selection subpage (`Adw.NavigationPage`) with five mutually-exclusive choices.
- **Key symbols/config:** `none_button`, `click_button`, `string_button`, `swing_button`, `hum_button`; grouped `CheckButton`s; `activate` and `toggled` callbacks.
- **Dependencies:** GTK4/Adwaita template system, gettext `_()`.
- **Risks/Study notes:** Signal split (`activate` vs `toggled`) is intentional: preview sound vs persistent setting update.

## FILE: `sources/desktop/gnome-control-center/panels/sound/cc-alert-chooser-page.c`
- **Purpose/Integration:** Implements alert-sound persistence and preview; bridges UI state to `org.gnome.desktop.sound`.
- **Key symbols/config:** `KEY_SOUNDS_SCHEMA`; `CUSTOM_THEME_NAME="__custom"`; `get_alert_name()`, `set_custom_theme()`, `set_sound_symlink()`, `play_sound()`, `toggled_cb()`, `get_selected_alert_display_name()`.
- **Dependencies:** `GSettings`, `GFile`/symlink ops, `GKeyFile` (`index.theme`), `GSoundContext`, compile-time `SOUND_DATA_DIR`.
- **Risks/Study notes:** Relies on symlink layout in user sound theme dir; migration hardcodes legacy fallback to `click`; warnings on fs failures but mostly non-fatal.

## FILE: `sources/desktop/gnome-control-center/panels/sound/cc-alert-chooser-page.h`
- **Purpose/Integration:** Public type/constructor and display-name helper for alert chooser page.
- **Key symbols/config:** `CC_TYPE_ALERT_CHOOSER_PAGE`, `cc_alert_chooser_page_new()`, `get_selected_alert_display_name()`.
- **Dependencies:** Adwaita type system (`AdwNavigationPage`).
- **Risks/Study notes:** `get_selected_alert_display_name()` returns translated static strings; caller should not free.

## FILE: `sources/desktop/gnome-control-center/panels/sound/cc-balance-slider.blp`
- **Purpose/Integration:** UI for left-right balance control.
- **Key symbols/config:** `Scale` + `Adjustment` with range `[-1,1]`, step `0.02`, central mark `0`, callback `changed_cb`.
- **Dependencies:** GTK4 template.
- **Risks/Study notes:** Numeric range must stay aligned with PulseAudio balance semantics.

## FILE: `sources/desktop/gnome-control-center/panels/sound/cc-balance-slider.c`
- **Purpose/Integration:** Applies slider movement to per-channel volume balance and syncs UI from channel-map updates.
- **Key symbols/config:** `changed_cb()` uses `pa_cvolume_set_balance`; `volume_changed_cb()` snaps near zero; `cc_balance_slider_set_channel_map()`.
- **Dependencies:** PulseAudio C API, `GvcChannelMap`, panel resources.
- **Risks/Study notes:** Signal blocking prevents feedback loops; verify handler blocking target correctness when auditing.

## FILE: `sources/desktop/gnome-control-center/panels/sound/cc-balance-slider.h`
- **Purpose/Integration:** Declares balance slider widget API.
- **Key symbols/config:** `cc_balance_slider_set_channel_map()`.
- **Dependencies:** GTK, `gvc-channel-map`.
- **Risks/Study notes:** Expects external lifetime discipline for passed channel maps.

## FILE: `sources/desktop/gnome-control-center/panels/sound/cc-device-combo-row.blp`
- **Purpose/Integration:** Combo row for selectable input/output devices.
- **Key symbols/config:** `Gio.ListStore device_list` of `GvcMixerUIDevice`; list item factory callbacks; `notify::selected` callback.
- **Dependencies:** GTK/Adwaita/Gio templates.
- **Risks/Study notes:** Selection callback drives device switching, so model consistency matters.

## FILE: `sources/desktop/gnome-control-center/panels/sound/cc-device-combo-row.c`
- **Purpose/Integration:** Populates and maintains device list from mixer-control signals; changes active input/output on selection.
- **Key symbols/config:** `cc_device_combo_row_set_mixer_control()`, `device_added/removed/update_cb`, `selection_changed_cb`, `lookup_device_id()`.
- **Dependencies:** `GvcMixerControl`, `GvcMixerUIDevice`, Adwaita ComboRow/list-factory APIs.
- **Risks/Study notes:** Filters loopback role sinks; uses signal blocking around model mutations to avoid spurious device changes.

## FILE: `sources/desktop/gnome-control-center/panels/sound/cc-device-combo-row.h`
- **Purpose/Integration:** Public API for device combo row wiring and selected-device retrieval.
- **Key symbols/config:** `cc_device_combo_row_set_mixer_control()`, `cc_device_combo_row_get_device()`.
- **Dependencies:** Adwaita + GVC mixer headers.
- **Risks/Study notes:** `get_device()` returns current selected item; NULL is a normal state.

## FILE: `sources/desktop/gnome-control-center/panels/sound/cc-fade-slider.blp`
- **Purpose/Integration:** UI template for front-rear fade control.
- **Key symbols/config:** `Adjustment` in `[-1,1]`, central mark, `changed_cb`.
- **Dependencies:** GTK4 template.
- **Risks/Study notes:** Same range contract as PulseAudio fade API.

## FILE: `sources/desktop/gnome-control-center/panels/sound/cc-fade-slider.c`
- **Purpose/Integration:** Applies fade to channel map and mirrors external volume changes to slider.
- **Key symbols/config:** `pa_cvolume_set_fade`, index `FADE`, `cc_fade_slider_set_channel_map()`.
- **Dependencies:** PulseAudio + internal `gvc-channel-map-private`.
- **Risks/Study notes:** Near-zero snapping improves keyboard UX; signal blocking avoids update recursion.

## FILE: `sources/desktop/gnome-control-center/panels/sound/cc-fade-slider.h`
- **Purpose/Integration:** Fade slider type/API declaration.
- **Key symbols/config:** `cc_fade_slider_set_channel_map()`.
- **Dependencies:** GTK + GVC channel map.
- **Risks/Study notes:** Designed as passive view/controller bound to external stream map.

## FILE: `sources/desktop/gnome-control-center/panels/sound/cc-level-bar.c`
- **Purpose/Integration:** Live peak meter widget for streams (input/output/activity).
- **Key symbols/config:** `SMOOTHING 0.3` EMA; PulseAudio monitor stream setup in `cc_level_bar_set_stream()`, callbacks `read_cb`/`suspended_cb`.
- **Dependencies:** PulseAudio low-level stream API, `GvcMixerStream`.
- **Risks/Study notes:** Protocol version check (`>=13`); monitor stream lifecycle handling is critical to avoid stale callbacks/leaks.

## FILE: `sources/desktop/gnome-control-center/panels/sound/cc-level-bar.h`
- **Purpose/Integration:** Declares level-bar widget and stream-binding API.
- **Key symbols/config:** `cc_level_bar_set_stream()`.
- **Dependencies:** GTK, `gvc-mixer-stream`.
- **Risks/Study notes:** Setting NULL stream intentionally resets meter to zero.

## FILE: `sources/desktop/gnome-control-center/panels/sound/cc-output-test-wheel.c`
- **Purpose/Integration:** Custom widget placing speaker test buttons in a circular/channel-layout pattern.
- **Key symbols/config:** `create_speaker_button()`, polar allocation in `allocate_speaker_button()`, channel visibility logic in `cc_output_test_wheel_set_stream()`.
- **Dependencies:** GTK custom layout hooks, GSound context setup, PulseAudio channel positions, `CcSpeakerTestButton`.
- **Risks/Study notes:** Geometry and CSS minimum size assumptions affect usability; mono/front-center substitution logic may hide channel conflicts.

## FILE: `sources/desktop/gnome-control-center/panels/sound/cc-output-test-wheel.h`
- **Purpose/Integration:** Public type and setter for stream-dependent speaker layout.
- **Key symbols/config:** `cc_output_test_wheel_set_stream()`.
- **Dependencies:** GTK + `gvc-mixer-stream`.
- **Risks/Study notes:** Caller must pass stream with valid channel map.

## FILE: `sources/desktop/gnome-control-center/panels/sound/cc-output-test-window.blp`
- **Purpose/Integration:** Dialog template hosting the speaker test wheel.
- **Key symbols/config:** `Adw.Dialog` title “Test Speakers”, `CcOutputTestWheel wheel`.
- **Dependencies:** GTK4/Adwaita templates.
- **Risks/Study notes:** `follows-content-size: false` implies explicit sizing expectations from style/layout.

## FILE: `sources/desktop/gnome-control-center/panels/sound/cc-output-test-window.c`
- **Purpose/Integration:** Creates test dialog and initializes wheel from selected output stream.
- **Key symbols/config:** `cc_output_test_window_new(stream)`, template child `wheel`, `g_type_ensure(CC_TYPE_OUTPUT_TEST_WHEEL)`.
- **Dependencies:** Adwaita dialog API, wheel widget.
- **Risks/Study notes:** No null checks inside constructor for stream before passing to wheel; relies on wheel-side handling.

## FILE: `sources/desktop/gnome-control-center/panels/sound/cc-output-test-window.h`
- **Purpose/Integration:** Public constructor/type for output test dialog.
- **Key symbols/config:** `cc_output_test_window_new(GvcMixerStream*)`.
- **Dependencies:** Adwaita + GVC stream.
- **Risks/Study notes:** Intended one-shot UI object creation pattern.

## FILE: `sources/desktop/gnome-control-center/panels/sound/cc-profile-combo-row.blp`
- **Purpose/Integration:** Combo row for selecting device card profiles.
- **Key symbols/config:** `Gio.ListStore profile_list` of `StringObject`; factory callbacks; `notify::selected` -> `profile_changed_cb`.
- **Dependencies:** GTK/Adwaita/Gio templates.
- **Risks/Study notes:** Stores display strings; machine profile key is attached as object data in C side.

## FILE: `sources/desktop/gnome-control-center/panels/sound/cc-profile-combo-row.c`
- **Purpose/Integration:** Populates profiles for current device and applies selected profile through mixer control.
- **Key symbols/config:** `PROFILE_KEY`, `cc_profile_combo_row_set_device()`, `profile_changed_cb()`, `cc_profile_combo_row_get_profile_count()`.
- **Dependencies:** `GvcMixerControl`, `GvcMixerUIDevice`, `GvcMixerCardProfile`.
- **Risks/Study notes:** Uses `g_object_set_data_full` for profile IDs; selection/model updates are signal-blocked to avoid unintended writes.

## FILE: `sources/desktop/gnome-control-center/panels/sound/cc-profile-combo-row.h`
- **Purpose/Integration:** Declares profile combo API.
- **Key symbols/config:** `cc_profile_combo_row_set_device()`, `cc_profile_combo_row_get_profile_count()`.
- **Dependencies:** Adwaita + GVC mixer types.
- **Risks/Study notes:** Profile count is used by panel to hide single-choice rows.

## FILE: `sources/desktop/gnome-control-center/panels/sound/cc-sound-enums.h`
- **Purpose/Integration:** Defines local stream-type enum used by shared widgets.
- **Key symbols/config:** `CcStreamType` with `OUTPUT` and `INPUT`.
- **Dependencies:** GLib declarations.
- **Risks/Study notes:** Keep enum synced with icon/accessibility logic in volume/stream widgets.

## FILE: `sources/desktop/gnome-control-center/panels/sound/cc-sound-panel.blp`
- **Purpose/Integration:** Main Sound panel UI structure: output/input groups, sliders, test dialog launcher, subpages.
- **Key symbols/config:** Template children for all custom widgets; `activated` hooks for volume-levels and alert-sound subpages; `SizeGroup` aligns row labels.
- **Dependencies:** Adwaita preference widgets and custom sound panel widgets.
- **Risks/Study notes:** Visibility toggling of “no devices” vs real groups depends on runtime signal wiring in C.

## FILE: `sources/desktop/gnome-control-center/panels/sound/cc-sound-panel.c`
- **Purpose/Integration:** Central controller for sound panel state, mixer wiring, subpage navigation, and settings sync.
- **Key symbols/config:** `KEY_SOUNDS_SCHEMA`; `set_output_stream()/set_input_stream()`, device update callbacks, `allow_amplified_changed_cb()`, subpage handlers.
- **Dependencies:** `GvcMixerControl`, `GSettings`, all custom widgets/pages (`CcVolumeSlider`, `CcDeviceComboRow`, etc.).
- **Risks/Study notes:** Heavy signal-driven flow; incorrect ordering can produce stale stream bindings. `update_alert_sound_label()` depends on helper reading filesystem theme state.

## FILE: `sources/desktop/gnome-control-center/panels/sound/cc-sound-panel.h`
- **Purpose/Integration:** Public panel type declaration for control-center registration.
- **Key symbols/config:** `CC_TYPE_SOUND_PANEL`.
- **Dependencies:** `CcPanel` base class.
- **Risks/Study notes:** Minimal API surface by design; behavior lives entirely in implementation.

## FILE: `sources/desktop/gnome-control-center/panels/sound/cc-speaker-test-button.c`
- **Purpose/Integration:** Per-speaker test button that plays channel-targeted sounds with fallback event IDs.
- **Key symbols/config:** `get_icon_name()`, `get_sound_events()`, async `play_sound()`/`finish_cb()`, CSS class `playing`, `set_channel_position()`.
- **Dependencies:** `GSoundContext`, PulseAudio channel position APIs, GTK button actions/signals.
- **Risks/Study notes:** Async retry chain across event IDs; cancellation logic prevents overlap. Tooltip set at creation may not refresh on later position changes.

## FILE: `sources/desktop/gnome-control-center/panels/sound/cc-speaker-test-button.h`
- **Purpose/Integration:** Declares speaker-test button constructor and channel-position mutator.
- **Key symbols/config:** `cc_speaker_test_button_new()`, `cc_speaker_test_button_set_channel_position()`.
- **Dependencies:** GSound, GTK, PulseAudio headers.
- **Risks/Study notes:** Requires external shared `GSoundContext` ownership pattern.

## FILE: `sources/desktop/gnome-control-center/panels/sound/cc-stream-row.blp`
- **Purpose/Integration:** Row UI for per-application stream control in Volume Levels page.
- **Key symbols/config:** Icon + name label area, `CcVolumeSlider`, `CcLevelBar`.
- **Dependencies:** GTK template with custom widgets.
- **Risks/Study notes:** `activatable: false` makes row purely control surface, not navigation.

## FILE: `sources/desktop/gnome-control-center/panels/sound/cc-stream-row.c`
- **Purpose/Integration:** Binds a `GvcMixerStream` to row widgets, picks icon heuristically, exposes stream/id.
- **Key symbols/config:** `SPEECH_DISPATCHER_PREFIX`, `get_icon_for_stream()`, `cc_stream_row_new()`.
- **Dependencies:** GVC stream/control, app-info/icon theme lookup, `CcVolumeSlider` + `CcLevelBar`.
- **Risks/Study notes:** `g_app_info_get_all()` lookup is broad/heuristic; icon-name fallback chain may still miss app identity.

## FILE: `sources/desktop/gnome-control-center/panels/sound/cc-stream-row.h`
- **Purpose/Integration:** Public constructor/getters for stream rows.
- **Key symbols/config:** `cc_stream_row_new()`, `cc_stream_row_get_stream()`, `cc_stream_row_get_id()`.
- **Dependencies:** GTK + GVC + `CcStreamType`.
- **Risks/Study notes:** `id` cached at creation; removal tracking elsewhere should use stream signals/list updates.

## FILE: `sources/desktop/gnome-control-center/panels/sound/cc-subwoofer-slider.blp`
- **Purpose/Integration:** UI template for LFE/subwoofer level.
- **Key symbols/config:** `Scale` + `Adjustment`, callback `changed_cb`.
- **Dependencies:** GTK template.
- **Risks/Study notes:** Adjustment bounds are configured at runtime from mixer control.

## FILE: `sources/desktop/gnome-control-center/panels/sound/cc-subwoofer-slider.c`
- **Purpose/Integration:** Controls LFE channel volume and tracks channel-map changes.
- **Key symbols/config:** `pa_cvolume_set_position(...LFE...)`; `cc_subwoofer_slider_set_mixer_control()` sets adjustment range from `vol_max_norm`.
- **Dependencies:** PulseAudio volume API, `GvcChannelMap`, `GvcMixerControl`.
- **Risks/Study notes:** Only meaningful when channel map has LFE; visibility is controlled upstream in panel.

## FILE: `sources/desktop/gnome-control-center/panels/sound/cc-subwoofer-slider.h`
- **Purpose/Integration:** Declares subwoofer slider API.
- **Key symbols/config:** `set_mixer_control()`, `set_channel_map()`.
- **Dependencies:** GTK + GVC control/map.
- **Risks/Study notes:** Must set mixer control before expecting proper adjustment limits.

## FILE: `sources/desktop/gnome-control-center/panels/sound/cc-volume-levels-page.blp`
- **Purpose/Integration:** Subpage template for per-app volume controls with empty-state fallback.
- **Key symbols/config:** `Stack` pages (`no-streams-found-page`, `streams-page`), `input_group`, `output_group`, `label_size_group`.
- **Dependencies:** Adwaita preferences/stack.
- **Risks/Study notes:** Visibility/state transitions depend on model `items-changed` events in C.

## FILE: `sources/desktop/gnome-control-center/panels/sound/cc-volume-levels-page.c`
- **Purpose/Integration:** Builds filtered/sorted stream models and binds them to UI groups as `CcStreamRow`s.
- **Key symbols/config:** `filter_stream()`, `sort_stream()`, `filter_stream_type()`, `items_changed_cb()`, `stream_added/removed_cb()`.
- **Dependencies:** `GvcMixerControl` stream APIs, GTK filter/sort models, Adwaita `bind_model`.
- **Risks/Study notes:** Filters exclude master/virtual/event streams; sorting prioritizes system event sink. Correct type classification (`source-output` as input) is key.

## FILE: `sources/desktop/gnome-control-center/panels/sound/cc-volume-levels-page.h`
- **Purpose/Integration:** Public type/constructor for volume-levels subpage.
- **Key symbols/config:** `cc_volume_levels_page_new(GvcMixerControl*)`.
- **Dependencies:** Adwaita + GVC control.
- **Risks/Study notes:** Constructor captures control and subscribes to stream add/remove signals.

## FILE: `sources/desktop/gnome-control-center/panels/sound/cc-volume-slider.blp`
- **Purpose/Integration:** Reusable volume widget: mute/unmute button + scale.
- **Key symbols/config:** action `volume-slider.mute`; `volume_adjustment` callback `volume_changed_cb`.
- **Dependencies:** GTK template/actions.
- **Risks/Study notes:** Accessibility label is generic in template; refined per stream type in C.

## FILE: `sources/desktop/gnome-control-center/panels/sound/cc-volume-slider.c`
- **Purpose/Integration:** Core volume/mute control for input/output/master/app streams.
- **Key symbols/config:** `update_volume_icon()`, `update_ranges()` (normal vs amplified), `mute_cb()`, stream notify handlers, `set_stream()/set_mixer_control()/set_is_amplified()`.
- **Dependencies:** `GvcMixerControl`, `GvcMixerStream`, PulseAudio volume type, GTK actions/accessibility.
- **Risks/Study notes:** Mute and zero-volume semantics are nuanced (unmute + restore default 25% when needed). Ensure signal disconnection on stream swap to avoid stale callbacks.

## FILE: `sources/desktop/gnome-control-center/panels/sound/cc-volume-slider.h`
- **Purpose/Integration:** Public API for volume widget binding/configuration.
- **Key symbols/config:** setters for mixer control/stream/amplified mode; getter for bound stream.
- **Dependencies:** GTK + GVC stream/control + `CcStreamType`.
- **Risks/Study notes:** Caller order matters (`set_mixer_control` affects adjustment upper bounds).

## FILE: `sources/desktop/gnome-control-center/panels/sound/gnome-sound-panel.desktop.in`
- **Purpose/Integration:** Desktop metadata for launching Sound panel entry.
- **Key symbols/config:** `Exec=gnome-control-center sound`, symbolic icon, search `Keywords`.
- **Dependencies:** i18n merge in build; GNOME session visibility.
- **Risks/Study notes:** `NoDisplay=true` indicates internal/control-center usage rather than standalone launcher.

## FILE: `sources/desktop/gnome-control-center/panels/sound/meson.build`
- **Purpose/Integration:** Build/install orchestration for sound panel code, resources, and assets.
- **Key symbols/config:** deps include `libgvc`, PulseAudio, `gsound`; `-DSOUND_DATA_DIR=...`; blueprint batch compile; `gnome.compile_resources`; installs alert `.ogg` files/icons.
- **Dependencies:** Meson, blueprint compiler, GNOME resource compiler.
- **Risks/Study notes:** Runtime file lookups in C depend on correct `SOUND_DATA_DIR` and install paths; missing sound assets breaks alert preview/theme symlinks.

## FILE: `sources/desktop/gnome-control-center/panels/sound/sound.gresource.xml`
- **Purpose/Integration:** Declares embedded UI and symbolic speaker icons in compiled resources.
- **Key symbols/config:** `/org/gnome/control-center/sound` for `.ui` files; icon aliases under `/org/gnome/Settings/icons/scalable/actions`.
- **Dependencies:** `gnome.compile_resources` build step and code calling `cc_sound_get_resource()`.
- **Risks/Study notes:** Resource alias names must match icon names used in `cc-speaker-test-button.c`; drift causes missing icons at runtime.

