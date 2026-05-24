# Research: sources/desktop/gtk/gtk/gtkfilechoosererrorstackprivate.h

Source group: `group-010525-77b7c4da8767`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gtk/gtkfilechooserentry.c`
- Purpose: Internal `GtkEntry` subclass that powers path typing + filename completion for file chooser UIs, including tab-complete behavior and per-action completion policy (`OPEN`, `SAVE`, `SELECT_FOLDER`).
- Important symbols/configuration: `GtkFileChooserEntry` fields (`base_folder`, `current_folder_file`, `dir_part`, `file_part`, `completion_store`, `model`, `current_filter`, bitflags like `eat_tabs/eat_escape`); `HIDE_ENTRY` signal; completion columns (`FILE_INFO_COLUMN`, `DISPLAY_NAME_COLUMN`, `FULL_PATH_COLUMN`).
- Dependencies: `GtkEntryCompletion`, `GtkTreeStore`, internal `_gtk_file_system_model_*`, `GtkFileFilter/GtkFilter`, `GFile/GFileInfo`, key/focus event controllers, Windows-only text validation hooks.
- Integration role: Bridges typed text to filesystem model queries; maintains folder context and prefix filter (`file_part*`), updates completion UI as model loads, and exposes helper API used by chooser widget internals (`_set_base_folder`, `_get_current_folder`, `_get_file_part`, `_set_action`, etc.).
- Risks: `match_func` unrefs `info` before using it (appears lifetime-unsafe); heavy reliance on property-notify side effects (`cursor-position`, `selection-bound`, `text`) is fragile; tab interception can trap focus intentionally; async load state (`complete_on_load`) can produce bell/error timing quirks.
- Study notes: Key control flow is `dispatch_properties_changed` → `refresh_current_folder_and_file_part` → `set_completion_folder` → async model load callbacks; completion filtering combines prefix filtering in model + explicit chooser file filter in `match_func`.

## `sources/desktop/gtk/gtk/gtkfilechooserentryprivate.h`
- Purpose: Private API contract for `GtkFileChooserEntry`.
- Important symbols/configuration: Type macros (`GTK_TYPE_FILE_CHOOSER_ENTRY`, casts/checks) and internal methods for lifecycle/behavior configuration.
- Dependencies: `deprecated/gtkfilechooser.h` types (`GtkFileChooserAction`), `GFile`, `GtkFileFilter`.
- Integration role: Used by other GTK file chooser internals to instantiate and drive the entry widget without exposing this widget as public API.
- Risks: Private header stability only; callers must obey ownership contracts (`const char*` borrowed returns vs full-transfer `GFile*`).
- Study notes: This header is thin; behavior details live almost entirely in `gtkfilechooserentry.c`.

## `sources/desktop/gtk/gtk/gtkfilechoosererrorstack.c`
- Purpose: Small widget that multiplexes predefined file/folder naming validation messages via a `GtkStack`.
- Important symbols/configuration: `GtkFileChooserErrorStack` with child `stack`; named pages (`no-error`, `custom`, and many `folder-*` / `file-*` labels); crossfade transition duration `50ms`.
- Dependencies: `GtkWidget`, `GtkStack`, `GtkLabel`, i18n (`_()`), bin layout manager.
- Integration role: UI feedback component for rename/create flows in file chooser; caller sets semantic error key and folder/file context, widget handles message selection.
- Risks: Error key contract is stringly typed (`label_name` suffixes); invalid names may map to missing stack child silently depending on stack behavior.
- Study notes: `set_error()` prefixes `folder-`/`file-` except for `no-error`; `set_custom_error()` uses a dedicated mutable label.

## `sources/desktop/gtk/gtk/gtkfilechoosererrorstackprivate.h`
- Purpose: Private type definition/API for the error stack widget.
- Important symbols/configuration: Full struct layout includes `GtkWidget *stack`; exported methods to set predefined/custom errors and fetch current visible error widget.
- Dependencies: `gtkstack.h`; guarded for GTK internal compilation.
- Integration role: Allows file chooser internals to instantiate and control validation messaging without public API exposure.
- Risks: Direct struct exposure means internal ABI coupling within GTK build.
- Study notes: Pairs directly with `.c`; no extra behavior beyond method declarations/type macros.

## `sources/desktop/gtk/gtk/gtkfilechoosernative.c`
- Purpose: Core `GtkFileChooserNative` implementation: wraps a `GtkNativeDialog` and dispatches to platform-native chooser backends or fallback `GtkFileChooserDialog`.
- Important symbols/configuration: Mode enum (`FALLBACK/WIN32/QUARTZ/ANDROID/PORTAL`), properties (`accept-label`, `cancel-label`), choice management (`GtkFileChooserNativeChoice` list), delegated dialog (`self->dialog`) plus cached selection state (`current_file/folder/name/filter`).
- Dependencies: `GtkNativeDialog`, `GtkFileChooser` interface delegation helpers, backend-specific show/hide entry points, deprecated chooser dialog fallback.
- Integration role: Central orchestration layer for platform chooser behavior, property forwarding, and compatibility fallback; emits native dialog responses regardless of backend.
- Risks: Mixed ownership/state between `self` and fallback dialog can drift; mode-specific code paths must keep `custom_files` and choices synchronized; deprecated surface (`Deprecated: 4.10`) increases long-term maintenance pressure.
- Study notes: Initialization always creates fallback dialog, then runtime `show()` probes backends in order; interface overrides only methods needing state interception (`set_current_folder`, `select_file`, `set_current_name`, `get_files`, choices).

## `sources/desktop/gtk/gtk/gtkfilechoosernativeandroid.c`
- Purpose: Android backend for `GtkFileChooserNative` using activity intents and async result callbacks.
- Important symbols/configuration: `GtkFileChooserNativeAndroidData` with `GCancellable`; intent action mapping by chooser action (`OPEN_DOCUMENT`, `CREATE_DOCUMENT`, `OPEN_DOCUMENT_TREE`); MIME filter mapping via `_gtk_file_filter_store_types_in_list`.
- Dependencies: JNI (`JNIEnv`), GDK Android helpers (`gdk_android_toplevel_launch_activity_for_result_async`), content-URI to `GFile` conversion.
- Integration role: Supplies native Android picker path and stores chosen files into `self->custom_files` for unified retrieval in main chooser code.
- Risks: JNI local ref handling must stay correct; assumes transient parent exists (hard failure path otherwise); cancellation/hide correctness depends on `mode_data` lifecycle discipline.
- Study notes: Result path handles both single URI (`get_data`) and multi-selection (`ClipData`), then reverses prepended GSList to preserve user order.

## `sources/desktop/gtk/gtk/gtkfilechoosernativeportal.c`
- Purpose: XDG portal backend (`org.freedesktop.portal.FileChooser`) for sandboxed or portal-preferred sessions.
- Important symbols/configuration: `FilechooserPortalData` (DBus connection, request handle, signal subscription, modal grab widget, exported window handle); request option serialization for filters/current filter/current file/current folder/choices.
- Dependencies: GDBus messaging/signals, window handle export APIs, portal capability check (`gdk_display_should_use_portal`), `GtkAlertDialog` for session-bus absence.
- Integration role: Implements out-of-process chooser flow while mapping portal response payload back into GTK chooser state (`custom_files`, selected choices, selected filter).
- Risks: Async race complexity (`hidden` state, in-flight reply vs hide); heuristic filter matching by name can mis-select if duplicate names; grab/export cleanup must be exact to avoid stuck modality or leaked subscriptions.
- Study notes: Hide path can send portal `Close` then clears local state early; response callback takes temporary self-ref to safely emit response after teardown.

## `sources/desktop/gtk/gtk/gtkfilechoosernativeprivate.h`
- Purpose: Shared private definitions for `GtkFileChooserNative` and all platform backend units.
- Important symbols/configuration: `GtkFileChooserNativeChoice` struct; internal `GtkFileChooserNative` fields (labels, mode, `custom_files`, cached current selection/filter, fallback dialog widgets, opaque `mode_data`).
- Dependencies: deprecated public `gtkfilechoosernative.h`.
- Integration role: Common data contract across `gtkfilechoosernative.c` and backend-specific `.c` files; declares `*_show/*_hide` backend hooks.
- Risks: Backends rely on mutable shared struct internals, so field changes require coordinated updates.
- Study notes: `mode_data` is backend-owned payload with per-backend lifecycle semantics.

## `sources/desktop/gtk/gtk/gtkfilechoosernativequartz.c`
- Purpose: macOS backend using `NSSavePanel`/`NSOpenPanel` with Objective-C bridge code.
- Important symbols/configuration: `FileChooserQuartzData` state bundle; custom `FilterComboBox` accessory updates GTK `current_filter`; mnemonic stripping (`strip_mnemonic`) for macOS labels.
- Dependencies: Cocoa (`NSOpenPanel`, `NSSavePanel`, `NSPopUpButton`), GDK macOS surface/display helpers, GTK file filter conversion to Cocoa patterns.
- Integration role: Presents native macOS chooser, maps selected URLs back to `GFile` list, synchronizes filter choice and response signaling with GTK core.
- Risks: Mixed ObjC/manual memory + GLib ownership is error-prone; unsupported chooser features still exist (notably shortcut folders); async completion + hide (`skip_response`) path must avoid double response/free issues.
- Study notes: If any GTK filter cannot convert to Cocoa patterns, backend declines (`FALSE`) and core falls back.

## `sources/desktop/gtk/gtk/gtkfilechoosernativewin32.c`
- Purpose: Windows backend using COM `IFileDialog` APIs, executed on a worker thread.
- Important symbols/configuration: `FilechooserWin32ThreadData`; custom `IFileDialogEvents` implementation for dialog HWND capture, close-on-hide, and filter change propagation; conversion helpers for filters, mnemonics, `GFile`↔`IShellItem`.
- Dependencies: Win32/COM (`IFileDialog`, `IFileDialogCustomize`, `IShellItem*`, `CoInitializeEx`), GDK Win32 native handle, GTK chooser/filter internals.
- Integration role: Provides full native picker integration including multi-select, folder mode, shortcuts, and chooser “choices” controls; marshals results back to main thread via `g_main_context_invoke`.
- Risks: Threaded COM lifecycle and cross-thread state handoff are high-complexity; uses `g_error()` for some failures (process-aborting path); ownership of `current_filter` looks suspicious (set then immediately unref in event handler).
- Study notes: Backend may return `FALSE` if filter conversion fails, enabling fallback dialog; hide uses event object to WM_CLOSE even before HWND exists (`do_close` latch).

## `sources/desktop/gtk/gtk/gtkfilechooserprivate.h`
- Purpose: Private definition of `GtkFileChooserIface` plus chooser-related settings keys and core method/signal vtable.
- Important symbols/configuration: Interface function pointers for folder/name/selection/filter/shortcut/choices operations; signals (`current_folder_changed`, `selection_changed`, etc.); persistent settings keys (`location-mode`, `show-hidden`, sort/view prefs).
- Dependencies: broad chooser stack internals (`gtkfilesystemmodelprivate.h`, search/query/recent/tree models).
- Integration role: Central private interface contract consumed by chooser implementations (`dialog`, `widget`, `native`) and utilities.
- Risks: Private ABI surface is large; changes cascade widely across implementations.
- Study notes: Adds “choices” methods as later extension (`3.22 additions`) that native backends also implement.

## `sources/desktop/gtk/gtk/gtkfilechooserutils.c`
- Purpose: Shared internal utility layer for chooser implementations: interface delegation, property installation, settings access, file labeling, and file-info helpers.
- Important symbols/configuration: `_gtk_file_chooser_install_properties`, `_gtk_file_chooser_delegate_iface_init`, `_gtk_file_chooser_set_delegate`, delegate method wrappers, settings quark cache, `_gtk_file_info_consider_as_directory`, `_gtk_file_info_get_icon`.
- Dependencies: GObject interface/property APIs, `GtkFileChooser` public methods, GSettings schema `org.gtk.gtk4.Settings.FileChooser`, icon theme + texture loading utilities.
- Integration role: Eliminates duplicated boilerplate in chooser implementations, especially delegate-based wrappers like `GtkFileChooserNative`.
- Risks: Delegate retrieval uses qdata and assumes correct setup; icon helper loads thumbnails from disk synchronously (potential UI/perf sensitivity depending on caller context).
- Study notes: `delegate_notify()` forwards only properties present on chooser interface; file label formatter creates localized `"path on host"` text for URI-like files.

## `sources/desktop/gtk/gtk/gtkfilechooserutils.h`
- Purpose: Private declarations/enums for chooser utility functions and delegate quark.
- Important symbols/configuration: `GtkFileChooserProp` enum values start at `0x1000` (avoids property ID collisions in implementing classes); helper prototypes for chooser settings/file metadata/icon handling.
- Dependencies: `gtkfilechooserprivate.h`, `gtkicontheme.h`.
- Integration role: Shared include for chooser internals that need delegation/property-install utilities and file-info convenience helpers.
- Risks: Enum ID assumptions must stay coordinated with implementers overriding chooser properties.
- Study notes: Header mirrors `.c` responsibilities; key integration point for classes implementing chooser interface via delegation.

