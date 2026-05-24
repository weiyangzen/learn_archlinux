# Research: sources/desktop/gtk/gtk/org.gtk.gtk4.Settings.ColorChooser.gschema.xml

Source group: `group-010564-25ace3d19fa4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gtk/gtkwindow.h`
- **Purpose:** Public `GtkWindow` API surface for GTK4 windows: lifecycle, title, child/titlebar management, modality/transiency, state transitions (min/max/fullscreen), application association, and window grouping.
- **Important symbols/configuration:** `GtkWindow`, `GtkWindowClass` vfuncs/signals (`activate_focus`, `activate_default`, `keys_changed`, `close_request`, `force_close`), `GtkWindowGravity` enum (since 4.20), many `GDK_AVAILABLE_IN_*` and deprecation markers (`gtk_window_present_with_time` deprecated in 4.14).
- **Dependencies:** `gtkapplication.h`, `gtkaccelgroup.h`, `gtkwidget.h`, GObject type macros; opaque interactions with GDK (`GdkDisplay`, `GdkMonitor`) and list models.
- **Integration role:** Central contract used by `gtkwindowcontrols`, `gtkwindowhandle`, and `gtkwindowgroup`; versioned annotations drive ABI/API compatibility and introspection.
- **Risks:** API breadth and version gating can cause misuse across GTK minor versions; modal/transient/deletable flags materially affect control logic in dependent widgets.
- **Study notes:** Treat this as authoritative behavior contract; implementation details live elsewhere (`gtkwindow.c` / private headers).

## `sources/desktop/gtk/gtk/gtkwindowbuttonsquartz.c`
- **Purpose:** macOS-native “traffic light” control widget (`GtkWindowButtonsQuartz`) bridging GTK headerbars to `NSWindow` standard buttons.
- **Important symbols/configuration:** `decoration-layout` property parsing; `enable_window_controls()` rules based on `modal`, `transient_for`, `resizable`, `deletable`; fullscreen visibility binding (`fullscreened` ↔ widget `visible`, inverted); Objective-C private `titlebarHeight` usage.
- **Dependencies:** AppKit (`NSWindow`, `NSButton`), `GdkMacosWindow`, GTK root/native/surface APIs, GObject properties/bindings.
- **Integration role:** Used by `GtkWindowControls` on macOS when native controls are requested; controls size/allocation and titlebar-height alignment.
- **Risks:** Depends on private selector/property (`setTitlebarHeight:`) and runtime `respondsToSelector`; non-macOS root/surface logs critical; layout correctness depends on coordinate/bounds computations.
- **Study notes:** Key path is `update_window_controls_from_decoration_layout()` + `realize/size_allocate`; verify behavior on modal/transient and fullscreen transitions.

## `sources/desktop/gtk/gtk/gtkwindowbuttonsquartzprivate.h`
- **Purpose:** Private type declaration/macros for `GtkWindowButtonsQuartz`.
- **Important symbols/configuration:** `GTK_TYPE_WINDOW_BUTTONS_QUARTZ`, cast/check macros, `gtk_window_buttons_quartz_get_type()`.
- **Dependencies:** `gtkwidget.h`, GObject type system.
- **Integration role:** Internal include for macOS-specific callers (not public API).
- **Risks:** Private header; external consumers should not rely on it for ABI stability.
- **Study notes:** Minimal; implementation and behavior are in `.c`.

## `sources/desktop/gtk/gtk/gtkwindowcontrols.c`
- **Purpose:** `GtkWindowControls` implementation that renders icon/minimize/maximize/close controls according to decoration layout and window state.
- **Important symbols/configuration:** Properties `side`, `decoration-layout`, `use-native-controls` (since 4.18), `empty`; `get_layout()` split by `:` and side; action names (`window.minimize`, `window.toggle-maximized`, `window.close`); accessibility labels/descriptions.
- **Dependencies:** GTK widgets/layout/action/accessibility APIs, `GtkSettings:gtk-decoration-layout`, `GtkWindow` state getters; conditional macOS integration via `GtkWindowButtonsQuartz`.
- **Integration role:** Titlebar/headerbar control compositor; reacts to settings/window property notifications and rebuilds children dynamically.
- **Risks:** Rebuild-on-notify can be churn-heavy; parsing layout tokens is stringly-typed; behavior diverges by platform and sovereign window constraints (modal/transient handling).
- **Study notes:** Core behavior in `update_window_buttons()`; inspect notification wiring in `root/unroot` for update triggers.

## `sources/desktop/gtk/gtk/gtkwindowcontrols.h`
- **Purpose:** Public API for `GtkWindowControls`.
- **Important symbols/configuration:** Final type declaration, constructor `gtk_window_controls_new()`, getters/setters for side/layout/native-controls, readonly `get_empty()`.
- **Dependencies:** `GtkWidget`, `GtkPackType`, version annotations.
- **Integration role:** External apps and GTK widgets consume this to place frame controls in custom titlebars.
- **Risks:** `use-native-controls` has no effect on non-macOS; callers must account for side-splitting semantics.
- **Study notes:** API maps directly to property-driven behavior in `.c`.

## `sources/desktop/gtk/gtk/gtkwindowgroup.c`
- **Purpose:** `GtkWindowGroup` implementation to scope grabs/modality-like behavior to groups of windows.
- **Important symbols/configuration:** Private `grabs` list; `gtk_window_group_add_window/remove_window/list_windows`; internal `_gtk_window_group_add_grab/remove_grab`; cleanup of grabs on group/window changes.
- **Dependencies:** `gtkwindowprivate.h` internals (`_gtk_window_get_window_group`, `_gtk_window_set_window_group`, `gtk_window_maybe_revoke_implicit_grab`), `gtkmain` grab APIs, toplevel enumeration.
- **Integration role:** Infrastructure for multi-window apps to isolate grab effects and group membership semantics.
- **Risks:** Uses internal ownership/refcount choreography; incorrect sequencing could leak refs or leave stale grabs if modified carelessly.
- **Study notes:** Focus on `window_group_cleanup_grabs()` and add/remove window reference pattern.

## `sources/desktop/gtk/gtk/gtkwindowgroup.h`
- **Purpose:** Public header for `GtkWindowGroup`.
- **Important symbols/configuration:** Legacy-style type macros, struct declarations, public functions `new/add/remove/list`.
- **Dependencies:** `gtkwindow.h`, GObject.
- **Integration role:** Public API boundary for grouping windows.
- **Risks:** Struct includes private pointer; consumers should treat internals opaque despite visible fields.
- **Study notes:** Matches implementation in `.c`; no additional policy logic here.

## `sources/desktop/gtk/gtk/gtkwindowhandle.c`
- **Purpose:** `GtkWindowHandle` widget implementing draggable/titlebar-like behavior and titlebar click gestures.
- **Important symbols/configuration:** Click and drag gesture controllers; titlebar gesture mapping (`double/middle/right click`) to platform actions with fallback via `GtkSettings` keys (`gtk-titlebar-*-click`); popup fallback menu (Restore/Minimize/Maximize/Close).
- **Dependencies:** GTK gesture/event/controller stack, `GtkNative`/`GdkToplevel` move/menu APIs, `GtkWindow` state/action APIs, buildable interface hooks.
- **Integration role:** Allows custom headerbar regions to behave like system titlebars, including move and context actions.
- **Risks:** Input-sequence arbitration is subtle (reset/claim/deny states); fallback behavior depends on settings strings and may warn for unsupported actions.
- **Study notes:** Critical flow: `click_gesture_pressed_cb()` + `drag_gesture_update_cb()` + `perform_titlebar_action*()`.

## `sources/desktop/gtk/gtk/gtkwindowhandle.h`
- **Purpose:** Public API for `GtkWindowHandle`.
- **Important symbols/configuration:** Final type, constructor, child getter/setter.
- **Dependencies:** `gtkwidget.h`.
- **Integration role:** Entry point for app/UI files to wrap draggable titlebar content.
- **Risks:** Child parenting ownership rules apply; misuse can trigger parent conflicts.
- **Study notes:** Behavior is mostly implicit via gesture setup in `.c`.

## `sources/desktop/gtk/gtk/gtkwindowprivate.h`
- **Purpose:** Internal window-private declarations used across GTK window internals.
- **Important symbols/configuration:** Internal grab/group helpers, focus/default updates, close-request emission, maximize toggle, pointer-focus tracking APIs, window handle export/unexport hooks, icon lookup.
- **Dependencies:** `gdk.h`, `gtkwindow.h`, pointer focus internals.
- **Integration role:** Shared internal contract between window-related implementation units (`gtkwindow`, `gtkwindowgroup`, controls/handle behavior).
- **Risks:** Private API; cross-file coupling is high and sensitive to signature/semantic drift.
- **Study notes:** Useful map of hidden subsystems: grabs, pointer focus, exported handles, internal actions.

## `sources/desktop/gtk/gtk/imm-extra.h`
- **Purpose:** Win32 IME compatibility shim adding missing IMM constants/structs (notably for Cygwin headers).
- **Important symbols/configuration:** Defines for `WM_IME_REQUEST`, `IMR_*` constants, and `IMECHARPOSITION` fallback typedef.
- **Dependencies:** `windows.h`, `imm.h`.
- **Integration role:** Normalizes build/runtime behavior for IME-related code paths on Windows toolchains lacking newer declarations.
- **Risks:** Potential macro/type collision if toolchain updates headers differently; guarded `#ifndef` mitigates this.
- **Study notes:** Pure compatibility layer; no runtime logic.

## `sources/desktop/gtk/gtk/language-names.c`
- **Purpose:** Builds a language-code → localized display-name map used for font/script/language UI.
- **Important symbols/configuration:** Global `language_map`; Windows path uses `EnumSystemLocalesEx`; non-Windows path parses ISO codes XML (`iso_639`, `iso_639_3`) with GLib markup; HarfBuzz tag conversion via `hb_ot_tag_to_language`.
- **Dependencies:** GLib hash/IO/markup/i18n, Pango languages, HarfBuzz, platform APIs (`windows.h` on Win32), ISO codes data files on non-Windows.
- **Integration role:** Provides `get_language_name()` and `get_language_name_for_tag()` for higher-level typography/UI components.
- **Risks:** Runtime dependency on external XML/locale files off Windows; warnings on missing/parse failures; singleton global map is process-lifetime and not explicitly synchronized beyond one-time check.
- **Study notes:** Non-Windows parser also sanitizes a small list of problematic long names.

## `sources/desktop/gtk/gtk/language-names.h`
- **Purpose:** Public/internal declarations for language name lookup helpers.
- **Important symbols/configuration:** `get_language_name(PangoLanguage*)`, `get_language_name_for_tag(guint32)`.
- **Dependencies:** Pango types.
- **Integration role:** Thin API boundary over `language-names.c`.
- **Risks:** Returns `const char *` from internal map; callers should not free/mutate.
- **Study notes:** No caching logic here; all initialization occurs in `.c`.

## `sources/desktop/gtk/gtk/libgtk.manifest.in`
- **Purpose:** Windows assembly manifest template for GTK library build artifacts.
- **Important symbols/configuration:** `@GTK_MANIFEST_VERSION@` substitution; dependency on `Microsoft.Windows.Common-Controls` v6.
- **Dependencies:** Meson `configure_file` substitution in Windows build path.
- **Integration role:** Enables modern Win32 common controls and assembly identity for GTK binaries.
- **Risks:** Incorrect version substitution can break manifest identity/compat expectations.
- **Study notes:** Activated only on Windows path in `meson.build`.

## `sources/desktop/gtk/gtk/meson.build`
- **Purpose:** Primary GTK subproject build definition: sources, headers, platform conditionals, code generation, resources, schemas, and library/introspection targets.
- **Important symbols/configuration:** `gtk_public_sources` vs `gtk_private_sources`, platform gates (`macos_enabled`, `win32_enabled`, `wayland_enabled`, `x11_enabled`), generated artifacts (`gdbus_codegen`, `mkenums`, `genmarshal`, `compile_resources`), install headers/data, `libgtk_static` and `libgtk` linking strategy.
- **Dependencies:** Meson/gnome modules, many external deps (Pango, HarfBuzz, Graphene, media, platform libs/frameworks), protocol/schema/resource files included in this work item.
- **Integration role:** Central integration hub wiring all GTK compilation units and generated code into final shared/static libraries and GIR outputs.
- **Risks:** High complexity and duplicated source additions across conditionals can cause accidental double-inclusion or platform drift; generated code/tool availability is build-critical.
- **Study notes:** For this file set, note explicit inclusion of `gtkwindow*`, `language-names.c`, `gtkwindowbuttonsquartz.c`, `org.freedesktop.portal.OpenURI.xml`, and settings schemas.

## `sources/desktop/gtk/gtk/open-type-layout.h`
- **Purpose:** Static table mapping OpenType feature tags to translatable human-readable names.
- **Important symbols/configuration:** `NamedTag`, `MAKE_TAG`, `open_type_layout_features[]`; uses `NC_()` for context-marked translations.
- **Dependencies:** Translation macros expected from surrounding compilation unit.
- **Integration role:** Likely used by typography/font-feature UI/inspection to label OpenType features.
- **Risks:** Static list can lag OpenType spec changes; header-defined array may affect compile-unit ownership if included multiple times without care.
- **Study notes:** Explicitly excludes `ss01-ss19` and `cv01-cv99` ranges by comment.

## `sources/desktop/gtk/gtk/org.freedesktop.portal.OpenURI.xml`
- **Purpose:** D-Bus interface definition for xdg-desktop-portal OpenURI API (documented through version 5).
- **Important symbols/configuration:** Methods `OpenURI`, `OpenFile`, `OpenDirectory`, `SchemeSupported`; `version` property; options keys like `handle_token`, `writable`, `ask`, `activation_token`; UnixFD annotations for FD-based methods.
- **Dependencies:** Used by `gnome.gdbus_codegen` in build to generate client stubs.
- **Integration role:** GTK portal integration for opening URIs/files/directories in sandbox-aware environments.
- **Risks:** API version/options mismatch against runtime portal implementation can alter behavior; FD/parent-window identifiers must be correctly formatted.
- **Study notes:** `file://` explicitly excluded from `OpenURI`; file opening is via `OpenFile`.

## `sources/desktop/gtk/gtk/org.gtk.gtk4.Inspector.gschema.xml`
- **Purpose:** GSettings schema for GTK Inspector recorder behavior.
- **Important symbols/configuration:** `org.gtk.gtk4.Inspector.Recorder` keys: `debug-nodes`, `record-events`, `highlight-sequences`, `dark`.
- **Dependencies:** Installed/compiled via Meson schema pipeline.
- **Integration role:** Persists inspector recorder UI/debug preferences.
- **Risks:** Debug settings can impact recording verbosity/perf during diagnostics.
- **Study notes:** All defaults are `false`.

## `sources/desktop/gtk/gtk/org.gtk.gtk4.Settings.ColorChooser.gschema.xml`
- **Purpose:** GSettings schema for color chooser persistence.
- **Important symbols/configuration:** `custom-colors` (`a(dddd)` RGBA tuples), `selected-color` (`(bdddd)` with “has selection” flag + RGBA).
- **Dependencies:** GSettings schema install/compile.
- **Integration role:** Remembers user color history and selected value across sessions.
- **Risks:** Type-strict tuples; schema changes require migration care.
- **Study notes:** RGBA normalized to `[0,1]`.

## `sources/desktop/gtk/gtk/org.gtk.gtk4.Settings.Debug.gschema.xml`
- **Purpose:** GSettings schema for debug/inspector user-facing safeguards.
- **Important symbols/configuration:** `enable-inspector-keybinding` and `inspector-warning`, both default `true`.
- **Dependencies:** GSettings.
- **Integration role:** Controls whether inspector shortcut is active and warning prompt behavior.
- **Risks:** Disabling warning/keybinding changes debugging accessibility/security posture.
- **Study notes:** Mentions default shortcuts `Ctrl+Shift+I` and `Ctrl+Shift+D`.

## `sources/desktop/gtk/gtk/org.gtk.gtk4.Settings.EmojiChooser.gschema.xml`
- **Purpose:** GSettings schema storing recently used emoji entries.
- **Important symbols/configuration:** `recently-used-emoji` type `a((aussasasu)u)` (complex structured emoji metadata + Fitzpatrick modifier).
- **Dependencies:** GSettings and consuming emoji chooser parser.
- **Integration role:** Persists emoji recents for chooser UX.
- **Risks:** Complex variant type is easy to misuse in manual tooling/tests.
- **Study notes:** Modifier integer supports placeholder replacement semantics.

## `sources/desktop/gtk/gtk/org.gtk.gtk4.Settings.FileChooser.gschema.xml`
- **Purpose:** GSettings schema (plus enums) for file chooser behavior/preferences.
- **Important symbols/configuration:** Multiple enums (`LocationMode`, `SortColumn`, `SortOrder`, `StartupMode`, `ClockFormat`, `DateFormat`, `TypeFormat`, `ViewType`) and keys for hidden files, sorting, window/sidebar size, view/date/type formatting.
- **Dependencies:** GSettings schema compilation/install.
- **Integration role:** Central persistence of file chooser UX defaults/state.
- **Risks:** Some keys are deprecated/ignored (`expand-folders`, `window-position`), so consumers must not assume they affect behavior.
- **Study notes:** Defaults favor path-bar, sorted directories-first, list view, and category type format.

## `sources/desktop/gtk/gtk/text-input-unstable-v3.xml`
- **Purpose:** Wayland protocol spec for `zwp_text_input_v3` and manager; supports IME/compositor text input coordination.
- **Important symbols/configuration:** Requests (`enable/disable/set_surrounding_text/set_content_type/set_cursor_rectangle/commit`), events (`preedit_string/commit_string/delete_surrounding_text/done`), enums for `change_cause`, `content_hint` bitmask, `content_purpose`.
- **Dependencies:** Consumed via Wayland scanner in Meson when wayland enabled (`wlmod.scan_xml`), then used by GTK IM context code.
- **Integration role:** Defines wire-level contract for GTK text input on Wayland compositors.
- **Risks:** Marked unstable/experimental; protocol/ABI can change incompatibly between versions; strict UTF-8 byte-index rules are error-prone.
- **Study notes:** State model is explicitly double-buffered; `done` serial must match commit count semantics.

