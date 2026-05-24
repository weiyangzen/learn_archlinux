# Research: sources/desktop/kwin/src/kcms/animations/ui/AnimationComboBox.qml

Source group: `group-011260-48215e465abb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/src/kcms/animations/ui/AnimationCheckBox.qml`

- **Purpose:** Wraps a `QQC2.CheckBox` around one row of an `animationsModel` and keeps UI state (`checked`, default/configurable metadata) synchronized with model roles.
- **Important symbols/config:**
- `required property var animationsModel`, `required property int index`: external model + row selector.
- Read-only API exposed to parent UI: `isDefault`, `isConfigurable`, `configurePluginId`.
- `Connections` to `onModelReset`/`onDataChanged` call `update()` to refresh from model.
- `onToggled` writes back via `setData(..., EffectsModel.StatusRole)`.
- Uses roles: `StatusRole`, `EnabledByDefaultRole`, `ConfigurableRole`, `ServiceNameRole`.
- **Dependencies:** Qt Quick/Controls and `org.kde.plasma.kcm.animations` (for `EffectsModel` role constants and model contract).
- **Integration role:** Delegate helper used by `main.qml` repeater for “other effects” rows; provides state used by configure button visibility/highlighting.
- **Risks/edge cases:**
- `onDataChanged` has no index/role filtering, so every change triggers full row refresh.
- Local variable named `index` inside functions can be confused with component property `index` during maintenance.
- Assumes model always returns valid values for all roles at the chosen row.
- **Study notes:** Good example of thin two-way binding between QML control and `QAbstractItemModel` roles without direct model binding loops.

## `sources/desktop/kwin/src/kcms/animations/ui/AnimationComboBox.qml`

- **Purpose:** Presents mutually exclusive animation choice for a category (plus explicit “None”), mirrors model status, and exposes configurability/default metadata for surrounding UI.
- **Important symbols/config:**
- `required property var animationsModel`.
- Internal `ListModel` rebuilt by `updateModel()` from source model; prepends synthetic `"None"` entry.
- `onActivated -> changeCurrentIndex()`: writes chosen status back to source model, including disabling current effect when selecting “None”.
- `updateCurrentIndex()` scans source model for checked row and maps to combobox index offset (`+1` for synthetic row).
- `updateEffectData()` computes:
- `isDefault` by comparing each row’s `StatusRole` vs `EnabledByDefaultRole`.
- `isConfigurable`/`configurePluginId` from current selection (`ConfigurableRole`, `ServiceNameRole`).
- `isAnyConfigurable` by scanning all rows.
- Custom delegate uses `Kirigami.TitleSubtitle` with `name` + `description`.
- **Dependencies:** Qt Quick/Layouts/Controls, Kirigami, and animation model role API from `org.kde.plasma.kcm.animations`.
- **Integration role:** Used by `main.qml` desktop-animation rows; drives configure button enable/visibility and setting highlighter state.
- **Risks/edge cases:**
- Full rescans on every update; acceptable for small lists, but not optimized.
- Assumes only one animation is checked at a time; behavior degrades if model allows multiple checked rows.
- “None” is UI-only and index-offset math must stay consistent across all functions.
- **Study notes:** Encapsulates model-to-view adaptation logic cleanly, especially synthetic-option handling and derived UI metadata.

## `sources/desktop/kwin/src/kcms/animations/ui/main.qml`

- **Purpose:** Top-level KCM UI for animation settings: global speed, per-category effect selection, per-effect toggles, and link-out to broader effects KCM.
- **Important symbols/config:**
- Root `KCM.SimpleKCM` with two twin `Kirigami.FormLayout`s (`mainLayout` + `separatorLayout`) to preserve repeater ordering.
- Global speed slider:
- Discrete `valueMapping` (`[4,2,1.5,1,0.75,0.5,0]`) with snap behavior.
- `0` treated as instant/no animations.
- Bound to `kcm.globalsSettings.animationDurationFactor` plus `KCM.SettingStateBinding`.
- Category repeater builds rows using `AnimationComboBox` for six animation groups from `kcm.*Animations`.
- “Other effects” repeater uses `AnimationCheckBox` over `kcm.otherEffects`.
- Configure buttons call `kcm.configure(pluginId, root)` with visibility/enablement tied to child component metadata.
- `KCM.SettingHighlighter` marks non-default states (suppressed when global factor is `0`).
- “More effects settings” button uses `kcm.effectsKCMData()` (`icon`/`name`) and `kcm.launchEffectsKCM()`.
- **Dependencies:** Qt Quick/Layouts/Controls, Kirigami, `org.kde.kcmutils`, and backend `kcm` object exposing models/settings/actions.
- **Integration role:** Aggregates specialized controls (`AnimationComboBox`, `AnimationCheckBox`) into one settings screen; bridges user actions to KCM backend models and global config object.
- **Risks/edge cases:**
- UI disablement at global factor `0` may hide per-effect intent while values remain persisted.
- Repeater labels/text pull model data inline; frequent model churn could cause extra lookups.
- Configure button visibility rules differ between combo and checkbox sections (`isAnyConfigurable` vs row-level `isConfigurable`), which may confuse UX consistency.
- **Study notes:** Central file for understanding backend contract (`kcm.globalsSettings`, animation models, configure/launch actions) and where state-highlighting logic is intentionally gated by global animation disablement.

