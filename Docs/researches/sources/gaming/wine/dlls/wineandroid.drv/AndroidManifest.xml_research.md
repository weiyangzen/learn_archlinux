# Research: sources/gaming/wine/dlls/wineandroid.drv/AndroidManifest.xml

Source group: `group-019720-91f73ad76551`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/wineandroid.drv/.gitattributes`
- Purpose: Git diff tuning for Java sources in this module.
- Important symbols/configuration: `*.java diff=java` enables Java-aware diff driver.
- Dependencies: Relies on repo/user Git config having a `java` diff driver behavior.
- Integration role: Improves review quality for `WineActivity.java` changes.
- Risks: Minimal runtime risk; only tooling behavior changes.
- Study notes: Useful when auditing large Java refactors in this driver.

## FILE: `sources/gaming/wine/dlls/wineandroid.drv/AndroidManifest.xml`
- Purpose: Android app manifest for Wine Android launcher activity.
- Important symbols/configuration: Package `org.winehq.wine`; permissions (`INTERNET`, `ACCESS_NETWORK_STATE`, `RECORD_AUDIO`, `WRITE_EXTERNAL_STORAGE`); `WineActivity` is `MAIN/LAUNCHER`, `singleInstance`, `sensorLandscape`, broad `configChanges`.
- Dependencies: Android framework manifest processing; resource refs (`@drawable/wine`).
- Integration role: Defines app entrypoint and lifecycle/configuration contract expected by native Wine bridge.
- Risks: `WRITE_EXTERNAL_STORAGE` is sensitive/deprecated on newer Android models; fixed landscape and `singleInstance` can affect UX/task behavior.
- Study notes: Compare permissions/orientation against current Wine Android runtime needs before modern SDK target bumps.

## FILE: `sources/gaming/wine/dlls/wineandroid.drv/Makefile.in`
- Purpose: Wine build-system definition for `wineandroid.drv` and Unix side library.
- Important symbols/configuration: `MODULE=wineandroid.drv`, `UNIXLIB=wineandroid.so`, `IMPORTS=ntoskrnl`, `UNIX_LIBS=-lwin32u $(PTHREAD_LIBS)`, source list, `EXTRA_TARGETS=wine-debug.apk`.
- Dependencies: Wine build infrastructure, pthreads, `win32u`, Gradle template/source files.
- Integration role: Connects C/Java/assets into the driver build and debug APK generation path.
- Risks: Build/link breakage if source list or Unix libs diverge from actual code use.
- Study notes: This is the top-level inventory for module composition and packaging outputs.

## FILE: `sources/gaming/wine/dlls/wineandroid.drv/WineActivity.java`
- Purpose: Java-side Android activity hosting Wine UI and bridging JNI calls/events/surfaces to native driver.
- Important symbols/configuration: Native methods (`wine_init`, `wine_looper_init`, `wine_surface_changed`, `wine_motion_event`, `wine_keyboard_event`); asset extraction/checksum logic; environment setup (`WINEPREFIX`, `LD_LIBRARY_PATH`, locale, optional `WINEDEBUG`); window model (`WineWindow`, `WineWindowGroup`, `WineView`, `TopView`); UI-thread dispatch via `postToUiThread`.
- Dependencies: Android UI/input/surface APIs (`TextureView`, `SurfaceTexture`, `PointerIcon`), JNI native implementation in C files, app assets (`files.sum`, binaries/libs).
- Integration role: Main runtime coordinator between Android app lifecycle and Wine’s user driver/device IOCTL backend.
- Risks: Complex cross-thread ordering (UI/native/bootstrap); asset sync mistakes can cause stale binaries; ABI detection failure aborts startup; input de-dup behavior is device-specific.
- Study notes: Focus on call chain `loadWine -> wine_init`, and on Java callbacks exposed to native (`createWindow`, `windowPosChanged`, `setCursor`, `obtainLooper`) for correctness.

## FILE: `sources/gaming/wine/dlls/wineandroid.drv/android.h`
- Purpose: Central shared header for Android Wine driver C side.
- Important symbols/configuration: Dynamic function pointers (`p__android_log_print`, `pANativeWindow_fromSurface`, AHardwareBuffer/ALooper symbols); pseudo-device APIs (`create_ioctl_window`, `ioctl_*`); USER driver exports; JNI entry points; `event_type`/`event_data` union protocol; global state (`java_vm`, `java_object`, display globals).
- Dependencies: JNI, Android NDK headers, Wine internal headers (`ntuser`, `gdi_driver`, `unixlib`).
- Integration role: Contract surface across `init.c`, `device.c`, `window.c`, `keyboard.c`, `opengl.c`.
- Risks: ABI drift or signature mismatch across modules; shared globals require careful synchronization.
- Study notes: Treat as the driver’s interface map; most cross-file coupling is declared here.

## FILE: `sources/gaming/wine/dlls/wineandroid.drv/android_native.h`
- Purpose: Local copy of selected Android native window structs/enums to avoid full Android source dependency.
- Important symbols/configuration: `ANativeWindow` struct layout, `native_window_query/perform/api` enums, pixel formats, magic constant.
- Dependencies: Assumes binary compatibility with platform `libandroid`.
- Integration role: Enables custom ANativeWindow wrapper implementation in `device.c`.
- Risks: High if Android internal struct/layout/API semantics change; this file explicitly acknowledges that risk.
- Study notes: Version-sensitivity hotspot; validate against target NDK/platform when updating API levels.

## FILE: `sources/gaming/wine/dlls/wineandroid.drv/build.gradle.in`
- Purpose: Gradle template for building Wine Android APK.
- Important symbols/configuration: Requires Gradle `9.4.0+`; Android Gradle plugin `9.1.0`; `compileSdkVersion 36`, `minSdkVersion 26`, `targetSdkVersion 28`; custom tasks for icon generation (`rsvg-convert`) and asset checksums (`sha256sum`); output naming `wine-${variant.name}.apk`; Java 8 compatibility.
- Dependencies: Android build tools, `rsvg-convert`, shell utilities (`find`, `sha256sum`, `sed`), generated `assets/lib/res` directories.
- Integration role: Packaging glue from Wine build output/assets into Android installable APK.
- Risks: Toolchain version skew (Gradle/AGP), external tool absence, old target SDK vs modern platform behavior.
- Study notes: Pre-build hooks (`dependsOn`) are key to reproducible assets/icons.

## FILE: `sources/gaming/wine/dlls/wineandroid.drv/device.c`
- Purpose: Android pseudo-device implementation plus bidirectional IOCTL IPC between Wine client processes and Java/UI process.
- Important symbols/configuration: IOCTL enum and payload structs; abstract Unix socket `\0\Device\WineAndroid`; `native_win_data` cache with AHardwareBuffer LRU; looper/socket handlers; `android_ioctl()` client transport; window/cursor/capture ioctls.
- Dependencies: JNI, ALooper, ANativeWindow/AHardwareBuffer APIs, Unix sockets, Wine server/process APIs.
- Integration role: Core transport layer for window operations, buffer dequeue/queue, and UI method invocation from non-Java Wine processes.
- Risks: Concurrency/locking complexity (`dispatch_ioctl_lock`, per-connection loops); buffer generation mismatch and stale handles; process termination path if parent socket dies; API support differences on devices.
- Study notes: Critical path is `create_ioctl_window` wrappers -> `android_ioctl` -> looper dispatch -> Java method callbacks.

## FILE: `sources/gaming/wine/dlls/wineandroid.drv/dllmain.c`
- Purpose: Minimal DLL entrypoint initialization.
- Important symbols/configuration: On `DLL_PROCESS_ATTACH`, disables thread callbacks and calls `__wine_init_unix_call()`.
- Dependencies: Wine unixlib init machinery.
- Integration role: Ensures Win32-side module is connected to Unix implementation.
- Risks: Minimal; failure in unix-call init prevents proper driver startup.
- Study notes: Straightforward bridge bootstrap, little behavior beyond initialization.

## FILE: `sources/gaming/wine/dlls/wineandroid.drv/init.c`
- Purpose: Driver initialization, user driver registration, display metrics/DPI setup, JNI native registration, Android symbol loading.
- Important symbols/configuration: `android_drv_funcs` table; `methods[]` JNI registration; dynamic `dlopen/dlsym` for `libandroid.so`/`liblog.so`; monitor/work area computation; registry DPI key write (`...Hardware Profiles\Current\Software\Fonts\LogPixels`).
- Dependencies: Wine USER/GDI driver interfaces, JNI VM object, Android shared libraries.
- Integration role: Entry integration point that wires all driver callbacks and platform function pointers.
- Risks: Hard `abort()` on missing symbols/libraries; registry key path assumptions; architecture-specific FS restore hack on i386 is delicate.
- Study notes: Understand `__wine_unix_lib_init()` first when tracing startup failures.

## FILE: `sources/gaming/wine/dlls/wineandroid.drv/keyboard.c`
- Purpose: Android key event translation/mapping for Wine input subsystem.
- Important symbols/configuration: `keycode_to_vkey`, `vkey_to_scancode`, `vkey_names`, `char_vkey_map`; JNI `keyboard_event`; lock-state reconciliation (`update_keyboard_lock_state`).
- Dependencies: Android key/meta constants, Wine input dispatch (`NtUserSendHardwareInput`), shared event queue via `send_event`.
- Integration role: Converts Android keycodes into Win32-style keyboard events and supports key-name/map APIs.
- Risks: Unmapped keys are dropped; mapping tables may lag newer Android keycodes/layouts; lock-state sync can cause extra synthetic events.
- Study notes: Data-table heavy; verify mappings first when debugging incorrect shortcuts or locale behavior.

## FILE: `sources/gaming/wine/dlls/wineandroid.drv/opengl.c`
- Purpose: Android OpenGL/WGL driver adapter over EGL and ANativeWindow wrappers.
- Important symbols/configuration: `ANDROID_OpenGLInit`; EGL platform init (`EGL_PLATFORM_ANDROID_KHR`); drawable lifecycle (`android_surface_create`, `android_drawable_swap/flush`); use of client window vs pbuffer fallback.
- Dependencies: Wine OpenGL driver framework, EGL/GLES (`SONAME_LIBGLESV2`), window module (`get_client_window`, `has_client_surface`).
- Integration role: Supplies GPU rendering path for Wine windows on Android surfaces.
- Risks: Limited extension setup; partial handling for drawable updates (“multiple surfaces not implemented” FIXME); runtime dependency on GLES library availability.
- Study notes: Rendering issues often involve interaction among client surface readiness, buffer format updates, and drawable invalidation.

## FILE: `sources/gaming/wine/dlls/wineandroid.drv/window.c`
- Purpose: Window management, event queue processing, surface flushing, cursor handling, and JNI event consumption.
- Important symbols/configuration: `android_win_data` context map; pipe-based `event_queue`; JNI callbacks (`desktop_changed`, `config_changed`, `surface_changed`, `motion_event`); `ANDROID_*` USER driver methods; `android_window_surface` flush path using `NATIVE_WINDOW_LOCK/UNLOCK_AND_POST`; cursor conversion and system cursor mapping.
- Dependencies: Wine USER/GDI/server APIs, `device.c` IOCTL windows, Android NDK input/window primitives.
- Integration role: Main USER-driver runtime logic connecting Wine window lifecycle with Android surface/input system.
- Risks: Thread safety around global maps/queues; event filtering/ordering edge cases; software blit path and clip/alpha/color-key correctness; cursor resource handling complexity.
- Study notes: Key runtime spine is `ANDROID_CreateDesktop` boot, then `ANDROID_ProcessEvents` loop and `WM_ANDROID_REFRESH` handling.

## FILE: `sources/gaming/wine/dlls/wineandroid.drv/wine.svg`
- Purpose: Source vector icon for Wine Android app branding.
- Important symbols/configuration: Inkscape-authored SVG with gradients/filters and 48x48 base canvas.
- Dependencies: Converted to PNG variants by Gradle task using `rsvg-convert`.
- Integration role: Feeds `res/drawable-*` icon assets consumed by manifest `@drawable/wine`.
- Risks: Build dependency on SVG converter; complex SVG effects may render differently across tools.
- Study notes: Asset pipeline correctness depends on this file plus `add_icon_task()` in Gradle template.

