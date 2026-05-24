# Research: sources/desktop/gnome-shell/tests/dbusmock-templates/accounts_service.py

Source group: `group-010345-8944dad1d368`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-shell/tests/dbusmock-templates/accounts_service.py`

### Purpose
Provides a `python-dbusmock` template for `org.freedesktop.Accounts` so GNOME Shell tests can simulate AccountsService behavior (user creation, lookup, and account-related properties/signals) on the system bus.

### Important symbols and configuration
- `BUS_NAME`, `MAIN_OBJ`, `MAIN_IFACE`, `USER_IFACE`, `SYSTEM_BUS`: define exported D-Bus service identity and object/interface layout.
- `DEFAULT_USER_PASSWORD`: declared constant but not used by this file’s logic.
- `get_user_path(uid)`: canonical object path format `/org/freedesktop/Accounts/User{uid}`.
- `load(mock, parameters=None)`:
  - Initializes state: `mock.mock_users`, `mock.users_auto_uids`.
  - Sets `HasNoUsers` / `HasMultipleUsers` on main interface.
  - Seeds users from `parameters.get('users', {})`.
- `AddUser(self, uid, username, password, overrides)` (`MOCK_IFACE`):
  - Creates per-user object with a broad property set matching AccountsService-style fields.
  - Adds extra `com.endlessm.ParentalControls.AppFilter` property.
  - Stores password and properties in mock state.
  - Emits `UserAdded` and updates global user-count properties.
- `ListMockUsers(self)` (`MOCK_IFACE`): returns all created user object paths.
- `FindUserById(_self, uid)` (`MAIN_IFACE`): object existence check + path return.
- `FindUserByName(self, username)` (`MAIN_IFACE`): reverse lookup from `mock_users` by `UserName`.

### Dependencies
- Python stdlib: `sys`, `time` are imported but unused in shown code.
- External:
  - `dbus` for type wrappers (`UInt64`, `Boolean`, `Array`, etc.) and D-Bus exceptions.
  - `dbusmock` and `dbusmock.mockobject` for mock object creation/property/signal plumbing.
- Relies on `dbus.service.method` decorators and `MOCK_IFACE`.

### Integration role in test stack
- Acts as a drop-in fake AccountsService endpoint used by GNOME Shell tests that depend on account enumeration and user metadata.
- Supports both service-level state (`HasNoUsers`, `HasMultipleUsers`) and object-level user properties, helping UI/session code paths behave as if a real daemon were present.
- Adds parental controls interface property, likely covering downstream consumers expecting that extension.

### Risks and edge cases
- `load()` iteration uses `for uid, name in parameters.get('users', {})`: if `users` is a dict, default iteration yields keys, not `(uid, name)` pairs; caller must pass an iterable of pairs or this can fail.
- `FindUserByName()` catches `ValueError`, but multiple matches would raise unpacking errors not handled explicitly (`[user_id] = ...` assumes exactly one match).
- Password is stored in plain attribute `user.password`; acceptable for tests, but sensitive semantics are intentionally simplified.
- No delete-user path shown, so long-running test processes may accumulate objects unless reset externally.
- `users_auto_uids` is initialized but unused in shown functions.

### Study notes
- D-Bus signature choices are important for consumers:
  - `AddUser`: `xssa{sv} -> o`
  - `ListMockUsers`: ` -> ao`
  - `FindUserById`: `x -> o`
  - `FindUserByName`: `s -> o`
- Property typing is explicit via `dbus.*` wrappers; this is key to avoiding subtle type mismatches in D-Bus client tests.
- Good candidate to compare against real `org.freedesktop.Accounts` introspection during deeper compatibility review.

