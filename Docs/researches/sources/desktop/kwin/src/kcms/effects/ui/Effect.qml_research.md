# Research: sources/desktop/kwin/src/kcms/effects/ui/Effect.qml

Source group: `group-011268-d025f4221bad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/desktop/kwin/src/kcms/effects/ui/Effect.qml](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/src/kcms/effects/ui/Effect.qml)

- **Purpose**
  - Delegate UI for one KWin effect row: enable/disable control, metadata display, expand/collapse behavior, and per-effect configure action.

- **Important symbols / configuration**
  - `QQC2.ItemDelegate` `listItem`: row root, toggles expansion by mutating `ListView.view.currentIndex`.
  - `QQC2.RadioButton` path for exclusive effects (`model.ExclusiveRole != ""`), with custom uncheck-on-second-click logic via `_toggled`.
  - `QQC2.CheckBox` path for non-exclusive effects (`model.ExclusiveRole == ""`), binds `checkState` to `model.StatusRole`.
  - `KCM.SettingHighlighter`: highlights changed state versus defaults, using either `EnabledByDefaultRole` or function-based default (`EnabledByDefaultFunctionRole`).
  - `configureButton`: visible when `model.ConfigurableRole`, enabled only when effect is not unchecked, triggers `kcm.configure(model.ServiceNameRole, listItem)`.

- **Dependencies**
  - Qt Quick/Controls/Layout modules.
  - Kirigami UI primitives (`Units`, `Heading`).
  - KDE KCM utils (`SettingHighlighter`).
  - External context assumptions: `model` roles, `effectsList.findButtonGroup(...)`, and `kcm` object/methods must exist.

- **Integration role**
  - Acts as the `ListView` delegate from `main.qml`, consuming proxy-model roles and delegating exclusivity grouping to parent list (`effectsList`).
  - Writes state directly back to model role (`StatusRole`), so UI interaction is immediate model mutation.

- **Risks / edge cases**
  - RadioButton uncheck behavior relies on `_toggled` ordering; fragile if signal semantics change.
  - Mixed use of `checked` vs `checkState` in highlighter logic can be subtle for tri-state values.
  - Expansion is single-row global (`currentIndex`), so repeated interactions may surprise users expecting multi-expand.
  - `configureButton` disable condition uses exact `Qt.Unchecked`; partial states could behave unexpectedly if present.

- **Study notes**
  - Verify role types from C++ model (`StatusRole` especially: bool vs `Qt.CheckState`).
  - Trace `kcm.configure` implementation for dialog lifecycle and error handling.
  - Check whether any effects intentionally use partial state and how highlighter should treat that.

## [sources/desktop/kwin/src/kcms/effects/ui/main.qml](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/src/kcms/effects/ui/main.qml)

- **Purpose**
  - Top-level KCM page for browsing/filtering/configuring KWin effects, including search, unsupported filter toggle, grouped list sections, and GHNS (“Get New…”) integration.

- **Important symbols / configuration**
  - `ScrollViewKCM`: page container with fixed implicit size.
  - `actions: NewStuff.Action`: GHNS action using `kwineffect.knsrc`; visibility gated by `KAuthorized.authorize(KAuthorized.GHNS)`.
  - `onEntryEvent`: on `StatusChangedEvent`, calls `kcm.onGHNSEntriesChanged()`.
  - Header controls:
    - `Kirigami.SearchField` -> `searchModel.query`.
    - Filter `ToolButton` + `MenuItem` toggling `searchModel.excludeUnsupported`.
  - `view: ListView`:
    - `model: Private.EffectsFilterProxyModel` over `kcm.effectsModel`.
    - `delegate: Effect`.
    - `section.property: "CategoryRole"` with `Kirigami.ListSectionHeader`.
    - `_buttonGroups: Map` + `findButtonGroup(name)` creates/caches `QQC2.ButtonGroup` instances for exclusive effect sets.

- **Dependencies**
  - KDE imports: `org.kde.kcmutils`, `org.kde.config`, `org.kde.kirigami`, `org.kde.newstuff`.
  - Private proxy model import: `org.kde.private.kcms.kwin.effects`.
  - Local delegate dependency: `Effect.qml`.
  - External `kcm` interface: requires `effectsModel`, `onGHNSEntriesChanged()`.

- **Integration role**
  - Bridges backend effect model into user-facing controls via filter proxy and delegate composition.
  - Centralizes list-level behavior needed by delegates (exclusive button group factory).
  - Connects plugin-install/update events (GHNS) back to backend refresh logic.

- **Risks / edge cases**
  - `Map`-backed button groups are append-only for list lifetime; acceptable for static categories but no explicit cleanup strategy.
  - GHNS refresh depends on `StatusChangedEvent`; if other event types matter, updates may be missed.
  - Unsupported filter is menu-only and boolean; no persisted UI state shown here (may rely on backend/config elsewhere).
  - Delegate width calculations subtract margins manually; layout issues possible if container metrics change.

- **Study notes**
  - Inspect `EffectsFilterProxyModel` behavior (`query` matching, `excludeUnsupported` semantics, role passthrough).
  - Confirm where filter/search settings are persisted (if at all).
  - Validate that `CategoryRole` values are localized/stable enough for section headers.

