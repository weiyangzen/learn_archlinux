# Research: sources/desktop/plasma-desktop/kcms/runners/plasmasearch/ui/main.qml

Source group: `group-011908-bf42b99b4f4f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/kcms/runners/plasmasearch/ui/main.qml`

### Purpose
UI for the Plasma Search/KRunner plugin-management KCM page.  
It provides:
- toolbar actions (open KRunner settings, fetch new plugins),
- explanatory header + text filter,
- plugin list with enable/disable/configure behavior,
- favorite marking and favorite-order drag/reorder.

### Important symbols and configuration
- `KCMUtils.ScrollViewKCM` (`root`): container KCM with fixed implicit size (`32x18` grid units).
- `actions`:
  - `Kirigami.Action` → `kcm.showKRunnerKCM()`.
  - `NewStuff.Action` (`configFile: "krunner.knsrc"`) gated by `KAuthorized.authorize(KAuthorized.GHNS)`; on `StatusChangedEvent` calls `kcm.reloadPlugins()`.
- `header`:
  - Instructional `QQC2.Label` (plain text, wrapped).
  - `Kirigami.SearchField` (`searchField`) used as query input.
- `view: KCMUtils.PluginSelector` (`pluginSelector`):
  - `sourceModel: kcm.model`, `query: searchField.text`, `reuseItems: true`.
  - Custom `delegate: Item` wrapper to avoid `ListItemDragHandle` glitches and preserve model access (`property var modelObject: model`).
  - `property bool isFavorite: model.category === kcm.favoriteCategory`.
- `KCMUtils.PluginDelegate`:
  - Config trigger: `kcm.showKCM(model.config, [], model.metaData)`.
  - Favorite action toggles via `kcm.addToFavorites/removeFromFavorites(model.metaData)`.
  - Drag handle (`Kirigami.ListItemDragHandle`) only attached for favorites; delayed move pattern:
    - `onMoveRequested` stores `dropNewIndex`,
    - `onDropped` calls `kcm.movePlugin(model.metaData, dropNewIndex)`.

### Dependencies
- Qt: `QtQuick`, `QtQuick.Controls`, `QtQuick.Layouts`.
- KDE QML modules: `org.kde.kcmutils`, `org.kde.kirigami`, `org.kde.newstuff`, `org.kde.config`.
- Backend/context object `kcm` must provide:
  - model + favorite category,
  - mutation APIs (`reloadPlugins`, favorite add/remove, move),
  - navigation/config APIs (`showKRunnerKCM`, `showKCM`).

### Integration role
This is the main interactive surface for runner/plugin management in Plasma desktop settings. It bridges UX interactions to backend `kcm` methods and NewStuff lifecycle events, and shares plugin state semantics with KRunner, launcher, and overview features (as stated in UI copy).

### Risks / edge cases
- Delegate model indirection is fragile; refactors around `model` binding can reintroduce binding loops.
- Drag reorder only applied on drop; if backend reorder fails, UI may feel inconsistent.
- Favorites detection depends on `model.category` string/category semantics staying stable.
- `StatusChangedEvent`-based reload may trigger more often than expected depending on GHNS engine behavior.
- Accessibility workaround comments reference QTBUG-130360; regressions possible if Qt behavior changes.

### Study notes
- `reuseItems: true` indicates delegate construction cost is known/high (ActionToolBar inside delegate).
- Wrapper `Item` around `PluginDelegate` is intentional for `ListItemDragHandle` visual stability.
- Good example of deferring model mutation during drag to avoid model reset during in-flight drag interactions.

