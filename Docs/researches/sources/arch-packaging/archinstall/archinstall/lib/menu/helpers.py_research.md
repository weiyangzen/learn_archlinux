# Research: sources/arch-packaging/archinstall/archinstall/lib/menu/helpers.py

## Purpose
Provides high-level wrapper classes around TUI screens to standardize interaction patterns (selection, confirmation, input, notifications, loading, table selection) and reset-confirmation behavior.

## Important Symbols / Config
- `Selection[ValueT]`:
  - Wraps `OptionListScreen` (single) and `SelectListScreen` (multi).
  - Parameters include `allow_skip`, `allow_reset`, preview location (`right`/`bottom`), filtering, wrapped previews.
  - On `ResultType.Reset`, enforces `_confirm_reset()` and retries if not confirmed.
- `Confirmation`:
  - Defaults to `MenuItemGroup.yes_no()` with preset focus.
  - Uses `OptionListScreen`, same reset-confirmation retry semantics.
- `Notify`:
  - Simple `NotifyScreen` wrapper returning `Result.true()`.
- `GenericValidator(Validator)`:
  - Adapts callback `Callable[[str], str | None]` into Textual `ValidationResult`.
- `Input`:
  - Wraps `InputScreen` with optional password mode, default value, validator callback, and live `info_callback`.
  - Handles reset-confirmation retry.
- `Loading[ValueT]`:
  - If `data_callback` provided, returns typed data result from `LoadingScreen`.
  - Else runs timer-based screen and returns success sentinel.
- `Table[ValueT]`:
  - Wraps `TableSelectionScreen` with optional static group or async `group_callback`.
  - Supports multi-select, loading header, preview config, reset-confirmation retry.
  - Enforces that either `group` or `group_callback` is provided.
- `_confirm_reset()`:
  - Shared confirmation dialog via yes/no option list, translated prompt.

## Dependencies
- External UI/validation:
  - `textual.validation.Validator`, `ValidationResult`.
- Internal TUI screens/types:
  - `InputScreen`, `OptionListScreen`, `SelectListScreen`, `TableSelectionScreen`, `NotifyScreen`, `LoadingScreen`.
  - `InputInfo`, `Result`, `ResultType`, `MenuItemGroup`.
- i18n: `tr()`.

## Integration Role
This module is the common interaction facade for menu flows across archinstall. It keeps screen invocation signatures consistent and centralizes reset handling so individual menus do not repeat that control logic.

## Risks
- Recursive retry (`return await self.show()`) on reset cancellation is simple but can grow call depth if abused.
- Wrapper behavior is tightly coupled to `ResultType` enums and screen APIs; upstream TUI contract changes will cascade here.
- Mixed return semantics in `Loading` (`Result.true()` vs typed result) require careful caller expectations.

## Study Notes
- Strong DRY pattern: nearly every helper normalizes reset confirmation.
- Good seam for test stubs/mocks: wrappers can be monkey-patched instead of patching each low-level screen.
- `preview_header` is accepted by `Confirmation` but not passed into `OptionListScreen` here, suggesting unused parameter surface.
