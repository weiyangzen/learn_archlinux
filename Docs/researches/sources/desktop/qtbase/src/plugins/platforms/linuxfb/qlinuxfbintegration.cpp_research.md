# Research: sources/desktop/qtbase/src/plugins/platforms/linuxfb/qlinuxfbintegration.cpp

Source group: `group-014583-be6753c4a278`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/plugins/platforms/linuxfb/CMakeLists.txt`
- **Purpose**: Defines the `QLinuxFbIntegrationPlugin` Qt platform plugin build target (`qlinuxfb`) and wires optional backends.
- **Important symbols/config**:
  - `qt_internal_add_plugin(... PLUGIN_TYPE platforms ...)`
  - `DEFAULT_IF "linuxfb" IN_LIST QT_QPA_PLATFORMS` controls default inclusion.
  - `QT_NO_FOREACH` compile define.
- **Dependencies**:
  - Core set: `Qt::Core`, `Qt::Gui`, `Qt::FbSupportPrivate`, plus private Qt internals.
  - Optional: `Qt::InputSupportPrivate` and `Qt::KmsSupportPrivate`.
- **Integration role**: Build-time switchboard deciding whether linuxfb includes classic fbdev path only, or also input/KMS-enhanced code.
- **Risks**:
  - Heavy reliance on private Qt modules increases internal API churn risk.
  - Feature availability depends on target presence (`TARGET ...Private`) and may vary by build config.
- **Study notes**: Track how `qt_internal_extend_target` conditions map to `QT_CONFIG(...)` branches used in source.

---

### `sources/desktop/qtbase/src/plugins/platforms/linuxfb/linuxfb.json`
- **Purpose**: Plugin metadata key registration.
- **Important symbols/config**:
  - `"Keys": ["linuxfb"]` is the lookup token used by Qt platform plugin loading.
- **Dependencies**: Consumed by `Q_PLUGIN_METADATA(... FILE "linuxfb.json")`.
- **Integration role**: Connects runtime platform string (`linuxfb`) to this plugin binary.
- **Risks**: Key mismatch would silently prevent plugin selection.
- **Study notes**: Keep key aligned with `main.cpp` string comparison and deployment docs (`-platform linuxfb` / env usage).

---

### `sources/desktop/qtbase/src/plugins/platforms/linuxfb/main.cpp`
- **Purpose**: Qt plugin entry point/factory for linuxfb integration.
- **Important symbols/config**:
  - `QLinuxFbIntegrationPlugin : QPlatformIntegrationPlugin`
  - `Q_PLUGIN_METADATA(IID ... FILE "linuxfb.json")`
  - `create(const QString &system, const QStringList &paramList)` returns `new QLinuxFbIntegration(paramList)` when `system == "linuxfb"` (case-insensitive).
- **Dependencies**: `qpa/qplatformintegrationplugin.h`, `qlinuxfbintegration.h`.
- **Integration role**: Runtime factory bridge between Qt plugin loader and platform integration object.
- **Risks**: Minimal; unknown key returns `nullptr` by design.
- **Study notes**: `paramList` is passed through to screen backend parsing later (`QLinuxFbScreen` / DRM screen).

---

### `sources/desktop/qtbase/src/plugins/platforms/linuxfb/qlinuxfbdrmscreen.cpp`
- **Purpose**: Experimental DRM dumb-buffer backend for linuxfb (double-buffered page-flip path).
- **Important symbols/config**:
  - `Q_LOGGING_CATEGORY(qLcFbDrm, "qt.qpa.fb")`
  - `BUFFER_COUNT = 2`
  - `QLinuxFbDevice : QKmsDevice` manages DRM fd, outputs, dumb buffers, mode setting, page flips.
  - Format/depth helpers: `bppForDrmFormat`, `depthForDrmFormat`, `formatForDrmFormat`.
  - `QLinuxFbDrmScreen::initialize()` creates KMS config/device, discovers outputs, allocates FBs, sets mode, initializes compositor/cursor.
  - `doRedraw()` composites dirty regions into current back buffer then flips.
- **Dependencies**:
  - Qt private KMS/Fb internals: `QKmsDevice`, `QKmsScreenConfig`, `QFbScreen`, `QFbCursor`.
  - DRM/libdrm ioctls + mmap (`drmIoctl`, `drmModeAddFB2`, `drmModePageFlip`, `drmHandleEvent`).
- **Integration role**: Optional accelerated-ish path selected by env (`QT_QPA_FB_DRM`) via `QLinuxFbIntegration`; still single-screen in practice (`output(0)`).
- **Risks**:
  - Explicit TODOs: multiscreen ownership model, device discovery, mode restore parity, `grabWindow`.
  - Blocking flip wait loop (`drmHandleEvent`) can stall redraw path.
  - Error handling in `createFramebuffers()` early-returns without full rollback.
  - Hardcoded initial device path `/dev/dri/card0` in constructor.
- **Study notes**:
  - Understand lifecycle symmetry: `createFramebuffers`/`destroyFramebuffers`, `setMode` + `cleanup`.
  - Track dirty-region per buffer logic (`output->dirty[i]`) and flip index mutation via callback.

---

### `sources/desktop/qtbase/src/plugins/platforms/linuxfb/qlinuxfbdrmscreen.h`
- **Purpose**: Declares DRM-backed screen class implementing `QFbScreen`.
- **Important symbols/config**:
  - `QLinuxFbDrmScreen` overrides `initialize`, `doRedraw`, `grabWindow`.
  - Holds `QKmsScreenConfig *m_screenConfig`, `QLinuxFbDevice *m_device`.
- **Dependencies**: `QtFbSupport/private/qfbscreen_p.h`; forward decls for KMS/device types.
- **Integration role**: Linuxfb screen abstraction for DRM path selected by integration layer.
- **Risks**: Raw pointers require strict destructor ordering (implemented in `.cpp`).
- **Study notes**: Compare interface parity with `QLinuxFbScreen` to see backend interchangeability.

---

### `sources/desktop/qtbase/src/plugins/platforms/linuxfb/qlinuxfbintegration.cpp`
- **Purpose**: Core linuxfb `QPlatformIntegration` implementation (screen setup, event loop hooks, backing store/window classes, input setup).
- **Important symbols/config**:
  - Constructor chooses backend:
    - DRM screen when `QT_CONFIG(kms)` and `QT_QPA_FB_DRM != 0`.
    - Otherwise `QLinuxFbScreen`.
  - `initialize()` adds screen, creates input context, VT handler, optional input handlers.
  - `hasCapability`: threaded pixmaps true; window management/RHI false.
  - `createInputHandlers()` env-driven selection:
    - `libinput` unless `QT_QPA_FB_NO_LIBINPUT`.
    - optional `tslib` when `QT_QPA_FB_TSLIB`.
    - `evdev` keyboard/mouse/touch fallback.
  - Evdev keymap APIs: `loadKeymap`, `switchLang`.
- **Dependencies**:
  - Qt private QPA/Fb/Input internals (`QFbWindow`, `QFbBackingStore`, `QFbVtHandler`, evdev/libinput/tslib managers).
- **Integration role**: Central orchestrator linking plugin factory to concrete screen backend and input stack.
- **Risks**:
  - Environment-variable driven branching can produce hard-to-debug runtime permutations.
  - If screen init fails, plugin stays loaded but unusable (`qWarning` only).
  - Uses many private APIs with upgrade fragility.
- **Study notes**:
  - Map env knobs: `QT_QPA_FB_DRM`, `QT_QPA_FB_DISABLE_INPUT`, `QT_QPA_FB_NO_LIBINPUT`, `QT_QPA_FB_TSLIB`.
  - Verify how VT handling interacts with tty mode changes in fbdev backend.

---

### `sources/desktop/qtbase/src/plugins/platforms/linuxfb/qlinuxfbintegration.h`
- **Purpose**: Declares linuxfb integration class and optional native interface for evdev key mapping.
- **Important symbols/config**:
  - Inherits `QPlatformIntegration`, `QPlatformNativeInterface`, and conditionally `QNativeInterface::Private::QEvdevKeyMapper`.
  - Declares platform factory methods (window/backing store/event dispatcher/font/services/input context/native interface).
  - Private state: primary screen, input context, font DB, services, VT handler, optional keyboard manager.
- **Dependencies**: QPA headers and private keymapper header.
- **Integration role**: API contract used by plugin entrypoint and Qt platform abstraction.
- **Risks**: Conditional interface inheritance (`QT_CONFIG(evdev)`) changes available runtime native functions by build.
- **Study notes**: Pair with `.cpp` for lifecycle ownership; destructor explicitly removes screen from window system.

---

### `sources/desktop/qtbase/src/plugins/platforms/linuxfb/qlinuxfbscreen.cpp`
- **Purpose**: Classic fbdev backend implementation for linux framebuffer devices (`/dev/fb*`) with software composition.
- **Important symbols/config**:
  - Device/TTY helpers: `openFramebufferDevice`, `openTtyDevice`, `switchToGraphicsMode`, `blankScreen`, `resetTty`.
  - Display derivation helpers: `determineDepth`, `determineGeometry`, `determinePhysicalSize`, `determineFormat`.
  - `initialize()` parses args (`fb=`, `tty=`, `size=`, `offset=`, `mmsize=`, `nographicsmodeswitch`), opens fb, reads `FBIOGET_*`, mmaps memory, sets compositor/cursor, switches tty mode.
  - `doRedraw()` paints dirty regions from compositor image to mapped fb image.
  - `grabWindow()` snapshots from composited framebuffer image.
- **Dependencies**:
  - Linux fb/tty ioctls (`linux/fb.h`, `linux/kd.h`) and POSIX APIs (`mmap`, `ioctl`, `open`, `access`).
  - Qt FbSupport (`QFbScreen`, `QFbCursor`, `QFbWindow`) and painting (`QPainter`).
- **Integration role**: Default linuxfb rendering path when DRM backend not selected/available.
- **Risks**:
  - Direct kernel interface usage is hardware/driver-specific; format detection may fail (`Format_Invalid` possible).
  - TTY mode changes may fail silently in remote/privilege-limited contexts.
  - Manual mmap offset arithmetic and raw fd lifecycle are error-prone.
- **Study notes**:
  - Understand geometry offset handling versus full virtual fb layout.
  - Review redraw path for partial updates and compositor image assumptions.

---

### `sources/desktop/qtbase/src/plugins/platforms/linuxfb/qlinuxfbscreen.h`
- **Purpose**: Declares fbdev-backed `QFbScreen` implementation.
- **Important symbols/config**:
  - `QLinuxFbScreen` overrides `initialize`, `doRedraw`, `grabWindow`.
  - State includes parsed args, fb/tty fds, mapped memory metadata, screen image, blitter pointer.
- **Dependencies**: `QtFbSupport/private/qfbscreen_p.h`, Qt image/painter types via implementation.
- **Integration role**: Concrete screen object instantiated by `QLinuxFbIntegration` as non-DRM primary screen.
- **Risks**: Raw fd and pointer members require strict cleanup (handled in destructor).
- **Study notes**: Struct `mMmap` stores base+offset model; destructor unmaps using `data - offset`, worth checking for correctness during future refactors.

