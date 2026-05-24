# Research: sources/desktop/qtbase/src/plugins/platforms/bsdfb/qbsdfbintegration.cpp

Source group: `group-014554-4b53d2493ef1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/bsdfb/bsdfb.json`
- Purpose: Plugin metadata mapping platform key `bsdfb` so Qt’s platform factory can discover/load this backend.
- Important symbols/config: `Keys: ["bsdfb"]` is the lookup token used by QPA selection (for example `-platform bsdfb`).
- Dependencies: Consumed by Qt plugin metadata system via `Q_PLUGIN_METADATA(... FILE "bsdfb.json")`.
- Integration role: Entry-point identifier tying runtime platform selection to this plugin binary.
- Risks: Key mismatch would make plugin undiscoverable.
- Study notes: Minimal file; behavior is entirely in C++ plugin/integration classes.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/bsdfb/main.cpp`
- Purpose: Declares and exports the `QBsdFbIntegrationPlugin` QPA plugin class.
- Important symbols/config:
  - `QBsdFbIntegrationPlugin : QPlatformIntegrationPlugin`
  - `Q_PLUGIN_METADATA(... FILE "bsdfb.json")`
  - `create(const QString& system, const QStringList& paramList)` returning `QBsdFbIntegration` only when `system == "bsdfb"` (case-insensitive).
- Dependencies: `qplatformintegrationplugin.h`, local `qbsdfbintegration.h`, Qt string literal helper `_L1`.
- Integration role: Factory bridge between Qt plugin loader and the concrete integration instance.
- Risks: If `system` token changes or metadata key diverges, backend won’t instantiate.
- Study notes: `paramList` is passed through to integration ctor; no validation here.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/bsdfb/qbsdfbintegration.cpp`
- Purpose: Implements platform integration lifecycle for BSD framebuffer backend.
- Important symbols/config:
  - Constructor builds `QGenericUnixFontDatabase` and `QBsdFbScreen`.
  - `initialize()` adds screen via `QWindowSystemInterface::handleScreenAdded`, creates input context/native interface/VT handler.
  - Env flags:
    - `QT_QPA_FB_DISABLE_INPUT` disables input handler creation.
    - `QT_QPA_FB_TSLIB` (if `QT_CONFIG(tslib)`) enables `QTsLibMouseHandler`.
  - Capability declarations: `ThreadedPixmaps=true`, `WindowManagement=false`, `RhiBasedRendering=false`.
  - Window/backing store types: `QFbWindow`, `QFbBackingStore`.
- Dependencies: Qt GUI private Unix infrastructure, QtFbSupport (`QFbVtHandler`, `QFbWindow`, `QFbBackingStore`, `QFbCursor`), QPA interfaces, optional QtInputSupport tslib.
- Integration role: Core glue between Qt event/render/input abstractions and `QBsdFbScreen`.
- Risks:
  - Uses many private Qt headers (`*_p.h`), increasing upgrade fragility.
  - No advanced window manager/RHI support by design.
  - Input behavior highly environment-variable-driven.
- Study notes: Destructor explicitly emits screen removal event; plugin appears single-screen oriented.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/bsdfb/qbsdfbintegration.h`
- Purpose: Declares `QBsdFbIntegration` API surface and owned platform services.
- Important symbols/config:
  - Multiple inheritance: `QPlatformIntegration`, `QPlatformNativeInterface`.
  - Overridden platform hooks: initialization, capabilities, window/backing store creation, dispatcher, font/services/input/native interface, `screens()`.
  - Owned objects via `QScopedPointer`: primary screen, input context, font DB, services, VT handler, native interface.
- Dependencies: QPA core headers and forward declarations of framebuffer-specific components.
- Integration role: Central contract object Qt uses for this platform backend.
- Risks: Single `m_primaryScreen` suggests no multi-head handling path here.
- Study notes: `services()` is lazily instantiated and mutable in `const` context.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/bsdfb/qbsdfbscreen.cpp`
- Purpose: Implements framebuffer screen device init, memory mapping, composition blit, and screen/window capture.
- Important symbols/config:
  - `openFramebufferDevice()` tries `O_RDWR`, then `O_RDONLY`.
  - Arg parsing via regex from `QStringList`:
    - `fb=<device>`
    - `mmsize=<w>x<h>`
    - `size=<w>x<h>`
    - `offset=<x>x<y>`
  - BSD framebuffer ioctls: `FBIOGTYPE`, `FBIO_GETLINEWIDTH`.
  - Geometry/physical size helpers with fallback DPI (`DefaultDPI=100`) and fallback resolution (`320x240` warning).
  - Pixel format mapping by depth: `32->RGB32`, `24->RGB888`, else fallback `RGB16`.
  - Framebuffer memory via `mmap`, then `QImage` wraps mapped bytes.
  - `doRedraw()` blits touched region from compositor image to onscreen image via `QPainter`.
  - `grabWindow()` captures whole screen or specific `QFbWindow` region.
- Dependencies: QtFbSupport `QFbScreen/QFbWindow/QFbCursor`, Unix syscalls/ioctl/mmap, BSD headers `sys/consio.h` and `sys/fbio.h`, Qt painting and core utilities.
- Integration role: Hardware-near screen backend used by `QBsdFbIntegration` as primary display.
- Risks:
  - Uses `STDIN_FILENO` when no `fb=` argument is provided, which is surprising and environment-sensitive.
  - `mmap` + raw pointer math are error-prone; correctness depends on ioctl-reported geometry/stride.
  - Depth fallback to `RGB16` may misrepresent uncommon framebuffer formats.
  - Resource cleanup assumes successful mapping layout (`munmap(m_mmap.data - m_mmap.offset, m_mmap.size)`).
- Study notes: Backend is classic software-composited fbdev path, not GPU/RHI-based.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/bsdfb/qbsdfbscreen.h`
- Purpose: Declares `QBsdFbScreen`, extending `QFbScreen` for BSD framebuffer specifics.
- Important symbols/config:
  - Overrides: `initialize()`, `grabWindow(...)`, `doRedraw()`.
  - State: startup args, framebuffer FD, onscreen `QImage`, stride, mmap bookkeeping (`data/offset/size`), optional blitter `QPainter`.
- Dependencies: `QtFbSupport/private/qfbscreen_p.h` plus Qt GUI/core types.
- Integration role: Concrete screen/compositor target object consumed by the integration class.
- Risks: Mmap bookkeeping uses raw fields without explicit in-class zero-init for `m_mmap`, so safe use depends on constructor/init paths in implementation.
- Study notes: Interface indicates tight coupling to software blit pipeline and single framebuffer device model.

