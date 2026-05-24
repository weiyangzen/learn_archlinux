# Research: sources/desktop/kwin/src/plugins/private/expolayout.cpp

Source group: `group-011369-bdfff399bf9b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/src/plugins/private/CMakeLists.txt`
- **Purpose:** Builds a private KWin QML module `effectsplugin` with URI `org.kde.kwin.private.effects`.
- **Important symbols/config:**
  - `ecm_add_qml_module(...)` declares module.
  - `ecm_target_qml_sources(...)` bundles `WindowHeap.qml` and `WindowHeapDelegate.qml`.
  - `target_sources(...)` adds C++ backend: `expoarea.cpp`, `expolayout.cpp`, `plugin.cpp`.
  - `ecm_finalize_qml_module(... DESTINATION ${KDE_INSTALL_QMLDIR})` installs into KDE QML dir.
- **Dependencies:** `kwin`, `Qt6::Quick`, `Qt6::Qml`, `KF6::I18n`.
- **Integration role:** Connects QML UI assets with C++ types exposed by the plugin; this is the assembly point for the private effects API.
- **Risks:** URI/version/type registration must stay aligned with QML imports and `registerTypes`; mismatch breaks runtime type loading.
- **Study notes:** This file is the quickest map of what “private effects” exposes and which source files implement it.

## `sources/desktop/kwin/src/plugins/private/expoarea.cpp`
- **Purpose:** Implements `KWin::ExpoArea`, a QObject wrapper exposing the maximizable client area of a screen in output-local coordinates.
- **Important symbols/config:**
  - `setScreen(LogicalOutput*)` reconnects `geometryChanged` and triggers recalculation.
  - `update()` pulls geometry via `workspace()->clientArea(MaximizeArea, m_screen)`, then translates by `-m_screen->geometry().topLeft()`.
  - Emits granular property signals: `xChanged`, `yChanged`, `widthChanged`, `heightChanged`.
- **Dependencies:** `virtualdesktops.h`, `workspace.h`, `core/output.h` (through header), `LogicalOutput`.
- **Integration role:** Supplies QML with dynamic usable area metrics per output for Expo-like window overview placement.
- **Risks:** No update when only workspace/client-area constraints change without output `geometryChanged`; relies on that signal as trigger.
- **Study notes:** Coordinate translation is key: global client area is remapped to per-output local space before exposing to QML.

## `sources/desktop/kwin/src/plugins/private/expoarea.h`
- **Purpose:** Declares `KWin::ExpoArea` QML-facing API.
- **Important symbols/config:**
  - Q_PROPERTIES: `screen`, `x`, `y`, `width`, `height`.
  - Internal state: `QRectF m_rect`, `LogicalOutput *m_screen`.
  - Private `update()` drives property refresh.
- **Dependencies:** `core/output.h`, Qt object/property system.
- **Integration role:** Defines the contract used by QML to bind to screen area values.
- **Risks:** Raw `LogicalOutput*` ownership is external; safety depends on QObject lifetime/signal disconnect behavior.
- **Study notes:** Minimal class; all behavior is in `update()` + signal wiring.

## `sources/desktop/kwin/src/plugins/private/expolayout.cpp`
- **Purpose:** Implements Expo window layout engine (`ExpoLayout`) and per-window proxy item (`ExpoCell`) for QML.
- **Important symbols/config:**
  - `ExpoCell`:
    - Mirrors visibility to `contentItem`.
    - Tracks scene position changes (`Kirigami.ScenePosition.x/y`) to keep mapped geometry updated.
    - Blends between laid-out geometry and natural geometry via `partialActivationFactor`.
    - Supports offsets, persistent ordering key, bottom margin.
  - `ExpoLayout`:
    - `updatePolish()` sorts cells by `persistentKey`, estimates scale, computes packing, applies target geometries.
    - `layout()` pipeline: adjust sizes -> choose rows/columns -> `findGoodPacking()` -> `refineAndApplyPacking()`.
    - Uses layered strip-packing with binary search and least-weight subsequence optimization (`getLayerStartPos`, `isDominated`) based on Hirschberg/Larmore.
    - Reflection helpers reuse row logic for column mode.
- **Dependencies:** Qt Quick/QML (`QQuickItem`, `QQmlProperty`), STL (`deque`, `tuple`, `cmath`, algorithms), Kirigami scene-position property contract.
- **Integration role:** Core placement logic for Expo overview; transforms arbitrary window sizes/positions into stable, visually balanced layouts.
- **Risks:**
  - Mathematical constraints are assumed, not enforced at runtime (`idealWidthRatio < 1`, nonzero areas, valid widths/heights).
  - Potential divide-by-zero/instability if total natural area is zero in scale estimate.
  - `setContentItem()` calls `connect(m_contentItem, ...)` without guarding null sender assignment path.
  - Constructor assumes static parent hierarchy for geometry tracking (explicit TODO).
- **Study notes:** Most complex file; understand in three layers: `ExpoCell` mapping, packing search, final refinement/alignment.

## `sources/desktop/kwin/src/plugins/private/expolayout.h`
- **Purpose:** Declares layout system types (`ExpoLayout`, `ExpoCell`, `Layer`, `LayeredPacking`) and QML properties.
- **Important symbols/config:**
  - `ExpoLayout` tunables (Q_PROPERTY members):
    - `searchTolerance` (default `0.2`)
    - `idealWidthRatio` (`0.8`, documented “must be < 1”)
    - margins (`0.07` each side)
    - `relativeMinLength` (`0.15`)
    - `maxGapRatio` (`1.5`)
    - `maxScale` (`1.0`)
  - `PlacementMode`: `Rows` / `Columns`.
  - `ExpoCell` properties for natural geometry, offsets, animation blending, persistent key, and content item.
- **Dependencies:** Qt (`QQuickItem`, `QList`, `QPointer`, properties/signals).
- **Integration role:** Public shape of C++/QML API that QML effects consume and animate.
- **Risks:** Several documented invariants are caller-config dependent (e.g., ideal ratio bound); invalid runtime values can degrade algorithm behavior.
- **Study notes:** Header docs are unusually strong and encode algorithm intent and complexity; worth reading before cpp details.

## `sources/desktop/kwin/src/plugins/private/plugin.cpp`
- **Purpose:** Registers C++ types into the plugin’s QML URI.
- **Important symbols/config:**
  - `qmlRegisterType<KWin::ExpoArea>(uri, 1, 0, "ExpoArea")`
  - `qmlRegisterType<ExpoLayout>(uri, 1, 0, "ExpoLayout")`
  - `qmlRegisterType<ExpoCell>(uri, 1, 0, "ExpoCell")`
- **Dependencies:** `QQmlExtensionPlugin`, exported classes.
- **Integration role:** Runtime bridge from module import to usable QML types.
- **Risks:** Version/name drift against QML imports causes runtime import/type errors.
- **Study notes:** Confirms the exact QML type names and major/minor version (`1.0`).

## `sources/desktop/kwin/src/plugins/private/plugin.h`
- **Purpose:** Declares `EffectKitExtensionPlugin` as a Qt QML extension plugin.
- **Important symbols/config:**
  - Inherits `QQmlExtensionPlugin`.
  - `Q_PLUGIN_METADATA(IID "org.qt-project.Qt.QQmlExtensionInterface")`.
  - Overrides `registerTypes(const char *uri)`.
- **Dependencies:** Qt plugin system and QML extension interface.
- **Integration role:** Entry point class loaded by QML engine for this module.
- **Risks:** Minimal logic; primary risk is metadata/interface mismatch (not visible here).
- **Study notes:** Thin declaration; behavior lives entirely in `registerTypes` implementation.

