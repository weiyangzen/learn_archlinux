# Research: sources/arch-packaging/archinstall/archinstall/lib/user/user_menu.py

## Purpose
Implements async TUI workflows for managing installer users (add user, change password, toggle sudo, delete) and exposes `select_users()` as the public entrypoint.

## Important Symbols / Config
- `class UserList(ListManager[User])`
- `UserList.show()` delegates to base `_run()`.
- `selected_action_display()` renders each row as `selection.username`.
- `handle_action()` handles four translated actions:
  - Add user (`_add_user`)
  - Change password (`get_password`)
  - Promote/demote (toggles `user.sudo`)
  - Delete user (filters entry out)
- `_check_for_correct_username()` validates with regex `^[a-z_][a-z0-9_-]*\$?$` and max length `32`.
- `_add_user()` flow:
  - Prompt username via `Input` + validator
  - Prompt password via `get_password`
  - Prompt sudo via `Confirmation` (default yes)
  - Return `User(username, password, sudo)`
- `async def select_users(prompt: str = '', preset: list[User] = []) -> list[User]`

## Dependencies
- Standard library: `re`, `typing.override`.
- Internal menu stack: `Confirmation`, `Input`, `ListManager`, `get_password`, `MenuItem`, `ResultType`.
- Domain model: `archinstall.lib.models.users.User`.
- i18n: `tr()` translation wrapper.

## Integration Role
- Called by authentication flow: `lib/authentication/authentication_menu.py` imports `select_users` and invokes it when configuring users.
- Acts as the user-editing UI adapter between domain model (`User`) and menu/result primitives.

## Risks
- Mutable default argument: `preset: list[User] = []` can leak shared state across calls.
- `next(filter(...))` assumes entry still exists in `data`; unexpected list mutation could raise `StopIteration`.
- Username policy is strict lowercase/Linux-style; valid edge-case names outside this pattern are rejected.
- Password prompt allows skip; if skipped, add-user silently cancels, which may be confusing in some UX paths.

## Study Notes
- Duplicate username handling is intentional: add flow replaces any existing user with same username.
- Result handling is strict; unexpected `ResultType` branches raise `ValueError`, aiding fail-fast diagnostics.
- Sudo confirmation preset is `True` (`MenuItem.yes()`), biasing toward privileged users unless changed.
