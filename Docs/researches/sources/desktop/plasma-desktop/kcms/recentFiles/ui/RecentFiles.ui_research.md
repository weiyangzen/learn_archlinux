# Research: sources/desktop/plasma-desktop/kcms/recentFiles/ui/RecentFiles.ui

Source group: `group-011902-a53f554b0b88`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/desktop/plasma-desktop/kcms/recentFiles/ui/RecentFiles.ui](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/kcms/recentFiles/ui/RecentFiles.ui)

### Purpose
Defines the Qt Designer UI for the Plasma “Recent Files / activity history” KCM page: retention duration, remember-mode policy, per-app exclusion UI, and history-clearing feedback/action.

### Important symbols and configuration
- Root widget/class: `QWidget` named/classed `RecentFiles`.
- `KMessageWidget messageWidget`
  - Static success text: “Cleared the activity history.”
  - `messageType=Positive`, icon `dialog-ok-apply`.
- KConfig-bound controls (via `kcfg_` naming convention):
  - `QSpinBox kcfg_keepHistoryFor` (history duration value).
  - `QGroupBox kcfg_whatToRemember` (remember-mode container).
  - `QCheckBox kcfg_blockedByDefault` (“Exclude applications not on the list”).
- Remember-mode radios:
  - `radioRememberAllApplications` (default checked).
  - `radioDontRememberApplications`.
  - `radioRememberSpecificApplications`.
- Clear action: `QPushButton buttonClearRecentHistory` with `edit-clear-history` icon.
- App-list area: `QQuickWidget viewExcludeddApplications`
  - `resizeMode=SizeRootObjectToView`
  - `minimumHeight=200`, expanding vertically.
- Declarative connection:
  - `radioRememberSpecificApplications.toggled(bool)` → `kcfg_blockedByDefault.setEnabled(bool)`.

### Dependencies
- Qt Widgets layouts/controls (`QVBoxLayout`, `QFormLayout`, `QSpinBox`, `QRadioButton`, etc.).
- KDE Frameworks: `KMessageWidget` (`kmessagewidget.h`).
- Qt Quick bridge: `QtQuickWidgets/QQuickWidget` for embedded QML-based app list/editor.

### Integration role
- Serves as the view layer for a KCM module likely backed by KConfigXT + controller logic.
- `kcfg_*` names suggest automatic settings load/save binding from generated config skeleton.
- `QQuickWidget` indicates mixed Widgets+QML composition, probably for richer list UX than pure widgets.

### Risks / edge observations
- `messageWidget` text is static in UI; runtime code must manage visibility/timing to avoid always showing success state.
- `viewExcludeddApplications` has a probable typo (`Excludedd`) that can cause confusion in code references.
- Only `kcfg_blockedByDefault` enablement is wired in `.ui`; other state coupling (e.g., disabling list when “all”/“none”) must be enforced in code.
- Empty `QGroupBox` title + flat style is intentional visually, but accessibility labeling depends on external labels and buddy wiring.

### Study notes
- Trace corresponding C++/KCM class to confirm:
  - how `buttonClearRecentHistory` triggers backend cleanup,
  - how `messageWidget` is shown/hidden,
  - how radio states map to config enum/flags,
  - how the QML loaded into `QQuickWidget` synchronizes with `kcfg_blockedByDefault`.

