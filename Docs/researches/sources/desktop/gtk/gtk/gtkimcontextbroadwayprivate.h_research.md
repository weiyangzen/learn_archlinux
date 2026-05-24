# Research: sources/desktop/gtk/gtk/gtkimcontextbroadwayprivate.h

Source group: `group-010532-3931a873c94e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gtk/gtkicontheme.c`
- **Purpose**: Core implementation of `GtkIconTheme`; loads icon themes from filesystem/resources, resolves icon names to `GtkIconPaintable`, tracks theme changes, and caches lookup results.
- **Important symbols/config**:  
  `GtkIconTheme`, `GtkIconThemeRef` (weak+lock lifetime helper), `GtkStringSet` (chunked intern pool), `FALLBACK_ICON_THEME`=`hicolor`, `LRU_CACHE_SIZE`=100, `MAX_LRU_TEXTURE_SIZE`=128, `GtkIconLookupFlags`, theme structs (`IconTheme`, `IconThemeDirSize`, `UnthemedIcon`), serial via `gtk_icon_theme_get_serial()`.
- **Dependencies**: GLib/GObject containers/signals/tasks, GDK display/settings/profiler, GTK settings/style notifications, `GtkIconPaintable`, `GtkIconCache`, resources (`g_resources_*`), platform branches (Win32 icon extraction).
- **Integration role**: Shared singleton via `gtk_icon_theme_get_for_display()`, reacts to `GtkSettings:gtk-icon-theme-name`, emits `changed`, drives icon resolution used by higher widgets/helpers (e.g. `GtkImage` via icon helper pipeline).
- **Risks**: Complex lock ordering (`theme lock`, global `icon_cache` lock, icon texture locks) is deadlock-sensitive; recursive missing-icon fallback must stay safe; cache invalidation on mtimes/theme changes can cause stale or expensive reload behavior if broken.
- **Study notes**: Follow lookup path: `lookup_icon()` → `choose_icon()` → `real_choose_icon()` → `theme_lookup_icon()`/unthemed/resource fallback; then inspect `ensure_valid_themes()` + `rescan_themes()` for reload policy.

## `sources/desktop/gtk/gtk/gtkicontheme.h`
- **Purpose**: Public API for themed icon lookup/configuration.
- **Important symbols/config**: `GtkIconTheme`, `GtkIconLookupFlags` (`FORCE_REGULAR`, `FORCE_SYMBOLIC`, `PRELOAD`, plus `NONE` since 4.18), `GtkIconThemeError`, lookup/has-icon/theme/search/resource-path APIs.
- **Dependencies**: GDK (`GdkDisplay`, `GIcon`), `GtkIconPaintable`, GTK enums.
- **Integration role**: Contract consumed by widgets and app code to fetch icons and react to theme behavior.
- **Risks**: Semantics depend on singleton-vs-custom theme usage (`set_theme_name` restrictions enforced in `.c`), and flag behavior influences fallback ordering.
- **Study notes**: Cross-check new enum availability macros and deprecation markers when targeting specific GTK minor versions.

## `sources/desktop/gtk/gtk/gtkiconthemeprivate.h`
- **Purpose**: Internal hooks for icon theme internals and cross-file coupling.
- **Important symbols/config**: `GtkStringSet` forward decl + `gtk_string_set_add`, `IMAGE_MISSING_RESOURCE_PATH`, serial accessor, icon-cache mutation helpers.
- **Dependencies**: `gtkicontheme.h`, CSS style private headers, `GtkIconPaintable`.
- **Integration role**: Shared private bridge used by icon-paintable/icon-helper internals.
- **Risks**: Private ABI; changes ripple across internal icon cache users.
- **Study notes**: Track callers of `icon_cache_remove`/`icon_cache_mark_used_if_cached` to understand ownership/lifetime contracts.

## `sources/desktop/gtk/gtk/gtkimage.c`
- **Purpose**: `GtkImage` widget implementation; stores one image source (file/resource/icon/gicon/paintable), renders via `GtkIconHelper`, handles sizing/snapshot and property notifications.
- **Important symbols/config**: `GtkImage` fields (`icon_helper`, `icon_size`, `filename`, `resource_path`), properties (`paintable`, `icon-name`, `gicon`, `pixel-size`, `use-fallback`, etc.), constructors/setters, `gtk_image_clear_internal()`.
- **Dependencies**: `GtkIconHelper` private API, GDK paintables/textures, GTK widget lifecycle (`snapshot`, `measure`, `css_changed`, `system_setting_changed`), Pango for baseline alignment.
- **Integration role**: Primary UI consumer-facing image widget; invalidates icon helper when CSS or icon-theme system setting changes.
- **Risks**: Signal management for non-static paintables must stay balanced to avoid leaks/dangling callbacks; file/resource loaders intentionally fallback to `"image-missing"` which can hide errors unless app handles loading itself.
- **Study notes**: Read state transitions around `gtk_image_set_from_*` + `gtk_image_clear_internal()`; that is where storage type and notifications are coordinated.

## `sources/desktop/gtk/gtk/gtkimage.h`
- **Purpose**: Public `GtkImage` API declarations.
- **Important symbols/config**: `GtkImageType` (`EMPTY`, `ICON_NAME`, `GICON`, `PAINTABLE`), constructors/setters/getters, deprecated pixbuf APIs (4.12).
- **Dependencies**: GIO (`GIcon`), GTK widget base, GDK paintable/pixbuf types.
- **Integration role**: Stable app-facing surface for image widgets.
- **Risks**: Storage-type dependent getters can return `NULL` if caller assumes wrong representation.
- **Study notes**: Validate migration paths from pixbuf APIs to paintable APIs.

## `sources/desktop/gtk/gtk/gtkimagedefinition.c`
- **Purpose**: Internal tagged-union model (`GtkImageDefinition`) for icon helper/image storage abstraction with manual refcounting.
- **Important symbols/config**: Variant structs for empty/icon-name/gicon/paintable; constructors, `ref/unref`, typed getters, `gtk_image_definition_get_storage_type()`.
- **Dependencies**: GObject refs for `GIcon`/`GdkPaintable`, `GtkImageType`.
- **Integration role**: Backend representation likely used by `GtkIconHelper` and `GtkImage` internal set/get-definition paths.
- **Risks**: Manual `int ref_count` (non-atomic) implies thread-unsuitable usage; `new_empty()` returns ref to static singleton wrapper requiring careful unref semantics.
- **Study notes**: Inspect who owns and mutates definitions; confirm single-thread assumptions and lifecycle handoff boundaries.

## `sources/desktop/gtk/gtk/gtkimagedefinitionprivate.h`
- **Purpose**: Private header exposing `GtkImageDefinition` constructors/accessors/refcount ops.
- **Important symbols/config**: Opaque `union _GtkImageDefinition`; API for creating each variant and querying underlying object.
- **Dependencies**: `gtkimage.h`, GTK type headers.
- **Integration role**: Internal contract between image/icon-helper modules.
- **Risks**: Private API drift can silently break internals if not updated together.
- **Study notes**: Pair with `.c` to verify no unbalanced refs when switching representations.

## `sources/desktop/gtk/gtk/gtkimageprivate.h`
- **Purpose**: Private `GtkImage` helpers beyond public API.
- **Important symbols/config**: `gtk_image_set_from_definition()`, `gtk_image_get_definition()`, `gtk_image_get_image_size()`.
- **Dependencies**: `GtkImageDefinition` private type.
- **Integration role**: Allows other GTK internals to drive `GtkImage` from prebuilt definitions.
- **Risks**: Skipping public setters means callers must preserve notify/invalidation expectations indirectly.
- **Study notes**: Track callers to understand optimization paths avoiding repeated conversion work.

## `sources/desktop/gtk/gtk/gtkimcontext.c`
- **Purpose**: Abstract base class for input methods; signal/vfunc framework for preedit, commit, surrounding text, deletion, hints/purpose, and OSK activation.
- **Important symbols/config**: Signals (`preedit-*`, `commit`, `retrieve-surrounding`, `delete-surrounding`, `invalid-composition`), properties (`input-purpose`, `input-hints`), default surrounding-text storage (`gtk-im-surrounding-info` object data), `gtk_im_context_filter_key()`.
- **Dependencies**: GObject type system/signals, GDK key translation/event creation, Pango attrs, internal marshalers.
- **Integration role**: Common contract for concrete IM modules (`simple`, `ime`, `android`, `broadway`, etc.) used by text widgets.
- **Risks**: Byte-index vs character-count semantics differ across APIs (`set/get_surrounding` vs delete offsets), easy source of bugs; default surrounding cache uses object data and must be used in expected signal flow.
- **Study notes**: Map each public method to class vfunc fallback path; important for backend-specific override behavior.

## `sources/desktop/gtk/gtk/gtkimcontext.h`
- **Purpose**: Public API/type definition for `GtkIMContext` and virtual method table.
- **Important symbols/config**: Full `GtkIMContextClass` vfunc surface, surrounding-with-selection APIs (4.2), OSK API (4.14), deprecations for older surrounding APIs.
- **Dependencies**: GTK widget + GDK event/surface/device types.
- **Integration role**: API used by widget implementations and IM modules.
- **Risks**: Implementers must fill compatible vfuncs; partial implementations rely on base fallbacks with different behavior.
- **Study notes**: For subclass work, use this header plus `gtkimcontext.c` defaults together.

## `sources/desktop/gtk/gtk/gtkimcontextandroid.c`
- **Purpose**: Android IM module subclassing `GtkIMContextSimple`, bridged to Java IM context via JNI.
- **Important symbols/config**: `GtkIMContextAndroidJavaCache` (JNI class/method/field cache, Android `InputType` constants), native JNI callbacks (`getInputType`, `getSurrounding`, `updatePreedit`, `commit`), focus/client-widget handling, `activate_osk_with_event`.
- **Dependencies**: Android GDK backend (`gdk/android/*`), JNI environment/classloader helpers, `GtkIMContextSimple`, IM module extension point.
- **Integration role**: Platform-specific IM bridge translating GTK input purpose/hints and surrounding/preedit/commit to Android keyboard/IME behavior.
- **Risks**: JNI ref lifecycle correctness is critical (global refs, native pointer invalidation); potential bug risk in mapping constants (e.g. `text_flag_cap_sentences` appears loaded from `"TEXT_FLAG_CAP_WORDS"`); preedit signal sequencing must stay consistent with GTK expectations.
- **Study notes**: Audit `gdk_im_context_init_jni()` constant mapping and all `NewGlobalRef/DeleteGlobalRef` paths first.

## `sources/desktop/gtk/gtk/gtkimcontextandroidprivate.h`
- **Purpose**: Private type declaration for Android IM context.
- **Important symbols/config**: `gtk_im_context_android_get_type()` exported as available in 4.24.
- **Dependencies**: `<gtk/gtk.h>`, Android GDK headers.
- **Integration role**: Enables backend/module registration and instantiation.
- **Risks**: Version gating (`GDK_AVAILABLE_IN_4_24`) must match build/runtime expectations.
- **Study notes**: Minimal header; key behavior lives entirely in `.c`.

## `sources/desktop/gtk/gtk/gtkimcontextbroadway.c`
- **Purpose**: Broadway backend IM module, lightweight subclass of `GtkIMContextSimple`.
- **Important symbols/config**: Overrides `set_client_widget`, `focus_in`, `focus_out`; extension-point registration name `"broadway"`.
- **Dependencies**: Broadway GDK display API (`gdk_broadway_display_show_keyboard/hide_keyboard`), IM module plumbing.
- **Integration role**: Toggles remote/on-screen keyboard visibility when focus changes in Broadway sessions.
- **Risks**: Stores raw widget pointer without weak refs/refcount; assumes widget lifetime/focus ordering is safe in this context.
- **Study notes**: Compare with Android implementation for richer lifecycle safeguards.

## `sources/desktop/gtk/gtk/gtkimcontextbroadwayprivate.h`
- **Purpose**: Private type declaration for Broadway IM context.
- **Important symbols/config**: `gtk_im_context_broadway_get_type()`.
- **Dependencies**: GTK umbrella include.
- **Integration role**: Required for module/type registration.
- **Risks**: Minimal; mostly declaration-only.
- **Study notes**: Behavior details are in the `.c`.

## `sources/desktop/gtk/gtk/gtkimcontextime.c`
- **Purpose**: Windows IME backend (`GtkIMContextIME`) integrating with Win32 IMM APIs and message filtering.
- **Important symbols/config**: Focus behavior enum (`COMMIT`/`DISCARD`/`FOLLOW`), private flag `pretend_empty_preedit` workaround for preedit/commit ordering, Win32 message filter handling (`WM_IME_*`), composition/candidate window positioning, attribute mapping to Pango.
- **Dependencies**: Win32 IMM (`ImmGetContext`, `ImmGetCompositionStringW`, etc.), GDK Win32 display/filter hooks, Pango Win32 font interop, GTK native/widget APIs.
- **Integration role**: Concrete IM module registered as `"ime"`; handles preedit lifecycle and commit for Windows text input.
- **Risks**: Highly stateful focus/preedit transitions; wrong ordering can duplicate commits or break assertions (explicitly documented); Win32 message filtering and surface/widget assumptions are fragile.
- **Study notes**: Trace `focus_in/out` + `gtk_im_context_ime_message_filter()` paths together; they jointly define preedit/commit semantics.

## `sources/desktop/gtk/gtk/gtkimcontextimeprivate.h`
- **Purpose**: Private declarations/struct layout for Win32 IME context type.
- **Important symbols/config**: `GtkIMContextIME` fields (`client_widget`, `client_surface`, flags, cursor rect, `priv`), constructor `gtk_im_context_ime_new()`.
- **Dependencies**: GTK base types.
- **Integration role**: Internal ABI shared with IME implementation file.
- **Risks**: Publicly visible struct fields (in private header) mean implementation changes require synchronized updates.
- **Study notes**: Field flags map directly to state-machine logic in `.c`, useful for debugging transitions.

## `sources/desktop/gtk/gtk/gtkimcontextprivate.h`
- **Purpose**: Internal utilities for associating IM contexts with CSS nodes.
- **Important symbols/config**: `gtk_im_context_set_parent_node()`, `gtk_im_context_get_parent_node()`.
- **Dependencies**: `GtkCssNode` private API.
- **Integration role**: Lets IM contexts inherit style context linkage from owning widgets.
- **Risks**: CSS-node lifetime coupling; requires proper object ownership (`g_set_object` in implementation).
- **Study notes**: Small but important for style-aware IM implementations or popup rendering paths.

