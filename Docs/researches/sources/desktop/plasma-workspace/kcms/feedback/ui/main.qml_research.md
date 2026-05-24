# Research: sources/desktop/plasma-workspace/kcms/feedback/ui/main.qml

Source group: `group-012562-7b01188cb5ba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/kcms/feedback/ui/main.qml`

### Purpose
QML UI for the Plasma User Feedback KCM. It presents privacy context, allows selecting telemetry level via a discrete slider, shows what data categories are included at that level, and links to locally stored audit files of sent data.

### Important symbols / configuration
- `SimpleKCM { id: root }`: top-level KCM container.
- `KCMUtils.ConfigModule.buttons`: enables `Default` and `Apply` actions.
- `header: Kirigami.InlineMessage`: warning shown when feedback is centrally disabled (`!form.enabled`).
- `form.enabled: kcm.feedbackEnabled`: central gate for all controls.
- `statisticsModeSlider`:
  - Maps slider indices to `UserFeedback.Provider.*` enum values via `modeOptions`.
  - `value` initialized from `kcm.feedbackSettings.feedbackLevel` using `findIndex(...)`.
  - `onMoved` writes back: `kcm.feedbackSettings.feedbackLevel = modeOptions[value]`.
  - `SettingStateBinding` tracks setting state for KCM apply/default handling.
- `UserFeedback.FeedbackConfigUiController` (`feedbackController`):
  - Provides user-facing telemetry level name via `telemetryName(...)`.
- Data disclosure list:
  - `Repeater { model: kcm.feedbackSources }`
  - Each row visible if `modelData.mode <= currentMode`.
- Audit links:
  - `Repeater { model: kcm.audits }`
  - Opens `file://` path from `modelData.audits` with `Qt.openUrlExternally`.

### Dependencies
- Qt modules: `QtQuick`, `QtQuick.Layouts`, `QtQuick.Controls`.
- KDE UI/framework: `org.kde.kirigami`, `org.kde.kcmutils`.
- Feedback stack: `org.kde.userfeedback`, `org.kde.userfeedback.kcm`.
- Backend-provided context object `kcm` with at least:
  - `feedbackEnabled`
  - `feedbackSettings.feedbackLevel`
  - `feedbackSources` (with `mode`, `description`)
  - `audits` (with `program`, `audits` path)

### Integration role
Acts as the presentation layer for the feedback KCM: reads/writes feedback level to settings, reflects policy disablement, and renders backend-provided source/audit metadata. It depends on backend model shape and enum compatibility with `UserFeedback.Provider`.

### Risks
- `findIndex` iterates with `for (var v in array)`, returning key-like values; type coercion likely works but is fragile style-wise.
- Slider-to-enum mapping is hardcoded in `modeOptions`; enum/order changes upstream can desync behavior.
- Audit URL construction (`"file://" + modelData.audits`) assumes safe/valid local paths and correct URI escaping.
- Visibility comparison (`modelData.mode <= currentMode`) assumes comparable numeric mode values.

### Study notes
- `SettingStateBinding` is key to KCM dirty-state/apply mechanics; trace this with backend `feedbackSettings`.
- Verify where `kcm.feedbackSources`/`kcm.audits` are populated to understand data provenance and mode semantics.
- Confirm expected enum ordering in `UserFeedback.Provider` to validate slider progression semantics.

