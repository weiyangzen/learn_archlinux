# Research: sources/desktop/plasma-desktop/applets/showActivityManager/qml/ConfigAppearance.qml

Source group: `group-011758-e7768f1907a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/applets/showActivityManager/qml/ConfigAppearance.qml`

- **Purpose**: Settings UI page for the applet’s appearance options.
- **Important symbols/config**
  - `cfg_showActivityIcon` (alias to `radioCurrentActivityIcon.checked`): persisted boolean that means “use current activity icon.”
  - `cfg_showActivityName` (alias to `checkShowActivityName.checked`): persisted boolean for showing activity title text.
  - `radioGenericActivityIcon.checked: !radioCurrentActivityIcon.checked`: enforces two-option mutual behavior via inverse binding.
  - `checkShowActivityName.enabled`: disabled on vertical form factor (`Plasmoid.formFactor === PlasmaCore.Types.Vertical`), matching runtime layout limits.
- **Dependencies**
  - QtQuick/Controls (`RadioButton`, `CheckBox`), Kirigami form layout metadata, Plasma plasmoid/form factor APIs, KCM container.
- **Integration role**
  - Exposes configuration keys consumed by `main.qml` (`Plasmoid.configuration.showActivityIcon/showActivityName`).
  - Provides the “Appearance” page content loaded by `config.qml`.
- **Risks / edge cases**
  - Inverse checked binding between two radios is simple but brittle if a third option is ever added (no `ButtonGroup`).
  - Disabling name toggle in vertical mode may hide user preference state editing (preference still exists, but control is unavailable in that form factor).
- **Study notes**
  - This is a standard Plasma config pattern: `cfg_*` aliases are the contract with plasmoid config storage.
  - i18n context markers (`i18nc`) are correctly scoped and useful for translator clarity.

---

### `sources/desktop/plasma-desktop/applets/showActivityManager/qml/config.qml`

- **Purpose**: Declares configuration categories/pages for the plasmoid config dialog.
- **Important symbols/config**
  - `ConfigModel` with one `ConfigCategory`:
    - `name: "Appearance"`
    - `icon: "activities"`
    - `source: "ConfigAppearance.qml"`
- **Dependencies**
  - `org.kde.plasma.configuration` (`ConfigModel`, `ConfigCategory`) and QtQuick.
- **Integration role**
  - Entry point that registers `ConfigAppearance.qml` as the applet’s config page.
  - Couples category metadata (title/icon) to the system config UI shell.
- **Risks / edge cases**
  - Single-page model is straightforward; expansion to multiple pages requires ordering/label consistency management.
  - Unqualified `i18nc` call is intentionally tolerated (`qmllint disable unqualified`), but this pattern can hide missing imports in stricter lint regimes.
- **Study notes**
  - This file is declarative wiring; business logic lives in `ConfigAppearance.qml` and runtime behavior in `main.qml`.

---

### `sources/desktop/plasma-desktop/applets/showActivityManager/qml/main.qml`

- **Purpose**: Runtime UI and behavior of the “Show Activity Manager” plasmoid button, including icon/title rendering, activation, DnD behavior, tooltip/accessibility, and contextual action.
- **Important symbols/config**
  - `PlasmoidItem root` with dynamic preferred width: icon-only vs icon+name (`showActivityName` dependent).
  - Derived flags:
    - `inVertical`: `Plasmoid.formFactor === PlasmaCore.Types.Vertical`
    - `showActivityName`: `Plasmoid.configuration.showActivityName`
    - `showActivityIcon`: `Plasmoid.configuration.showActivityIcon`
  - Activation:
    - `Plasmoid.onActivated` and mouse/keyboard handlers call `ActivitySwitcher.Backend.toggleActivityManager()`.
  - Drag-and-drop:
    - `DND.DropArea.onDragEnter` checks `ActivitySwitcher.Backend.dragContainsWindows(...)`, toggles drop mode.
    - `onDragLeave` resets drop mode.
  - Current activity data:
    - `Activities.ActivityInfo { activityId: ":current" }` provides `name` and `icon`.
  - Icon selection fallback chain:
    - generic `"activities"` when config disables current icon or current icon is empty.
  - Context menu action:
    - `"Configure Activities…"` shown only if authorized via `KConfig.KAuthorized.authorize("kcm_activities")`.
    - launches system settings KCM via `KCM.KCMLauncher.openSystemSettings("kcm_activities")`.
- **Dependencies**
  - Plasma/QML stack (`Plasmoid`, `PlasmaCore`, `PlasmaComponents3`, Kirigami), drag-and-drop module, Activity Switcher backend, Activities info provider, KCM launcher, KConfig authorization.
- **Integration role**
  - Central interaction surface for opening activity manager from panel/desktop.
  - Consumes config set by `ConfigAppearance.qml`.
  - Bridges UI events to backend (`ActivitySwitcher.Backend`) and to system settings KCM.
- **Risks / edge cases**
  - `onDragLeave` always resets drop mode; if drop completion path also needs reset, backend must handle it robustly.
  - Keyboard handler doesn’t explicitly `accept` events; propagation behavior depends on surrounding focus/event chain.
  - Name label hidden in vertical mode; accessibility name depends on `name.text`, so in cases with empty activity name accessibility string becomes empty.
- **Study notes**
  - Good accessibility baseline (`Accessible.role/name/description`) and tooltip are present.
  - Layout logic is intentionally minimal: vertical mode is icon-centric; horizontal mode optionally includes title.
  - This file is a useful reference for how Plasma applets mix plasmoid config, backend singletons, and declarative UI reactions.

