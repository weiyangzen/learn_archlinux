# Research: sources/desktop/plasma-workspace/kcms/notifications/ui/ApplicationConfiguration.qml

Source group: `group-012590-332e98015bf2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/kcms/notifications/ui/ApplicationConfiguration.qml`
- **Purpose:** Detail pane for one notification source (app/service), with top-level behavior toggles plus per-event action/sound configuration.
- **Important symbols/config:** `rootIndex` (selected source), `behaviorSettings` (`kcm.behaviorSettings(rootIndex)`), `otherAppsId="@other"`, `eventsConfigVisible`, `configureEvents(eventId)` (selects + expands event row), `eventsModel` (`DelegateModel` over `kcm.sourcesModel`), `ActionCheckBox` component mutating `model.actions`, `FileDialog` writing `SoundRole`.
- **Dependencies:** Qt Quick/Controls/Layouts/Dialog, Kirigami UI, `KCM.SettingStateBinding`/`SettingHighlighter`, private roles from `org.kde.private.kcms.notifications`, backend `kcm` methods (`indexOfEvent`, `playSound`, `soundsLocation`, `setData`).
- **Integration role:** Embedded by `SourcesPage.qml` as the right-side configuration panel; also supports deep-linking into a specific event via `configureEvents`.
- **Risks:** `Qt.callLater` expansion assumes `eventsList.currentItem` exists (race under heavy model churn); `eventRow` index from dialog can go stale after model changes; `model.actions` is mutated in-place before reassignment (binding/update edge cases possible); badges checkbox is conditionally enabled only for real desktop entries.
- **Study notes:** Good example of role-driven model editing in QML; watch how defaults indicators/highlighters represent “changed from default” state.

## `sources/desktop/plasma-workspace/kcms/notifications/ui/PopupPositionDialog.qml`
- **Purpose:** Modal dialog to choose popup placement and commit/cancel it explicitly.
- **Important symbols/config:** `newPosition` staging property, `ScreenPositionSelector.selectedPosition`, footer `DialogButtonBox` with `Ok/Cancel`.
- **Dependencies:** Kirigami dialog shell, Qt Controls button box, `kcm.notificationSettings.popupPosition`.
- **Integration role:** Opened from `main.qml` when user chooses custom popup location.
- **Risks:** `newPosition` is only set via `onSelectedPositionChanged`; if that signal path does not fire before `Ok`, assignment could write an unset value.
- **Study notes:** Pattern is “edit in child component, commit in dialog footer,” avoiding immediate writes during preview.

## `sources/desktop/plasma-workspace/kcms/notifications/ui/ScreenPositionSelector.qml`
- **Purpose:** Visual selector for six screen anchor positions (top/bottom × left/center/right).
- **Important symbols/config:** `selectedPosition`, `positionRadios` `ButtonGroup`, repeater model using `NotificationManager.Settings.*` enums, `onSelectedPositionChanged` sync loop.
- **Dependencies:** Qt Quick + Layouts + Controls, Kirigami sizing/theme units, `org.kde.notificationmanager` enums.
- **Integration role:** Reusable content item used by `PopupPositionDialog` to pick `popupPosition`.
- **Risks:** `disabledPositions` exists but is unused (incomplete feature/debt); `onCheckedButtonChanged` accesses `checkedButton.position` without a guard; `screenRatio` uses global `Screen` dimensions, which may not reflect target display in multi-monitor setups.
- **Study notes:** The repeater model is explicit and easy to extend; hit-area TODO indicates known UX limitation.

## `sources/desktop/plasma-workspace/kcms/notifications/ui/SourcesPage.qml`
- **Purpose:** App/service notification configuration page with searchable source list (left) and `ApplicationConfiguration` detail pane (right).
- **Important symbols/config:** `rootIndex` alias into child config, `showOnlyEventsConfig`, `eventId`, `Binding` of `filteredModel.query` to search text, section headers via `sourceType`, startup `Qt.callLater` for selection/deep-link.
- **Dependencies:** `KCM.AbstractKCM`, Kirigami list/placeholder/search widgets, `kcm.filteredModel` ↔ `kcm.sourcesModel` index mapping, private source type enums.
- **Integration role:** Pushed from `main.qml` for “Configure for Applications/System”; central navigation surface for per-source and per-event editing.
- **Risks:** Multiple source/proxy index conversions can fail silently if model resets during initialization; `onRootIndexChanged` auto-`pop()` in events-only mode may surprise if root invalidates transiently.
- **Study notes:** Clear master-detail architecture; good reference for persistent index handling across proxy models.

## `sources/desktop/plasma-workspace/kcms/notifications/ui/main.qml`
- **Purpose:** Top-level Notifications KCM page for global behavior (DND, visibility rules, popup behavior, feedback/badges) plus entry points to per-source settings.
- **Important symbols/config:** Notification ownership gate (`currentOwnerInfo`, `notificationsAvailable`), navigation helpers (`openSourcesSettings`, `openSystemNotificationSettings`), external navigation handler (`onNavigateToComponent`), popup position controls + dialog, many `KCM.SettingStateBinding`s, timeout `SpinBox` milliseconds/seconds conversion.
- **Dependencies:** `KCM.SimpleKCM`, Kirigami form/message/action components, `KQuickControls.KeySequenceItem`, `NotificationManager.ServerInfo/Settings`.
- **Integration role:** Root orchestration UI; enforces whether Plasma currently owns notifications, shows status messages, and routes into `SourcesPage`.
- **Risks:** “`+ kcm.currentIndex * 0`” binding hack is brittle/readability debt; repeated `push` creates new `SourcesPage` and intentionally loses prior page state; custom-position radio uses `MouseArea` forwarding clicks to button (possible accessibility/focus quirks).
- **Study notes:** Good map of backend settings domains: `dndSettings`, `notificationSettings`, `jobSettings`, `badgeSettings`; useful entry point for tracing config write paths.

