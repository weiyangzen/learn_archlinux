# Research: sources/desktop/gtk/gdk/android/gdkandroidchoreographersource-private.h

Source group: `group-010463-103fa41debf2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/gtk/gdk/android/gdkandroid.h`
- **Purpose:** Public Android backend umbrella header for GDK; central include point for Android-specific APIs.
- **Important symbols/config:** `__GDKANDROID_H_INSIDE__` guard gates direct inclusion of subheaders.
- **Dependencies:** Pulls in init/display/device/seat/monitor/surface/toplevel/popup/content-file headers.
- **Integration role:** Defines the backend’s public surface area and include ordering contract.
- **Risks/study notes:** Keep subheader list synchronized with exported backend API; missing includes here can silently hide features from users.

### FILE: `sources/desktop/gtk/gdk/android/gdkandroidcairocontext-private.h`
- **Purpose:** Private type declaration for Android `GdkCairoContext` subclass.
- **Important symbols/config:** `GDK_TYPE_ANDROID_CAIRO_CONTEXT`, cast/is macros, `gdk_android_cairo_context_get_type()`.
- **Dependencies:** `gdkcairocontextprivate.h` and GLib type system.
- **Integration role:** Lets display class set `cairo_context_type` to Android implementation.
- **Risks/study notes:** Private ABI only; safe place for backend-internal extension.

### FILE: `sources/desktop/gtk/gdk/android/gdkandroidcairocontext.c`
- **Purpose:** Software rendering path for Android surfaces and drag-shadow surfaces.
- **Important symbols/config:** `GdkAndroidCairoContext` holds either `ANativeWindow` lock state or drag `jintArray`; hooks `begin_frame/end_frame/empty_frame`.
- **Dependencies:** Cairo, Android NDK window/bitmap APIs, JNI, `gdk_memory_convert`, Android surface/DnD internals.
- **Integration role:** Converts Cairo image data into Android buffer memory for normal surfaces, and into Java bitmap drag shadows for DnD.
- **Risks:**
  - Assumes native buffer format `AHARDWAREBUFFER_FORMAT_R8G8B8A8_UNORM` with `g_assert` (hard fail if mismatch).
  - Premultiplied format uncertainty is called out in TODO; can produce color/alpha artifacts.
  - Complex JNI/global-ref lifecycle around drag buffer is fragile.
- **Study notes:** Frame lifecycle is split by surface type; empty frame uses Java `SurfaceHolder` lock/unlock to force post without draw.

### FILE: `sources/desktop/gtk/gdk/android/gdkandroidchoreographersource-private.h`
- **Purpose:** Private API for a vsync-driven `GSource` wrapper around Android `AChoreographer`.
- **Important symbols/config:** `gdk_android_choreographer_source_new/pause/unpause/get_presentation_time`.
- **Dependencies:** GLib `GSource`, `GMainContext`.
- **Integration role:** Display-level timing source (one per display) to trigger frame phases.
- **Risks/study notes:** Explicitly starts paused; callers must unpause when surfaces become visible.

### FILE: `sources/desktop/gtk/gdk/android/gdkandroidchoreographersource.c`
- **Purpose:** Implements cross-thread bridge from Android UI-thread vsync callbacks to GTK main loop dispatch.
- **Important symbols/config:** Atomic `needs_dispatch`, `paused`, `presentation_time`; callback repost loop via `AChoreographer_postFrameCallback64`.
- **Dependencies:** Android choreographer API, GLib atomics/main context wakeup.
- **Integration role:** Powers frame-clock paint requests in display code.
- **Risks:**
  - `presentation_time` write/read is non-atomic on 32-bit despite comment assumptions.
  - Callback self-repost strategy can race pause/unpause edges (though guarded by atomic paused checks).
- **Study notes:** Design mirrors macOS display-link source behavior (single pending dispatch).

### FILE: `sources/desktop/gtk/gdk/android/gdkandroidclipboard-private.h`
- **Purpose:** Private clipboard backend contract plus JNI callback entrypoint.
- **Important symbols/config:** `GdkAndroidClipboard` stores `manager`, `listener`, `cancellable`; async conversion/read helper APIs.
- **Dependencies:** GDK clipboard internals, JNI.
- **Integration role:** Shared utility surface used by clipboard and DnD paths.
- **Risks/study notes:** Contains explicit platform caveat: Android clipboard listener is unreliable, so format refresh is focus-driven.

### FILE: `sources/desktop/gtk/gdk/android/gdkandroidclipboard.c`
- **Purpose:** Android clipboard backend implementation for claim/read/update + provider-to-`ClipData` conversion.
- **Important symbols/config:** 
  - `gdk_android_clipboard_provider_write_or_serialize_async()` fallback strategy between direct MIME write and value serialization.
  - `GdkAndroidClipboardWriteMgr` batches async extraction for text/html/uri-list.
  - `gdk_android_clipdata_read_async()` decodes Java `ClipData` into `GInputStream`.
- **Dependencies:** GTask/GIO streams, GDK content provider/serializer APIs, JNI helpers, content-file wrappers.
- **Integration role:** Bridges GTK content formats and Android `ClipboardManager` data model; reused by DnD read path.
- **Risks:**
  - `gdk_android_clipboard_clipdata_from_provider_finish()` deletes `NULL` global ref instead of `global` (likely leak/bug).
  - MIME handling uses `NewStringUTF`/`GetStringUTFChars` comments noting high-codepoint issues.
  - In `clipdata_from_provider_async`, when `n_mimes > 0` but no supported MIME selected, task may never complete.
- **Study notes:** Remote-format refresh (`gdk_android_clipboard_update_remote_formats`) is central to platform behavior correctness.

### FILE: `sources/desktop/gtk/gdk/android/gdkandroidcontentfile-private.h`
- **Purpose:** Private helpers/types for Android `content://` file integration.
- **Important symbols/config:** Exception mapping helper, JNI-backed `GFileInputStream`/`GFileOutputStream` wrapper type APIs.
- **Dependencies:** Public `gdkandroidcontentfile.h`, JNI, GIO stream types.
- **Integration role:** Internal bridge layer used by clipboard URI reads and GFile interface implementation.
- **Risks/study notes:** Stream wrappers rely on correct JNI thread attachment behavior.

### FILE: `sources/desktop/gtk/gdk/android/gdkandroidcontentfile.c`
- **Purpose:** Full GIO `GFile` adapter for Android SAF/DocumentProvider `content://` URIs, plus Java stream wrappers and directory enumerator.
- **Important symbols/config:**
  - `gdk_android_content_file_has_exception()` maps Java exceptions to `G_IO_ERROR`.
  - `GdkAndroidJavaFileInputStream` / `GdkAndroidJavaFileOutputStream` wrappers implement read/write/seek/tell/truncate.
  - `GdkAndroidContentFile` stores `context`, `uri`, optional unresolved `child_name`.
  - `gdk_android_content_file_make_valid()` resolves deferred child paths by querying parent children.
- **Dependencies:** JNI cache (`gdkandroidinit-private.h`), GIO `GFile` iface, Android DocumentsContract/ContentResolver APIs.
- **Integration role:** Enables GTK/GIO file operations over SAF documents (read/write/create/query/enumerate/copy subset).
- **Risks:**
  - Multiple type-cast mistakes (output finalize/wrap functions cast to input-stream struct types).
  - Several unsupported stubs (`move`, monitor) and platform capability assumptions (`can_seek`, `can_truncate`, always readable).
  - Potential API misuse/bugs: copy overwrite path appears to replace source (`g_file_replace(file, ...)`) instead of destination.
  - UTF assumptions noted in comments can break non-ASCII MIME/paths in edge cases.
- **Study notes:** Key design is “lazy child resolution” (`child_name` non-NULL means target unresolved until first operation).

### FILE: `sources/desktop/gtk/gdk/android/gdkandroidcontentfile.h`
- **Purpose:** Public API for Android `GFile` wrapper object.
- **Important symbols/config:** `GdkAndroidContentFile` type, `from_uri()`, `get_uri_object()`, guarded inclusion via `__GDKANDROID_H_INSIDE__`.
- **Dependencies:** GDK + JNI types.
- **Integration role:** Public entry point for apps/backend code needing direct `content://` interop.
- **Risks/study notes:** API availability tagged (`4.18`); object primarily meaningful on Android backend.

### FILE: `sources/desktop/gtk/gdk/android/gdkandroiddevice-private.h`
- **Purpose:** Private device state extension for Android pointer/keyboard devices.
- **Important symbols/config:** Tracks `button_state`, last modifiers/surface/coords; helper functions for surface/focus transitions.
- **Dependencies:** `gdkdeviceprivate.h`, Android init and surface internals.
- **Integration role:** Shared mutable state used by event translation pipeline.
- **Risks/study notes:** Weak-pointer tracking means callers must honor lifetime ordering.

### FILE: `sources/desktop/gtk/gdk/android/gdkandroiddevice.c`
- **Purpose:** Implements Android `GdkDevice` behavior (cursor updates, grab/ungrab, surface hit position, focus/crossing helpers).
- **Important symbols/config:** `set_surface_cursor` supports named Android pointer icons and bitmap cursors; `maybe_update_surface` emits enter/leave; keyboard focus updater emits focus events.
- **Dependencies:** JNI, texture downloader, seat/event internals.
- **Integration role:** Converts backend device state into GDK event model and cursor operations.
- **Risks:**
  - Recursive fallback in cursor set can loop if cursor fallback chain is pathological.
  - Grab implementation is mostly no-op; may diverge from expected desktop semantics.
- **Study notes:** Pointer crossing suppressed while buttons pressed (`button_state != 0`) to avoid spurious leave/enter during drags.

### FILE: `sources/desktop/gtk/gdk/android/gdkandroiddevice.h`
- **Purpose:** Public Android device type declaration.
- **Important symbols/config:** Type macros and `get_type()`.
- **Dependencies:** GDK core headers.
- **Integration role:** Public RTTI exposure for backend-specific type checks.
- **Risks/study notes:** Minimal surface; behavior defined in base class and private impl.

### FILE: `sources/desktop/gtk/gdk/android/gdkandroiddisplay-private.h`
- **Purpose:** Private display struct and backend helper declarations.
- **Important symbols/config:** Surface hash + lock, monitor list, seat/keymap, drags table, night/accent state, choreographer source, `visible_surfaces`.
- **Dependencies:** `gdkdisplayprivate.h`, seat/private display headers.
- **Integration role:** Central shared state for Android backend subsystems.
- **Risks/study notes:** Multiple mutable collections imply strict threading/lock discipline (surface table protected; others largely main-thread).

### FILE: `sources/desktop/gtk/gdk/android/gdkandroiddisplay.c`
- **Purpose:** Core Android `GdkDisplay` implementation (lifecycle, settings, seats/monitors/clipboard, EGL init, vsync hookup).
- **Important symbols/config:**
  - `GdkAndroidDisplayNightMode` enum type registration.
  - Display class sets Android toplevel/popup/cairo/gl context types.
  - `gdk_android_display_update_configuration()` updates night mode + accent color and emits property/setting notifications.
  - Singleton-like open (`_gdk_android_display_open`) with one global instance.
- **Dependencies:** many backend modules; EGL via epoxy; GTK enum for color-scheme setting.
- **Integration role:** Root object that wires rendering, input, clipboard, GL, and configuration notifications.
- **Risks:**
  - `get_next_serial()` always returns 0 (could impact consumers expecting monotonic serials).
  - `gdk_android_display_add_surface()` hash insert key is `surface` pointer while lookup uses identifier cast; keying looks inconsistent and merits verification.
  - Vsync source exists but pause/unpause against `visible_surfaces` is not shown here.
- **Study notes:** Settings exposed via `get_setting()` include dark-theme and color-scheme, enabling GTK theming reactions.

### FILE: `sources/desktop/gtk/gdk/android/gdkandroiddisplay.h`
- **Purpose:** Public Android display API and enums.
- **Important symbols/config:** Night-mode enum/type, `gdk_android_display_get_env`, night/accent getters, `get_egl_display`.
- **Dependencies:** GDK public API.
- **Integration role:** Backend-specific extension points for apps/libraries.
- **Risks/study notes:** Availability tags (`4.18`, `4.24`) indicate evolving API surface.

### FILE: `sources/desktop/gtk/gdk/android/gdkandroiddnd-private.h`
- **Purpose:** Private DnD type declarations and handler entrypoints.
- **Important symbols/config:** `GdkAndroidDragSurface`, `GdkAndroidDrag`, `GdkAndroidDrop` fields include Java drop ref and action bookkeeping.
- **Dependencies:** GDK drag/drop/surface internals, JNI, display type.
- **Integration role:** Contracts between surface event handlers and DnD backend logic.
- **Risks/study notes:** Drop lifecycle state (`drop_finished`, `commited_action`) is timing-sensitive.

### FILE: `sources/desktop/gtk/gdk/android/gdkandroiddnd.c`
- **Purpose:** Implements Android drag source/drag surface/drop target behavior and event-state bridging.
- **Important symbols/config:**
  - Drag surface uses idle frame clock; `present` updates size and invalidates.
  - Drag begin serializes provider into `ClipData`, then starts Java DnD with native identifier.
  - Drop handling maps Android drag actions into GDK enter/motion/drop/leave/finish flow.
- **Dependencies:** Clipboard conversion helpers, display/surface internals, JNI drag event APIs.
- **Integration role:** Connects GTK DnD abstractions with Android view drag-and-drop APIs.
- **Risks:**
  - `action_drop` path spins `g_main_context_iteration(NULL, FALSE)` until completion; potential reentrancy/starvation hazards.
  - Native-ID hash table ownership/lifecycle can leak or stale-reference if start/end callbacks mismatch.
- **Study notes:** Local drags are tracked in display `drags` table via pointer-derived IDs.

### FILE: `sources/desktop/gtk/gdk/android/gdkandroidevents-private.h`
- **Purpose:** Private event translation entrypoints for motion and key events.
- **Important symbols/config:** `gdk_android_events_handle_motion_event`, `..._handle_key_event`.
- **Dependencies:** Android surface private type + JNI objects.
- **Integration role:** Called by Java/native glue to feed input into GDK event system.
- **Risks/study notes:** Thin API; most complexity lives in `.c`.

### FILE: `sources/desktop/gtk/gdk/android/gdkandroidevents.c`
- **Purpose:** Translates Android input events (`AInputEvent`) into GDK touch/mouse/stylus/scroll/pad/key events.
- **Important symbols/config:**
  - Modifier/button mapping helpers (`meta_to_gdk`, `buttons_to_gdkmods`).
  - Touch sequence generation from down-time + event id + pointer id hash.
  - Pointer/tool-specific paths for button, motion, scroll, stylus side buttons.
  - Key translation via backend keymap and `gdk_keymap_translate_keyboard_state`.
- **Dependencies:** Android input NDK APIs, seat/device/display internals, GDK private event constructors.
- **Integration role:** Primary input normalization layer for backend correctness.
- **Risks:**
  - Comment indicates possible confusion around Android key action constants (`AKEY_STATE_*` usage).
  - Hash-based touch sequence IDs can collide theoretically; acceptable but worth awareness.
  - Some event classes intentionally unhandled or partially handled (hover enter/exit, back/forward buttons).
- **Study notes:** Also updates keyboard focus opportunistically on motion for toplevel/autohide surfaces.

### FILE: `sources/desktop/gtk/gdk/android/gdkandroidglcontext-private.h`
- **Purpose:** Private type declaration for Android `GdkGLContext` subclass.
- **Important symbols/config:** Type/getter macros and `get_type`.
- **Dependencies:** GDK public headers.
- **Integration role:** Enables display to instantiate Android EGL-backed GL contexts.
- **Risks/study notes:** No extra fields; behavior is in implementation.

### FILE: `sources/desktop/gtk/gdk/android/gdkandroidglcontext.c`
- **Purpose:** Android EGL GL context integration and draw-context hooks.
- **Important symbols/config:**
  - Rejects GL on drag surfaces.
  - `surface_attach/surface_resized/surface_detach` map to `gdk_gl_context_set_egl_native_window`.
  - `backend_type = GDK_GL_EGL`; exposes `gdk_android_display_get_egl_display`.
- **Dependencies:** GDK GL internals, Android surface private, EGL via epoxy.
- **Integration role:** Hardware rendering path for normal Android surfaces.
- **Risks:**
  - Assumes native window availability managed elsewhere; attach/resized called with stale/null native would fail later.
  - `empty_frame` is a no-op; if callers rely on side effects, behavior differs from Cairo path.
- **Study notes:** Explicitly handles Android cases where resize/fullscreen does not trigger full surface recreate.

### FILE: `sources/desktop/gtk/gdk/android/gdkandroidinit-private.h`
- **Purpose:** Central private initialization contract for Android backend JNI integration.
- **Important symbols/config:** Massive `GdkAndroidJavaCache` with cached classes/methods/fields/constants across activity/surface/clipboard/intent/input/uri/IO APIs; thread guard API (`gdk_android_get_thread_env`, detach).
- **Dependencies:** `gdkandroidinit.h`, JNI, backend-wide helpers.
- **Integration role:** Foundational registry used by almost every Android backend module to avoid repeated class/method lookups.
- **Risks:**
  - Very high coupling; cache mismatches to Java side signatures will break broad runtime behavior.
  - Thread attachment/detachment correctness is critical for JNI safety.
- **Study notes:** This file is the best map of all Java interop touchpoints; changes here require coordinated updates in Java glue code and all callers.

