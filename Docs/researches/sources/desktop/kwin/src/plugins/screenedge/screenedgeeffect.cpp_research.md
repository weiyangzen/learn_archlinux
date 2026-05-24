# Research: sources/desktop/kwin/src/plugins/screenedge/screenedgeeffect.cpp

Source group: `group-011378-7060d556bda0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/src/plugins/screenedge/CMakeLists.txt`
- **Purpose**: Builds the `screenedge` built-in KWin effect from `main.cpp` and `screenedgeeffect.cpp`.
- **Important symbols/config**:
  - `screenedge_SOURCES` file list.
  - `kwin_add_builtin_effect(screenedge ...)` registers it as an in-tree effect plugin target.
  - Links `kwin`, `KF6::Svg`, `KF6::ConfigCore`.
- **Dependencies**: KWin effect framework + KDE Frameworks SVG/theme/config APIs.
- **Integration role**: Build-time wiring that makes the runtime plugin discoverable/loadable by KWin.
- **Risks**: Missing/incorrect link deps would fail build or break runtime resource/theme handling.
- **Study notes**: Track where `kwin_add_builtin_effect` also handles metadata installation/stripping (`metadata.json.stripped` usage in `main.cpp`).

### `sources/desktop/kwin/src/plugins/screenedge/main.cpp`
- **Purpose**: Minimal plugin entrypoint and factory declaration.
- **Important symbols/config**:
  - `KWIN_EFFECT_FACTORY(ScreenEdgeEffect, "metadata.json.stripped")`.
- **Dependencies**: `screenedgeeffect.h`; KWin macro-based plugin factory system.
- **Integration role**: Connects the `ScreenEdgeEffect` class to KWin’s effect loader and metadata.
- **Risks**: Metadata filename mismatch would prevent proper plugin registration/details exposure.
- **Study notes**: Confirm build step that generates `metadata.json.stripped` from `metadata.json`.

### `sources/desktop/kwin/src/plugins/screenedge/metadata.json`
- **Purpose**: User-facing plugin metadata (name, description, category, defaults, license, i18n strings).
- **Important symbols/config**:
  - `Category: "Appearance"`.
  - `EnabledByDefault: true`.
  - `License: "GPL"`.
  - Extensive localized `Name[...]` / `Description[...]`.
- **Dependencies**: KPlugin metadata consumption in KWin/KDE plugin infrastructure.
- **Integration role**: Drives listing, labeling, translation, and default enablement behavior in effect UI/config.
- **Risks**:
  - Translation drift/inconsistency across locales.
  - Default-enabled behavior can surprise if effect has performance/theme issues.
- **Study notes**: Compare keys against other KWin effects for schema consistency and optional fields (e.g., authors, version, service types).

### `sources/desktop/kwin/src/plugins/screenedge/screenedgeeffect.cpp`
- **Purpose**: Runtime behavior for highlighting hot edges/corners as cursor approaches trigger zones.
- **Important symbols/config**:
  - Constructor connects:
    - `EffectsHandler::screenEdgeApproaching` → `edgeApproaching(...)`.
    - `screenLockingChanged` → immediate `cleanup()` on lock.
  - `m_cleanupTimer` (5s single-shot) clears stale glow items.
  - `ensureGlowSvg()` loads plasma theme (`plasmarc` `Theme/name`) and watches config via `KConfigWatcher`.
  - Glow composition:
    - `cornerGlowImage(...)` chooses themed corner pixmaps with border-to-corner mapping.
    - `edgeGlowImage(...)` stitches left/right caps + center segment, stretch vs tile via `hint-stretch-borders`.
  - `createGlowItem(...)` inserts `ImageItem` under `scene->overlayItem()`.
  - `isActive()` requires non-empty items and unlocked screen.
- **Dependencies**:
  - KWin scene/effect internals: `Effect`, `EffectsHandler`, `WorkspaceScene`, `ImageItem`.
  - KDE config/theme stack: `KSharedConfig`, `KConfigGroup`, `KConfigWatcher`, `KSvg::Svg`.
  - Qt painting/timing: `QPainter`, `QPixmap/QImage`, `QTimer`.
- **Integration role**: Visual feedback layer tied to KWin’s electric border events; theme-aware rendering in compositor overlay.
- **Risks**:
  - Repaint/composition cost on high-frequency approach updates (image regeneration on geometry changes).
  - Exact `factor == 0.0` check may be brittle if non-exact floating values are emitted.
  - Potential invalid center rect dimensions if target geometry is smaller than cap pixmaps.
  - Theme asset assumptions (`widgets/glowbar` elements) may produce null images depending on theme completeness.
- **Study notes**:
  - Verify `EffectsHandler::screenEdgeApproaching` emission semantics (factor range/frequency).
  - Check whether geometry is guaranteed sane for all outputs/scales.
  - Inspect how often theme config changes recreate/refresh already displayed items.

### `sources/desktop/kwin/src/plugins/screenedge/screenedgeeffect.h`
- **Purpose**: Declares `ScreenEdgeEffect` API/state for the screen-edge highlight effect.
- **Important symbols/config**:
  - Inherits `Effect`; overrides `isActive()` and `requestedEffectChainPosition()` (returns `10`).
  - Slots: `edgeApproaching(...)`, `cleanup()`.
  - Internal rendering helpers: `ensureGlowSvg`, `cornerGlowImage`, `edgeGlowImage`, `glowImage`, `createGlowItem`.
  - State:
    - `KConfigWatcher::Ptr m_configWatcher`
    - `KSvg::Svg *m_glow`
    - `std::unordered_map<ElectricBorder, std::unique_ptr<ImageItem>> m_glowItems`
    - `QTimer *m_cleanupTimer`
- **Dependencies**: KWin effect API/types (`ElectricBorder`, `Rect`), KDE config watcher, Qt object model.
- **Integration role**: Defines lifecycle + event-driven rendering contract used by the factory and compositor runtime.
- **Risks**:
  - Hashability/equality expectations for `ElectricBorder` in `unordered_map`.
  - Ownership split (`m_glow` raw pointer with QObject parent vs smart pointers elsewhere) is safe but mixed-style maintenance risk.
- **Study notes**: Correlate chain position `10` with other effects to understand ordering/overdraw expectations.

