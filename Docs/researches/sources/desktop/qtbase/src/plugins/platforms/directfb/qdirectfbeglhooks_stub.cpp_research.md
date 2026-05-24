# Research: sources/desktop/qtbase/src/plugins/platforms/directfb/qdirectfbeglhooks_stub.cpp

Source group: `group-014561-e04ab29e3396`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/plugins/platforms/directfb/CMakeLists.txt`
- **Purpose:** Builds the DirectFB Qt platform plugin (`qdirectfb`) and wires optional EGL support.
- **Important symbols/config:** `qt_internal_add_plugin(QDirectFbIntegrationPlugin)`, `DIRECTFB_GL_EGL`, `DIRECTFB_PLATFORM_HOOKS`, `DIRECTFB_PLATFORM_HOOKS_SOURCES_ISEMPTY`.
- **Dependencies:** `PkgConfig::DirectFB`, `EGL::EGL`, `Qt::Core/Gui` + private Qt modules.
- **Integration role:** Defines compile-time feature surface: base DirectFB backend, optional `qdirectfb_egl.*`, optional platform hook stubs.
- **Risks/study notes:** Build behavior is heavily conditional; verify `QT_CONFIG___contains___directfb_egl` and hook source variables when diagnosing missing GL/EGL behavior.

### `sources/desktop/qtbase/src/plugins/platforms/directfb/directfb.json`
- **Purpose:** Plugin metadata keys for Qt platform selection.
- **Important symbols/config:** `"Keys": ["directfb", "directfbegl"]`.
- **Dependencies:** Consumed by `Q_PLUGIN_METADATA` in `main.cpp`.
- **Integration role:** Lets `-platform directfb` and `-platform directfbegl` resolve to this plugin.
- **Risks/study notes:** Runtime key mismatch would make backend undiscoverable.

### `sources/desktop/qtbase/src/plugins/platforms/directfb/main.cpp`
- **Purpose:** Entry point plugin factory creating DirectFB integration instances.
- **Important symbols/config:** `QDirectFbIntegrationPlugin`, `create(system, paramList)`, `DIRECTFB_GL_EGL` macro path, `Q_PLUGIN_METADATA(... FILE "directfb.json")`.
- **Dependencies:** Qt QPA plugin API, `qdirectfbintegration.h`, optional `qdirectfb_egl.h`.
- **Integration role:** Dispatches between raster DirectFB (`directfb`) and EGL flavor (`directfbegl`), then calls `connectToDirectFb()`.
- **Risks/study notes:** `paramList` ignored; backend configuration relies on system key and compile-time flags.

### `sources/desktop/qtbase/src/plugins/platforms/directfb/qdirectfb_egl.cpp`
- **Purpose:** EGL/OpenGL ES path layered on DirectFB windows/screens.
- **Important symbols/config:** `QDirectFbScreenEGL`, `QDirectFbWindowEGL`, `QDirectFbEGLContext`, `hooks` (`QDirectFBEGLHooks`), `DSCAPS_GL`, `eglCreateWindowSurface`.
- **Dependencies:** EGL API, Qt EGL private helpers (`QEGLPlatformContext`, `q_configFromGLFormat`), DirectFB surface/window APIs.
- **Integration role:** Overrides window/context/screen setup for GL windows, exposes extra capabilities via hook chain.
- **Risks/study notes:** Minimal EGL error handling (often just `eglGetError()`); assumes DirectFB surface can be EGL-native; hook behavior depends on external platform hook object.

### `sources/desktop/qtbase/src/plugins/platforms/directfb/qdirectfb_egl.h`
- **Purpose:** Declares EGL-enabled integration subclass.
- **Important symbols/config:** `QDirectFbIntegrationEGL`, guarded by `#ifdef DIRECTFB_GL_EGL`.
- **Dependencies:** Inherits from `QDirectFbIntegration`.
- **Integration role:** Adds EGL-specific implementations for window/context creation and capability reporting.
- **Risks/study notes:** Entire class excluded when EGL support flag is off.

### `sources/desktop/qtbase/src/plugins/platforms/directfb/qdirectfbbackingstore.cpp`
- **Purpose:** Implements software backing store flushing and scrolling to DirectFB surface.
- **Important symbols/config:** `QDirectFbBackingStore`, `flush`, `resize`, `scroll`, `QDirectFbBlitterPlatformPixmap`.
- **Dependencies:** `QPlatformBackingStore`, DirectFB `IDirectFBSurface::Flip/Blit`, Qt blitter pixmap internals.
- **Integration role:** Bridge between Qt raster painting and onscreen DirectFB window surface.
- **Risks/study notes:** Lifetime/locking discipline is manual (`unlock()` before flips); `//WRONGSIZE` comment suggests known sizing concern worth validating.

### `sources/desktop/qtbase/src/plugins/platforms/directfb/qdirectfbbackingstore.h`
- **Purpose:** Backing-store interface declaration for DirectFB platform windows.
- **Important symbols/config:** `paintDevice`, `flush`, `resize`, `scroll`, `toImage`, `m_pmdata`, `m_dfbSurface`.
- **Dependencies:** QPA backing store API, DirectFB types, blitter pixmap API.
- **Integration role:** Provides platform-specific paint target management.
- **Risks/study notes:** Declares private `lockSurfaceToImage()` not shown implemented in provided files.

### `sources/desktop/qtbase/src/plugins/platforms/directfb/qdirectfbblitter.cpp`
- **Purpose:** Hardware/software blit implementation for pixmaps, alpha composition, scaling, and glyph batching.
- **Important symbols/config:** `QDirectFbBlitter`, `drawPixmapOpacity`, `drawCachedGlyphs`, `doLock/doUnlock`, env var `QT_DIRECTFB_BLITTER_DEBUGPAINT`.
- **Dependencies:** DirectFB surface APIs, Qt private blitter and glyph cache internals (`QImageTextureGlyphCache` path).
- **Integration role:** Core rendering primitive used by backing store and platform pixmaps.
- **Risks/study notes:** Uses many DirectFB flags/porter-duff modes that are driver-dependent; explicit casts from pixmap handles assume DirectFB pixmap backend; image-loader fast path may fallback silently.

### `sources/desktop/qtbase/src/plugins/platforms/directfb/qdirectfbblitter.h`
- **Purpose:** Declares blitter, DirectFB pixmap backend, and texture glyph cache classes.
- **Important symbols/config:** `QDirectFbBlitter`, `QDirectFbBlitterPlatformPixmap`, `QDirectFbTextureGlyphCache`, `dfbSurface()`.
- **Dependencies:** `QBlittable`, DirectFB API, Qt font/glyph cache internals.
- **Integration role:** Defines rendering abstractions consumed across DirectFB plugin code.
- **Risks/study notes:** Relies on Qt private API headers; sensitive to Qt internal ABI changes.

### `sources/desktop/qtbase/src/plugins/platforms/directfb/qdirectfbconvenience.cpp`
- **Purpose:** Utility layer for DirectFB singleton init, format conversion, event/key/button mapping, and type adapters.
- **Important symbols/config:** `dfbInterface()`, `dfbDisplayLayer()`, `imageFormatFromSurfaceFormat()`, `keyMap()`, `toDfbScreen()`.
- **Dependencies:** DirectFB C API and Qt event/key enums.
- **Integration role:** Shared glue used by screen/window/input/cursor/blitter paths.
- **Risks/study notes:** Keymap is large static mapping and easy to drift; snippet shows a probable typo (`insert(DIKS_CALL..., Qt::Key_Call)` missing semicolon) to verify against real source.

### `sources/desktop/qtbase/src/plugins/platforms/directfb/qdirectfbconvenience.h`
- **Purpose:** Declares utility API and `QDirectFBPointer` RAII wrapper.
- **Important symbols/config:** `QDirectFBPointer<T>::outPtr()`, `QDirectFbConvenience` static methods, `QDFB_PRETTY`.
- **Dependencies:** Qt core/gui types + DirectFB interfaces.
- **Integration role:** Central header enabling uniform DirectFB resource ownership and conversions.
- **Risks/study notes:** `pixelFomatHasAlpha` typo in name is harmless but indicates old/legacy code quality.

### `sources/desktop/qtbase/src/plugins/platforms/directfb/qdirectfbcursor.cpp`
- **Purpose:** Implements platform cursor shape updates on DirectFB display layer.
- **Important symbols/config:** `QDirectFBCursor::changeCursor`, `SetCooperativeLevel`, `SetCursorShape`.
- **Dependencies:** `QPlatformCursorImage`, DirectFB layer/surface APIs, convenience pixmap-surface conversion.
- **Integration role:** Converts Qt cursor assets into DirectFB cursor surface/hotspot.
- **Risks/study notes:** Cooperative-level switching can fail or contend with other layer users; fallback/error behavior is minimal.

### `sources/desktop/qtbase/src/plugins/platforms/directfb/qdirectfbcursor.h`
- **Purpose:** Cursor backend declaration for DirectFB screens.
- **Important symbols/config:** `QDirectFBCursor`, optional `changeCursor` behind `QT_NO_CURSOR`.
- **Dependencies:** QPA cursor API + DirectFB.
- **Integration role:** Attached to `QDirectFbScreen::cursor()`.
- **Risks/study notes:** Cursor support compile-time gated; ensure builds with/without cursor path are tested.

### `sources/desktop/qtbase/src/plugins/platforms/directfb/qdirectfbeglhooks.h`
- **Purpose:** Declares platform hook interface for EGL init/destroy/capability augmentation.
- **Important symbols/config:** `struct QDirectFBEGLHooks` methods.
- **Dependencies:** QPA `QPlatformIntegration::Capability`.
- **Integration role:** Optional vendor/platform extension seam used from `qdirectfb_egl.cpp`.
- **Risks/study notes:** No virtual methods; concrete hook object is externally linked symbol, so ABI/link consistency matters.

### `sources/desktop/qtbase/src/plugins/platforms/directfb/qdirectfbeglhooks_stub.cpp`
- **Purpose:** No-op fallback implementation when no platform-specific EGL hooks are provided.
- **Important symbols/config:** `platformInit()`, `platformDestroy()`, `hasCapability()` all inert.
- **Dependencies:** Hook header.
- **Integration role:** Guarantees linkable defaults under `DIRECTFB_PLATFORM_HOOKS_SOURCES_ISEMPTY`.
- **Risks/study notes:** Silent no-op may mask missing vendor hook integration unless explicitly checked.

### `sources/desktop/qtbase/src/plugins/platforms/directfb/qdirectfbglcontext.cpp`
- **Purpose:** DirectFBGL context wrapper implementing `QPlatformOpenGLContext` behavior.
- **Important symbols/config:** `QDirectFbGLContext`, `makeCurrent/doneCurrent`, `getProcAddress`, `platformWindowFormat`.
- **Dependencies:** `directfbgl.h`, `dlsym`.
- **Integration role:** Appears to be legacy/non-EGL GL path.
- **Risks/study notes:** `swapBuffers()` is effectively stubbed (`qDebug` only); likely incomplete/deprecated.

### `sources/desktop/qtbase/src/plugins/platforms/directfb/qdirectfbglcontext.h`
- **Purpose:** Header placeholder for DirectFB GL context.
- **Important symbols/config:** Includes only, no class declaration in provided snippet.
- **Dependencies:** QPA OpenGL context API, convenience header.
- **Integration role:** In current provided state, not usable as declaration source.
- **Risks/study notes:** Strong sign this path is stale or partially removed; cross-check build inclusion.

### `sources/desktop/qtbase/src/plugins/platforms/directfb/qdirectfbinput.cpp`
- **Purpose:** Event-thread pump translating DirectFB window events into Qt window system events.
- **Important symbols/config:** `QDirectFbInput::run`, `handleEvents`, handlers for mouse/wheel/key/focus/close/geometry.
- **Dependencies:** DirectFB event buffer/window events, `QWindowSystemInterface`.
- **Integration role:** Core input bridge feeding Qt’s event pipeline.
- **Risks/study notes:** Thread-shutdown and map lookups rely on window lifetime correctness; missing null checks on `m_tlwMap.value()` can propagate invalid targets.

### `sources/desktop/qtbase/src/plugins/platforms/directfb/qdirectfbinput.h`
- **Purpose:** Declares DirectFB input thread and event dispatch helpers.
- **Important symbols/config:** `QThread` subclass, `m_eventBuffer`, `m_tlwMap`, `stopInputEventLoop`.
- **Dependencies:** Qt threading/container/event types + DirectFB.
- **Integration role:** Stateful input coordinator used by integration/window objects.
- **Risks/study notes:** Shared mutable map across thread and window lifecycle operations should be reviewed for synchronization assumptions.

### `sources/desktop/qtbase/src/plugins/platforms/directfb/qdirectfbintegration.cpp`
- **Purpose:** Main QPA integration implementation for DirectFB.
- **Important symbols/config:** `connectToDirectFb()`, `initializeDirectFB/Screen/Input`, capability flags, factory methods for pixmap/window/backingstore/event dispatcher.
- **Dependencies:** QPA internals, DirectFB init API, Unix font DB/event dispatcher, input context factory.
- **Integration role:** Orchestrates full backend startup and object creation.
- **Risks/study notes:** Manual argv duplication around `DirectFBInit` is fragile; destructor assumes input thread was started and objects valid.

### `sources/desktop/qtbase/src/plugins/platforms/directfb/qdirectfbintegration.h`
- **Purpose:** Declares integration class and owned backend resources.
- **Important symbols/config:** Inherits `QPlatformIntegration` and `QPlatformNativeInterface`; owns `m_dfb`, `m_primaryScreen`, `m_input`, `m_fontDb`, `m_inputContext`.
- **Dependencies:** QPA headers, DirectFB headers.
- **Integration role:** Public contract used by plugin factory and optional EGL subclass.
- **Risks/study notes:** `m_inputRunner` exists but appears unused in provided implementation (possible leftover).

### `sources/desktop/qtbase/src/plugins/platforms/directfb/qdirectfbscreen.cpp`
- **Purpose:** Implements platform screen from DirectFB display layer config.
- **Important symbols/config:** reads `DFBDisplayLayerConfig`, sets `m_geometry/m_format/m_depth/m_physicalSize`, creates `QDirectFBCursor`.
- **Dependencies:** DirectFB display layer, convenience format/depth helpers.
- **Integration role:** Provides screen metrics/cursor to Qt and anchors primary display.
- **Risks/study notes:** Physical size is inferred using fixed 72 DPI, so reported dimensions may be inaccurate on real devices.

### `sources/desktop/qtbase/src/plugins/platforms/directfb/qdirectfbscreen.h`
- **Purpose:** Screen backend declaration.
- **Important symbols/config:** overrides `geometry/depth/format/physicalSize/cursor`, stores `m_layer`.
- **Dependencies:** QPA screen API, cursor and convenience classes.
- **Integration role:** Exposes DirectFB layer-backed screen handle to other components.
- **Risks/study notes:** Several state fields are public, increasing accidental mutation risk.

### `sources/desktop/qtbase/src/plugins/platforms/directfb/qdirectfbwindow.cpp`
- **Purpose:** Implements platform window creation/lifecycle/stacking/grab logic for DirectFB.
- **Important symbols/config:** `createDirectFBWindow`, `setGeometry`, `setVisible`, `setWindowFlags`, `setKeyboardGrabEnabled`, `dfbSurface`.
- **Dependencies:** DirectFB window/layer APIs, input bridge, screen helper.
- **Integration role:** Concrete QPA window object used by integration and EGL variant.
- **Risks/study notes:** Visibility is implemented by moving windows off-screen when hidden; can interact poorly with compositor/layer semantics.

### `sources/desktop/qtbase/src/plugins/platforms/directfb/qdirectfbwindow.h`
- **Purpose:** Window backend declaration with DirectFB handle accessors.
- **Important symbols/config:** `QDirectFbWindow`, `createDirectFBWindow()`, `dfbWindow()`, `dfbSurface()`, owned `QDirectFBPointer` members.
- **Dependencies:** QPA platform window API, DirectFB types, input handler.
- **Integration role:** Base class for normal and EGL window implementations.
- **Risks/study notes:** API assumes underlying DirectFB objects are valid after creation; callers should treat accessors as lifecycle-sensitive.

