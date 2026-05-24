# Research: sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_brcm/qeglfsbrcmintegration.cpp

Source group: `group-014565-1a05923b89ab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_brcm/eglfs_brcm.json`
**Purpose**
- Plugin metadata declaring the device integration key for EGLFS Broadcom backend.

**Important symbols / configuration**
- `"Keys": ["eglfs_brcm"]`: factory lookup key used by Qt’s EGLFS device-integration plugin loader.

**Dependencies**
- Consumed by Qt plugin metadata system via `Q_PLUGIN_METADATA(... FILE "eglfs_brcm.json")`.

**Integration role**
- Binds runtime plugin discovery name to the `QEglFSBrcmIntegrationPlugin` implementation.

**Risks**
- Key mismatch would make plugin undiscoverable even if compiled.

**Study notes**
- Check where EGLFS chooses integration key (env/config) to confirm selection path for `eglfs_brcm`.

---

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_brcm/qeglfsbrcmintegration.cpp`
**Purpose**
- Implements Broadcom/DispmanX-specific EGLFS device integration: host init, display open/close, screen sizing, native window/layer create-destroy, and capability reporting.

**Important symbols / configuration**
- `static DISPMANX_DISPLAY_HANDLE_T dispman_display`: process-global display handle.
- `createDispmanxLayer(...)` / `destroyDispmanxLayer(...)`: wraps `vc_dispmanx_*` element lifecycle and alloc/free of `EGL_DISPMANX_WINDOW_T`.
- `getDisplayId()`: reads `QT_QPA_EGLFS_DISPMANX_ID` and clamps to range `0..6`, fallback `0`.
- `platformInit()` calls `bcm_host_init()`.
- `platformDisplay()` opens DispmanX display and returns `EGL_DEFAULT_DISPLAY`.
- `screenSize()` uses `graphics_get_display_size`.
- `createNativeWindow(...)`: creates z=1 layer at `(0,0)`; alpha mode depends on `QSurfaceFormat::hasAlpha()`.
- `hasCapability(...)`: reports true for `ThreadedPixmaps`, `OpenGL`, `ThreadedOpenGL`, `BufferQueueingOpenGL`.

**Dependencies**
- Broadcom stack: `<bcm_host.h>`, DispmanX APIs, `EGL_DISPMANX_WINDOW_T`.
- Qt platform internals: `QEglFSDeviceIntegration` contract, `QPlatformIntegration::Capability`, `QSurfaceFormat`, env helpers.

**Integration role**
- Concrete backend that adapts generic EGLFS device interface to Raspberry Pi-era Broadcom firmware display pipeline.

**Risks**
- Global `dispman_display` can be fragile for multi-display or re-init scenarios.
- No explicit error checks for `vc_dispmanx_display_open`, `vc_dispmanx_update_start`, `element_add/remove`, or `graphics_get_display_size`.
- Manual heap allocation for `EGL_DISPMANX_WINDOW_T`; misuse of destroy path would leak.
- Assumes valid lifecycle ordering (`platformDisplay` before window creation, proper single-threaded ownership).

**Study notes**
- Verify how many windows EGLFS BRCM expects concurrently and whether z-order `1` is intentional/fixed.
- Compare with other EGLFS backends for error handling and capability parity.

---

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_brcm/qeglfsbrcmintegration.h`
**Purpose**
- Declares `QEglFSBrcmIntegration`, the Broadcom-specific subclass of `QEglFSDeviceIntegration`.

**Important symbols / configuration**
- Overrides: `platformInit`, `platformDestroy`, `platformDisplay`, `screenSize`, `createNativeWindow`, `destroyNativeWindow`, `hasCapability`.

**Dependencies**
- `private/qeglfsdeviceintegration_p.h` (Qt internal/private API).

**Integration role**
- Interface contract surface used by EGLFS core and plugin factory.

**Risks**
- Reliance on private Qt header implies internal API coupling and potential breakage across Qt internal refactors.

**Study notes**
- Map each override to base-class call sites to understand runtime sequence guarantees.

---

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_brcm/qeglfsbrcmmain.cpp`
**Purpose**
- Registers the BRCM EGLFS integration as a Qt plugin and provides factory creation hook.

**Important symbols / configuration**
- `QEglFSBrcmIntegrationPlugin : QEglFSDeviceIntegrationPlugin`.
- `Q_PLUGIN_METADATA(IID QEglFSDeviceIntegrationFactoryInterface_iid FILE "eglfs_brcm.json")`.
- `create()` returns `new QEglFSBrcmIntegration`.

**Dependencies**
- Qt plugin system (`Q_OBJECT`, metadata IID).
- Base plugin class `QEglFSDeviceIntegrationPlugin`.
- Metadata file `eglfs_brcm.json`.

**Integration role**
- Entry point loaded by Qt at runtime to instantiate this backend when key/IID match.

**Risks**
- Metadata IID/file mismatch or moc/build misconfiguration would prevent plugin loading.
- Factory always allocates; ownership expectations must match Qt plugin framework.

**Study notes**
- Confirm build target emits a loadable plugin artifact in expected EGLFS deviceintegration path.

