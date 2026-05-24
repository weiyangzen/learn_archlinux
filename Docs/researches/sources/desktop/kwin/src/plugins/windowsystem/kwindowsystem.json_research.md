# Research: sources/desktop/kwin/src/plugins/windowsystem/kwindowsystem.json

Source group: `group-011427-fa1b5c932932`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kwin/src/plugins/windowsystem/CMakeLists.txt`
- **Purpose:** Builds the KWin-specific KWindowSystem plugin as an object library.
- **Important symbols/configuration:**
  - `kwindowsystem_plugin_SRCS`: plugin implementation units.
  - `add_library(... OBJECT ...)`: object target `KF6WindowSystemKWinPlugin`.
  - `QT_STATICPLUGIN` compile definition: plugin is built for static plugin usage.
  - Links against `kwin`.
- **Dependencies:** KWin target, Qt plugin build machinery.
- **Integration role:** Registers the plugin objects into KWin build; provides KWindowSystem backend behavior inside KWin/Wayland context.
- **Risks:** Object-library/static-plugin assumptions can break dynamic plugin expectations if consumer side changes.
- **Study notes:** Verify where `KF6WindowSystemKWinPlugin` objects are consumed/linked in higher-level targets.

### FILE: `sources/desktop/kwin/src/plugins/windowsystem/kwindowsystem.json`
- **Purpose:** Plugin metadata restricting supported platform plugin.
- **Important symbols/configuration:** `"platforms": ["wayland-org.kde.kwin.qpa"]`.
- **Dependencies:** Qt plugin metadata loading.
- **Integration role:** Ensures plugin activates only on KWin’s Wayland QPA platform.
- **Risks:** Platform string mismatch would silently disable plugin loading.
- **Study notes:** Cross-check this platform key against current QPA plugin naming in runtime logs/startup code.

### FILE: `sources/desktop/kwin/src/plugins/windowsystem/plugin.cpp`
- **Purpose:** Concrete plugin factory wiring KWindowSystem interfaces to KWin-specific implementations.
- **Important symbols/configuration:**
  - `KWindowSystemKWinPlugin` ctor/dtor.
  - Factory overrides:
    - `createEffects()` -> `KWin::WindowEffects`
    - `createWindowSystem()` -> `KWin::WindowSystem`
    - `createWindowShadowTile()` -> `KWin::WindowShadowTile`
    - `createWindowShadow()` -> `KWin::WindowShadow`
  - Includes generated `moc_plugin.cpp`.
- **Dependencies:** `plugin.h`, `windoweffects.h`, `windowshadow.h`, `windowsystem.h`.
- **Integration role:** Central instantiation point connecting KDE private interfaces to KWin implementations.
- **Risks:** Ownership/lifetime correctness depends on caller contract of private interface factories.
- **Study notes:** Confirm deletion semantics in `KWindowSystemPluginInterface` users.

### FILE: `sources/desktop/kwin/src/plugins/windowsystem/plugin.h`
- **Purpose:** Declares Qt plugin class implementing `KWindowSystemPluginInterface`.
- **Important symbols/configuration:**
  - `Q_PLUGIN_METADATA(... FILE "kwindowsystem.json")`
  - `Q_INTERFACES(KWindowSystemPluginInterface)`
  - Factory overrides for effects/system/shadow types.
- **Dependencies:** `<private/kwindowsystemplugininterface_p.h>`, Qt MOC.
- **Integration role:** Exposes plugin identity + interface contract to Qt plugin system.
- **Risks:** Reliance on private KDE headers (`_p`) makes ABI/API changes upstream sensitive.
- **Study notes:** Track KDE private interface version changes when rebasing/upgrading.

### FILE: `sources/desktop/kwin/src/plugins/windowsystem/windoweffects.cpp`
- **Purpose:** Implements KWin-backed `KWindowEffectsPrivate`.
- **Important symbols/configuration:**
  - `Q_DECLARE_METATYPE(KWindowEffects::SlideFromLocation)`.
  - `isEffectAvailable()` maps effects to loaded effect names:
    - `contrast`, `blur`, `slidingpopups`.
  - `slideWindow()` sets `kwin_slide` and `kwin_slide_offset` window properties.
  - `enableBlurBehind()` sets/clears `kwin_blur` using `RegionF(region)`.
  - `enableBackgroundContrast()` intentionally no-op with note that contrast merged into blur/global params.
- **Dependencies:** KWin effect handler (`effects` global/member contract), `core/region.h`, Qt window property system.
- **Integration role:** Bridge from KWindowEffects API to KWin effect activation via dynamic window properties.
- **Risks:** Stringly-typed property keys; behavior depends on external effect names and loaded state; background contrast API accepted but ignored.
- **Study notes:** Inspect where `kwin_*` properties are consumed in compositor/effects pipeline.

### FILE: `sources/desktop/kwin/src/plugins/windowsystem/windoweffects.h`
- **Purpose:** Declares `KWin::WindowEffects` implementation class.
- **Important symbols/configuration:** Overrides effect availability/slide/blur/background-contrast methods from `KWindowEffectsPrivate`.
- **Dependencies:** `<private/kwindoweffects_p.h>`, Qt types.
- **Integration role:** Type contract for plugin factory and effect bridge.
- **Risks:** Signature compatibility tied to private header evolution and `kwindowsystem_version.h` guards.
- **Study notes:** Compare against newer KWindowEffects private API for added/removed virtuals.

### FILE: `sources/desktop/kwin/src/plugins/windowsystem/windowshadow.cpp`
- **Purpose:** Implements window shadow tile/shadow private backends using window properties.
- **Important symbols/configuration:**
  - `Q_DECLARE_METATYPE(QMargins)`.
  - `WindowShadowTile::create()` returns true; `destroy()` no-op.
  - `WindowShadow::create()` sets up to 8 tile image properties plus `kwin_shadow_padding`, then sets `kwin_shadow_enabled` last.
  - `WindowShadow::destroy()` clears all shadow-related properties; guards null `window`.
- **Dependencies:** Qt `QVariant`; inherited fields from `KWindowShadowPrivate` (`window`, tiles, `padding`).
- **Integration role:** Transfers shadow assets/geometry to compositor through agreed property keys.
- **Risks:** High property count and ordering sensitivity (`enabled` must be last); potential stale properties if partial lifecycle misuse; performance/memory overhead with separate tile images.
- **Study notes:** Evaluate TODO about packing tiles into one image; profile property-update cost.

### FILE: `sources/desktop/kwin/src/plugins/windowsystem/windowshadow.h`
- **Purpose:** Declares `WindowShadowTile` and `WindowShadow` final implementations.
- **Important symbols/configuration:** `create()/destroy()` overrides for both classes.
- **Dependencies:** `<private/kwindowshadow_p.h>`.
- **Integration role:** Concrete types instantiated by plugin factory for shadow handling.
- **Risks:** Final/private-interface coupling limits extension and is sensitive to upstream private ABI changes.
- **Study notes:** Confirm whether any additional lifecycle hooks exist in newer private API revisions.

### FILE: `sources/desktop/kwin/src/plugins/windowsystem/windowsystem.cpp`
- **Purpose:** Implements KWin-specific `KWindowSystemPrivateV3` behavior, mostly for Wayland internal context.
- **Important symbols/configuration:**
  - `Q_DECLARE_METATYPE(NET::WindowType)`.
  - Many operations intentionally no-op (`activateWindow`, showing desktop, export/unexport, setMainWindow, setCurrentToken).
  - Deprecated path (`#if KWINDOWSYSTEM_BUILD_DEPRECATED_SINCE(6, 19)`) `requestToken()`:
    - Requests privileged token via Wayland server xdg activation integration.
    - Emits `xdgActivationTokenArrived` asynchronously via `QTimer::singleShot(0, ...)`.
  - `lastInputSerial()` resolves internal window via `workspace()->findInternal()` and returns `lastUsageSerial()`.
  - `xdgActivationToken()` returns ready `QFuture<QString>` with privileged token.
- **Dependencies:** `KWaylandExtras`, `KWindowSystem`, Wayland server internals (`waylandServer()`, seat/display serial), workspace/window internals, QtFuture/QTimer.
- **Integration role:** Adapts KWindowSystem API to KWin compositor-internal realities where many external-window operations are invalid.
- **Risks:** Silent no-op methods can confuse callers expecting effects; token generation currently uses seat display serial, ignoring method `serial` parameter; privileged token flow must remain security-audited.
- **Study notes:** Trace callers of no-op methods to ensure behavior is intentional; review deprecation transition around 6.19 token APIs.

### FILE: `sources/desktop/kwin/src/plugins/windowsystem/windowsystem.h`
- **Purpose:** Declares `KWin::WindowSystem` class implementing `KWindowSystemPrivateV3`.
- **Important symbols/configuration:**
  - Overrides for activation, showing desktop, token APIs, serial lookup, export/unexport, main-window mapping.
  - Version-gated deprecated override `requestToken(...)`.
- **Dependencies:** `<private/kwindowsystem_p.h>`, Qt `QObject`, `QFuture`.
- **Integration role:** Interface surface exposed by plugin factory for KWindowSystem backend behavior in KWin.
- **Risks:** Private API inheritance and version guards can drift with KDE framework updates.
- **Study notes:** Keep header/implementation alignment with KDE framework version macros and virtual table expectations.

