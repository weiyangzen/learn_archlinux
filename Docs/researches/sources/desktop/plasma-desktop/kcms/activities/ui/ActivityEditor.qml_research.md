# Research: sources/desktop/plasma-desktop/kcms/activities/ui/ActivityEditor.qml

Source group: `group-011864-abe8a366b77a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/kcms/activities/ui/ActivityEditor.qml`

**Purpose**
- Edit or create one Activity in a dedicated KCM page.
- Handles user input for icon, name, description, privacy/power behavior, and switch shortcut, then persists via `settings.save()`.

**Important symbols / configuration**
- `KCM.SimpleKCM`: page container.
- `property alias activityId: settings.activityId`: exposes selected/new activity identity to parent flow.
- `title`: switches between “Create” and “Settings for %1” based on `activityId`.
- `actions` (`Save`): enabled only when `settings.name.length > 0 && settings.isSaveNeeded`.
- `saveContents()`: calls `settings.save(); kcm.pop();`.
- `ActivityConfig { id: settings }`: main state/backend bridge.
- Form controls:
  - Icon chooser via `KIconThemes.IconDialog` -> `settings.iconName`.
  - `TextField`s for `settings.name`, `settings.description`.
  - Checkboxes map “allow X” UI to inverted backend flags (`isPrivate`, `inhibitScreen`, `inhibitSleep`).
  - `KQuickControls.KeySequenceItem` binds `settings.shortcut`.

**Dependencies**
- Qt Quick + QQC2 UI primitives.
- KDE Kirigami layout/components.
- `org.kde.kcms.activities` (`ActivityConfig`).
- `org.kde.iconthemes` icon picker.
- `org.kde.kquickcontrols` key-sequence capture.

**Integration role**
- Likely pushed from the activities list page (`kcm.configureActivity(...)` / new activity flow) and dismissed with `kcm.pop()` after save/cancel.

**Risks / caveats**
- `Keys.onReturnPressed` calls `saveContents()` unconditionally; UI-level save-enable checks are bypassed by Enter key.
- No visible error handling around `settings.save()` before popping view.
- Inverted checkbox semantics (`checked: !backendFlag`) are easy to misread and regress during maintenance.

**Study notes**
- Review `ActivityConfig` implementation for validation/error signaling and exact meaning of `isSaveNeeded`.
- Confirm keyboard handling priority (Enter in text fields vs page-level key handler).

---

### FILE: `sources/desktop/plasma-desktop/kcms/activities/ui/main.qml`

**Purpose**
- Main Activities KCM list screen: view activities, open editor, create new activity, and delete activity with confirmation.

**Important symbols / configuration**
- `KCM.ScrollViewKCM`: scrollable KCM root.
- `KCM.ConfigModule.buttons: KCM.ConfigModule.Help`: exposes Help only.
- `ListView` model: `Activities.ActivityModel`.
- Delegate (`QQC2.ItemDelegate`):
  - Click -> `kcm.configureActivity(model.id)`.
  - Shows icon (`model.icon`) + name (`model.name`).
  - Delete toolbutton:
    - `visible: kcm.isNewActivityAuthorized`
    - `enabled: activitiesList.count > 1` (prevents deleting last activity from UI).
- Page action: “Create New…” -> `kcm.newActivity()`, gated by same authorization.
- `Kirigami.PromptDialog` for deletion:
  - Holds `activityId`/`activityName`.
  - Confirm action -> `kcm.deleteActivity(removePrompt.activityId)`.

**Dependencies**
- Qt Quick/QQC2/Layout primitives.
- KDE Kirigami + KCM framework.
- `org.kde.activities` model provider (`Activities.ActivityModel`).
- Backend `kcm` object methods/flags (`configureActivity`, `newActivity`, `deleteActivity`, `isNewActivityAuthorized`).

**Integration role**
- Entry point for activity management UI; routes into editor page and calls backend actions for create/delete.

**Risks / caveats**
- Authorization flag name (`isNewActivityAuthorized`) is reused for delete visibility; if permissions differ, UI policy could be wrong.
- Last-activity protection is UI-only here (`count > 1`); backend should also enforce.
- Deletion call has no visible async/error feedback in this file.

**Study notes**
- Verify backend permission model: whether create/delete rights are truly identical.
- Check `kcm.deleteActivity` failure behavior and whether model updates are immediate or async.

