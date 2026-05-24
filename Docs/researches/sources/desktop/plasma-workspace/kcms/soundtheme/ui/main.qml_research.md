# Research: sources/desktop/plasma-workspace/kcms/soundtheme/ui/main.qml

Source group: `group-012597-e6be0c3da57c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/kcms/soundtheme/ui/main.qml`

**Purpose**
- QML UI for KDE’s Sound Theme KCM: lists available themes, allows selecting/saving theme, previews sounds, toggles global notification sounds, and installs themes from archive files or drag-and-drop.

**Important symbols / configuration**
- `KCM.GridViewKCM` (`root`): main settings page container with grid-based theme cards.
- `KCM.SettingStateBinding`:
  - Binds `theme` setting at root level.
  - Binds `soundsEnabled` inside checkbox UI.
- `actions`:
  - Install action (`document-import`) activates lazy `FileDialog` loader.
  - Enable sounds action rendered as custom `QQC2.CheckBox`, writes `kcm.settings.soundsEnabled`.
- `header: Kirigami.InlineMessage` (`infoLabel`):
  - Displays success/error/info messages.
  - Receives backend signals `onShowSuccessMessage` / `onShowErrorMessage`.
- `DropArea`:
  - Accepts URL drops and calls `kcm.installThemeFromFile(drop.urls[0])`.
- `view.delegate: KCM.GridDelegate`:
  - Renders theme metadata (`name`, `comment`, inheritance chain via `kcm.nameFor`).
  - Single click sets `kcm.settings.theme`; double click also calls `kcm.save()`.
  - Includes preview buttons and a demo button.
- `component SoundButton`:
  - Reusable preview trigger with play/stop behavior tied to `kcm.playingTheme`/`kcm.playingSound`.
  - Calls `kcm.playSound(themeId, sounds)`, handles return codes (`0`, `-9`, default error).
- `Loader + QtDialogs.FileDialog`:
  - Lazy-created install dialog with archive filter (`*.tar.*`, `*.zip`), defaulting to home dir.

**Dependencies**
- Qt modules: `QtCore`, `QtQuick`, `QtQuick.Layouts`, `QtQuick.Dialogs`, `QtQuick.Controls`.
- KDE modules: `org.kde.kirigami`, `org.kde.kcmutils`.
- Strong runtime dependency on exposed `kcm` object API:
  - Data/state: `themes`, `currentIndex`, `settings`, `playingTheme`, `playingSound`.
  - Methods: `save`, `playSound`, `cancelSound`, `installThemeFromFile`, `nameFor`, `errorString`.
  - Signals: `showSuccessMessage`, `showErrorMessage`.

**Integration role**
- Frontend layer for sound-theme management in Plasma System Settings.
- Bridges user interaction (selection, preview, install) with backend KCM logic and persistence.
- Uses Kirigami/KCM conventions for settings dirty-state tracking and adaptive KDE UX.

**Risks / edge cases**
- `drop.urls[0]` assumes at least one URL; malformed drops could need stronger guard.
- Uses numeric error codes (`0`, `-9`) inline; fragile if backend/error enum changes.
- `theme` shape assumptions (`inherits`, `example`, `id`, `comment`) are unchecked.
- Preview fallback sound names may not exist, generating frequent info/error messages depending on theme completeness.
- Duplicate message pathways (`infoLabel.display` plus backend signals) can race/overwrite visible message state.

**Study notes**
- Verify backend contract for `playSound` return codes and whether symbolic enums can replace magic numbers.
- Confirm drag-drop URL validation/security expectations (local file only? archive MIME check?).
- Check whether `kcm.currentIndex` is kept in sync when `kcm.settings.theme` changes externally.
- Review install workflow UX for failure details and progress feedback beyond inline messages.

