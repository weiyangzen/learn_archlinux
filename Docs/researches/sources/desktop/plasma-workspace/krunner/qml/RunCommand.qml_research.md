# Research: sources/desktop/plasma-workspace/krunner/qml/RunCommand.qml

Source group: `group-012633-2dcfeb7fbfc0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/krunner/qml/RunCommand.qml`

### Purpose
`RunCommand.qml` is the main KRunner search UI container: it coordinates query input, runner results display, recent-history browsing, keyboard navigation, and control actions (help, configure, pin, single-runner reset).

### Important symbols and configuration
- `root` (`ColumnLayout`): owns state and wires UI + runner interactions.
- Required `runnerWindow: RunnerWindow`: external window/controller contract (visibility, pinning, history behavior, activity, retainPriorSearch).
- State properties:
  - `query`, `singleRunner`, `showHistory`, `priorSearch`
  - `runnerManager` aliased from `results.runnerManager`
- Key behavior helpers:
  - `isKeyUp(event)`: `Up` or `Ctrl+K`
  - `isKeyDown(event)`: `Down` or `Ctrl+J`
- History modes are driven by `runnerWindow.historyBehavior`:
  - disabled vs suggestion vs immediate completion (enum values referenced as `RunnerWindow.Disabled`, `CompletionSuggestion`, `ImmediateCompletion`)
- History UI cap: shows first 20 entries from stored history (`slice(0, 20)`), despite larger underlying storage.
- Query completion UI:
  - `fadedTextCompletion` for ghost suggestion text
  - immediate completion path mutates `queryField.text` + selection range
- Busy feedback delay: `queryTimer` waits 500ms before showing `BusyIndicator`, avoiding flicker on short queries.

### Dependencies
- Qt/QML modules: `QtQuick`, `QtQuick.Controls`, `QtQuick.Layouts`, `QtQuick.Window`.
- KDE/Plasma modules:
  - `org.kde.milou` (`ResultsView`, `ResultDelegate`)
  - `org.kde.krunner.private.view` (`RunnerWindow`, backend wiring)
  - `org.kde.kcmutils` (`KCMLauncher`)
  - `org.kde.config` (`KAuthorized`)
  - `org.kde.plasma.components`, `org.kde.plasma.extras`, `org.kde.kirigami`.

### Integration role
- Serves as the glue layer between:
  - UI input widget (`PlasmaExtras.SearchField`)
  - results backend/view (`Milou.ResultsView` + `runnerManager`)
  - window lifecycle (`runnerWindow.visible`, pin behavior, prior-search restore)
  - global settings access (launching KCM and gating via authorization).
- Handles focus handoff between query field, results list, and history list to keep keyboard-first flow consistent.

### Risks / edge cases
- `onShowHistoryChanged` sets `listView.model` to sliced history, but `runCurrentIndex()` reads from full `runnerManager.history[currentIndex]`; this may desync if displayed model diverges from source ordering/length.
- Immediate completion rewrites text during `onTextChanged`; can create subtle cursor/selection UX issues with IME or rapid edits.
- Multiple key handlers (`onPressed`, `onUpPressed`, `onDownPressed`) increase chance of duplicate/competing navigation behavior.
- History toggle icon visibility/enabled depends on `historyEnabled` and non-empty history; UX may be confusing when history exists but behavior mode disables it.
- State reset on window hide (`query`, `singleRunner`, `showHistory`) is strict; any caller expecting retained transient state must rely on `retainPriorSearch`.

### Study notes
- Track event flow in this order: `queryField.Keys.onPressed` -> `results.navigationKeyHandler(event)` fallback.
- Validate history behavior by testing all three modes with keyboard-only interaction.
- Focus management is central; inspect transitions around `runnerWindow.onVisibleChanged`, `focusCurrentListView()`, and list/tab handlers first.
- Useful file reference: [RunCommand.qml](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/krunner/qml/RunCommand.qml).

