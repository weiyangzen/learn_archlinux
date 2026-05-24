# Research: sources/desktop/gtk/gdk/android/gdkandroidtoplevel-private.h

Source group: `group-010464-26e89cb92591`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gdk/android/gdkandroidinit.c`
- **Purpose:** Central Android backend bootstrap/teardown for GDK: registers JNI natives, caches Java classes/method/field IDs, tracks current `Activity`, and provides thread↔JNIEnv attachment helpers.
- **Important symbols/config:** `gdk_android_initialize()`, `gdk_android_finalize()`, `gdk_android_set_latest_activity()`, `gdk_android_get_env()`, `gdk_android_get_thread_env()/drop_thread_env()`, large `GdkAndroidJavaCache`, `JNINativeMethod` tables for context/surface/toplevel/clipboard.
- **Dependencies:** JNI (`JavaVM`, `JNIEnv`, refs), GLib/GIO (`GApplication`, `GHashTable`, memory mgmt), Android framework class names/signatures, backend modules (`surface`, `toplevel`, `clipboard`, `contentfile`, `utils`).
- **Integration role:** Foundational runtime glue every Android backend subsystem depends on (events, surfaces, drag/drop, clipboard, intents, file/content APIs).
- **Risks/study notes:** Huge manual JNI cache is brittle to Java signature drift; weak error handling for failed `FindClass/GetMethodID`; potential leak: `gdk_android_user_classloader` global ref is created but not released in `finalize`; lifecycle correctness depends on strict pairing of global refs and thread attach/detach.

## `sources/desktop/gtk/gdk/android/gdkandroidinit.h`
- **Purpose:** Public API surface for backend init/finalize.
- **Important symbols/config:** `gdk_android_initialize()`, `gdk_android_finalize()`, availability macro `GDK_AVAILABLE_IN_4_18`.
- **Dependencies:** JNI types and GDK headers.
- **Integration role:** Entry points used by runtime loader / Android app bootstrap.
- **Risks/study notes:** Minimal API; internal lifecycle constraints are not visible here.

## `sources/desktop/gtk/gdk/android/gdkandroidkeymap-private.h`
- **Purpose:** Private type declaration for Android `GdkKeymap` implementation.
- **Important symbols/config:** `GdkAndroidKeymap` type macros and `gdk_android_keymap_get_type()`.
- **Dependencies:** `gdkandroidsurface-private.h` + GObject type system.
- **Integration role:** Enables backend internals to instantiate/use Android keymap.
- **Risks/study notes:** No behavior here; all semantics live in `.c` and keysyms mapping header.

## `sources/desktop/gtk/gdk/android/gdkandroidkeymap.c`
- **Purpose:** Implements `GdkKeymap` behavior for Android keycodes.
- **Important symbols/config:** Overrides for `get_entries_for_keycode`, `lookup_key`, `translate_keyboard_state`, lock-state getters, modifier-state getter.
- **Dependencies:** `gdkandroidkeysyms-private.h` mappings, GDK keymap internals.
- **Integration role:** Converts Android hardware keycodes into GDK keyvals used by event pipeline.
- **Risks/study notes:** Mostly stubbed capabilities (bidi/locks/modifiers always false/0); likely bug: `if (*effective_group)` dereferences nullable pointer before checking; likely bug: `g_warn_if_fail (key->level > 1)` condition seems inverted.

## `sources/desktop/gtk/gdk/android/gdkandroidkeysyms-private.h`
- **Purpose:** Inline translation tables from Android `AKEYCODE_*` to GDK key symbols (normal + shifted).
- **Important symbols/config:** `gdk_android_keysyms_translate_keycode()`, `..._shifted()`.
- **Dependencies:** Android keycodes header and GDK keysyms.
- **Integration role:** Shared keycode-to-keyval mapping backend uses during key event processing/keymap queries.
- **Risks/study notes:** Hardcoded US-like shift mapping; comments flag uncertain mappings (`MEDIA_CLOSE`, `BREAK`, etc.); unsupported codes log warnings (can spam logs on unknown hardware).

## `sources/desktop/gtk/gdk/android/gdkandroidmonitor-private.h`
- **Purpose:** Private monitor lifecycle/update API for Android display backend.
- **Important symbols/config:** `gdk_android_monitor_new/update/add_toplevel/drop_toplevel`.
- **Dependencies:** `GdkDisplay`, `GdkMonitor` internals, Android monitor public type.
- **Integration role:** Lets toplevels drive monitor list membership and geometry changes.
- **Risks/study notes:** Counter-based membership requires balanced add/drop calls.

## `sources/desktop/gtk/gdk/android/gdkandroidmonitor.c`
- **Purpose:** Android `GdkMonitor` implementation with dynamic presence based on active toplevel count.
- **Important symbols/config:** `toplevel_counter`, `gdk_android_monitor_update()`, add/drop functions.
- **Dependencies:** `GListStore` monitor list in `GdkAndroidDisplay`, scale/geometry APIs.
- **Integration role:** Exposes monitor geometry/scale to GDK using current activity bounds/density.
- **Risks/study notes:** `drop_toplevel` pre-decrement can underflow if misused; geometry conversion divides by density (requires valid nonzero density).

## `sources/desktop/gtk/gdk/android/gdkandroidmonitor.h`
- **Purpose:** Public Android monitor type declaration.
- **Important symbols/config:** `GDK_TYPE_ANDROID_MONITOR`, `gdk_android_monitor_get_type()`.
- **Dependencies:** GDK public API.
- **Integration role:** Public ABI for monitor object exposure.
- **Risks/study notes:** Straightforward type header.

## `sources/desktop/gtk/gdk/android/gdkandroidpopup-private.h`
- **Purpose:** Private struct/class layout for Android popup surface.
- **Important symbols/config:** `did_initial_present`, `layout`, `popup_bounds`.
- **Dependencies:** `GdkAndroidSurface`, `GdkPopupLayout`.
- **Integration role:** Stores popup placement state for present/reposition.
- **Risks/study notes:** Ownership of `layout` must be maintained carefully (ref/unref in `.c`).

## `sources/desktop/gtk/gdk/android/gdkandroidpopup.c`
- **Purpose:** Implements `GdkPopup` on Android using child surfaces attached to toplevel view.
- **Important symbols/config:** `gdk_android_popup_present()`, anchor/position getters, property handling (`parent`, `autohide`), `reposition` override.
- **Dependencies:** Parent `GdkAndroidToplevel`, JNI methods (`push_popup`, `reposition`, `set_visibility`), GDK popup layout helper.
- **Integration role:** Positions/shows popups relative to parent surface and forwards geometry to Java side.
- **Risks/study notes:** Relies on parent activity/surface existence; parent-child list mutation is manual; first-create path vs existing-surface path diverges and must stay consistent.

## `sources/desktop/gtk/gdk/android/gdkandroidpopup.h`
- **Purpose:** Public Android popup type declaration.
- **Important symbols/config:** `GDK_TYPE_ANDROID_POPUP`, `gdk_android_popup_get_type()`.
- **Dependencies:** GDK public headers.
- **Integration role:** Exposes popup type to public API.
- **Risks/study notes:** Simple type wrapper.

## `sources/desktop/gtk/gdk/android/gdkandroidruntime.c`
- **Purpose:** Optional embedded runtime loader that starts GTK app `main()` from an Android Java runtime application.
- **Important symbols/config:** `JNI_OnLoad`, `_gdk_android_application_start_runtime`, log handlers, `GdkAndroidRuntimeData`, GTK thread entry, looper exit callback.
- **Dependencies:** GLib threads/main loop, `gmodule` for loading app shared library, Android `ALooper`, JNI, backend init/finalize.
- **Integration role:** Bridges Java `RuntimeApplication.startRuntime(String lib)` to native app startup and lifecycle management.
- **Risks/study notes:** Thread/lifecycle complexity (attach/detach, barriers, pipe/looper signaling); structured log handler treats `__android_log_print` return oddly (`rc==0` as handled); potential null-free bug path (`g_error_free(err)` after `g_module_symbol` failure where `err` may be `NULL`).

## `sources/desktop/gtk/gdk/android/gdkandroidseat-private.h`
- **Purpose:** Private Android seat definition and event-axis helper declarations.
- **Important symbols/config:** Logical devices, tool objects, `active_grab_view`, `normalize_range`, `create_axes_from_motion_event`, `consume_event`.
- **Dependencies:** Android input NDK types, GDK seat/surface internals.
- **Integration role:** Central input abstraction across pointer/touch/keyboard/stylus.
- **Risks/study notes:** JNI global ref in `active_grab_view` requires strict cleanup.

## `sources/desktop/gtk/gdk/android/gdkandroidseat.c`
- **Purpose:** Implements `GdkSeat` for Android, including grabs, logical devices, tool mapping, and axis normalization.
- **Important symbols/config:** `gdk_android_seat_grab/ungrab`, logical device creation, tool creation (`stylus/eraser/mouse`), axis extraction and normalization math, `gdk_android_seat_consume_event`.
- **Dependencies:** `GdkAndroidDevice`, toplevel Java view methods for grab routing, Android motion APIs, GDK private event queue.
- **Integration role:** Routes Android input into GDK event system with device/tool semantics.
- **Risks/study notes:** Division by zero risk in normalization when motion range `max==min`; grab failure rollback is partial but reasonable; finalize assumes tool/device objects exist.

## `sources/desktop/gtk/gdk/android/gdkandroidseat.h`
- **Purpose:** Public Android seat type declaration.
- **Important symbols/config:** `GDK_TYPE_ANDROID_SEAT`, `gdk_android_seat_get_type()`.
- **Dependencies:** GDK public API.
- **Integration role:** Public type exposure.
- **Risks/study notes:** No behavior; private helpers are elsewhere.

## `sources/desktop/gtk/gdk/android/gdkandroidsurface-private.h`
- **Purpose:** Private base surface contract for Android backend and JNI callback declarations.
- **Important symbols/config:** JNI callback prototypes (`bind_native`, `on_layout_*`, input events, visibility), `GdkAndroidSurfaceConfiguration`, core fields (`surface`, `native`, `delayed_map`, `active_drop`), class hooks (`on_layout`, `reposition`).
- **Dependencies:** `ANativeWindow`, JNI, `GdkSurface` internals.
- **Integration role:** Shared base for toplevel/popup surfaces and Java↔native event bridge.
- **Risks/study notes:** Multi-threaded state (`native_lock`, delayed mapping) is sensitive to ordering.

## `sources/desktop/gtk/gdk/android/gdkandroidsurface.c`
- **Purpose:** Core Android `GdkSurface` implementation: lifecycle, JNI callbacks, visibility synchronization, native window binding, frame timing, input region transfer.
- **Important symbols/config:** `_gdk_android_surface_*` JNI entrypoints, `gdk_android_surface_eventloop_idle` barrier choreography, `gdk_android_surface_handle_map`, class overrides (`hide/get_geometry/set_input_region/destroy/get_scale`).
- **Dependencies:** Display surface registry hash table, Java cache methods, choreographer source, GL context native window binding, DND/events subsystems.
- **Integration role:** Main backend surface engine connecting Java `SurfaceView` events with GDK mapping, sizing, redraw, and input behavior.
- **Risks/study notes:** Complex cross-thread synchronization with stack-allocated barrier data passed to idle callback (safe only due to explicit waits); visibility/mapping hacks indicate known lifecycle edge cases (popup destroy/unrealize race); recursive child surface ref dropping is manual and fragile.

## `sources/desktop/gtk/gdk/android/gdkandroidsurface.h`
- **Purpose:** Public Android surface type declaration/macros.
- **Important symbols/config:** `GDK_TYPE_ANDROID_SURFACE`, class/instance macros, `gdk_android_surface_get_type()`.
- **Dependencies:** GDK public API + GObject type macros.
- **Integration role:** Public type used by backend-specific consumers.
- **Risks/study notes:** Standard header; no logic.

## `sources/desktop/gtk/gdk/android/gdkandroidtoplevel-private.h`
- **Purpose:** Private Android toplevel declaration and JNI callback prototypes.
- **Important symbols/config:** Fields for `monitor`, `intent`, `activity`, `layout`, `title`, async activity request table/counter; callbacks for configuration/state/back/destroy/result.
- **Dependencies:** Toplevel/surface private APIs, monitor private API, JNI.
- **Integration role:** Defines state machine for Activity-backed windows.
- **Risks/study notes:** Async activity request map ownership and cancellation semantics are nontrivial.

## `sources/desktop/gtk/gdk/android/gdkandroidtoplevel.c`
- **Purpose:** Implements `GdkToplevel` on Android as Activity-backed surfaces with async activity-launch APIs.
- **Important symbols/config:** Native bind/state callbacks, present/minimize/focus, property plumbing, monitor updates on layout, window title/config updates, async `launch_activity_for_result`.
- **Dependencies:** Android activity/intent JNI methods, display configuration/night-mode, clipboard sync on focus, monitor subsystem.
- **Integration role:** High-level window management layer for Android backend (creation, visibility, state, parent/transient relationships, activity interop).
- **Risks/study notes:** Many no-op features (`begin_move/resize`, icon/decorated/deletable semantics fixed); request-code counter monotonic with no wrap handling; cancel path calls `finish_activity`; mixed lifecycle between GDK destroy and Android activity recreation remains delicate.

## `sources/desktop/gtk/gdk/android/gdkandroidtoplevel.h`
- **Purpose:** Public toplevel type + Android-specific activity interop APIs.
- **Important symbols/config:** `gdk_android_toplevel_get_activity()`, `launch_activity()`, async launch-for-result APIs.
- **Dependencies:** GDK + JNI/GIO async types.
- **Integration role:** Public extension points for apps needing direct Android activity/intents integration.
- **Risks/study notes:** Returns JNI local refs; callers must respect JNI local lifetime rules.

## `sources/desktop/gtk/gdk/android/gdkandroidutils-private.h`
- **Purpose:** Private utility API for JNI/GLib bridging and error handling.
- **Important symbols/config:** UTF8↔Java string converters, color/rect conversion, runnable scheduling on main loop, `gdk_android_check_exception`, error quark/enums.
- **Dependencies:** JNI, GDK, GLib error system.
- **Integration role:** Shared helpers used across backend subsystems.
- **Risks/study notes:** Exception conversion relies on initialized Java cache (`j_throwable`, conversion exception class).

## `sources/desktop/gtk/gdk/android/gdkandroidutils.c`
- **Purpose:** Implements utility helpers for main-thread dispatch, type conversions, and Java exception propagation into `GError`.
- **Important symbols/config:** `_gdk_android_glib_context_run_on_main`, `gdk_android_utils_color_to_android`, `gdk_android_utils_rect_to_gdk`, `gdk_android_utf8[n]_to_java`, `gdk_android_java_to_utf8`, `gdk_android_check_exception`.
- **Dependencies:** GLib main loop (`g_idle_add_full`), JNI local/global ref APIs, Unicode conversion helpers.
- **Integration role:** Foundational helper library used by runtime/init/toplevel/surface/event code.
- **Risks/study notes:** `gdk_android_java_to_utf8()` assumes non-NULL `jstring`; exception path may set Java exception and still return pointer state depending on conversion result.

## `sources/desktop/gtk/gdk/android/meson.build`
- **Purpose:** Build wiring for Android backend static library and optional runtime component.
- **Important symbols/config:** `gdk_android_sources`, `gdk_android_public_headers`, NDK header check (`jni.h`), Android libs (`android`, `jnigraphics`, `nativewindow`), option-gated `gdkandroidruntime.c` + `log`.
- **Dependencies:** Meson options (`android-runtime`), compiler header/library discovery, core `gdk_deps`.
- **Integration role:** Controls which backend units compile and what becomes installed public API.
- **Risks/study notes:** Runtime support is optional; missing NDK headers hard-fail configuration; static library means linkage responsibility is upstream build target.

