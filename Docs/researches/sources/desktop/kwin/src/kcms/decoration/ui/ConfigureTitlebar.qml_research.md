# Research: sources/desktop/kwin/src/kcms/decoration/ui/ConfigureTitlebar.qml

Source group: `group-011264-eb54cf07ca57`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `ButtonGroup.qml`
- **Purpose**: Reusable horizontal list component for titlebar button previews, with drag-and-drop support for reordering and cross-list moves.
- **Important symbols/config**:
  - `ListView` root with `key`, `dragActive`, `iconSize`.
  - `delegate` wraps `KDecoration.Button` and a `MouseArea` driving drag gestures.
  - Drag metadata: `Drag.keys: ["decoButtonRemove", view.key]` enables remove-zone drops and side-aware drops (`decoButtonLeft`/`decoButtonRight` from parent usage).
  - Animated transitions: `add`, `move`, `displaced` (including bounce easing on displacement).
- **Dependencies**:
  - `QtQuick` drag APIs (`Drag`, `MouseArea`).
  - `Kirigami.Units` for sizing/spacing/timings.
  - `org.kde.kwin.private.kdecoration` for `KDecoration.Button`.
  - External context objects: `bridgeItem.bridge`, `settingsItem` are assumed to exist in parent scope.
- **Integration role**: Used by `Buttons.qml` for left/right titlebar button lanes; provides the per-button drag source state consumed by parent drop areas.
- **Risks/edge cases**:
  - Relies on parent-provided IDs (`bridgeItem`, `settingsItem`), so reuse outside expected scope will fail.
  - `buttonsModel` is read from `parent.ListView.view.model`; fragile if delegate hierarchy changes.
- **Study notes**:
  - This component is intentionally “dumb” about model mutation; it only exposes drag source info, while parent handles add/move/remove logic.

## `Buttons.qml`
- **Purpose**: Full UI for arranging window decoration buttons: left/right titlebar slots plus a grid of available buttons to add.
- **Important symbols/config**:
  - Root “fake window” preview (`Rectangle`) with `draggingTitlebarButtons` / `hideDragHint` computed state.
  - Two `ButtonGroup`s bound to `kcm.leftButtonsModel` and `kcm.rightButtonsModel`.
  - Titlebar `DropArea` accepts `decoButtonAdd`, `decoButtonLeft`, `decoButtonRight`; computes insertion index from child positions and mutates models (`add`, `move`, `remove`).
  - `GridView` of `kcm.availableButtonsModel` with draggable `KDecoration.Button` sources (`Drag.keys: ["decoButtonAdd"]`).
  - Removal zone: grid-level `DropArea` keyed `decoButtonRemove` removes source from its model.
  - Setting-state visuals via `KCM.SettingStateBinding` (left/right button config highlight).
- **Dependencies**:
  - `QtQuick`, `QtQuick.Layouts`, `QtQuick.Controls`.
  - `KCM` setting state machinery.
  - `Kirigami` sizing/theme utilities.
  - `KDecoration` bridge/settings/button preview rendering.
  - Context object `kcm` with models/settings and mutator-capable list models.
- **Integration role**: Core editor surface embedded in `ConfigureTitlebar.qml`; acts as bridge between user drag interactions and KCM settings-backed models.
- **Risks/edge cases**:
  - Index calculation uses `view.contentItem.children` ordering and `(view.count - 1)` loop; assumptions about children structure could break with delegate/internal changes.
  - Cross-view move does add-then-remove; correctness depends on model semantics and source index stability.
  - Drag-state coupling (`dragActive`) controls global hint opacity; racey transitions are possible during rapid drags.
- **Study notes**:
  - Drag key taxonomy is central (`Add`, `Left`, `Right`, `Remove`); understanding these keys explains all move/remove behavior.
  - Good file to trace actual setting writes for titlebar button layout.

## `ConfigureTitlebar.qml`
- **Purpose**: KCM page for titlebar-button configuration, combining drag UI (`Buttons`) and related checkbox settings.
- **Important symbols/config**:
  - Root `KCM.AbstractKCM` titled “Titlebar Buttons”.
  - Body: themed `Rectangle` hosting `Buttons`.
  - Footer controls:
    - `closeOnDoubleClickOnMenu` checkbox with inline info message toggling.
    - `showToolTips` checkbox.
    - `alwaysShowExcludeFromCapture` checkbox gated by `kcm.excludeFromCaptureButtonSelected`.
    - `Kirigami.ContextualHelpButton` updates tooltip text based on enabled state.
  - `KCM.SettingStateBinding` used per checkbox for non-default highlighting/state tracking.
- **Dependencies**:
  - `QtQuick`, `Layouts`, `QQC2`.
  - `KCM` and `Kirigami`.
  - External `kcm.settings` properties and `kcm.excludeFromCaptureButtonSelected`.
- **Integration role**: Secondary page opened from main decoration KCM (`kcm.push("ConfigureTitlebar.qml")`) for advanced titlebar behavior and button arrangement.
- **Risks/edge cases**:
  - `infoLabel.visible` is driven on toggle, not directly bound to setting value; initial persisted `true` won’t auto-show unless toggled in-session.
  - Availability logic for exclude-from-capture relies on external `kcm.excludeFromCaptureButtonSelected` correctness.
- **Study notes**:
  - This file mixes UX affordances (help/info text) with setting persistence hooks; useful for studying KCM checkbox binding patterns.

## `Themes.qml`
- **Purpose**: Theme selection grid with live decoration thumbnails (active/inactive previews), selection, configuration action, and apply-on-double-click.
- **Important symbols/config**:
  - Root `KCM.GridView` with `view.model: kcm.themesModel`, `view.currentIndex: kcm.theme`.
  - Helper `updateDecoration(item, marginTopLeft, marginBottomRight)` adjusts preview margins using shadow paddings.
  - Delegate `KCM.GridDelegate`:
    - Thumbnail builds `KDecoration.Bridge`, `KDecoration.Settings`, and two `KDecoration.Decoration` instances.
    - Click selects theme; double-click triggers `kcm.save()`.
    - Action button (`edit-entry`) calls `bridgeItem.bridge.configure(delegate)` when `model.configurable`.
  - `Connections` sync border size and theme index changes from `kcm`.
- **Dependencies**:
  - `QtQuick`, `KCM`, `Kirigami`, `KDecoration`.
  - `kcm` models/properties (`themesModel`, `theme`, `borderSize`) and methods (`save`).
  - Model roles used: `display`, `plugin`, `theme`, `kcmoduleName`, `configurable`.
- **Integration role**: Main content component of decoration KCM `main.qml`; provides browse/select/configure workflow for decoration themes.
- **Risks/edge cases**:
  - Margin math depends on `client.decoration.titleBar.height` and shadow availability timing; lifecycle ordering issues could affect initial layout.
  - Repeated per-delegate decoration objects may be heavy in large model sets (performance sensitivity).
- **Study notes**:
  - The dual preview (active/inactive) is a key design choice to show theme state contrast.
  - `Connections` indicates runtime syncing rather than one-time initialization.

## `main.qml`
- **Purpose**: Entry KCM page for window decoration configuration, wiring global actions and embedding the themes browser.
- **Important symbols/config**:
  - Root `KCM.AbstractKCM` uses `kcm.name` as title; fixed implicit dimensions.
  - Actions:
    - Border size selector (`QQC2.ComboBox` over `kcm.borderSizesModel`, writes `kcm.borderIndex`, highlighted when non-default).
    - “Configure Titlebar Buttons…” action pushes `ConfigureTitlebar.qml`.
    - `NewStuff.Action` (`window-decorations.knsrc`) refreshes/reloads KWin settings on relevant entry events.
  - Body: `Themes` fills parent with `KCM.SettingStateBinding` for `pluginName`.
- **Dependencies**:
  - `QtQuick`, `Layouts`, `QQC2`.
  - `KCM`, `Kirigami`, `NewStuff`.
  - External `kcm` API (`name`, `borderIndex`, `borderSizesModel`, `push`, `reloadKWinSettings`, `load`, `settings`).
- **Integration role**: Top-level composition point joining theme management, border sizing, titlebar-button subpage, and NewStuff download/update flow.
- **Risks/edge cases**:
  - Action ID and inner `ComboBox` share `id: borderSizeComboBox`; legal due to different object scopes but can reduce readability/maintainability.
  - Correct refresh behavior depends on `NewStuff` event mapping and `kcm` reload/load implementation.
- **Study notes**:
  - This is the navigation/orchestration layer; detailed behavior lives in `Themes.qml` and `ConfigureTitlebar.qml`.

