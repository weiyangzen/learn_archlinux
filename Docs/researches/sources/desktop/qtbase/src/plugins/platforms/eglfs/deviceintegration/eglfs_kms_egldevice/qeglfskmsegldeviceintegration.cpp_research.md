# Research: sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_kms_egldevice/qeglfskmsegldeviceintegration.cpp

Source group: `group-014568-c0262ed8e756`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_kms_egldevice/CMakeLists.txt`
- **Purpose:** Builds `QEglFSKmsEglDeviceIntegrationPlugin` as an EGLFS device-integration plugin (`qeglfs-kms-egldevice-integration`).
- **Important symbols/config:** `PLUGIN_TYPE egldeviceintegrations`; `QT_EGL_NO_X11` compile define; source set includes device, integration, screen, and plugin entrypoint classes.
- **Dependencies:** `Libdrm::Libdrm`, Qt Core/Gui public + private modules, `EglFSDeviceIntegrationPrivate`, `EglFsKmsSupportPrivate`, `KmsSupportPrivate`.
- **Integration role:** Wiring point that links DRM/KMS + EGLStream implementation into Qt’s EGLFS plugin system.
- **Risks:** Heavy use of private Qt modules implies ABI/internal API fragility across Qt versions.
- **Study notes:** This file is the authoritative dependency map for what runtime capabilities this plugin expects.

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_kms_egldevice/eglfs_kms_egldevice.json`
- **Purpose:** Declares plugin key metadata.
- **Important symbols/config:** `"Keys": [ "eglfs_kms_egldevice" ]`.
- **Dependencies:** Consumed by Qt plugin loader via `Q_PLUGIN_METADATA`.
- **Integration role:** Selection token used by EGLFS integration factory logic.
- **Risks:** Key mismatch would make plugin undiscoverable under expected name.
- **Study notes:** Keep key aligned with runtime configuration/selection strings.

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_kms_egldevice/qeglfskmsegldevice.cpp`
- **Purpose:** Implements KMS device behavior specialized for EGLDevice/EGLStream path.
- **Important symbols/config:** `QEglFSKmsEglDevice::open/close/nativeDisplay/createScreen/destroyGlobalCursor`; special-case `"drm-nvdc"` path; global cursor ownership.
- **Dependencies:** `drmOpen/drmClose`, `qt_safe_open`, `QEglFSCursor`, `QEglFSKmsEglDeviceScreen`, integration object for `eglDevice()`.
- **Integration role:** Bridges DRM fd lifecycle + native EGL display handle exposure to higher EGLFS KMS layers.
- **Risks:** Uses `qFatal` on open failure (process abort); mixed open/close paths (`qt_safe_open`/`drmClose`) rely on compatible fd semantics; cursor lifetime tied to screen teardown sequencing.
- **Study notes:** Cursor behavior differs by `separateScreens()` and is coordinated with screen destructor logic.

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_kms_egldevice/qeglfskmsegldevice.h`
- **Purpose:** Declares `QEglFSKmsEglDevice` interface and state.
- **Important symbols/config:** Overrides for `open`, `close`, `nativeDisplay`, `createScreen`; `globalCursor()` accessor; `destroyGlobalCursor()`.
- **Dependencies:** Inherits `QEglFSKmsDevice`; forward declares integration and cursor types.
- **Integration role:** Contract layer used by integration/screen code to access device-specific behavior.
- **Risks:** Raw pointers (`m_devInt`, `m_globalCursor`) require strict lifecycle discipline from surrounding code.
- **Study notes:** Minimal header; most behavior and policy is in `.cpp`.

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_kms_egldevice/qeglfskmsegldeviceintegration.cpp`
- **Purpose:** Core EGLDevice-based EGLFS KMS integration: display creation, window/surface stream setup, device discovery, cursor policy.
- **Important symbols/config:**  
  - `surfaceFormatFor()` forces alpha buffer size 8.  
  - `surfaceType()` returns `EGL_STREAM_BIT_KHR`.  
  - `createDisplay()` uses `EGL_DRM_MASTER_FD_EXT` and optional `EGL_EXT_platform_device`.  
  - `supportsSurfacelessContexts()` hard-disabled due to known NVIDIA issue note.  
  - Internal `QEglFSKmsEglDeviceWindow` creates/destroys `EGLStreamKHR`, chooses output layer, builds stream producer surface.  
  - Env vars: `QT_QPA_EGLFS_STREAM_FIFO_LENGTH`, `QT_QPA_EGLFS_LAYER_INDEX`.
- **Dependencies:** `QEGLStreamConvenience`, EGL extensions (`egl_output_base`, `egl_output_drm`, stream producer/consumer extensions), KMS output data (`QKmsOutput`), Qt EGLFS window/device integration internals.
- **Integration role:** Central glue between Qt window surfaces and EGLStream-to-KMS output layers/planes.
- **Risks:** Many hard-fail paths via `qFatal`; extension-dependent behavior; layer selection can be overridden by env var (potential misrouting); `invalidateSurface()` destroys stream without explicit null/reset guard.
- **Study notes:** This is the key runtime behavior file; extension capability checks in `createWindow()` are critical for startup success.

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_kms_egldevice/qeglfskmsegldeviceintegration.h`
- **Purpose:** Declares integration class deriving from `QEglFSKmsIntegration`.
- **Important symbols/config:** `createDisplay`, `surfaceType`, `createWindow`, `createDevice`, cursor creation, `eglDevice()` getter; private `query_egl_device()`; friend access for window helper class.
- **Dependencies:** DRM headers (`xf86drm*.h`) and `qeglstreamconvenience_p.h`.
- **Integration role:** Public/private interface boundary for plugin’s integration implementation.
- **Risks:** Declares `setup_kms()` but no implementation shown in provided files (possible dead declaration or implemented elsewhere); raw `m_funcs` pointer lifecycle is implicit.
- **Study notes:** Header makes clear that EGL device handle is shared into device object via `nativeDisplay()` path.

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_kms_egldevice/qeglfskmsegldevicemain.cpp`
- **Purpose:** Plugin entrypoint registering factory for this integration.
- **Important symbols/config:** `QEglFSKmsEglDeviceIntegrationPlugin`; `Q_PLUGIN_METADATA(... FILE "eglfs_kms_egldevice.json")`; `create()` returns new integration instance.
- **Dependencies:** Qt plugin system and EGLFS device-integration factory interface.
- **Integration role:** Loader-facing bridge that makes implementation instantiable at runtime.
- **Risks:** If JSON metadata/key changes or IID mismatch, plugin discovery fails.
- **Study notes:** Pure registration code; no runtime rendering logic here.

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_kms_egldevice/qeglfskmsegldevicescreen.cpp`
- **Purpose:** Implements screen-specific KMS behavior for EGLDevice path, including default dumb framebuffer setup and initial modeset/plane programming.
- **Important symbols/config:**  
  - Constructor creates dumb buffer via `DRM_IOCTL_MODE_CREATE_DUMB`, registers FB with `drmModeAddFB2` (`DRM_FORMAT_ARGB8888`).  
  - Destructor removes FB and destroys dumb buffer.  
  - `cursor()` switches between per-screen cursor and device global cursor based on `separateScreens()`.  
  - `waitForFlip()` performs one-time mode set and optional forced plane set; checks `QT_QPA_EGLFS_ALWAYS_SET_MODE`.
- **Dependencies:** libdrm ioctls/KMS APIs, `QGuiApplication` for remaining screen count, shared device/screen config objects.
- **Integration role:** Owns KMS-side bootstrap state needed before EGLStream content is presented.
- **Risks:** Constructor uses `qFatal` on allocation failure; mode/plane setup errors are warnings (may leave partial output state); one-time flags (`mode_set`, `forced_plane_set`) can mask later recovery opportunities.
- **Study notes:** Default FB appears to be a safety/initialization target for CRTC/plane setup before stream surface is active.

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_kms_egldevice/qeglfskmsegldevicescreen.h`
- **Purpose:** Declares `QEglFSKmsEglDeviceScreen`.
- **Important symbols/config:** Overrides `cursor()` and `waitForFlip()`; stores `m_default_fb_handle` and `m_default_fb_id`.
- **Dependencies:** Inherits `QEglFSKmsScreen`.
- **Integration role:** Screen-level specialization for EGLDevice backend, especially around cursor policy and initial KMS programming.
- **Risks:** Uses sentinel `uint32_t(-1)` ids; correctness depends on consistent sentinel handling in ctor/dtor paths.
- **Study notes:** Compact API surface; implementation details are concentrated in `.cpp`.

