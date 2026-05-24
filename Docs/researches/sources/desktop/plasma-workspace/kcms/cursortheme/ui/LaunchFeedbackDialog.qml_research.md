# Research: sources/desktop/plasma-workspace/kcms/cursortheme/ui/LaunchFeedbackDialog.qml

Source group: `group-012557-418aa2c1a1d9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/kcms/cursortheme/ui/Delegate.qml`

- **Purpose**: Grid item delegate for one cursor theme in the KCM list; renders preview thumbnails, selection behavior, and per-item delete/undo actions.
- **Important symbols/config**
  - `KCM.GridDelegate` root with `text`, `toolTip`, `opacity` bound to model roles (`display`, `description`, `pendingDeletion`).
  - Aliases to `PreviewWidget` tuning knobs: `previewPadding`, `previewSpacing`, `maximumPreviewCount`.
  - `thumbnail: PreviewWidget` bound to `kcm.cursorsModel`, item `index`, and `kcm.cursorThemeSettings.cursorSize`.
  - Actions:
    - Delete (`edit-delete`): enabled only when `model.isWritable` and not current theme; sets `model.pendingDeletion = true`.
    - Undo (`edit-undo`): visible only when pending deletion; resets flag.
  - Click sets selected theme: `kcm.cursorThemeSettings.cursorTheme = kcm.cursorThemeFromIndex(index)`.
  - Double-click triggers save: `kcm.save()`.
- **Dependencies**
  - QtQuick/Layouts/Window, Kirigami, KCM components, and private module `org.kde.private.kcm_cursortheme` (`PreviewWidget`, `kcm` context object).
- **Integration role**
  - Used as `view.delegate` in `main.qml`; participates in live selection and deferred deletion UX.
  - Refreshes preview on `kcm.themeApplied` signal via `Connections`.
- **Risks**
  - Deletion is modeled as a flag here; actual commit/delete semantics are external and could desync if backend logic changes.
  - Uses `delegate.GridView.isCurrentItem` checks for active theme protection; depends on GridView current-item correctness.
- **Study notes**
  - Confirm where `pendingDeletion` is persisted/applied (likely C++ model save path).
  - Verify `PreviewWidget.refresh()` trigger coverage for all theme/size update paths.

## `sources/desktop/plasma-workspace/kcms/cursortheme/ui/LaunchFeedbackDialog.qml`

- **Purpose**: Dialog to configure launch feedback behavior (busy cursor animation style, task manager animation, timeout).
- **Important symbols/config**
  - `Kirigami.Dialog` titled “Launch Feedback”.
  - `FormLayout` computes `cursorImmutable` from three immutability flags.
  - `QQC2.ButtonGroup` enforces mutually exclusive pointer feedback modes:
    - None / Static / Blinking / Bouncing.
    - `onCheckedButtonChanged` maps radio state into three settings: `busyCursor`, `blinking`, `bouncing`.
  - Task manager checkbox toggles `launchFeedbackSettings.taskbarButton`.
  - Timeout spinbox (`1..60`) writes both `cursorTimeout` and `taskbarTimeout` together.
  - `KCM.SettingStateBinding` used on selected controls for settings-state integration.
- **Dependencies**
  - QtQuick, QQC2, Layouts, Kirigami, KCM setting-state helpers; relies on `kcm.launchFeedbackSettings` API.
- **Integration role**
  - Instantiated lazily from `main.qml` action; acts as secondary configuration surface tied to same KCM backend/settings object.
- **Risks**
  - Coupling both timeout settings in one control may mask cases where backend allows independent values.
  - Mixed immutability logic (`cursor` vs `taskbar`) could permit partial edits that are hard to reason about without backend policy.
- **Study notes**
  - Validate whether `checked` bindings plus `onCheckedButtonChanged` can cause transient binding churn.
  - Inspect backend defaults/migration for `busyCursor` + `blinking` + `bouncing` consistency.

## `sources/desktop/plasma-workspace/kcms/cursortheme/ui/main.qml`

- **Purpose**: Main Cursor Theme KCM UI: theme grid, size selector, install/get-new flows, launch feedback dialog entry, message area, and drag-drop install.
- **Important symbols/config**
  - Root `KCM.GridViewKCM` with calculated preview geometry:
    - `previewCursorsPerRow = 4`, `previewCursorRows = 2`.
    - `previewPadding = cursorSize/2`, `previewSpacing = max(16, cursorSize/2)`.
  - `view.model = kcm.cursorsModel`; `view.delegate = Delegate { ... }`.
  - Selection sync:
    - `view.currentIndex` initialized from `kcm.cursorThemeIndex(...)`.
    - `onCurrentIndexChanged` writes `cursorTheme` and repositions view.
  - State binding: `cursorTheme` setting disabled while `kcm.downloadingFile`.
  - Header `Kirigami.InlineMessage` listens to `kcm` signals: success/info/error.
  - `DropArea` installs dropped URL via `kcm.installThemeFromFile`.
  - Actions:
    - Size combo bound to `kcm.sizesModel`; sets `cursorSize` and `preferredSize`.
    - Launch feedback action lazily creates `LaunchFeedbackDialog.qml`.
    - Install-from-file action opens lazy-loaded `QtDialogs.FileDialog`.
    - `NewStuff.Action` (`xcursor.knsrc`) forwards status changes to `kcm.ghnsEntryChanged`.
- **Dependencies**
  - QtCore/Quick/Layouts/Controls/Dialogs, Kirigami, KWindowSystem, KCM, NewStuff, and private cursor-theme module.
  - Strong dependency on `kcm` context methods/models/settings.
- **Integration role**
  - Central orchestrator tying model, settings, and install/update flows together; delegates rendering to `Delegate.qml` and advanced feedback settings to `LaunchFeedbackDialog.qml`.
- **Risks**
  - Multiple write paths to `cursorTheme` (delegate click + `onCurrentIndexChanged`) rely on stable index/theme mapping.
  - Dynamic component creation for dialog/file dialog requires lifecycle care; leaks unlikely but worth confirming ownership/destruction.
  - Drag/drop accepts first URL only; no explicit MIME/type validation in QML layer beyond backend handling.
- **Study notes**
  - Trace `kcm` C++ API for install/save/apply lifecycle and error handling.
  - Check Wayland/X11 icon-size branch correctness (`devicePixelRatio` logic) against current Plasma behavior.


