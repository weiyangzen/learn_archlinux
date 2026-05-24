# Research: sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_kms_vsp2/qeglfskmsvsp2integration.cpp

Source group: `group-014570-8221ebd65ddf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_kms_vsp2/eglfs_kms_vsp2.json`
- **Purpose:** Qt plugin metadata; advertises the EGLFS device integration key.
- **Important symbols/config:** `Keys: ["eglfs_kms_vsp2"]`.
- **Dependencies:** Consumed by Qt plugin loader via `Q_PLUGIN_METADATA` in `qeglfskmsvsp2main.cpp`.
- **Integration role:** Enables selecting this backend when EGLFS asks for `eglfs_kms_vsp2`.
- **Risks:** Key mismatch would make plugin undiscoverable.
- **Study notes:** Small but critical registration contract between build artifact and runtime loader.

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_kms_vsp2/qeglfskmsvsp2device.cpp`
- **Purpose:** Concrete KMS device wrapper for VSP2 path; owns DRM FD and GBM device lifecycle.
- **Important symbols/config:** `open()`, `close()`, `nativeDisplay()`, `gbmDevice()`, `createScreen()`.
- **Dependencies:** `qt_safe_open/close`, `gbm_create_device/destroy`, `QEglFSKmsVsp2Screen`.
- **Integration role:** Supplies native display handle to EGL setup and creates per-output screen objects.
- **Risks:** `createHeadlessScreen()` and cloning registration are unimplemented; runtime warnings for those paths.
- **Study notes:** Cleanup order is explicit (GBM first, then FD), which matters for resource safety.

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_kms_vsp2/qeglfskmsvsp2device.h`
- **Purpose:** Declares VSP2-specific `QEglFSKmsDevice` subclass.
- **Important symbols/config:** Overrides for open/close, native display, screen creation, cloning API; `m_gbm_device`.
- **Dependencies:** Private Qt EGLFS KMS API (`qeglfskmsdevice_p.h`), `gbm.h`.
- **Integration role:** Type boundary used by integration/screen code for GBM access.
- **Risks:** Private Qt headers imply ABI fragility across Qt internals.
- **Study notes:** `Q_DISABLE_COPY` enforces unique ownership of FD/GBM state.

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_kms_vsp2/qeglfskmsvsp2integration.cpp`
- **Purpose:** Main EGLFS integration logic for VSP2+KMS+GBM: display creation, window/surface path, presenting.
- **Important symbols/config:** `createDisplay()`, `createNativeOffscreenWindow()`, `presentBuffer()`, `createDevice()`, inner `QEglFSKmsVsp2Window::resetSurface()`.
- **Dependencies:** EGL extension probes (`EGL_KHR/MESA_platform_gbm`), GBM, DRM headers, `QDeviceDiscovery`.
- **Integration role:** Bridges Qt window/swap flow to `QEglFSKmsVsp2Screen::flip()` and device discovery.
- **Risks:** Offscreen window is always `1x1 XRGB8888`; TODO in `destroyNativeWindow`; assumes screen handle is VSP2 screen type.
- **Study notes:** Has robust fallback from platform-EGL APIs to legacy `eglGetDisplay/eglCreateWindowSurface`.

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_kms_vsp2/qeglfskmsvsp2integration.h`
- **Purpose:** Interface declaration for the VSP2 integration class.
- **Important symbols/config:** Overrides for display creation, offscreen window lifecycle, present path, custom window creation, device factory.
- **Dependencies:** `qeglfskmsintegration_p.h` (private Qt platform API).
- **Integration role:** Contract consumed by plugin factory (`create()` in main cpp).
- **Risks:** Private header usage ties this plugin tightly to matching Qt internals.
- **Study notes:** Minimal API surface; most behavior implemented in `.cpp`.

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_kms_vsp2/qeglfskmsvsp2main.cpp`
- **Purpose:** Qt plugin entry point/factory.
- **Important symbols/config:** `QEglFSKmsVsp2IntegrationPlugin`, `Q_PLUGIN_METADATA(... FILE "eglfs_kms_vsp2.json")`, `create()`.
- **Dependencies:** Qt plugin system, EGLFS device integration factory interface.
- **Integration role:** Runtime registration and object construction boundary.
- **Risks:** Metadata IID/JSON mismatch would break loading.
- **Study notes:** Very thin wrapper; no runtime logic beyond factory instantiation.

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_kms_vsp2/qeglfskmsvsp2screen.cpp`
- **Purpose:** Per-screen compositor path: GBM buffer acquisition, VSP2 blend scheduling, DRM mode-set/pageflip.
- **Important symbols/config:** `createSurface()`, `flip()`, `blendAndFlipDrm()`, `ensureModeSet()`, `initDumbFrameBuffer()`, async `Blender::event()`.
- **Dependencies:** `gbm`, DRM/KMS ioctls (`drmModeSetCrtc`, `drmModePageFlip`, `drmWaitVBlank`), `QVsp2BlendingDevice`, Qt event loop.
- **Integration role:** Core frame pipeline: compositor GBM buffer -> dmabuf -> VSP2 blend -> dumb FB -> DRM flip.
- **Risks:** Many TODOs/hardcoded assumptions (32bpp, ARGB8888, secondary vblank, limited plane support); several fatal exits on ioctl failures; potential fd/resource leaks around dumb buffers and dmabuf conversions.
- **Study notes:** Uses posted `QEvent::User` to serialize blending on event loop because screen class is not `QObject`.

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_kms_vsp2/qeglfskmsvsp2screen.h`
- **Purpose:** Declares VSP2 screen class and native VSP2 layer-control interface implementation.
- **Important symbols/config:** `QNativeInterface::Private::QVsp2Screen` methods (`addLayer`, `setLayerBuffer/Position/Alpha`, `removeLayer`), double framebuffer state, GBM BO tracking.
- **Dependencies:** `qeglfskmsscreen_p.h`, `qvsp2blendingdevice.h`, `gbm.h`, Qt private QPA interface.
- **Integration role:** Exposes API used by Qt/native clients to submit extra layers for hardware blending.
- **Risks:** Callback list uses raw function pointers (`QList<void (*)()>`), no ownership semantics.
- **Study notes:** Distinguishes two buffer domains: pre-blend compositor GBM BO vs post-blend DRM framebuffers.

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_kms_vsp2/qlinuxmediadevice.cpp`
- **Purpose:** Utility wrapper around Linux media controller + V4L2 subdevice/video ioctls.
- **Important symbols/config:** `QLinuxMediaDevice`, nested `CaptureSubDevice`/`OutputSubDevice`, helpers for links/pads/entity lookup, format/crop/compose/alpha, stream control.
- **Dependencies:** `mediactl`/`v4l2subdev` C APIs, `ioctl` with `VIDIOC_*`, `linux/v4l2-mediabus`.
- **Integration role:** Abstraction used by `QVsp2BlendingDevice` to configure VSP2 media graph and queue dmabuf buffers.
- **Risks:** Frequent hardcoded one-plane assumptions and 4-byte pixel math; minimal fd lifecycle management (subdevice fds opened, no explicit closes here); heavy runtime dependence on exact kernel/media topology.
- **Study notes:** Includes compatibility overload trick for `media_get_entity_by_name` signature changes across v4l-utils versions.

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_kms_vsp2/qlinuxmediadevice.h`
- **Purpose:** Public declaration of media-controller helper used by VSP2 backend internals.
- **Important symbols/config:** device graph APIs (`parseLink`, `parsePad`, link toggles), nested capture/output queueing APIs, static subdev format/selection/alpha helpers.
- **Dependencies:** V4L2 mediabus types, forward-declared mediactl structs.
- **Integration role:** Defines reusable low-level control surface consumed by blend device class.
- **Risks:** API exposes raw `media_*` pointers and integer fds directly, increasing misuse potential.
- **Study notes:** Defaults imply ARGB/ABGR32 path (`MEDIA_BUS_FMT_ARGB8888_1X32`, `V4L2_PIX_FMT_ABGR32`).

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_kms_vsp2/qvsp2blendingdevice.cpp`
- **Purpose:** Hardware compositor controller for Renesas VSP2 media pipeline.
- **Important symbols/config:** ctor graph wiring (`/dev/media0`, `fe960000.vsp`, 5 inputs), `enableInput/disableInput`, `setInputBuffer/Position/Alpha`, `blend()`, `hasContinuousLayers()`, `setInputFormat()`.
- **Dependencies:** `QLinuxMediaDevice`, media link/pad strings, V4L2/DRM fourcc mapping helpers.
- **Integration role:** Receives layer buffers from screen, programs media graph, runs stream on/off, writes blended output to target dmabuf.
- **Risks:** Strong platform assumptions (fixed media node/name, exactly 5 inputs); hardcoded bpp=4; strict “continuous layers from 0” requirement can reject sparse layer use; partial recovery paths after queue/stream failures.
- **Study notes:** Tracks `m_dirty` to skip unnecessary blends and batches buffer updates until blend time.

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_kms_vsp2/qvsp2blendingdevice.h`
- **Purpose:** Declares VSP2 blending orchestrator and per-input state model.
- **Important symbols/config:** `Input` struct (enable flag, geometry/alpha, dmabuf metadata, media pads/links/subdevices), `m_wpfOutput`, `m_dirty`.
- **Dependencies:** `qlinuxmediadevice.h`, Qt containers/geometry types.
- **Integration role:** Central state holder used by `QEglFSKmsVsp2Screen` for layer management and frame blending.
- **Risks:** Raw pointers for subdevice wrappers/pads/links with no visible ownership cleanup in header.
- **Study notes:** Class is intentionally narrow: configure inputs + execute blend to output dmabuf; no threading primitives shown.

