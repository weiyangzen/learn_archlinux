# Research: sources/desktop/plasma-workspace/kcms/wallpaper/ui/ScreenView.qml

Source group: `group-012615-0c521191d97e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `Output.qml`
**Purpose**
- Renders one monitor “thumbnail” in the wallpaper KCM screen selector, including geometry scaling, orientation indicator, and selection state.
- Emits `screenSelected(screenName)` when clicked.

**Important symbols/config**
- Input properties: `relativeFactor`, `screen`, `xOffset`, `yOffset`, `isSelected`.
- Derived geometry:
  - `outputSize` from `screen.geometry.width/height`
  - `position` from `screen.geometry.x/y`
  - `x/y/width/height` scale by `relativeFactor` and offsets.
- Visuals:
  - `outline` rectangle with gradient; bottom strip (`orientationPanelWidth`) indicates orientation edge.
  - Border color switches between `Kirigami.Theme.highlightColor` and `disabledTextColor` with animated transition.
- Orientation states use numeric constants on `screen.orientation`:
  - `1` portrait (`rot90`), `2` landscape (`rot0`), `4` inverted portrait (`rot270`), `8` inverted landscape (`rot180`).
- Interaction:
  - `HoverHandler` sets pointing cursor.
  - `TapHandler` emits on press.

**Dependencies**
- Qt Quick primitives/states/handlers.
- Qt Quick Controls `Label`.
- Kirigami theme/units.

**Integration role**
- Used as `Repeater` delegate by `ScreenView.qml`.
- Relies on upstream `screen` objects having `name`, `geometry`, `orientation`.

**Risks**
- Hard-coded orientation numeric literals reduce readability/maintainability.
- No guard if `screen` or `screen.geometry` is missing.
- `onPressedChanged` selects on press, not release; can select during aborted taps/drag intent.

**Study notes**
- Good example of QML state-driven orientation transforms + margin compensation for rotated content.
- Gradient hard-cut uses `Number.EPSILON` to avoid interpolation ambiguity.

---

## `ScreenView.qml`
**Purpose**
- Displays all outputs in a centered, scaled overview pane and forwards selection events.

**Important symbols/config**
- API:
  - `outputs` (array-like model), `selectedScreen`, signal `screenSelected(string)`.
- Bounding box calculation:
  - `totalSize` computes union rect of `outputs[*].geometry`.
- Scaling:
  - `relativeFactor` chooses max of width/height scale ratios against `80%` of pane size.
- Centering:
  - `xOffset`, `yOffset` computed from scaled `totalSize`.
- `Repeater` creates `Output` delegate with selection check:
  - `isSelected: selectedScreen ? outputs[index].name === selectedScreen.name : false`.

**Dependencies**
- QQC2 `Pane`, Qt Quick layouts, local `Output` component.

**Integration role**
- Embedded by `main.qml` when per-screen mode is active (`!kcm.allScreens && kcm.screens.length > 1`).
- Bridges UI click (`Output.screenSelected`) to KCM state (`kcm.setSelectedScreen` in parent).

**Risks**
- Assumes `outputs[0]` exists; `totalSize` will fail on empty list.
- `relativeFactor` depends on pane dimensions; transient `0` sizes handled partially but still sensitive during initial layout.
- Uses JS loops/properties in bindings; frequent re-evaluation could be noisy with large models (likely fine here).

**Study notes**
- Clear pattern for multi-monitor preview: union-rect normalization + single scale factor + centered offsets.

---

## `main.qml`
**Purpose**
- Top-level wallpaper KCM page: screen targeting, wallpaper plugin selection, dynamic plugin config UI loading, and config synchronization with backend `kcm`.

**Important symbols/config**
- Page/action state:
  - `allScreensAction` toggle bound to `kcm.allScreens`.
  - `ScreenView` shown only in multi-screen per-screen mode.
- Plugin selection:
  - `wallpaperComboBox` model `kcm.wallpaperConfigModel`, updates `kcm.currentWallpaper` via `ConfigModel.PluginNameRole`.
- Dynamic config page host:
  - `QQC2.StackView id: main`.
  - `loadSourceFile()` resolves `kcm.wallpaperPluginSource`, builds `props`, and `replace(...)` with plugin QML item.
- Config sync flow:
  - `onWallpaperConfigurationChanged()` pushes backend config into `currentItem` `cfg_*` properties.
  - `appearanceRoot.onConfigurationChanged()` pulls `cfg_*` values from `currentItem` back into `kcm.configuration`.
  - Signal wiring for `cfg_*Changed` and optional `configurationChanged`.
- Compatibility workaround:
  - Temporary component instance (`temp`) introspects which `cfg_*` properties exist before passing props, to avoid noisy unknown-property warnings and preserve third-party plugin behavior.

**Dependencies**
- Qt Quick/Controls/Layout/QML dynamic component APIs.
- Kirigami, KCM utils, NewStuff button.
- Backend module `org.kde.plasma.kcm.wallpaper` (`kcm`, `ConfigModel` roles, screen/wallpaper model/state).

**Integration role**
- Orchestrates backend KCM state and plugin-provided configuration UIs.
- Central integration point between:
  - screen selector (`ScreenView`),
  - wallpaper provider model (`wallpaperConfigModel`),
  - per-plugin config page (`wallpaperPluginSource`).

**Risks**
- Heavy reliance on dynamic properties/signals (`cfg_*`, `cfg_*Changed`) can fail silently if plugin contracts are inconsistent.
- Multiple connect/disconnect paths are delicate; missed disconnects can cause duplicate updates.
- `wallpaperConfig`/`wallpaperPluginSource` null handling exists, but race/order issues can still occur around asynchronous model/plugin updates.
- Temporary component creation/destruction on each load has runtime overhead and complexity.

**Study notes**
- Key file for understanding Plasma wallpaper KCM plugin contract.
- The temp-object introspection workaround is explicitly marked for Plasma 7 reevaluation, indicating technical debt boundary.

