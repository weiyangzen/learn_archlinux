# Research: sources/desktop/gtk/demos/node-editor/org.gtk.gtk4.NodeEditor.appdata.xml.in

Source group: `group-010397-677d7b881107`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/demos/node-editor/completion`
- **Purpose:** Bash completion script for `gtk4-node-editor`.
- **Important symbols/config:** `_gtk4_node_editor()` computes completions only for option-like tokens; `opts` includes `--reset`, `--help*`, `--version`, `--gapplication-service`.
- **Dependencies:** Bash completion builtins (`COMP_WORDS`, `COMP_CWORD`, `compgen`, `complete`).
- **Integration role:** Installed by Meson as the `gtk4-node-editor` completion file when Bash is available.
- **Risks:** No positional/file completion; only flags are suggested.
- **Study notes:** Mirrors GApplication options plus app-local `--reset`.

## `sources/desktop/gtk/demos/node-editor/gtkrendererpaintable.c`
- **Purpose:** `GtkRendererPaintable` adapter that wraps a `GdkPaintable` and optionally re-renders it through a chosen `GskRenderer`.
- **Important symbols/config:** GObject properties `paintable` and `renderer`; `GDK_TYPE_PAINTABLE` interface methods (`snapshot`, intrinsic size/aspect getters); invalidation forwarding via `invalidate-contents` / `invalidate-size` signals.
- **Dependencies:** GTK/GDK/GSK object system (`GObject`, `GdkPaintable`, `GskRenderer`, `GtkSnapshot`).
- **Integration role:** Used by the node editor to show renderer-specific preview thumbnails for the same node content.
- **Risks:** Intrinsic width/height from wrapped paintable can be unknown/negative; converted to `gsize` in snapshot path could be problematic if upstream returns non-positive values. Also relies on renderer realization state.
- **Study notes:** Fallback behavior is safe: if renderer absent/unrealized, it delegates directly to wrapped paintable snapshot.

## `sources/desktop/gtk/demos/node-editor/gtkrendererpaintableprivate.h`
- **Purpose:** Private API declaration for `GtkRendererPaintable`.
- **Important symbols/config:** `GTK_TYPE_RENDERER_PAINTABLE`, final type declaration, constructor/getter/setter prototypes.
- **Dependencies:** `gsk/gsk.h`, GObject type macros.
- **Integration role:** Internal header shared by node editor sources; not installed public API.
- **Risks:** Minimal; private header coupling to internal implementation.
- **Study notes:** Exposes enough surface for renderer preview plumbing without leaking internals.

## `sources/desktop/gtk/demos/node-editor/help-window.ui`
- **Purpose:** UI definition for Help window that displays node format documentation text.
- **Important symbols/config:** `GtkWindow` with `GtkScrolledWindow` + read-only monospace `GtkTextView` and `GtkTextBuffer` id `buffer`.
- **Dependencies:** GTK Builder XML resource loading.
- **Integration role:** Instantiated by `activate_help()` in application actions.
- **Risks:** Static layout only; no search/navigation for long docs.
- **Study notes:** Margins and wrap mode are set for readability of markdown-like content.

## `sources/desktop/gtk/demos/node-editor/main.c`
- **Purpose:** Program entry point.
- **Important symbols/config:** `main()` calls `g_application_run()` on `node_editor_application_new()`.
- **Dependencies:** GLib/GApplication, `node-editor-application.h`.
- **Integration role:** Thin launcher; delegates lifecycle to `NodeEditorApplication`.
- **Risks:** None significant.
- **Study notes:** `G_MODULE_EXPORT` keeps symbol export behavior consistent in demo build contexts.

## `sources/desktop/gtk/demos/node-editor/meson.build`
- **Purpose:** Build/install recipe for the demo app and assets.
- **Important symbols/config:** `node_editor_sources`; compiled resource target `node_editor_resources`; executable `gtk4-node-editor`; installs icons, desktop file, appdata, and optional bash completion.
- **Dependencies:** Meson + `gnome.compile_resources`, GTK deps (`libgtk_dep`, `gmodule_headers_dep`), demo build vars from parent project.
- **Integration role:** Connects code, UI/resources, and desktop integration artifacts into installable demo.
- **Risks:** Completion install is conditional on Bash detection; runtime assumes resources packaged correctly.
- **Study notes:** Resource compilation pulls in `node-editor.gresource.xml`, central to runtime UI/help/icon loading.

## `sources/desktop/gtk/demos/node-editor/node-editor-application.c`
- **Purpose:** `GtkApplication` subclass managing global actions, startup styling, window creation/restoration, and CLI local option handling.
- **Important symbols/config:** Actions `about`, `quit`, `inspector`, `help`; accelerators (`F1`, `Ctrl+Q`, `Ctrl+O`); `--reset` option removes autosave files; `restore_window` state keys: `zoom-level`, `dark-mode`, `auto-reload`, `paned-position`.
- **Dependencies:** GTK/GIO/GSK, `node-editor-window.h`, build config symbols (`PACKAGE_VERSION`, `PROFILE`, `VCS_TAG`).
- **Integration role:** Top-level coordinator between command line, application menu/actions, and `NodeEditorWindow` instances.
- **Risks:** About dialog renderer detection compares type names as strings; brittle if renderer class names change. Help window creation ignores builder errors.
- **Study notes:** Uses resource-loaded markdown (`node-format.md`) as in-app reference content.

## `sources/desktop/gtk/demos/node-editor/node-editor-application.h`
- **Purpose:** Public header for `NodeEditorApplication` type and constructor.
- **Important symbols/config:** Type macros and `node_editor_application_new()`.
- **Dependencies:** GTK headers, GObject type system.
- **Integration role:** Included by `main.c` and window code to reference app type.
- **Risks:** Old-style manual macros instead of `G_DECLARE_*`; functionally fine.
- **Study notes:** Minimal API surface by design.

## `sources/desktop/gtk/demos/node-editor/node-editor-window.c`
- **Purpose:** Core editor window: text editing, parsing/highlighting, render preview, renderer comparisons, file I/O, autosave/recovery, export, clipboard, drag/drop, smart edit helpers.
- **Important symbols/config:**  
  - `NodeEditorWindow` state fields: `node`, `renderers`, `errors`, autosave/recovery flags, zoom/dark/paned properties.  
  - Properties: `auto-reload`, `zoom-level`, `dark-mode`, `paned-position`.  
  - Zoom table `zoom_levels[]`; actions `open`, `smart-edit`, `paste-node`.  
  - Autosave path helper `get_autosave_path()`, unsafe/safe marker flow with `after-paint`.
- **Dependencies:** GTK4 widgets/actions/dialogs, GSK render-node parse/serialize APIs, Cairo (optional SVG export), GIO file/monitor/clipboard/drag-drop.
- **Integration role:** Main functional unit behind `node-editor-window.ui`; called by app for open/restore/activate flows.
- **Risks:**  
  - Many async callbacks allocate `Selection`; lifetime handling is manual and could leak on some user paths.  
  - `testcase_save_clicked_cb()` assumes deserialization succeeds before serialize; malformed text could cause null deref risk if parser returns `NULL`.  
  - File monitor reload triggers only on `G_FILE_MONITOR_EVENT_CHANGED`; some platforms may emit other relevant events.  
  - Renderer realize/unrealize path spans multiple backends and conditional Broadway support; backend-specific failures can reduce preview coverage.
- **Study notes:**  
  - Highlighting logic is lightweight token scanning, not full parser-based syntax highlighting.  
  - Editor doubles as tooling for GTK tests (`testsuite/gsk/compare`) with optional Cairo-rendered reference output.  
  - Crash recovery intentionally disables auto-reload when “unsafe” autosave exists.

## `sources/desktop/gtk/demos/node-editor/node-editor-window.h`
- **Purpose:** Window type declaration and small public API.
- **Important symbols/config:** `node_editor_window_new()`, `node_editor_window_load()`, `get_autosave_path()`.
- **Dependencies:** GTK, `node-editor-application.h`.
- **Integration role:** Interface used by application class and possibly sibling demo code.
- **Risks:** Exposes autosave path helper, creating cross-file coupling to cache layout.
- **Study notes:** API focuses on construction/load only; most behavior remains internal in `.c`.

## `sources/desktop/gtk/demos/node-editor/node-editor-window.ui`
- **Purpose:** Declarative UI template for the main Node Editor window and related menus/popover.
- **Important symbols/config:**  
  - Menus `gear_menu` and `extra_menu` bound to actions (`win.auto-reload`, `app.help`, `smart-edit`, `paste-node`, etc.).  
  - Template binds `paned-position` bidirectionally.  
  - Headerbar controls for open/save/export/copy/testcase/zoom/theme toggle.  
  - Overlay crash warning revealer.  
  - Main split: text editor + picture preview + renderer list.  
  - Drag source/async drop target for render node MIME type.
- **Dependencies:** GTK Builder template system, resource icons, callbacks defined in `node-editor-window.c`.
- **Integration role:** Structural and action wiring counterpart to window class implementation.
- **Risks:** Correctness depends on callback IDs and child IDs matching C bindings exactly.
- **Study notes:** Includes UX affordances for advanced workflows (context menu assisted edit, drag/drop node payloads).

## `sources/desktop/gtk/demos/node-editor/node-editor.gresource.xml`
- **Purpose:** Defines bundled runtime resources.
- **Important symbols/config:** Resource prefix `/org/gtk/gtk4/node-editor`; includes both UI XML files, aliased `node-format.md`, and app icon SVG.
- **Dependencies:** GLib resource compiler via Meson `gnome.compile_resources`.
- **Integration role:** Enables runtime `gtk_builder_add_from_resource()` and `g_resources_lookup_data()` calls.
- **Risks:** Alias path `../../docs/reference/gsk/node-format.md` depends on source tree layout at build time.
- **Study notes:** Central mapping between code resource URIs and real files.

## `sources/desktop/gtk/demos/node-editor/org.gtk.gtk4.NodeEditor.appdata.xml.in`
- **Purpose:** AppStream metadata template for software centers.
- **Important symbols/config:** Component id, summary/description, screenshot URL, homepage, translation domain, `@BUILD_VERSION@` release substitution.
- **Dependencies:** AppStream spec, Meson `configure_file` substitution.
- **Integration role:** Installed metadata for discoverability and release information.
- **Risks:** Screenshot URL and contact metadata can stale over time if not maintained.
- **Study notes:** Declares LGPL project license and CC0 metadata license.

## `sources/desktop/gtk/demos/node-editor/org.gtk.gtk4.NodeEditor.desktop`
- **Purpose:** Desktop entry for launcher integration.
- **Important symbols/config:** `Exec=gtk4-node-editor`, icon name `org.gtk.gtk4.NodeEditor`, categories `Development;GTK;`.
- **Dependencies:** Freedesktop desktop-entry ecosystem.
- **Integration role:** Connects installed binary and icon into desktop menus/shell search.
- **Risks:** Category/metadata are minimal; discoverability depends on environment indexing.
- **Study notes:** Must stay consistent with installed executable/icon names from Meson build.

