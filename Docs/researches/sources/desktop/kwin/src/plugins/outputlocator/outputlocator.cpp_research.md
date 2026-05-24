# Research: sources/desktop/kwin/src/plugins/outputlocator/outputlocator.cpp

Source group: `group-011364-900ded67bb98`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/src/plugins/outputlocator/CMakeLists.txt`
- **Purpose**: Builds the `outputlocator` KWin built-in effect and its QML module.
- **Important symbols/config**
  - `kwin_add_builtin_effect(outputlocator main.cpp outputlocator.cpp)`: registers effect target and sources.
  - `ecm_add_qml_module(... URI org.kde.kwin.outputlocator ... QML_FILES qml/OutputLabel.qml QT_NO_PLUGIN)`: embeds QML module without a standalone Qt plugin artifact.
  - Links: `kwin`, `Qt::DBus`, `Qt::Quick`, `KF6::I18n`.
- **Dependencies**: KWin effect build macros, ECM QML module tooling, Qt DBus/Quick, KDE i18n framework.
- **Integration role**: Bridges C++ effect code with QML label UI (`OutputLabel.qml`) used at runtime by `OffscreenQuickScene::loadFromModule(...)`.
- **Risks**: Build/runtime coupling to exact QML URI and file naming; if URI/component name drift, effect UI fails at runtime.

### `sources/desktop/kwin/src/plugins/outputlocator/main.cpp`
- **Purpose**: Effect entrypoint/factory registration.
- **Important symbols/config**
  - `KWIN_EFFECT_FACTORY(OutputLocatorEffect, "metadata.json.stripped");`
- **Dependencies**: `outputlocator.h`; KWin effect factory macro infrastructure; generated/processed metadata file.
- **Integration role**: Connects plugin metadata + class type so KWin can instantiate the effect.
- **Risks**: Hard dependency on `metadata.json.stripped` naming/packaging generated in build system.
- **Study notes**: File is intentionally minimal; lifecycle logic is in `OutputLocatorEffect`.

### `sources/desktop/kwin/src/plugins/outputlocator/metadata.json`
- **Purpose**: KPlugin metadata and localization bundle for the effect.
- **Important symbols/config**
  - `KPlugin.Name`: “Output Locator”
  - `KPlugin.Description`: “Show screen names”
  - `Category`: `Appearance`
  - `EnabledByDefault`: `true`
  - `License`: `GPL`
  - `org.kde.kwin.effect.internal`: `true`
- **Dependencies**: KPlugin metadata consumer in KWin/KF; translation catalogs for localized fields.
- **Integration role**: Drives discoverability, naming, category, and internal/default behavior in effect management.
- **Risks**: Metadata translation quality inconsistencies can surface in UI; `internal: true` means behavior/visibility is intended for internal effect workflows, not external plugin distribution.

### `sources/desktop/kwin/src/plugins/outputlocator/outputlocator.cpp`
- **Purpose**: Runtime behavior for showing temporary per-output labels and exposing DBus trigger slots.
- **Important symbols/config**
  - `outputName(const LogicalOutput*)`: builds multiline label from manufacturer/model/serial (serial only when duplicate manufacturer+model exists) plus output name.
  - Constructor:
    - Registers DBus object at `/org/kde/KWin/Effect/OutputLocator1`
    - Interface: `org.kde.KWin.Effect.OutputLocator1`
    - Exports all slots (`show`, `hide`)
    - Timer timeout wired to `hide()`
  - `show()`:
    - If already active: only extends timer (2500ms).
    - Else: creates `OffscreenQuickScene` per screen, loads QML `org.kde.kwin.outputlocator` / `OutputLabel`, passes `outputName`, `resolution`, `scale`.
    - Centers scene on each output geometry.
  - `hide()`:
    - Stops timer, accumulates repaint region from scene geometries, clears scenes, requests repaint.
- **Dependencies**: KWin `effects` global API (`screens()`, `addRepaint()`), `LogicalOutput`, `OffscreenQuickScene`, Qt DBus/Quick/Timer.
- **Integration role**: Core orchestrator between output state, QML rendering, and effect repaint lifecycle.
- **Risks**
  - No explicit error handling if DBus registration fails.
  - Assumes `scene->rootItem()` exists after `loadFromModule`; null would crash.
  - Raw `LogicalOutput*` keys in map depend on output lifetime assumptions during active display window.
- **Study notes**: 2.5s timeout is the central UX constant; repeated `show()` acts as “keep visible longer” rather than re-create scenes.

### `sources/desktop/kwin/src/plugins/outputlocator/outputlocator.h`
- **Purpose**: Declares `OutputLocatorEffect` API/state.
- **Important symbols/config**
  - Inherits `KWin::Effect`, overrides `isActive()`.
  - Public slots: `show()`, `hide()` (DBus-exportable due to constructor registration flags).
  - State:
    - `QTimer m_showTimer`
    - `std::unordered_map<LogicalOutput*, std::unique_ptr<OffscreenQuickScene>> m_scenesByScreens`
- **Dependencies**: KWin effect base class, Qt object model (`Q_OBJECT`, `QTimer`), forward-declared `OffscreenQuickScene`.
- **Integration role**: Defines effect contract used by factory registration and runtime DBus control.
- **Risks**: Pointer-keyed map requires careful assumptions about output object stability; no explicit cleanup hook besides `hide()`.

