# Research: sources/desktop/gtk/gdk/android/glue/java/org/gtk/android/RuntimeApplication.java

Source group: `group-010465-713db23135e8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gdk/android/glue/java/org/gtk/android/ClipboardProvider.java`

- **Purpose**: Android clipboard/drag-and-drop glue types used by GTK’s Android backend, including listener callbacks and drag shadow helpers.
- **Important symbols/config**:
  - `ClipboardChangeListener` bridges `OnPrimaryClipChangedListener` to native via `notifyClipboardChange()` on GTK main context.
  - `ClipboardBitmapDragShadow` draws bitmap drag preview; `vflip()` compensates GL vertical flip.
  - `ClipboardEmptyDragShadow` allocates large initial drag surface and `(0,0)` hotspot due to Android drag-shadow sizing behavior.
  - `InternalClipdata` creates sentinel `ClipData` with `gobject://internal`.
  - `NativeDragIdentifier` wraps native pointer/id for drag lifecycle correlation.
- **Dependencies**: Android `ClipboardManager`, `ClipData`, `View.DragShadowBuilder`, graphics APIs; `GlibContext.runOnMain`; JNI native methods.
- **Integration role**: Shared helper container for `ToplevelActivity.Surface` DND flow and clipboard change notifications routed back to native GTK/GDK.
- **Risks**:
  - JNI pointer lifecycle (`long nativePtr/nativeIdentifier`) must stay valid.
  - Workaround comments indicate platform behavior assumptions may break across Android versions.
  - Potential bitmap memory pressure if large drag images are used.
- **Study notes**: Confirm where `InternalClipdata` is checked on native side and how `notifyDNDStartFailed` handles failures.

## `sources/desktop/gtk/gdk/android/glue/java/org/gtk/android/GlibContext.java`

- **Purpose**: Thread-bridging utility between Android/UI thread and GTK/GLib main thread.
- **Important symbols/config**:
  - `@GtkThread` annotation marks methods expected on GTK thread.
  - `runOnMain(Runnable)` is native bridge primitive.
  - `blockForMain(Supplier<T>/Runnable)` synchronously waits via `CountDownLatch` + `AtomicReference`.
- **Dependencies**: JNI implementation of `runOnMain`; Java concurrency primitives; `@UiThread` annotation.
- **Integration role**: Core synchronization primitive used across activity, IME, input, DND, and lifecycle callbacks.
- **Risks**:
  - Blocking calls can deadlock if invoked from wrong thread or if main-loop dispatch stalls.
  - Interrupted wait escalates to runtime exception.
- **Study notes**: High-value to inspect native `runOnMain` implementation and reentrancy behavior.

## `sources/desktop/gtk/gdk/android/glue/java/org/gtk/android/ImContext.java`

- **Purpose**: JNI-backed IME adapter translating Android `InputConnection` events to GTK input method context operations.
- **Important symbols/config**:
  - Native API: `getInputType`, `getSurrounding`, `deleteSurrounding`, `getPreedit`, `updatePreedit`, `commit`.
  - `SurroundingRetVal` carries surrounding text and selection indexes.
  - `reset(View)` calls `InputMethodManager.restartInput`.
  - `ImeConnection` overrides composing/commit/delete behavior.
- **Dependencies**: Android input APIs (`BaseInputConnection`, `InputMethodManager`, `Selection`, `KeyEvent`); `GlibContext.blockForMain`; `Logger`.
- **Integration role**: Bound from `ToplevelActivity.Surface.onCreateInputConnection`; mediates editor state and commit/preedit synchronization with native side.
- **Risks**:
  - Frequent synchronous `blockForMain` in IME callbacks may hurt latency.
  - `deleteSurroundingText` workaround (looped DEL key events) may produce device-specific side effects.
  - Logging every IME event can be noisy/perf-impacting in production.
- **Study notes**: `outAttrs.inputType` is currently forced to `TYPE_NULL` in caller; check whether native `getInputType()` is intentionally disabled.

## `sources/desktop/gtk/gdk/android/glue/java/org/gtk/android/RuntimeApplication.java`

- **Purpose**: Application bootstrap for GTK-on-Android runtime.
- **Important symbols/config**:
  - Static `System.loadLibrary("gtk-4")`.
  - `onCreate()` writes packaged resources to app files dir, then calls native `startRuntime(...)`.
  - Manifest metadata key `gtk.android.lib_name` (`LIBNAME_KEY`) resolved via `getApplicationLibrary()`.
- **Dependencies**: Android `Application`, `PackageManager` metadata APIs; `SystemFilesystem`; JNI `startRuntime`.
- **Integration role**: Earliest Java entrypoint that initializes native runtime and passes mapped app library filename.
- **Risks**:
  - Missing/incorrect manifest meta-data causes runtime failure.
  - Startup ordering depends on successful resource extraction and library load.
- **Study notes**: Verify expected manifest snippet and whether `startRuntime` assumes extraction already completed.

## `sources/desktop/gtk/gdk/android/glue/java/org/gtk/android/SystemFilesystem.java`

- **Purpose**: Copies assets into app internal filesystem when fingerprint mismatch (or missing prior state).
- **Important symbols/config**:
  - Fingerprint file name `afpr`, fixed `fprSize=128`.
  - `writeResources()` compares `assets/afpr` vs `<filesDir>/afpr`; on mismatch/error runs full copy.
  - Recursive helpers: `cleanDirectory`, `copyFromAssets`, `copyStream`.
- **Dependencies**: Android `Context` assets/files APIs; Java I/O; `Build.VERSION.SDK_INT` branch for `InputStream.transferTo`.
- **Integration role**: Called during app startup (`RuntimeApplication.onCreate`) to ensure native runtime-visible file tree mirrors packaged assets.
- **Risks**:
  - `cleanDirectory` deletes entire files dir tree recursively; dangerous if non-asset app data is colocated.
  - `copyStream` pre-33 loop writes before first read (`count` starts `0`), unusual pattern; likely works but is fragile/readability-poor.
  - Fingerprint fixed-size read doesn’t validate full-length reads.
- **Study notes**: Confirm files dir ownership assumptions and whether runtime stores mutable data elsewhere.

## `sources/desktop/gtk/gdk/android/glue/java/org/gtk/android/ToplevelActivity.java`

- **Purpose**: Main Android `Activity` hosting GTK toplevel surfaces, input routing, DND, IME, window state, and lifecycle bridging.
- **Important symbols/config**:
  - `toplevelIdentifierKey` for restoring native window identity.
  - `GdkContext` native calls: `_set_latest_activity`, `activate`, `open`.
  - Nested `ToplevelView` and `Surface` manage multiple `SurfaceView` children (toplevel + popups), layout with insets, grabs, and event dispatch.
  - Extensive native callbacks: bind/attach/layout/detach/input/drag/state/config/back/destroy/activity-result.
  - API-level branches for back handling (`OnBackInvokedCallback` on API 33+), density retrieval, fullscreen bars behavior.
- **Dependencies**: Broad Android UI stack (`SurfaceView`, `WindowInsetsController`, IME, pointer icons, drag/drop, lifecycle); `GlibContext`; `ImContext`; `ClipboardProvider`.
- **Integration role**: Central Java-side orchestrator between Android framework events and native GTK/GDK window/input model.
- **Risks**:
  - Heavy JNI crossing and mixed async/sync dispatch (`runOnMain` vs `blockForMain`) increase deadlock/ordering risk.
  - Event/object identity assumptions (`System.identityHashCode(event)`) rely on native correlation discipline.
  - Comments note Android quirks (drag shadow resizing, back key with IME), indicating behavior fragility across OEMs/versions.
  - Potential race surfaces around queued IME show/hide state and UI-thread sequencing.
- **Study notes**: Priority deep-dive areas are lifecycle ordering (`surfaceCreated/surfaceChanged`), restoration via `nativeIdentifier`, and popup/grabbed-surface input semantics.

