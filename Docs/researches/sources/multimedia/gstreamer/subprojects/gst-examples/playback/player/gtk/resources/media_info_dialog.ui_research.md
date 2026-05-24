# Research: sources/multimedia/gstreamer/subprojects/gst-examples/playback/player/gtk/resources/media_info_dialog.ui

Source group: `group-024027-0e683a7cc23b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-examples/playback/player/gtk/resources/gresources.xml`

- **Purpose**: Declares bundled GTK resources for the player UI, mapping runtime resource paths to UI/CSS files.
- **Important symbols/config**: Two `<gresource>` prefixes: `/ui` (contains `toolbar.ui`, `media_info_dialog.ui`) and `/css` (contains `toolbar.css`).
- **Dependencies**: GLib/GIO resource system (`gresource` compilation/loading) and GTK builder/CSS consumers that load from these paths.
- **Integration role**: Central manifest that controls which UI assets are embedded and where code should look them up (e.g., `/ui/toolbar.ui`).
- **Risks**: XML declaration is written as `<? xml ... ?>` (extra space), which is non-standard and may break strict XML parsers/tooling.
- **Study notes**: Any added/renamed UI asset must be listed here and referenced with the matching resource prefix in code.

## `sources/multimedia/gstreamer/subprojects/gst-examples/playback/player/gtk/resources/media_info_dialog.ui`

- **Purpose**: Defines a GTK dialog for displaying media stream metadata in a tree view.
- **Important symbols/config**: `GtkDialog` id `media_info_dialog`; `GtkTreeStore` id `tree` with one `gchararray` column; `GtkTreeView` id `view` bound to `tree`; close button signal `media_info_dialog_button_clicked_cb`.
- **Dependencies**: GTK+ 3.10+, GtkBuilder signal autoconnection, and controller code that populates `tree` model rows.
- **Integration role**: Presentation layer for media-info inspection; expects backend/player code to provide stream details and wire close behavior.
- **Risks**: UI text has grammatical typo (“contains” vs “contained”); only one text column limits structured metadata display; missing explicit accessibility hints.
- **Study notes**: Verify where the model is filled and whether rows are hierarchical (tree) or flat (list-like use of `GtkTreeStore`).

## `sources/multimedia/gstreamer/subprojects/gst-examples/playback/player/gtk/resources/toolbar.css`

- **Purpose**: Applies visual styling to the playback toolbar widgets.
- **Important symbols/config**: Global `*` rule sets transparent background/padding; `GtkLabel` default font/color; `#toolbar` rounded semi-transparent panel; `GtkButton:hover` hover styling; `#title_label` larger font.
- **Dependencies**: GTK3 CSS provider loading from resource `/css/toolbar.css`; widget `name` properties in `.ui` (`toolbar`, `title_label`) for ID selectors.
- **Integration role**: Theme overlay for the toolbar UI, giving the example player its translucent control-bar look.
- **Risks**: Broad `*` selector can unintentionally override widget defaults; GTK3 type selectors (`GtkLabel`, `GtkButton`) are toolkit-version-sensitive; hardcoded colors may conflict with system themes.
- **Study notes**: Confirm CSS provider priority and scope to avoid affecting non-toolbar widgets.

## `sources/multimedia/gstreamer/subprojects/gst-examples/playback/player/gtk/resources/toolbar.ui`

- **Purpose**: Defines the main playback control bar UI: seek, time labels, volume, fullscreen, transport controls, title, and rate label.
- **Important symbols/config**: Root `GtkBox` id `toolbar`; key widgets `seekbar`, `volume_button`, `fullscreen_button`, `play_pause_button`, `prev/next/rewind/forward_button`, `title_label`, `rate_label`; image objects (`*_image`) with icon names; signal handlers for clicks/toggles/value changes (e.g., `seekbar_value_changed_cb`, `play_pause_button_clicked_cb`).
- **Dependencies**: GTK+ 3.12+, icon theme names (e.g., `media-playback-start`, `view-fullscreen`), GtkBuilder signal binding, and player logic implementing all callbacks.
- **Integration role**: Primary interaction surface for transport/state changes; provides stable object IDs used by controller code for state sync (time, rate, title, button images).
- **Risks**: ID typo `elapshed_time` can propagate confusion in code; dense callback surface increases breakage risk if any handler signature/name drifts; icon availability varies by theme.
- **Study notes**: Track where code swaps `play_image`/`pause_image` and `fullscreen_image`/`restore_image`, and how seek/volume callbacks avoid feedback loops during programmatic updates.

