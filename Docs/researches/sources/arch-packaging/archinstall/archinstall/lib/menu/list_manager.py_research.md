# Research: sources/arch-packaging/archinstall/archinstall/lib/menu/list_manager.py

## Purpose
Defines an abstract, reusable controller for managing editable lists in TUI: show entries plus global actions, run entry-specific sub-actions, and return updated list or cancellation.

## Important Symbols / Config
- `ListManager[ValueT]` constructor:
  - Inputs: `entries`, `base_actions`, `sub_menu_actions`, optional `prompt`.
  - Deep-copies initial entries (`copy.deepcopy`) into mutable `_data`.
  - Injects translated terminate actions: `Confirm and exit`, `Cancel`.
- Flow methods:
  - `_run() -> list[ValueT] | None`:
    - Builds menu with `MenuHelper` combining current data and action rows.
    - Processes selected value:
      - base action -> `handle_action(action, None, data)`
      - terminate action -> break
      - data entry -> `_run_actions_on_entry(entry)`
    - Stores `_last_choice`; returns `None` on cancel, else updated list.
  - `_run_actions_on_entry(entry)`:
    - Builds action submenu from `filter_options(...) + [Cancel]`.
    - Executes chosen action via `handle_action(action, entry, data)` unless canceled.
- Abstract extension points:
  - `selected_action_display(selection)` for submenu header text.
  - `handle_action(action, entry, data)` for mutation logic.
  - `filter_options(selection, options)` default pass-through.
- Convenience state:
  - `last_choice` property.
  - `is_last_choice_cancel()` helper.

## Dependencies
- Menu wrappers/components:
  - `Selection` helper.
  - `MenuHelper` table-to-menu adapter.
  - `MenuItem`, `MenuItemGroup`.
  - `ResultType`.
- i18n: `tr()`.
- Python: `copy.deepcopy`, `typing.cast`.

## Integration Role
Provides the shared engine for concrete list-editing workflows (e.g., add/edit/delete items) where behavior differs per domain but navigation/control flow is identical.

## Risks
- `_run()` is a non-public method but appears to be primary executor; subclasses must know implicit calling convention.
- `deepcopy` can fail or be expensive for complex/non-copyable entry types.
- Action identification is string-based; collisions between entry display values and action labels could create ambiguity if not controlled.
- Raises `ValueError('Unhandled return type')` for non-selection results, so skip/reset behavior must be prevented by caller settings.

## Study Notes
- Design intentionally separates orchestration (base class) from domain operations (subclass methods).
- Uses `MenuHelper` to present tabular entry rows with non-selectable headers/separators.
