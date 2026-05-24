# Research: sources/desktop/plasma-desktop/kcms/kded/ui/main.qml

Source group: `group-011875-aa689ec5a9f2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/kcms/kded/ui/main.qml`

### Purpose
UI for the KDED KCM page that lets users:
- view background services,
- filter/search them,
- toggle autostart,
- start/stop running services,
- receive operational warnings/errors.

### Important symbols/configuration
- Root: `KCM.ScrollViewKCM` (`id: root`), with custom header and `ListView` body.
- Two `Binding`s push UI state into backend model:
  - `kcm.filteredModel.query <- searchField.text`
  - `kcm.filteredModel.statusFilter <- filterCombo.model[currentIndex].statusFilter`
- Header inline messages:
  - Always-visible bug-report warning (`bugs.kde.org` link).
  - Error when `!kcm.kdedRunning`.
  - Hint messages shown by `kcm` signals:
    - `onShowSelfDisablingModulesHint`
    - `onShowRunningModulesChangedAfterSaveHint`
  - Generic runtime error message from `onErrorMessage(errorString)`.
- Filter combo model:
  - `All Services` -> `Private.KCM.UnknownStatus`
  - `Running` -> `Private.KCM.Running`
  - `Not Running` -> `Private.KCM.NotRunning`
- `ListView`:
  - Model: `kcm.filteredModel`
  - Sectioning by `type` with headers:
    - `Private.KCM.AutostartType` -> Startup Services
    - `Private.KCM.OnDemandType` -> Load-on-Demand Services
- Delegate behavior (`QQC2.ItemDelegate`):
  - Checkable only for non-on-demand services.
  - Toggle `model.autoloadEnabled`.
  - Status label and start/stop button shown only when `kcm.kdedRunning` and non-on-demand.
  - Start/stop calls:
    - `kcm.stopModule(model.moduleName)`
    - `kcm.startModule(model.moduleName)`

### Dependencies
- Qt/QML: `QtQuick`, `QtQuick.Layouts`, `QtQuick.Controls`, `QtQml`
- KDE UI/framework: `Kirigami`, `Kirigami.delegates`, `KCM` (`org.kde.kcmutils`)
- Private enum/types: `org.kde.private.kcms.style as Private`
- Backend contract via `kcm` object and `kcm.filteredModel` roles/signals.

### Integration role
This file is the presentation/controller layer for the KDED module manager. It binds filter/search controls to backend filtering, renders model roles (`display`, `description`, `status`, `type`, `autoloadEnabled`, etc.), and dispatches service control actions to backend methods/signals.

### Risks / edge cases
- Potential double-toggle risk: both delegate `onClicked` and checkbox `onToggled` mutate `model.autoloadEnabled`; needs event-propagation verification to ensure one user click does not invert twice.
- `statusFilter` uses `UnknownStatus` for “All Services”; backend must interpret this as “no filter”, otherwise behavior could be incorrect.
- `visible: true` on the bug-report warning makes it persistent; intentional but always consumes vertical space.
- Runtime control visibility depends on `kcm.kdedRunning`; stale/rapid state changes could create brief UI mismatch unless backend updates are immediate.

### Study notes
- Confirm `filteredModel` role names/types and enum values in backend implementation.
- Verify whether checkbox clicks bubble to delegate click in this control composition.
- Trace `kcm` signals (`errorMessage`, hints) to see when hints are reset and whether they persist across page reloads.

