# Research: sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_emu/qeglfsemulatorintegration.cpp

Source group: `group-014566-9de6931ba51d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_emu/CMakeLists.txt`
- **Purpose:** Builds the `QEglFSEmulatorIntegrationPlugin` EGLFS device-integration plugin for Qt Emulator environments.
- **Important symbols/config:**
  - `qt_internal_add_plugin(...)`
  - `OUTPUT_NAME qeglfs-emu-integration`
  - `PLUGIN_TYPE egldeviceintegrations`
  - `DEFINES QT_EGL_NO_X11` (forces EGL path without X11 assumptions)
- **Dependencies:** `Qt::Core`, `Qt::CorePrivate`, `Qt::EglFSDeviceIntegrationPrivate`, `Qt::Gui`, `Qt::GuiPrivate`, plus local `../../api` includes.
- **Integration role:** Registers this plugin as an EGLFS backend option that can be selected by key (`eglfs_emu` metadata).
- **Risks:** Uses private Qt APIs (`*Private` libs), so tighter coupling to Qt internals and higher upgrade fragility.
- **Study notes:** Map this with other `eglfs_*` plugins to compare capability flags and screen bootstrap behavior.

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_emu/eglfs_emu.json`
- **Purpose:** Plugin metadata key declaration.
- **Important symbols/config:** `"Keys": ["eglfs_emu"]`.
- **Dependencies:** Consumed by `Q_PLUGIN_METADATA` in plugin entrypoint.
- **Integration role:** Enables runtime lookup/selection of this integration via Qt’s plugin factory.
- **Risks:** Key mismatch with expected runtime selection string would make plugin undiscoverable.
- **Study notes:** Verify how EGLFS chooses integration key (env vars / platform args) in `qeglfsintegration`.

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_emu/qeglfsemulatorintegration.cpp`
- **Purpose:** Core device integration logic: discover emulator displays, register Qt screens, and route window creation to selected emulator display.
- **Important symbols/config:**
  - Runtime-resolved extension funcs: `qgsGetDisplays`, `qgsSetDisplay` via `eglGetProcAddress`.
  - `usesDefaultScreen() -> false` to bypass default EGLFS screen and inject emulator-provided screen list.
  - `screenInit()` parses JSON array and calls `QWindowSystemInterface::handleScreenAdded(new QEglFSEmulatorScreen(...))`.
  - `createNativeWindow(...)` sets active display then returns unique synthetic native window IDs via atomic counter.
  - Capabilities enabled: `ThreadedPixmaps`, `OpenGL`, `ThreadedOpenGL`.
- **Dependencies:** EGL extension hooks, Qt JSON classes, QPA window system interface, `QEglFSEmulatorScreen`.
- **Integration role:** Bridge layer between emulator-specific multi-display API and generic Qt EGLFS/QPA screen/window lifecycle.
- **Risks:**
  - Hard failure (`qFatal`) if extensions are unavailable.
  - Trusts external JSON shape/types; malformed/partial data can yield incomplete screen state.
  - Synthetic `EGLNativeWindowType` IDs rely on backend tolerance for non-real native handles.
- **Study notes:** Confirm expected JSON contract from emulator side and where `setDisplay` impacts context/surface binding.

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_emu/qeglfsemulatorintegration.h`
- **Purpose:** Declares emulator EGLFS integration class and extension function pointer types.
- **Important symbols/config:**
  - `PFNQGSGETDISPLAYSPROC`, `PFNQGSSETDISPLAYPROC`.
  - `QEglFSEmulatorIntegration : QEglFSDeviceIntegration`.
  - Overridden hooks: `platformInit`, `platformDestroy`, `usesDefaultScreen`, `screenInit`, `hasCapability`, `createNativeWindow`.
- **Dependencies:** `qeglfsdeviceintegration_p.h` (private), EGL function pointer macros/types.
- **Integration role:** Defines contract points that EGLFS calls during platform/screen/window init.
- **Risks:** Public members `getDisplays`/`setDisplay` are mutable and not encapsulated; no explicit null-initialization shown here (constructor sets them).
- **Study notes:** Compare with other device integration headers for common override patterns and safety checks.

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_emu/qeglfsemulatorscreen.cpp`
- **Purpose:** Implements emulator-backed `QEglFSScreen` with properties populated from JSON description.
- **Important symbols/config:**
  - Constructor uses `QEglFSScreen(eglGetDisplay(EGL_DEFAULT_DISPLAY))`.
  - `initFromJsonObject(...)` parses keys: `id`, `description`, `geometry`, `depth`, `format`, `physicalSize`, `refreshRate`, `nativeOrientation`, `orientation`.
  - `logicalBaseDpi()` fixed to `QDpi(100, 100)`.
- **Dependencies:** Qt JSON API, Qt string literals (`"_L1"`), EGL default display, `QEglFSScreen` private API.
- **Integration role:** Converts emulator-reported display metadata into Qt screen abstraction consumed by QPA and app-facing screen APIs.
- **Risks:**
  - Members like `m_depth`, `m_format`, `m_refreshRate`, orientations are not explicitly initialized in initializer list; missing JSON fields may leave indeterminate state unless class defaults elsewhere.
  - Uses numeric casts for enum-like fields without validation.
  - Fixed DPI may not reflect physical truth.
- **Study notes:** High-priority to verify default member initialization expectations in this Qt branch; this is the main correctness hotspot.

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_emu/qeglfsemulatorscreen.h`
- **Purpose:** Declares screen wrapper class carrying emulator screen metadata.
- **Important symbols/config:**
  - Overrides geometry/depth/format/DPI/refresh/orientation/name getters.
  - Private state mirrors JSON payload fields.
  - `uint id() const` used by integration when selecting render target.
- **Dependencies:** `qeglfsemulatorintegration.h`, `qeglfsscreen_p.h`, `QJsonObject`.
- **Integration role:** Data object + behavior endpoint for Qt’s screen subsystem under emulator mode.
- **Risks:** Same initialization concern visible from field declarations (no in-class defaults).
- **Study notes:** Track call sites relying on `id()` and `name()` for mapping/debugging multi-screen behavior.

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_emu/qeglfsemumain.cpp`
- **Purpose:** Qt plugin entrypoint wiring factory metadata to concrete integration instance.
- **Important symbols/config:**
  - `QEglFSEmulatorIntegrationPlugin : QEglFSDeviceIntegrationPlugin`.
  - `Q_PLUGIN_METADATA(... FILE "eglfs_emu.json")`.
  - `create() override { return new QEglFSEmulatorIntegration; }`.
- **Dependencies:** Qt plugin system, EGLFS device integration plugin interface.
- **Integration role:** Dynamic loader hook so Qt can instantiate emulator integration at runtime.
- **Risks:** Minimal; mostly factory boilerplate.
- **Study notes:** If plugin load issues occur, inspect IID/key consistency across this file and JSON metadata first.

