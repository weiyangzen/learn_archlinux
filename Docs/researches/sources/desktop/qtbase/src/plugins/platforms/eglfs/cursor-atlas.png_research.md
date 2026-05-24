# Research: sources/desktop/qtbase/src/plugins/platforms/eglfs/cursor-atlas.png

Source group: `group-014562-20653cf9cdf4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/CMakeLists.txt`
- **Purpose:** Builds the EGLFS platform plugin stack: internal `EglFSDeviceIntegrationPrivate` module, `QEglFSIntegrationPlugin` (`qeglfs`), and device-integration subplugins.
- **Important symbols/configuration:**
  - Chooses `_device_integration` from feature flags (`QT_FEATURE_eglfs_gbm`, `..._egldevice`, `..._viv`, `..._brcm`, `..._openwfd`).
  - Exposes `QT_QPA_DEFAULT_EGLFS_INTEGRATION` as a cache string.
  - Defines `EGLFS_PREFERRED_PLUGIN=${QT_QPA_DEFAULT_EGLFS_INTEGRATION}`, `QT_EGL_NO_X11`, `QT_BUILD_EGL_DEVICE_LIB`.
  - Conditionally adds OpenGL sources (`qeglfscontext`, `qeglfscursor`) only with `QT_FEATURE_opengl`.
  - Conditionally embeds cursor resources (`cursor-atlas.png`, `cursor.json`) only with `QT_FEATURE_cursor`.
- **Dependencies:** `EGL::EGL`, Qt private libs (`CorePrivate`, `GuiPrivate`, `FbSupportPrivate`, `DeviceDiscoverySupportPrivate`), optional `InputSupportPrivate`, optional `PlatformGraphics::PlatformGraphics`, optional `OpenGLPrivate`.
- **Integration role:** Central build-time orchestrator for EGLFS backend selection and plugin packaging; links main entrypoint (`qeglfsmain.cpp`) to the internal EGLFS integration library and subdirectory `deviceintegration`.
- **Risks:** Default integration depends on feature ordering; misconfigured feature set can silently change runtime backend. Private Qt APIs increase internal coupling. Cursor resources absent if cursor feature disabled.
- **Study notes:** Track how `EGLFS_PREFERRED_PLUGIN` is consumed in `qeglfsintegration*` and how `deviceintegration/` plugins match these names.

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/cursor-atlas.png`
- **Purpose:** Atlas bitmap for software/hardware cursor shapes used by EGLFS cursor handling.
- **Important symbols/configuration:** Binary PNG; header indicates indexed-color image (palette-based). From IHDR bytes, likely `256x96`.
- **Dependencies:** Loaded via Qt resource system (`:/cursor-atlas.png`) referenced by `cursor.json`.
- **Integration role:** Provides sprite sheet frames for cursor types; indexing/layout is interpreted by cursor metadata.
- **Risks:** Atlas layout must stay in sync with `cursorsPerRow` and hotspot list; visual regressions are easy if edited without metadata updates.
- **Study notes:** Validate frame grid dimensions and cursor ordering against `qeglfscursor` parsing logic.

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/cursor.json`
- **Purpose:** Metadata describing how to map cursor atlas frames to cursor hotspots.
- **Important symbols/configuration:**
  - `"image": ":/cursor-atlas.png"`
  - `"cursorsPerRow": 8`
  - `"hotSpots"` list with 22 `[x, y]` entries.
- **Dependencies:** Consumed by EGLFS cursor code (built when `QT_FEATURE_cursor` + OpenGL path active).
- **Integration role:** Data contract between static resource image and runtime cursor hit-point behavior.
- **Risks:** Hotspot count/order mismatch with expected cursor enum/order can cause incorrect click targets; off-by-one atlas indexing can misrender cursor type.
- **Study notes:** Map hotspot indices to Qt cursor shapes in `qeglfscursor` implementation to confirm ordering assumptions.

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/eglfs.json`
- **Purpose:** Plugin metadata file advertising the platform key.
- **Important symbols/configuration:** `"Keys": ["eglfs"]`.
- **Dependencies:** Referenced by `Q_PLUGIN_METADATA(... FILE "eglfs.json")` in `qeglfsmain.cpp`.
- **Integration role:** Enables Qt plugin loader/factory lookup for `-platform eglfs` (or equivalent selection).
- **Risks:** Key mismatch breaks plugin discovery despite successful build.
- **Study notes:** Confirm plugin output name (`qeglfs`) and metadata key (`eglfs`) alignment in platform selection path.

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/qeglfsmain.cpp`
- **Purpose:** Minimal Qt platform integration plugin entrypoint for EGLFS.
- **Important symbols/configuration:**
  - `QEglFSIntegrationPlugin : QPlatformIntegrationPlugin`.
  - `Q_PLUGIN_METADATA(IID ... FILE "eglfs.json")`.
  - `create(const QString& system, ...)` returns `new QEglFSIntegration` when `system == "eglfs"` (case-insensitive).
- **Dependencies:** Qt QPA plugin API (`qplatformintegrationplugin.h`), private EGLFS integration implementation (`qeglfsintegration_p.h`), metadata file `eglfs.json`.
- **Integration role:** Runtime factory bridge from plugin loader to concrete `QEglFSIntegration` instance.
- **Risks:** Hardcoded key check means metadata/string drift causes null returns; direct use of private header ties plugin to internal ABI.
- **Study notes:** Follow `QEglFSIntegration` constructor/init path to understand device integration selection and runtime environment handling.

