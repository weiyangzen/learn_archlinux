# Research: sources/desktop/kwin/src/kcms/rules/ui/RuleItemDelegate.qml

Source group: `group-011271-4c0cbd00b5ef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/src/kcms/rules/ui/FileDialogLoader.qml`
- **Purpose**: Lazy-loads a native file dialog on demand (`Loader.active`) for rule import/export.
- **Important symbols/config**:
  - `title`, `lastFolder`, `isSaveDialog`, `fileSelected(path)`.
  - `fileMode` switches between `OpenFile`/`SaveFile`.
  - `currentFolder` falls back to `StandardPaths.HomeLocation`.
  - Filter and suffix target `*.kwinrule`.
- **Dependencies**: `QtQuick`, `QtQuick.Dialogs`, `QtCore` (`StandardPaths`), i18n context.
- **Integration role**: Reused by `main.qml` for both import and export; communicates only via signals/properties.
- **Risks**:
  - `defaultSuffix: "*.kwinrule"` may be unusual (suffix often expected without `*.` depending on dialog backend behavior).
  - `lastFolder` stored as string while assigned `currentFolder` (URL-like type in some APIs); type coercion may vary by backend.
- **Study notes**: Central abstraction for dialog state-sharing (folder sync) and lifecycle cleanup (`active = false` on accept/reject).

---

### `sources/desktop/kwin/src/kcms/rules/ui/OptionsComboBox.qml`
- **Purpose**: Extends `QQC2.ComboBox` to support both single-select and bitmask-based multi-select with mixed exclusive/non-exclusive options.
- **Important symbols/config**:
  - `multipleChoice`, `selectionMask`, `allOptionsMask`, `toggleOption(index)`.
  - `displayText` computes summaries: none/one/all/N selected.
  - Uses model roles from `OptionsModel`: `OptionTypeRole`, `BitMaskRole`, `ExclusiveOption`.
  - Keyboard support: `Keys.onSpacePressed` toggles highlighted item when popup open.
- **Dependencies**: `QtQuick.Controls`, `Kirigami`, `org.kde.kcms.kwinrules` (`OptionsModel` roles/constants).
- **Integration role**: Core selector used by `ValueEditor.qml` for `Option`, `NetTypes`, `OptionList`.
- **Risks**:
  - Bit/index derivation in single-selection display path can be fragile if model ordering and bit positions diverge.
  - Delegate uses both `bitMask` and `model.bitMask`; role exposure consistency is required.
  - Popup width workaround tied to known KDE bug; may become stale.
- **Study notes**: Important place for selection semantics; if option behavior is wrong, inspect mask math and role contracts here first.

---

### `sources/desktop/kwin/src/kcms/rules/ui/RuleItemDelegate.qml`
- **Purpose**: Renders one editable rule-property row in the rule editor list.
- **Important symbols/config**:
  - Left: icon/name/description help.
  - Middle-right: `OptionsComboBox` bound to `policyModel`; updates `policy = currentValue`.
  - `ValueEditor` binds `ruleValue`, `ruleOptions`, `controlType`; writes back via `model.value`.
  - Delete button sets `model.enabled = false`.
- **Dependencies**: `Kirigami`, `QQC2`, local `OptionsComboBox` and `ValueEditor`.
- **Integration role**: Delegate used by `RulesEditor.qml` list of enabled rule properties.
- **Risks**:
  - Assumes delegate context exposes mutable roles/properties (`policy`, `model.value`, `model.enabled`), so backend model must support writes.
  - Tooltip/help visibility depends on `model.description` non-null string.
- **Study notes**: Good entry point for per-property UX behavior; policy/value/delete pathways are all here.

---

### `sources/desktop/kwin/src/kcms/rules/ui/RulesEditor.qml`
- **Purpose**: Full page for editing one rule’s enabled properties; includes add-property sheet, detection workflow, warnings, and formatting helpers.
- **Important symbols/config**:
  - `view` list uses `enabledRulesModel` (`KSortFilterProxyModel` filtering `RulesModel.EnabledRole`).
  - Footer actions:
    - `Add Property...` opens `propertySheet`.
    - `Detect Window Properties` calls `kcm.rulesModel.detectWindowProperties(delay)`.
  - `Connections` to `kcm.rulesModel`:
    - `onShowSuggestions()` opens overlay in suggestions-only mode.
    - `onShowErrorMessage(title, message)` opens error dialog.
  - `propertySheet` overlays candidate properties via `overlayModel` (optional+not enabled or suggested, plus search filter).
  - `formatValue(...)` formats multiple `RuleItem` value types for suggestion preview.
- **Dependencies**: `KCM.ScrollViewKCM`, `Kirigami`, `KSortFilterProxyModel`, `org.kde.kcms.kwinrules` (`RulesModel`, `RuleItem`, model roles/signals).
- **Integration role**: Secondary page pushed from `main.qml` when editing a specific rule (`kcm.editIndex` logic in main page).
- **Risks**:
  - Multiple role-name assumptions (`EnabledRole`, `SuggestedValueRole`, `SelectableRole`, etc.) tightly couple UI to model contract.
  - `formatValue` has type-specific conversions; adding new `RuleItem` types needs update here.
  - Detect flow and error flow are async signal-driven; race conditions with dialog visibility are partially guarded but still stateful.
- **Study notes**: Main orchestration file for rule-property lifecycle; proxy model filtering logic here determines what users can add/edit.

---

### `sources/desktop/kwin/src/kcms/rules/ui/ValueEditor.qml`
- **Purpose**: Type-dispatched editor factory (`Loader`) for rule values.
- **Important symbols/config**:
  - Switches on `controlType` (`RuleItem.*`) to component editors.
  - Emits uniform `valueEdited(var)` regardless of widget type.
  - Editors implemented for: boolean, string, integer, option, net types bitmask, percentage, point/size, shortcut, option-list.
  - `optionListEditor` maps between list-of-values and internal bitmask UI state.
- **Dependencies**: `QQC2`, `Kirigami`, `org.kde.kquickcontrols` (`KQC.KeySequenceItem`), `org.kde.kcms.kwinrules` (`RuleItem`, option model roles).
- **Integration role**: Embedded by `RuleItemDelegate` as the right-hand value control.
- **Risks**:
  - Boolean editor uses two radio buttons with inverse toggles; verify no duplicate/unintended emissions on state flips.
  - `stringEditor` avoids self-overwrite with focus guard; still relies on external `ruleValue` consistency.
  - `optionListEditor` assumes `ruleValue.includes(...)` and stable `Qt.UserRole` identity values.
- **Study notes**: Central for value-type correctness; backend/frontend type mismatches usually surface here.

---

### `sources/desktop/kwin/src/kcms/rules/ui/main.qml`
- **Purpose**: Top-level KCM page for managing the rule list (create/import/export/reorder/enable/edit/duplicate/delete) and navigation to property editor page.
- **Important symbols/config**:
  - `actions`: Add New, Import, Export/Cancel Export toggle.
  - `selectedIndexes` tracks export selection state.
  - `Connections` on `kcm.editIndex` pushes/pops `RulesEditor.qml`.
  - `ListView` over `kcm.ruleBookModel` with `RuleBookDelegate`.
  - Delegate controls:
    - Drag handle calls `kcm.moveRule`.
    - Enabled checkbox writes `model.isEnabled`.
    - Description field commits via `kcm.setRuleDescription`.
    - Buttons call `kcm.editRule`, `kcm.duplicateRule`, `kcm.removeRule`.
    - Export-mode checkbox mutates `selectedIndexes`.
  - Import/export via two `FileDialogLoader` instances; share `lastFolder`; export calls `kcm.exportToFile(path, selectedIndexes)`.
- **Dependencies**: `KCM`, `Kirigami`, `QQC2`, local `FileDialogLoader`, backend `kcm` object and models.
- **Integration role**: Entry UI for rules KCM; coordinates page stack depth and file-based persistence workflows.
- **Risks**:
  - `selectedIndexes` is index-based; list reordering/changes during export mode could desync intended selections.
  - Manual `selectedIndexesChanged()` use after `push/splice` indicates imperative state management; easy to regress.
  - `MouseArea` overlay behavior in export mode triggers checkbox toggle indirectly; interaction edge cases possible.
- **Study notes**: Most backend API surface is exercised here; useful map of expected `kcm` methods/signals and model mutability.

