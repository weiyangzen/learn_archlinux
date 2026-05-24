# Research: sources/desktop/gtk/gtk/gtkimcontextquartzprivate.h

Source group: `group-010533-53a95a598ead`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gtk/gtkimcontextquartz.c`

- **Purpose**: macOS/Quartz-specific `GtkIMContext` implementation that bridges GTK IM signals to Cocoa text input (`NSEvent`/`NSView`/`NSTextInputContext`), handling commit/preedit lifecycle for native IMEs.
- **Important symbols/configuration**:
  - Type wiring: `G_DEFINE_TYPE_WITH_CODE(..., "quartz", 0)` registers this IM module at the GTK IM extension point.
  - Core state in `GtkIMContextQuartz`: `helper` (`GtkIMContextSimple` fallback), `client_surface`, `client_widget`, `preedit_str`, `cursor_index`, `selected_len`, `cursor_rect`, `focused`.
  - Key methods: `quartz_filter_keypress`, `output_result`, `discard_preedit`, `quartz_set_cursor_location`, `quartz_get_preedit_string`.
  - Uses `g_object_set_data/get_data` keys (`TIC_INSERT_TEXT`, `TIC_MARKED_TEXT`, `TIC_SELECTED_POS`, `TIC_SELECTED_LEN`, `GIC_FILTER_KEY`, `GIC_CURSOR_RECT`, `TIC_IN_KEY_DOWN`) as bridge state between GTK and native view code.
- **Dependencies**:
  - GTK/GObject IM APIs (`GtkIMContext`, IM signals).
  - GDK macOS internals (`_gdk_macos_display_get_matching_nsevent`, `_gdk_macos_surface_get_view`).
  - Objective-C Cocoa types (`NSEvent`, `NSView`, `NSTextInputContext`) and `GdkMacosBaseView`.
  - Pango for preedit underline attributes.
- **Integration role**:
  - Receives GTK key events, forwards macOS key-down events to native view, then pulls back committed/marked text and emits GTK `"commit"`/`"preedit-changed"`.
  - Maintains cursor rectangle for IME candidate UI placement.
  - Commits/discards pending preedit on focus transitions to avoid cross-widget contamination.
  - Falls back to `GtkIMContextSimple` when no matching `NSEvent` exists.
- **Risks/edge cases**:
  - Heavy reliance on per-surface object-data keys; incorrect key coordination with macOS view layer can silently break IM behavior.
  - Hardcoded keycodes (`55` Command, `102/104` JIS keys) are platform-layout specific.
  - Mixed C/ObjC lifecycle paths require careful null/type checks; invalid `client_surface`/`nsview` paths are guarded but fragile to backend refactors.
  - `set_use_preedit` is effectively a no-op, so caller expectations may diverge.
- **Study notes**:
  - Trace end-to-end flow: GTK key event -> `quartz_filter_keypress` -> native `keyDown:` -> `output_result` -> GTK signals.
  - Read alongside macOS view implementation that sets `TIC_*`/`GIC_*` data keys; this file assumes that contract.

---

## `sources/desktop/gtk/gtk/gtkimcontextquartzprivate.h`

- **Purpose**: private declaration surface for Quartz IM context type.
- **Important symbols/configuration**:
  - Declares `gtk_im_context_quartz_get_type()`.
  - Guarded with `#pragma once`, `G_BEGIN_DECLS`/`G_END_DECLS`.
- **Dependencies**:
  - Includes `<gtk/gtk.h>` for GTK/GType definitions.
- **Integration role**:
  - Enables internal GTK code to reference/register the Quartz IM context type without exposing broader API.
- **Risks/edge cases**:
  - Minimal; risk is mostly ABI/visibility mismatch if type signature changes.
- **Study notes**:
  - This header is intentionally thin; functional behavior is entirely in `gtkimcontextquartz.c`.

---

## `sources/desktop/gtk/gtk/gtkimcontextsimple.c`

- **Purpose**: generic GTK IM context handling compose sequences, dead keys, and Ctrl-Shift-U Unicode hex input; acts as fallback/default IM logic across platforms/modules.
- **Important symbols/configuration**:
  - Type registration as `"gtk-im-context-simple"` with low priority (`G_MININT`) at IM extension point.
  - Private state: compose buffer, tentative match string, flags (`in_hex_sequence`, `in_compose_sequence`, `modifiers_dropped`).
  - Compose tables:
    - Global table list `global_tables` protected by `G_LOCK(global_tables)`.
    - Built-in table loaded from resources (`/org/gtk/libgtk/compose/sequences`, `/chars`).
    - Optional user/system compose files (`~/.config/gtk-4.0/Compose`, `~/.XCompose`, selected X11 locale tables).
  - Major logic points:
    - `gtk_im_context_simple_filter_keypress` (main state machine).
    - `check_hex`, `no_sequence_matches`, `handle_invalid_composition`.
    - Preedit rendering in `gtk_im_context_simple_get_preedit_string`.
  - Async initialization: `init_compose_table_async` runs compose-table setup in a worker thread.
- **Dependencies**:
  - GDK key/event/surface APIs and modifier/keycode mapping.
  - GTK settings (`gtk-error-bell`) for invalid composition feedback.
  - Compose table subsystem (`gtkcomposetable.*`, generated compose data resource).
  - GLib threading/task primitives (`GTask`, `G_LOCK`).
- **Integration role**:
  - Default IM context behavior for text input when platform IM module is absent/insufficient.
  - Also used by Quartz module as helper fallback path for non-native-handled events.
  - Emits canonical IM signals (`preedit-start/changed/end`, `commit`, `invalid-composition`) consumed by widgets/editables.
- **Risks/edge cases**:
  - Complex branching in key filtering/state transitions; high regression risk around modifier handling and key-release behavior.
  - Global mutable compose-table state with async init requires lock discipline; table load timing can affect early input behavior.
  - Locale/file-based compose loading is heuristic and may miss unusual locale setups.
  - Invalid-sequence beeping depends on settings and surface/display availability.
- **Study notes**:
  - Best read as a state machine: entry conditions (hex vs compose vs passthrough), mutation of `compose_buffer`, then commit/preedit signal emission.
  - Pay attention to Windows-specific AltGr handling and dead-key visualization logic in preedit rendering.

---

## `sources/desktop/gtk/gtk/gtkimcontextsimple.h`

- **Purpose**: public API/type declaration for `GtkIMContextSimple`.
- **Important symbols/configuration**:
  - GType macros and structs for `GtkIMContextSimple`.
  - API:
    - `gtk_im_context_simple_new()`
    - `gtk_im_context_simple_add_compose_file()`
    - Deprecated `gtk_im_context_simple_add_table()` (deprecated in 4.4).
  - Legacy macro `GTK_MAX_COMPOSE_LEN` retained for compatibility.
  - `G_DEFINE_AUTOPTR_CLEANUP_FUNC` for automatic unref support.
- **Dependencies**:
  - GTK IM base type via `<gtk/gtkimcontext.h>`.
  - Header include guard policy enforcing inclusion through `<gtk/gtk.h>` unless building GTK.
- **Integration role**:
  - External entry point for apps/libraries that want explicit simple IM context or custom compose-file injection.
- **Risks/edge cases**:
  - Deprecated table API may still be used by older callers; behavior compatibility matters.
  - Public struct includes private pointer; ABI stability depends on opaque-private discipline.
- **Study notes**:
  - Pair with `.c` for runtime behavior; header mostly defines contract and compatibility surface.

