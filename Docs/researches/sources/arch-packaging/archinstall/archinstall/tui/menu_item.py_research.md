# Research: sources/arch-packaging/archinstall/archinstall/tui/menu_item.py

## Purpose
Defines the core menu data model (`MenuItem`) and collection/navigation manager (`MenuItemGroup`) used by TUI screen components.

## Important symbols/config
- `MenuItem` dataclass fields:
  - Display/value: `text`, `value`, `display_action`, `preview_action`.
  - Behavior: `action`, `enabled`, `read_only`, `mandatory`.
  - Conditional visibility/enabling: `dependencies`, `dependencies_not`.
  - Identity: `key` and internal `_id` (uses `key` when provided, else object `id`).
- `MenuItem.yes()` / `MenuItem.no()`: Cached class-level singleton items using translated labels.
- `MenuItem.has_value()`: Treats `None`, empty list, and empty dict as no-value.
- `MenuItemGroup`:
  - Initialization validates non-empty input and optional sorting/case-sensitivity.
  - Maintains `focus_item`, `selected_items`, `default_item`, filter pattern, and checkmark flag.
  - `items` cached property applies text filtering and score-based ordering (prefix matches first).
  - Focus controls: `focus_first/last/prev/next`, `focus_index`, and internal circular selectable search.
  - Selection helpers: `set_selected_by_value`, `set_focus_by_value`, `set_default_by_value`.
  - Lookup helpers: `find_by_id`, `find_by_key`.
  - Enablement logic: `is_enabled` resolves key-based dependencies recursively and function dependencies dynamically.

## Dependencies
- `archinstall.lib.translationhandler.tr` for translated labels/suffixes.
- Standard library: dataclasses, enum support, cached properties, typing.

## Integration role
- Shared model consumed by multiple TUI screens (`OptionListScreen`, `SelectListScreen`, `TableSelectionScreen`, etc.).
- Centralizes item enablement and filtering so UI layers can stay mostly presentation-focused.
- Provides predictable identifiers used by widget option IDs and lookup during selection events.

## Risks
- `yes`/`no` are cached singletons; passing different `action` values on later calls will not update existing instances.
- `is_enabled` reuses variable name `item` while traversing dependencies, which can reduce readability and increase maintenance error risk.
- Cached property invalidation uses `del self.items`; this depends on property existence and can be brittle if refactored.
- Dependency callbacks (`Callable[[], bool]`) are executed directly and may raise uncaught errors.
- `checkmarks` flag is stored but not used in this module, suggesting dead or externally coupled behavior.

## Study notes
- The group intentionally filters from `_menu_items` (source of truth) and recalculates `items` cache on filter/add changes.
- Focus navigation skips non-selectable entries (empty text/read-only/disabled), preventing invalid selection states.
- `get_focused_index` includes a guard for rapid filtering scenarios where focused item disappears.
