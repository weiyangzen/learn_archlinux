# Research: `sources/arch-packaging/archinstall/archinstall/lib/locale/locale_menu.py`

## Purpose
Implements the interactive TUI submenu for locale configuration in Archinstall. It exposes selection flows for keyboard layout, locale language, locale encoding, and console font, returning updated `LocaleConfiguration` data.

## Important Symbols / Configuration
- `LocaleMenu(AbstractSubMenu[LocaleConfiguration])`
  - Initializes menu options bound to a `LocaleConfiguration` instance.
  - Uses `MenuItemGroup(..., sort_items=False, checkmarks=True)` for deterministic item ordering and visual state.
  - `show()` override returns a default `LocaleConfiguration` when the submenu exits with `None`.
  - `_select_kb_layout()` applies selected keymap immediately via `set_kb_layout()`.
- Async selector functions:
  - `select_locale_lang(preset=None)`
  - `select_locale_enc(preset=None)`
  - `select_kb_layout(preset=None)`
  - `select_console_font(preset=None)`
- Each selector:
  - Builds `MenuItem` entries from utility-derived data.
  - Uses `Selection[T](..., enable_filter=True)` for searchable lists.
  - Handles `ResultType.Selection` and `ResultType.Skip`; any other type raises `ValueError('Unhandled return type')`.

## Dependencies
- Locale utilities:
  - `list_locales`, `list_keyboard_languages`, `list_console_fonts`, `set_kb_layout`
- Menu/TUI framework:
  - `AbstractSubMenu`, `Selection`, `MenuItem`, `MenuItemGroup`, `ResultType`
- Data model and i18n:
  - `LocaleConfiguration`
  - `tr()` for translatable UI labels
- Typing:
  - `typing.override`

## Integration Role
- Serves as the locale configuration UI layer between low-level locale discovery (`utils.py`) and installer configuration state (`LocaleConfiguration`).
- Bridges user decisions into both persisted config values and (for keymap) live system keymap updates during ISO runtime.
- The async API aligns with the broader TUI event loop architecture.

## Risks
- Locale parsing assumptions:
  - `select_locale_lang` and `select_locale_enc` rely on `line.split()[0/1]`; malformed locale lines could raise `IndexError`.
- Non-deterministic ordering:
  - Language/encoding sets are deduplicated with `set(...)`; then sorted by `MenuItemGroup(sort_items=True)` so ordering is mostly stable, but depends on group behavior.
- Error strictness:
  - Unknown `ResultType` values cause hard failure (`ValueError`), which is safe for invariants but can surface abruptly if menu result semantics evolve.
- Side effects:
  - Keyboard layout selection triggers `set_kb_layout`; behavior differs depending on ISO/host mode (delegated to utility logic).

## Study Notes
- `select_kb_layout` intentionally sorts by `(len(x), x)` (shorter identifiers first, then alphabetical), not purely alphabetical.
- `show()` defaulting to `LocaleConfiguration.default()` ensures downstream callers always receive a usable config object.
