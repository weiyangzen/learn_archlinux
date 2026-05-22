# Research: sources/arch-packaging/archinstall/archinstall/lib/authentication/authentication_menu.py

## Purpose
Defines the interactive authentication configuration submenu for archinstall TUI. It captures root password, user accounts, and optional U2F login preferences, returning an `AuthenticationConfiguration` model.

## Important Symbols / Config
- `AuthenticationMenu(AbstractSubMenu[AuthenticationConfiguration])`:
  - Initializes from optional preset; otherwise default `AuthenticationConfiguration()`.
  - Menu keys:
    - `root_enc_password` via `select_root_password()`
    - `users` via `_create_user_account()` / `select_users()`
    - `u2f_config` via `select_u2f_login()`
  - Preview helpers:
    - `_prev_root_pwd`: masked root password display
    - `_prev_users`: tabular users via `as_table`
    - `_prev_u2f_login`: selected U2F method + sudo mode, or no-device message
- `_depends_on_u2f()`:
  - Checks `Fido2.get_fido2_devices()`; returns bool (currently not wired into option gating in this file).
- `select_root_password()`:
  - Uses `get_password(..., allow_skip=True)`.
- `select_u2f_login(preset)`:
  - Returns `None` immediately when no FIDO2 device is detected.
  - Presents all `U2FLoginMethod` enum values via selection UI.
  - On selection, asks confirmation for `passwordless_sudo`.
  - Result handling:
    - `Selection` -> new `U2FLoginConfiguration`
    - `Skip` -> preserve preset
    - `Reset` -> `None`

## Dependencies
- Internal UI/menu stack:
  - `AbstractSubMenu`, `MenuItem`, `MenuItemGroup`, `Selection`, `Confirmation`, `ResultType`
- Device detection:
  - `archinstall.lib.disk.fido.Fido2`
- Models:
  - `AuthenticationConfiguration`, `U2FLoginConfiguration`, `U2FLoginMethod`, `User`, `Password`
- User/password helpers:
  - `select_users`, `get_password`
- Presentation:
  - `tr` translation wrapper, `as_table`

## Integration Role
- Front-end configuration producer for authentication domain.
- Its resulting `AuthenticationConfiguration` feeds backend application logic (notably `AuthenticationHandler`).
- Device-presence checks reduce invalid U2F choices before installation stage.

## Risks
- `_depends_on_u2f()` appears unused locally; potential dead code or missed conditional binding.
- `select_u2f_login()` silently returns `None` when no device exists, which may obscure why option has no effect.
- `passwordless_sudo` prompt sets skip behavior indirectly (`result_sudo.item() == MenuItem.yes()`), so skip maps to `False`; this may or may not match intended UX semantics.

## Study Notes
- Strong typing with generic menu/result classes simplifies state propagation.
- Uses preview actions to make selection state inspectable before final confirmation.
- U2F configuration is optional and resilient to reset/skip flows.
