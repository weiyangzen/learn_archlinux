# Research: sources/desktop/gtk/gtk/gtkmenutrackeritemprivate.h

Source group: `group-010540-d40997d97adf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/gtk/gtkmediacontrols.c`
- **Purpose:** Implements `GtkMediaControls`, a UI widget that binds play/seek/volume controls to a `GtkMediaStream`.
- **Important symbols/config:** `GtkMediaControls` struct fields (`stream`, `time_adjustment`, `volume_adjustment`, button/label widgets), property `media-stream`, template resource `/org/gtk/libgtk/ui/gtkmediacontrols.ui`, CSS name `controls`.
- **Dependencies:** `GtkWidget` template system, `GtkAdjustment`, `GtkButton`, `GtkLabel`, `GtkMediaStream` APIs (`seek`, `set_playing`, `set_volume`, `notify` properties), i18n macros (`C_`).
- **Integration role:** Acts as reactive glue between stream state (`timestamp`, `duration`, `playing`, `seekable`, `muted`, `volume`, `has-audio`) and control widgets; used by higher-level video widgets.
- **Risks:** Floating-point equality checks on adjustments can be fragile; frequent notify storms may cause UI churn; `totem_time_to_string()` is marked FIXME/legacy.
- **Study notes:** Track interactions with `gtkmediastream.c` notify ordering comments, and inspect `gtkmediacontrols.ui` for signal/template wiring details.

### `sources/desktop/gtk/gtk/gtkmediacontrols.h`
- **Purpose:** Public API for `GtkMediaControls`.
- **Important symbols/config:** `G_DECLARE_FINAL_TYPE`, constructor `gtk_media_controls_new()`, getter/setter for `media-stream`.
- **Dependencies:** Public GTK headers (`gtkmediastream.h`, `gtkwidget.h`), inclusion guard requiring `<gtk/gtk.h>`.
- **Integration role:** External entry point for embedding controls and binding a stream.
- **Risks:** Minimal; API surface is intentionally small.
- **Study notes:** Pair with `.c` for behavior; no extra protocol/contract beyond stream binding.

### `sources/desktop/gtk/gtk/gtkmediafile.c`
- **Purpose:** Abstract `GtkMediaStream` subclass representing media backed by file or input stream, with pluggable backend extension resolution.
- **Important symbols/config:** Private fields `file`/`input_stream`; properties `file`, `input-stream`; virtuals `open`/`close`; extension-point selection via `GTK_MEDIA_FILE_EXTENSION_POINT_NAME` and env var `GTK_MEDIA`.
- **Dependencies:** GIO extension system (`GIOExtensionPoint`, module scanning), backend types (`GtkNoMediaFile`, optional GStreamer impl), `GtkMediaStream` lifecycle methods.
- **Integration role:** Core factory/dispatch layer: public constructors choose backend impl type, while setters clear current source and invoke backend `open`.
- **Risks:** Backend selection depends on module discovery/env var correctness; mismatch of `#ifdef HAVE_MEDIA_GSTREAMER` vs `#ifdef HAVE_GSTREAMER` suggests potential config inconsistency; incorrect backend can hard-fail (`g_error`) when no extension exists.
- **Study notes:** Follow `gtk_media_file_extension_init()` call sites in GTK startup, and backend class implementations (e.g., gst/no-media) for real playback behavior.

### `sources/desktop/gtk/gtk/gtkmediafile.h`
- **Purpose:** Public API for media-file stream creation and source switching.
- **Important symbols/config:** `GTK_MEDIA_FILE_EXTENSION_POINT_NAME`, derivable class with `open`/`close` vfuncs, constructors for filename/resource/file/input-stream, setters/getters, `clear`.
- **Dependencies:** `GtkMediaStream`, `GFile`, `GInputStream`.
- **Integration role:** Stable application-facing API for file/stream media playback.
- **Risks:** Callers may assume seekability; contract only guarantees stream object creation, backend-specific capability varies.
- **Study notes:** Check backend docs for behavior of `open`/`close`, errors, and seek support.

### `sources/desktop/gtk/gtk/gtkmediafileprivate.h`
- **Purpose:** Internal declarations for media-file extension lifecycle helpers.
- **Important symbols/config:** `gtk_media_file_extension_init()`, `gtk_media_file_get_extension()`.
- **Dependencies:** Internal include of `gtkmediafile.h`, GIO extension types.
- **Integration role:** Used by GTK internals to initialize/load media backend providers.
- **Risks:** Private API; misuse outside core can break across versions.
- **Study notes:** Read alongside `gtkmediafile.c` extension logic.

### `sources/desktop/gtk/gtk/gtkmediastream.c`
- **Purpose:** Abstract base for media playback state machine plus implementation-facing helper API.
- **Important symbols/config:** Private state bits (`prepared`, `playing`, `ended`, `seekable`, `seeking`, `muted`, etc.); properties for all playback state; vfuncs (`play/pause/seek/update_audio/realize/unrealize`); helper methods (`stream_prepared`, `stream_unprepared`, `update`, `stream_ended`, `seek_success/failed`, error setters).
- **Dependencies:** GObject property/notify model, `GdkPaintable` interface, `GdkSurface` hooks.
- **Integration role:** Canonical state authority used by UI (`GtkMediaControls`) and subclasses (`GtkMediaFile` backends).
- **Risks:** Correct sequencing is strict (`prepared` assertions, seek state transitions); subclasses must call helper APIs consistently or UI/flags desync; realize/unrealize requires balanced ref lifecycle by caller.
- **Study notes:** The `gtk_media_stream_update()` comment about notify ordering is key for controls/seek-bar correctness.

### `sources/desktop/gtk/gtk/gtkmediastream.h`
- **Purpose:** Public and implementer API contract for `GtkMediaStream`.
- **Important symbols/config:** Derivable class vfunc table, public control getters/setters, implementer-only helper methods including deprecated aliases replaced by `stream_*` APIs since 4.4.
- **Dependencies:** `gdk/gdk.h`, GObject type system.
- **Integration role:** Defines how playback engines and GTK widgets interoperate.
- **Risks:** Subclass authors can misuse deprecated helpers or skip required state updates.
- **Study notes:** Treat deprecations as migration guidance; prefer `stream_prepared/unprepared/ended`.

### `sources/desktop/gtk/gtk/gtkmenubutton.c`
- **Purpose:** Implements `GtkMenuButton`, a toggle-driven button that opens a `GtkPopover` or model-derived menu popover.
- **Important symbols/config:** Properties (`menu-model`, `popover`, `direction`, `icon-name`, `label`, `always-show-arrow`, `primary`, `child`, `active`, `can-shrink`), action signal `activate`, internal toggle button child, arrow CSS class management.
- **Dependencies:** `GtkToggleButton`, `GtkPopover`/`GtkPopoverMenu`, `GtkBuildable`, accessibility state/relation APIs, helper widgets (`GtkBox`, `GtkLabel`, `GtkImage`, builtin icons, gizmo).
- **Integration role:** Standard GTK menu trigger widget; bridges menu models or explicit popovers with consistent accessibility and style behavior.
- **Risks:** Ownership/state transitions are subtle when swapping `menu-model` and `popover`; duplicate notify in `set_active()` path possible; toplevel “primary menu” list uses object data keying and must stay balanced on root/unroot.
- **Study notes:** Follow `update_sensitivity()`, `gtk_menu_button_toggled()`, and arrow/style update paths for rendering/state bugs.

### `sources/desktop/gtk/gtk/gtkmenubutton.h`
- **Purpose:** Public API for `GtkMenuButton`.
- **Important symbols/config:** Type macros, popup creation callback typedef, setters/getters for popover/model/direction/content/behavior flags.
- **Dependencies:** `GtkToggleButton`, `GtkPopover`, `GMenuModel`, versioned availability macros (`4.4`, `4.6`, `4.10`, `4.12`).
- **Integration role:** App-facing interface for dropdown/menu-trigger controls.
- **Risks:** Legacy macro-style type declaration (not `G_DECLARE_*`) means more manual macro usage; API combinations can reset each other (`label` vs `icon-name` vs `child`).
- **Study notes:** Check property interaction notes in doc comments before changing content programmatically.

### `sources/desktop/gtk/gtk/gtkmenubuttonprivate.h`
- **Purpose:** Placeholder private header for menu button internals.
- **Important symbols/config:** No extra private API beyond including public header.
- **Dependencies:** `gtkmenubutton.h`.
- **Integration role:** Internal include anchor; currently minimal.
- **Risks:** None functionally; may exist for symmetry/future expansion.
- **Study notes:** No behavior here; focus on `.c`.

### `sources/desktop/gtk/gtk/gtkmenusectionbox.c`
- **Purpose:** Internal widget (`GtkMenuSectionBox`) that materializes `GMenuModel` sections/submenus/custom slots into popover menu UI.
- **Important symbols/config:** Separator sync logic with rules for empty/iconic/labeled sections; `GtkMenuTracker` callbacks (`insert/remove`); flags for display hints (`horizontal-buttons`, `inline-buttons`, `circular-buttons`); custom slot hash table by `custom` ID.
- **Dependencies:** `GtkMenuTracker`/`GtkMenuTrackerItem`, `GtkPopoverMenu`, `GtkModelButton`, `GtkStack`, `GtkSizeGroup`, `GtkGizmo`, GMenu links (`SECTION`, `SUBMENU`).
- **Integration role:** Main renderer/adapter from tracked menu data to concrete GTK widgets in popover menus.
- **Risks:** Separator behavior is complex and stateful (idle-scheduled sync); submenu naming by label can collide; custom-slot IDs can duplicate; focus flow for custom content relies on custom gizmo focus handlers.
- **Study notes:** Validate behavior by tracing tracker insert/remove + idle separator sync, especially with dynamic/hidden items.

### `sources/desktop/gtk/gtk/gtkmenusectionboxprivate.h`
- **Purpose:** Private type/API declarations for `GtkMenuSectionBox`.
- **Important symbols/config:** Type macros, toplevel constructor, custom widget slot add/remove APIs.
- **Dependencies:** `GtkPopoverMenu`, tracker-item private API, `GtkBox`.
- **Integration role:** Internal interface consumed by popover-menu implementation.
- **Risks:** Private ABI; not stable for external users.
- **Study notes:** Pair with `.c` for expected slot IDs and lifecycle.

### `sources/desktop/gtk/gtk/gtkmenutracker.c`
- **Purpose:** Flattens and tracks `GMenuModel` changes, issuing deterministic insert/remove callbacks with position accounting.
- **Important symbols/config:** `GtkMenuTracker` and recursive `GtkMenuTrackerSection`; options `with_separators`, `merge_sections`, `mac_os_mode`; separator sync algorithm; handling of item visibility via fake sections for `hidden-when`.
- **Dependencies:** `GMenuModel` change signals, `GtkMenuTrackerItem`, action observable propagation.
- **Integration role:** Core data-plane for GTK menu UIs (`GtkMenuSectionBox` and similar) to stay synced with dynamic menu/action state.
- **Risks:** Position bookkeeping is delicate; callback consumer must strictly honor insert/remove ordering; recursive section/offset logic is easy to regress.
- **Study notes:** Keep mental model: list stores either subsection pointers or `NULL` as stable item placeholders; this drives measure/offset math.

### `sources/desktop/gtk/gtk/gtkmenutrackeritem.c`
- **Purpose:** Represents a single tracked menu item with live action-bound state (sensitive/toggled/visibility/accel/submenu control).
- **Important symbols/config:** Read-only properties (`label`, `icon`, `verb-icon`, `sensitive`, `role`, `toggled`, `accel`, `submenu-shown`, `is-visible`); hidden-when modes; action observer callbacks; submenu opener helper object coordinating `submenu-action`.
- **Dependencies:** `GtkActionObservable`/`GtkActionMuxer`, `GMenuItem` attributes (`action`, `target`, `hidden-when`, `submenu-action`, hints), `GVariant` type checks.
- **Integration role:** Semantic adapter from menu model + action system to UI-bindable properties and activation behavior.
- **Risks:** Action parameter/target mismatch disables activation; visibility depends on hidden-when and action presence; submenu opener forces boolean state back to `TRUE` which can mask app-side state races.
- **Study notes:** For debugging menu oddities, inspect `action_and_target` construction and observer lifecycle (`register/unregister`) first.

### `sources/desktop/gtk/gtk/gtkmenutrackeritemprivate.h`
- **Purpose:** Private declarations for `GtkMenuTrackerItem` APIs and role enum.
- **Important symbols/config:** Constructor `_gtk_menu_tracker_item_new`, getters for attributes/links/state, activation and submenu request APIs.
- **Dependencies:** Action-observable private API, `GMenuModel`, `GIcon`, `GVariant`.
- **Integration role:** Contract used by `GtkMenuTracker` and menu-rendering internals.
- **Risks:** Private API stability only; misuse can bypass tracker invariants.
- **Study notes:** Use as reference for which item attributes are expected/consumed by GTK internals.

### `sources/desktop/gtk/gtk/gtkmenutrackerprivate.h`
- **Purpose:** Private declarations for tracker construction and callback signatures.
- **Important symbols/config:** `GtkMenuTrackerInsertFunc`, `GtkMenuTrackerRemoveFunc`, constructors for model root or item-link submodel, `gtk_menu_tracker_free`.
- **Dependencies:** `GtkMenuTrackerItem` private header and action observable context.
- **Integration role:** Entry API for internal menu widgets to receive flattened dynamic menu updates.
- **Risks:** Consumer callback correctness is mandatory; position-based protocol has no safety net.
- **Study notes:** Ensure any consumer keeps a strict positional list model in lockstep with callbacks.

