# Research: `sources/base-system/bluez/gdbus/polkit.c`

## Purpose
Implements asynchronous PolicyKit authorization checks for D-Bus callers using `org.freedesktop.PolicyKit1.Authority.CheckAuthorization`.

## Important Symbols and Configuration
- Entry point: `polkit_check_authorization(...)`.
- D-Bus constants:
  - `AUTHORITY_DBUS`, `AUTHORITY_INTF`, `AUTHORITY_PATH`.
- Message construction helpers:
  - `add_dict_with_string_value`, `add_empty_string_dict`, `add_arguments`.
- Reply parsing:
  - Validates signature `(bba{ss})`, returns only `authorized` boolean.
- Callback state:
  - `authorization_data` carries completion callback + user pointer.

## Dependencies
- libdbus message/pending call APIs.
- Used by `object.c` builtin privilege path (`builtin_security_function`).

## Integration Role
Provides the default security backend for privileged methods when `G_DBUS_SECURITY_FLAG_BUILTIN` is used or no custom security function is provided.

## Risks
- Minimal semantic parsing: challenge/details are ignored; callers only receive authorized yes/no.
- Uses fixed fallback action `org.freedesktop.policykit.exec` when `action == NULL`; misuse may over-broaden checks.
- Error reporting is coarse (`-EIO`, `-ENOMEM`, etc.) and asynchronous failures collapse to unauthorized in callback path.

## Study Notes
- Authorization state is fully async; there is no synchronous code path.
- Interaction capability maps to flag bit `0x00000001` in the Polkit request.
