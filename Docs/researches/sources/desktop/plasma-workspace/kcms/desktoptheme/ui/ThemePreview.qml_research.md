# Research: sources/desktop/plasma-workspace/kcms/desktoptheme/ui/ThemePreview.qml

Source group: `group-012560-a1cb6815591d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/kcms/desktoptheme/ui/Hand.qml`
- **Purpose:** Reusable clock-hand component (`KSvg.SvgItem`) that computes scaled size, anchor offsets, and rotation origin from SVG hints, then animates angle changes.
- **Important symbols/config:**
  - `property alias rotation: rotation.angle` exposes transform angle to parent.
  - `svgScale` drives pixel-scaled `width/height` and center calculations.
  - `rotationCenterHintId` selects SVG hint element for rotation pivot.
  - `horizontalRotationCenter` / `verticalRotationCenter` derive pivot from `svg.elementRect(...)`; fallback is center.
  - `transform: Rotation` with `RotationAnimation` (`Clockwise`, `OutElastic`, `Kirigami.Units.longDuration`).
- **Dependencies:**
  - Imports `QtQuick`, `org.kde.ksvg`, `org.kde.kirigami`.
  - Expects parent context objects/ids: `clock`, `clockSvg`, `elementId`.
- **Integration role:** Used by preview clock to render hour/minute hands with theme-specific SVG geometry and smooth motion.
- **Risks/edge cases:**
  - Tight coupling to external ids (`clock`, `clockSvg`) reduces standalone reusability.
  - Center fallback uses `width/2` for vertical too; acceptable for square assets but could misalign non-square hands.
  - Even/odd pixel rounding logic is subtle; changes can cause blur/jitter.
- **Study notes:** Focus on hint ids (`hint-*-rotation-center-offset`) and how `svgScale` + parity correction keep crisp rendering.

### `sources/desktop/plasma-workspace/kcms/desktoptheme/ui/ThemePreview.qml`
- **Purpose:** Theme thumbnail preview widget showing themed background and analog clock, plus compatibility icon.
- **Important symbols/config:**
  - `themeName` input; `Component.onCompleted` calls `kcm.applyPlasmaTheme(root, themeName)`.
  - `KSvg.FrameSvgItem` background with `generalMargin` normalization to counter large transparent theme margins.
  - Clock model: fixed `hours: 9`, `minutes: 5` for deterministic previews.
  - `clockSvg` helpers estimate hand shadow offsets from optional hint elements and refresh on `onRepaintNeeded`.
  - Two `Hand` instances (`HourHand`, `MinuteHand`) with per-hand rotation center hints.
  - `Kirigami.Icon` shown when `model.colorType === Private.ThemesModel.FollowsColorTheme`.
- **Dependencies:**
  - Imports `QtQuick`, `QtQuick.Layouts`, `org.kde.ksvg`, `org.kde.kirigami`, private desktoptheme module.
  - Depends on `Hand.qml`, KCM-provided `kcm`, and delegate/model context (`model.colorType`).
- **Integration role:** Serves as `thumbnail` component in the KCM grid delegate, giving visual comparison of Plasma themes.
- **Risks/edge cases:**
  - Uses model-scoped data (`model.colorType`) from delegate context; reusing outside that context may break icon logic.
  - Margin normalization is heuristic; extreme themes may still crop or look off.
  - Shadow-offset properties are computed but not directly applied here, implying possible legacy/forward-use coupling.
- **Study notes:** Good example of defensive theming preview logic against inconsistent third-party SVG assets.

### `sources/desktop/plasma-workspace/kcms/desktoptheme/ui/main.qml`
- **Purpose:** Main Desktop Theme KCM UI: browse, filter, preview, apply, install, edit, and mark themes for deletion.
- **Important symbols/config:**
  - Root `KCM.GridViewKCM` bound to `kcm.filteredModel`; current index tracks `selectedThemeIndex`.
  - Two `Binding`s propagate UI state into model: search query and filter enum.
  - `KCM.SettingStateBinding` tracks unsaved state for `desktopThemeSettings.name`, gated by `!kcm.downloadingFile`.
  - Header includes `InlineMessage` wired to `kcm` success/error signals.
  - Filter combo provides `All/Light/Dark/Color scheme compatible` via `Private.FilterProxyModel`.
  - Actions: local file install (`FileDialog` via `Loader`) and `NewStuff.Action` (“Get New…”).
  - Delegate uses `ThemePreview` thumbnail, conditional subtitle, edit/delete/undo actions, single-click apply selection, double-click save.
  - `DropArea` supports drag-and-drop install from URL.
- **Dependencies:**
  - Qt modules (`QtCore`, `QtQuick`, `Layouts`, `Dialogs`, `Controls`, `QtQml`).
  - KDE modules (`Kirigami`, `NewStuff`, `KCM`, private desktoptheme types).
  - Backend API contract via `kcm` object (model, settings, install/edit/load/save, capability flags, signals).
- **Integration role:** Top-level orchestration layer connecting backend theme management with Kirigami/KCM presentation and user actions.
- **Risks/edge cases:**
  - Drop handler uses only first dropped URL (`drop.urls[0]`), silently ignoring others.
  - Delete action is soft state (`pendingDeletion`) in model; correctness depends on backend commit/save flow.
  - `fileDialogLoader` lazily instantiates dialog; lifecycle is explicit but easy to regress if loader state handling changes.
- **Study notes:** Central place to map UI events to backend methods; review `kcm` C++ side for actual deletion/install persistence semantics.

