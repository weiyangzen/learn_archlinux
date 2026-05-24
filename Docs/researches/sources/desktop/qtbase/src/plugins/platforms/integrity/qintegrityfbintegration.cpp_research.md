# Research: sources/desktop/qtbase/src/plugins/platforms/integrity/qintegrityfbintegration.cpp

Source group: `group-014578-d92cb1d580cf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/plugins/platforms/integrity/integrity.json`
- **Purpose**: Plugin metadata mapping this platform plugin to the QPA key `integrityfb`.
- **Important config**: `"Keys": ["integrityfb"]` controls how `-platform integrityfb` resolves.
- **Dependencies**: Consumed by Qt plugin loader via `Q_PLUGIN_METADATA(... FILE "integrity.json")`.
- **Integration role**: Entry point for selecting this backend at runtime.
- **Risks**: Key mismatch would make plugin undiscoverable.
- **Study notes**: Keep key synchronized with string checks in `main.cpp`.

## `sources/desktop/qtbase/src/plugins/platforms/integrity/main.cpp`
- **Purpose**: QPA plugin factory class (`QIntegrityFbIntegrationPlugin`) for creating platform integration instances.
- **Important symbols**: `Q_PLUGIN_METADATA`, `QPlatformIntegrationFactoryInterface_iid`, `create(...)`.
- **Behavior**: Returns `new QIntegrityFbIntegration(paramList)` only when `system` equals `integrityfb` (case-insensitive), else `0`.
- **Dependencies**: Qt QPA plugin API + local `qintegrityfbintegration.h`.
- **Integration role**: Bridges Qt plugin loading to concrete INTEGRITY framebuffer integration.
- **Risks**: `Q_UNUSED(paramList)` is inconsistent since `paramList` is actually passed onward (cosmetic but confusing).
- **Study notes**: This is pure factory wiring; real platform behavior is in `QIntegrityFbIntegration`.

## `sources/desktop/qtbase/src/plugins/platforms/integrity/qintegrityfbintegration.cpp`
- **Purpose**: Implements the platform integration lifecycle (screen init, event dispatcher, windows/backing store, input context/services/native interface).
- **Important symbols/config**:
  - `initialize()` adds screen and conditionally starts input handlers.
  - `QT_QPA_FB_DISABLE_INPUT` env var disables HID thread startup.
  - `hasCapability()` sets `ThreadedPixmaps=true`, `WindowManagement=false`.
  - Uses `QFbBackingStore`, `QFbWindow`, generic Unix font DB and dispatcher.
- **Dependencies**: QtGui private/QPA APIs, QtFbSupport private classes, local screen/HID manager classes.
- **Integration role**: Core QPA backend object used after plugin selection.
- **Risks**:
  - Uses several private Qt headers (`*_p.h`) that are version-fragile.
  - Single-screen assumption (`m_primaryScreen` only).
  - Input handling is mouse-focused via HID manager; broader input support may be limited.
- **Study notes**: Good map of backend capabilities and startup order; check here first when debugging platform bring-up.

## `sources/desktop/qtbase/src/plugins/platforms/integrity/qintegrityfbintegration.h`
- **Purpose**: Declares `QIntegrityFbIntegration`, the backend’s main QPA integration class.
- **Important symbols**: Overrides for `initialize`, `createPlatformWindow`, `createPlatformBackingStore`, `createEventDispatcher`, `fontDatabase`, `services`, `inputContext`, `nativeInterface`, `screens`.
- **Dependencies**: `QPlatformIntegration`, `QPlatformNativeInterface`, local `QIntegrityFbScreen`.
- **Integration role**: Interface contract between Qt GUI stack and this platform plugin.
- **Risks**: Raw pointer members (`m_primaryScreen`, `m_inputContext`) rely on external lifecycle discipline.
- **Study notes**: Header is useful for quick capability inventory and owned subsystems.

## `sources/desktop/qtbase/src/plugins/platforms/integrity/qintegrityfbscreen.cpp`
- **Purpose**: Framebuffer screen implementation for INTEGRITY; opens FB device, maps memory, composes/draws updates, exposes damaged rects.
- **Important symbols/config**:
  - Argument parsing: `fb=...`, `size=WxH`, `offset=WxH`.
  - Driver/device calls: `gh_FB_*`, memory-region APIs.
  - Pixel format mapping via `determineFormat(FBInfo*)`.
  - Redraw path: `QFbScreen::doRedraw()` + `QPainter` blit + `gh_FB_expose`.
- **Dependencies**: INTEGRITY framebuffer/memory APIs, QtFbSupport (`QFbScreen`, `QFbWindow`, `QFbCursor`), Qt image/painting classes.
- **Integration role**: Owns physical framebuffer connection and display update pipeline.
- **Risks**:
  - `offset=` is parsed but not applied to final geometry.
  - Unsupported/invalid pixel format path can propagate to `QImage`.
  - Hardcoded DPI (`100`) may misreport physical size.
  - No explicit disconnect/error recovery path once running.
- **Study notes**: This file is the primary source for display bring-up failures and rendering artifacts.

## `sources/desktop/qtbase/src/plugins/platforms/integrity/qintegrityfbscreen.h`
- **Purpose**: Declares INTEGRITY framebuffer screen class derived from `QFbScreen`.
- **Important symbols**: `initialize()`, `doRedraw()`, `grabWindow(...)`, framebuffer handles/info members.
- **Dependencies**: QtFbSupport private screen base + INTEGRITY `fbdriver.h`.
- **Integration role**: Data/handle owner for FB driver state used by rendering path.
- **Risks**: Resource fields are low-level handles; correctness depends on full init/teardown coverage.
- **Study notes**: Member list reveals all OS-level state carried by the screen object.

## `sources/desktop/qtbase/src/plugins/platforms/integrity/qintegrityhidmanager.cpp`
- **Purpose**: Threaded HID event manager for INTEGRITY; discovers HID drivers/devices and forwards pointer-button events into Qt.
- **Important symbols/config**:
  - `IntNotifier` abstraction for INTEGRITY `Activity`.
  - `HIDDriverHandler::find_devices()` supports modern enum API and legacy contiguous-index fallback.
  - `HIDDeviceHandler::process_event()` maps HID axis/button/sync events to Qt mouse events.
  - `QIntegrityHIDManager` runs perpetual `WaitForActivity` loop in its own `QThread`.
- **Dependencies**: INTEGRITY HID APIs (`gh_hid_*`), Qt event injection (`QWindowSystemInterface`), Qt threading/container types.
- **Integration role**: Input pipeline feeding mouse state into the platform plugin.
- **Risks**:
  - Destructor uses `terminate()` (abrupt thread stop; cleanup/race risk).
  - `HID_TYPE_DISCONNECT` marked `FIXME` (device removal handling incomplete).
  - Only mouse-like input is handled; no keyboard/touch path here.
  - `key/spec` constructor params are unused.
- **Study notes**: Critical for pointer issues, hotplug behavior, and event-loop deadlock/debugging.

## `sources/desktop/qtbase/src/plugins/platforms/integrity/qintegrityhidmanager.h`
- **Purpose**: Declares `QIntegrityHIDManager` thread class and driver-handler ownership.
- **Important symbols**: `run()`, `open_devices()`, `m_drivers`, constructor/destructor.
- **Dependencies**: `QThread`, local forward declaration `HIDDriverHandler`.
- **Integration role**: Public surface used by integration class to start HID subsystem.
- **Risks**: Interface exposes minimal lifecycle controls (start in ctor, hard stop in dtor pattern in cpp).
- **Study notes**: Small API; behavior details are all in `.cpp`, especially thread lifecycle and shutdown semantics.

