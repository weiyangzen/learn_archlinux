# Research: sources/desktop/kwin/src/plugins/screenshot/org.kde.KWin.ScreenShot2.xml

Source group: `group-011379-bf0ddae71e37`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/src/plugins/screenshot/CMakeLists.txt`
- **Purpose:** Builds and installs the KWin screenshot plugin and generates D-Bus adaptor glue.
- **Key symbols/config:** `screenshot_SOURCES`; `qt_add_dbus_adaptor(... org.kde.KWin.ScreenShot2.xml ...)`; plugin install namespace `kwin/plugins`; logging category `KWIN_SCREENSHOT` with default severity `Warning`.
- **Dependencies:** Internal `kwin` target plus `KF6::Service`, `KF6::I18n`, `Qt::DBus`.
- **Integration role:** Wires XML interface into generated adaptor code (`screenshot2adaptor.*`) and exposes runtime logging channel.
- **Risks:** Build coupling to XML/adaptor names; interface/signature drift in XML can break generated code or runtime D-Bus compatibility.
- **Study notes:** This file defines the plugin’s external contract surface indirectly (via adaptor generation), not just build mechanics.

### `sources/desktop/kwin/src/plugins/screenshot/main.cpp`
- **Purpose:** Plugin entrypoint/factory registration for KWin.
- **Key symbols/config:** `ScreenshotManagerFactory`, `Q_PLUGIN_METADATA(... "metadata.json")`, `create()` returning `ScreenShotManager`.
- **Dependencies:** KWin plugin framework (`PluginFactory`, `Plugin`), Qt meta-object system (`main.moc`).
- **Integration role:** Enables plugin discovery/loading and object instantiation by KWin.
- **Risks:** Minimal; factory returns one concrete implementation only.
- **Study notes:** Useful starting point to trace lifecycle: load plugin -> create `ScreenShotManager` -> construct D-Bus interface.

### `sources/desktop/kwin/src/plugins/screenshot/metadata.json`
- **Purpose:** Plugin metadata toggle.
- **Key symbols/config:** `"EnabledByDefault": true`.
- **Dependencies:** KPlugin metadata consumption.
- **Integration role:** Ensures screenshot plugin is active unless explicitly disabled.
- **Risks:** Default-enabled behavior broadens exposure of D-Bus API; security posture depends on runtime checks in implementation.
- **Study notes:** No capability declarations here beyond enablement.

### `sources/desktop/kwin/src/plugins/screenshot/org.kde.KWin.ScreenShot2.xml`
- **Purpose:** Authoritative D-Bus API spec for screenshot v2 interface.
- **Key symbols/config:** `Version` property; methods `CaptureWindow`, `CaptureActiveWindow`, `CaptureArea`, `CaptureScreen`, `CaptureActiveScreen`, `CaptureInteractive`, `CaptureWorkspace`; options keys (`include-cursor`, `include-decoration`, `include-shadow`, `native-resolution`, `hide-caller-windows`); return metadata keys (`type`, `width`, `height`, `stride`, `format`, `windowId`, `screen`, `scale`).
- **Dependencies:** Qt D-Bus type annotations for `QVariantMap` and Unix FD (`h`).
- **Integration role:** Drives generated adaptor and defines client-facing compatibility contract, including “since version X” semantics.
- **Risks:** Backward-compatibility burden is high; any key/type mismatch vs implementation can break clients.
- **Study notes:** Versioned feature additions are documented inline; implementation reports `Version = 5`, matching newest described option (`hide-caller-windows`).

### `sources/desktop/kwin/src/plugins/screenshot/screenshot.cpp`
- **Purpose:** Core rendering/readback implementation for screen/area/window screenshots.
- **Key symbols/config:** `ScreenShotManager`; overloads of `takeScreenShot(...)`; helpers `shouldFilterWindowFromCapture`, `convertFromGLImage`; flags `ScreenShotInclude*`, `ScreenShotNativeResolution`.
- **Dependencies:** KWin compositor/scene stack (`Compositor`, `WorkspaceScene`, `ItemRenderer`, `WindowItem`, etc.), OpenGL/EGL (`EglBackend`, `GLTexture`, `GLFramebuffer`, `glReadnPixels`), Qt image types.
- **Integration role:** Produces `QImage` snapshots used by D-Bus layer; applies window filtering (exclude-from-capture and optional caller PID hiding); sets device pixel ratio metadata.
- **Risks:** GPU readback is synchronous and potentially expensive; multiple paths assume `workspace()->outputs().front()` exists; failures return `std::nullopt` with no detailed error propagation at this layer.
- **Study notes:** `convertFromGLImage` handles byte-order/channel swizzle + vertical flip + transform correction, which is critical for accurate output format.

### `sources/desktop/kwin/src/plugins/screenshot/screenshot.h`
- **Purpose:** Public internal interface for screenshot plugin manager and flags.
- **Key symbols/config:** `enum ScreenShotFlag`, `Q_DECLARE_FLAGS(ScreenShotFlags, ...)`, `ScreenShotManager` with three `takeScreenShot` overloads.
- **Dependencies:** KWin `Plugin` base class; forward declarations for `LogicalOutput`, `Rect`, `Window`, DBus interface class.
- **Integration role:** Defines API boundary between D-Bus handler and rendering implementation.
- **Risks:** Flag semantics must stay aligned with XML options mapping in D-Bus layer.
- **Study notes:** `ScreenShotManager` owns `ScreenShotDBusInterface2`, so D-Bus registration lifecycle follows plugin lifecycle.

### `sources/desktop/kwin/src/plugins/screenshot/screenshotdbusinterface2.cpp`
- **Purpose:** Implements `org.kde.KWin.ScreenShot2` D-Bus service, permission checks, request validation, async pipe delivery.
- **Key symbols/config:** `ScreenShotDBusInterface2`; `ScreenShotSinkPipe2`; `ScreenShotWriter2` (`QRunnable`); constants for service/object/interface names and D-Bus error IDs/messages; `version() = 5`; env override `KWIN_SCREENSHOT_NO_PERMISSION_CHECKS`.
- **Dependencies:** Qt D-Bus, Qt thread pool, POSIX fd APIs (`fcntl`, `poll`, `close`), KWin workspace/effects helpers, restricted-interface lookup (`fetchRestrictedDBusInterfacesFromPid`).
- **Integration role:** Entrypoint for external clients; converts options->flags; duplicates inbound FD safely (`F_DUPFD_CLOEXEC`); sends delayed reply with metadata, then streams raw image bytes asynchronously.
- **Risks:** `CaptureInteractive` path does not call `checkPermissions()` unlike other capture methods (may be intentional UX policy, but security-relevant difference); async write can timeout (60s) or fail after reply metadata is sent; typo-like error name `...Error.NoAuthorized` may be legacy but awkward for consumers.
- **Study notes:** Reply ordering is “metadata reply first, image bytes second”; callers must read both correctly and handle partial/failed pipe writes.

### `sources/desktop/kwin/src/plugins/screenshot/screenshotdbusinterface2.h`
- **Purpose:** Declares D-Bus interface object and capture slots.
- **Key symbols/config:** `Q_PROPERTY(int Version READ version CONSTANT)`; public slots matching XML methods; private overloads of `takeScreenShot(...)`; `determineCallerPid`, `checkPermissions`.
- **Dependencies:** `QDBusContext`, `QDBusUnixFileDescriptor`, `QVariantMap`, screenshot manager/types.
- **Integration role:** Contract bridge between generated adaptor and implementation class.
- **Risks:** Signature drift vs XML/adaptor would break runtime dispatch.
- **Study notes:** `QDBusContext` inheritance is central for per-call metadata (`message()`, caller service PID lookup).

### `sources/desktop/kwin/src/plugins/screenshot/screenshotlayer.cpp`
- **Purpose:** Minimal `OutputLayer` implementation to render screenshot frames into an offscreen framebuffer.
- **Key symbols/config:** `ScreenshotLayer::doBeginFrame()` returns `RenderTarget(m_buffer)` and `Region::infinite()`; `doEndFrame()` always true.
- **Dependencies:** KWin output layering/render-target abstractions.
- **Integration role:** Lets scene rendering pipeline run through an `OutputLayer` abstraction even for non-display screenshot targets.
- **Risks:** Stubbed capabilities (`scanoutDevice` null, no DRM formats, empty `releaseBuffers`) are fine for offscreen path but unsuitable for scanout-like reuse.
- **Study notes:** Newly introduced (2025) adapter layer likely aligns screenshot path with modern output-layer rendering APIs.

### `sources/desktop/kwin/src/plugins/screenshot/screenshotlayer.h`
- **Purpose:** Declares lightweight offscreen `OutputLayer` subclass used by screenshot capture.
- **Key symbols/config:** constructor `(LogicalOutput*, GLFramebuffer*)`; overrides for scanout/formats/buffer lifecycle and frame begin/end.
- **Dependencies:** `core/outputlayer.h`, `GLFramebuffer`.
- **Integration role:** Type boundary enabling screenshot code to instantiate a synthetic layer for frame rendering.
- **Risks:** Raw pointer `m_buffer` is non-owning; lifetime correctness depends on caller-managed framebuffer scope.
- **Study notes:** Class is intentionally narrow; all functional behavior is in cpp override implementations.

