# Research: sources/desktop/plasma-desktop/kcms/keys/ui/ShortcutActionDelegate.qml

Source group: `group-011884-50370dcae6c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/kcms/keys/ui/ShortcutActionDelegate.qml`

**Purpose**
- Delegate UI for one shortcut action row in the right-side shortcuts list.
- Supports collapsed summary view and expanded inline editor for default/custom bindings.

**Important symbols/configuration**
- `showExpandButton`: toggles expand affordance; disables hover/down feedback when only one row exists.
- `selected`: `highlighted || down`; drives text color/theme behavior.
- `expandAction`: switches `shortcutsList.selectedIndex` between this `index` and `-1`.
- Accessibility:
  - `Accessible.name` changes between summary and “Editing shortcut: …”.
  - `Accessible.onPressAction` triggers expand/collapse action.
- `Loader` (`editLoader`): lazy-loads heavy editing UI only in expanded state.
- `originalIndex` mapping:
  - `kcm.filteredModel.mapToSource(dm.modelIndex(index))`
  - then `kcm.shortcutsModel.mapToSource(...)`
  - used for backend mutations on source model.
- Edit controls:
  - Default shortcuts via checkbox repeater (`defaultShortcuts`) with `kcm.requestKeySequence(...)` / `disableShortcut(...)`.
  - Custom shortcuts via `KeySequenceItem` repeater (`customShortcuts`) with capture + delete.
  - “Add…” flow dynamically creates a temporary capture row (`newKeySequenceComponent`), starts capture, then destroys on finish.
- State machine:
  - `"expanded"` when selected or only item (`shortcutsList.count == 1`).
  - Hides summary sequence label, promotes heading level, activates loader.
- `Behavior on height`: animated expansion/collapse.

**Dependencies**
- QtQuick/Layouts/Controls (`QQC2`), Kirigami, KCM helpers.
- Context objects/roles expected from parent:
  - `shortcutsList`, `dm`, `kcm`, `model` roles (`display`, `activeShortcuts`, `defaultShortcuts`, `customShortcuts`, `supportsMultipleKeys`, `isDefault`).
- `KeySequenceItem`, `ShortcutPattern`, `ShortcutType` from the keys UI/imported modules.

**Integration role**
- Instantiated as `DelegateModel` delegate in `main.qml` right pane.
- Acts as the main per-action editing surface while delegating persistence/conflict validation to `kcm` backend APIs/signals.

**Risks**
- Heavy reliance on implicit outer IDs (`shortcutsList`, `dm`, `kcm`) makes reuse fragile.
- Dynamic child scan in “Add…” (`instanceof KeySequenceItem` loop) is brittle if component structure changes.
- Multi-model index mapping is easy to break if proxy/source layering changes.
- Rejection handler only resets editor when mismatch detected; timing/race issues may still produce transient stale UI.

**Study notes**
- Track data flow: UI capture → `kcm.requestKeySequence` → backend validation → optional `onShortcutChangeRejected`.
- Understand why `checkForConflictsAgainst: ShortcutType.None` is used here (conflicts likely handled centrally in backend).
- Expansion logic is partly state-driven and partly list-driven (`selectedIndex`, `count==1`); test both paths.

---

## `sources/desktop/plasma-desktop/kcms/keys/ui/main.qml`

**Purpose**
- Top-level KCM page for managing keyboard shortcuts: browse components, inspect/edit per-action shortcuts, import/export schemes, and add/edit/remove command-based components.

**Important symbols/configuration**
- Root: `KCM.AbstractKCM`, `framedView: false`, explicit `implicitWidth/Height`.
- `sectionNames`: must match backend `ComponentType` enum order.
- Global UI state:
  - `exportActive` (alias of `exportInfo.visible`) toggles export-selection mode.
  - `errorOccured` from `kcm.lastError !== ""` (note spelling).
- Header messages:
  - Error banner from `kcm.lastError`.
  - Export warning shown when unsaved changes block export.
  - Export info banner with action to open save dialog.
- Search binding:
  - `kcm.filteredModel.filter <- search.text`.
- Left pane (`components` ListView):
  - Model: `kcm.filteredModel`.
  - Delegate supports:
    - export checkbox (`model.checked`),
    - command edit button (for `Private.ComponentType.Command`),
    - deletion/undo (`model.pendingDeletion`),
    - default-indicator dot (`kcm.defaultsIndicatorsVisible` + `model.isDefault`).
  - Section header checkbox toggles all items in a section through `kcm.shortcutsModel` with `Private.BaseModel` roles.
- Right pane (`shortcutsList`):
  - `DelegateModel` rooted at selected component (`dm.rootIndex`).
  - Uses `ShortcutActionDelegate`.
  - Disabled when selected component pending deletion.
- Dialog flows:
  - Import/export file dialog loader (`FileDialog`, `.kksrc`).
  - Add/Edit command prompt (`Kirigami.PromptDialog`) with command chooser file dialog.
  - Import sheet with built-in schemes + “Custom Scheme”.

**Dependencies**
- QtQuick stack, QtQuick.Dialogs `FileDialog`, QtQml Models `DelegateModel`.
- KDE modules: Kirigami, KCM, `org.kde.private.kcms.keys as Private`.
- Backend contract with `kcm`:
  - Models: `filteredModel`, `shortcutsModel`.
  - Operations/signals: `addApplication`, `addCommand`, `editCommand`, `loadScheme`, `writeScheme`, `defaultSchemes`, `showComponent`, `quoteUrl`, `findBaseName`, `urlFilename`.
  - Roles from `Private.BaseModel` and component type enum values.

**Integration role**
- Orchestrates all keys KCM interactions and routes user actions to backend model APIs.
- Coordinates two synchronized list contexts: component-level selection (left) and action-level editing (right).

**Risks**
- Enum-order coupling (`sectionNames` comment) can silently mislabel sections if backend enum changes.
- Export mode and unsaved-state gating are distributed across actions/messages; easy to regress visibility logic.
- Section checkbox recomputation on every `dataChanged` may be costly on large models.
- Deletion UX is “pending until apply”; correctness depends on backend apply/reset semantics not visible here.
- `cmdField.text` assigned twice on script selection (raw then quoted); harmless but redundant and easy to misread.

**Study notes**
- Map lifecycle: component selection updates `dm.rootIndex`, then action delegates operate through filtered model.
- Verify model-role assumptions (`pendingDeletion`, `checked`, `isRemovable`, `section`, etc.) against C++ model definitions.
- Regression-test mode interactions: `exportActive`, search filtering, pending deletion, and dialog-driven mutations.

