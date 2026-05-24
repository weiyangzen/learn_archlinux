# Research: sources/desktop/kwin/src/plugins/tileseditor/tileseditoreffect.cpp

Source group: `group-011407-0da9078c2ac0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/src/plugins/tileseditor/CMakeLists.txt`

**Purpose**
Build script for the KWin built-in `tileseditor` effect plugin and its QML module payload.

**Important symbols/config**
- `if (KWIN_BUILD_KCMS) add_subdirectory(kcm)`: conditionally builds related KCM config UI.
- `tileseditor_SOURCES`: C++ sources (`main.cpp`, `tileseditoreffect.cpp`).
- `kwin_add_builtin_effect(tileseditor ...)`: registers as a built-in KWin effect (not external plugin package).
- `ecm_add_qml_module(... URI org.kde.kwin.tileseditor ...)`: embeds QML/asset resources into module.
- `QT_NO_PLUGIN`: indicates static/no separate Qt plugin artifact for the QML module.

**Dependencies**
- Internal: `kwin`.
- KDE Frameworks: `KF6::ConfigGui`, `KF6::GlobalAccel`, `KF6::I18n`.
- Qt: `Qt::Quick`.

**Integration role**
Connects C++ effect runtime with QML UI (`Main.qml`, handles/delegates, `layouts.svg`) under URI `org.kde.kwin.tileseditor`.

**Risks**
- Resource/URI mismatch would fail runtime QML loading (`loadFromModule` side).
- Global accel + config KCM are linked at build level; feature flags or missing libs can break build variants.

**Study notes**
- Verify where `kcm/` writes settings consumed by this effect.
- Confirm whether `QT_NO_PLUGIN` impacts dynamic QML discovery in downstream packaging.

---

## `sources/desktop/kwin/src/plugins/tileseditor/main.cpp`

**Purpose**
Effect entry point/factory registration for KWin plugin system.

**Important symbols/config**
- `KWIN_EFFECT_FACTORY_SUPPORTED(TilesEditorEffect, "metadata.json.stripped", return TilesEditorEffect::supported();)`

**Dependencies**
- `tileseditoreffect.h` and KWin macro infrastructure.
- Metadata file key (`metadata.json.stripped`) must exist in build output.

**Integration role**
Binds metadata + support check to concrete class so KWin can instantiate effect when available.

**Risks**
- If `supported()` conditions fail (defined upstream in base/type), effect silently unavailable.
- Metadata filename mismatch would break plugin discovery.

**Study notes**
- `supported()` is not defined here; likely inherited/static from base effect macro conventions. Confirm in KWin effect API.

---

## `sources/desktop/kwin/src/plugins/tileseditor/metadata.json`

**Purpose**
Plugin metadata: identity, i18n name/description, defaults, and KWin-specific flags.

**Important symbols/config**
- `EnabledByDefault: true`
- `X-KDE-ConfigModule: "kwin_tileseditor_config"` (links to config module)
- `"org.kde.kwin.effect": { "internal": true }` (internal effect classification)
- Extensive localized `Name`/`Description`.

**Dependencies**
- KDE plugin metadata consumers.
- Config module ID must resolve to built KCM.

**Integration role**
Drives discovery/presentation in effect lists and ties effect to settings UI.

**Risks**
- Metadata drift (wrong config module id, missing translations) impacts UX/integration but not core logic.
- Enabled-by-default may surprise users if shortcut conflicts exist.

**Study notes**
- Check whether “internal” suppresses normal UI exposure paths in KWin.
- Validate consistency between metadata license (`GPL`) and source headers (`GPL-2.0-or-later`).

---

## `sources/desktop/kwin/src/plugins/tileseditor/tileseditoreffect.cpp`

**Purpose**
Runtime behavior of tile editor overlay effect: activation, deactivation, keyboard shortcut handling, and animation config propagation.

**Important symbols/config**
- Constructor wiring:
  - `m_shutdownTimer` single-shot; timeout triggers `realDeactivate`.
  - `effects->screenAboutToLock` also forces `realDeactivate`.
  - `QAction` named `"Edit Tiles"` with text `"Toggle Tiles Editor"`.
  - Global shortcut: `Meta+T` via `KGlobalAccel`.
  - `loadFromModule("org.kde.kwin/tileseditor", "Main")` loads QML scene.
- Lifecycle:
  - `toggle()`: activate/deactivate.
  - `activate()`: `setRunning(true)`.
  - `deactivate(int timeout)`: invokes QML `stop` on each screen root, then starts shutdown timer.
  - `realDeactivate()`: `setRunning(false)`.
- Animation:
  - `reconfigure()` sets `animationDuration` from `animationTime(200ms)`.
  - Property change signal `animationDurationChanged`.
- Stacking/input:
  - `requestedEffectChainPosition() -> 70`.
  - `grabbedKeyboardEvent`: intercepts toggle shortcut; delegates others to base class.

**Dependencies**
- KWin effect APIs: `EffectsHandler`, `QuickSceneEffect`, `QuickSceneView`, outputs/screens API.
- Qt: `QAction`, `QTimer`, `QMetaObject`, event/key types.
- KDE: `KGlobalAccel`, `KLocalizedString`.

**Integration role**
Acts as controller between compositor state and QML editor UI; ensures clean shutdown on lock and shortcut-driven toggling.

**Risks**
- `QMetaObject::invokeMethod(view->rootItem(), "stop")` is stringly-typed; missing QML `stop()` causes runtime warning/failure path.
- Shortcut collision risk (`Meta+T`) with user/global bindings.
- Deactivation timing depends on caller-provided timeout; `0` can hard-cut transitions.
- Screen iteration assumes valid view/rootItem per output; null checks exist only for `view`.

**Study notes**
- Inspect `qml/Main.qml` for `stop()` contract and animation completion expectations.
- Confirm whether `setRunning(true/false)` handles grab release/focus correctly in base class.
- Check effect chain position rationale against other overlays to avoid z-order/input conflicts.

---

## `sources/desktop/kwin/src/plugins/tileseditor/tileseditoreffect.h`

**Purpose**
Class declaration for the tile editor effect, exposing animation duration to QML and effect lifecycle slots.

**Important symbols/config**
- Inherits `QuickSceneEffect`.
- `Q_PROPERTY(int animationDuration READ animationDuration NOTIFY animationDurationChanged)`.
- Public slots: `toggle()`, `activate()`, `deactivate(int timeout)`.
- Overrides:
  - `reconfigure(ReconfigureFlags)`
  - `requestedEffectChainPosition()`
  - `grabbedKeyboardEvent(QKeyEvent *)`
  - `initialProperties(LogicalOutput *screen)`.

**Dependencies**
- `effect/quickeffect.h` (KWin scene effect base).
- Qt types: `QAction`, `QTimer`, `QKeySequence`, `QVariantMap`.

**Integration role**
Defines C++/QML bridge surface (`animationDuration`, `effect`, `targetScreen` props), plus keyboard and lifecycle hooks used by KWin compositor.

**Risks**
- Property default (`200`) may diverge from runtime-configured value if `reconfigure()` not called in expected sequence.
- Ownership/lifetime relies on `unique_ptr` and QObject connections; safe but order-sensitive during shutdown.

**Study notes**
- Verify where `initialProperties()` keys (`effect`, `targetScreen`) are consumed in QML.
- Look for any external callers of `deactivate(timeout)` to understand animation timeout semantics.

