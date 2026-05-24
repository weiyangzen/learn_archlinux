# Research: sources/desktop/gnome-shell/subprojects/extensions-app/data/dbus-interfaces/org.gnome.Shell.Extensions.xml

Source group: `group-010323-a3a53388c633`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gnome-shell/subprojects/extensions-app/data/dbus-interfaces/org.gnome.Shell.Extensions.xml`

**Purpose**
Defines the D-Bus introspection contract for `org.gnome.Shell.Extensions`, i.e., the public IPC surface used by GNOME components/apps to query extension metadata, manage lifecycle (install/enable/disable/reload/uninstall), open prefs, and trigger update checks.

**Important Symbols / Configuration**
- **Interface**: `org.gnome.Shell.Extensions`
- **Core query methods**
  - `ListExtensions() -> a{sa{sv}}`: map `uuid -> info vardict`
  - `GetExtensionInfo(uuid) -> a{sv}`
  - `GetExtensionErrors(uuid) -> as`
- **Lifecycle / management**
  - `InstallRemoteExtension(uuid) -> result`
  - `UninstallExtension(uuid) -> success`
  - `ReloadExtension(uuid)`
  - `EnableExtension(uuid) -> success`
  - `DisableExtension(uuid) -> success`
  - `CheckForUpdates()`
- **Prefs**
  - Deprecated: `LaunchExtensionPrefs(uuid)`
  - Current: `OpenExtensionPrefs(uuid, parent_window, options)` with recognized option `modal: b` (default false)
- **Signals**
  - Current: `ExtensionStateChanged(uuid, state: a{sv})`
  - Deprecated: `ExtensionStatusChanged(uuid, state: i, error: s)`
- **Properties**
  - `ShellVersion` (read-only `s`)
  - `UserExtensionsEnabled` (read/write `b`)
- **Documented `GetExtensionInfo` keys**
  - Required-ish contract keys include: `uuid`, `name`, `description`, `shell-version`, `type`, `state`, `path`, `error`, `hasPrefs`
  - Conventional optional keys: `version`, `version-name`, `url`, `settings-schema`, `gettext-domain`
- **Enumerations encoded in docs**
  - `type`: `1 SYSTEM`, `2 PER_USER`
  - `state`: includes `ACTIVE(1)`, `INACTIVE(2)`, `ERROR(3)`, transitional states (`DEACTIVATING`, `ACTIVATING`), and `UNINSTALLED(99)`

**Dependencies**
- D-Bus introspection XML format and freedesktop DTD.
- Consumers/producers must correctly marshal GLib/GVariant-compatible types (`a{sv}`, `a{sa{sv}}`, etc.).
- Implicit dependency on GNOME Shell extension manager implementation honoring this ABI.

**Integration Role**
- Serves as a stable API boundary between GNOME Shell internals and external clients (e.g., extensions app/UI tools).
- Enables reactive UI via state-change signals, and centralized extension policy via writable `UserExtensionsEnabled`.

**Risks**
- `a{sv}`-heavy schema is flexible but weakly typed at compile time; clients can break on missing keys or unexpected value types.
- Deprecated methods/signals remain present; mixed old/new client behavior can cause compatibility complexity.
- Enum values are documented in comments, not enforced by XML type system.
- `InstallRemoteExtension` returns string `result` (not enum/bool), increasing parsing ambiguity across clients.

**Study Notes**
- Track migration path: `LaunchExtensionPrefs`/`ExtensionStatusChanged` to modern replacements.
- Verify how `parent_window` identifiers are encoded/validated in real callers.
- Confirm real-world `result` strings from `InstallRemoteExtension` and error-handling patterns in consumers.
- Cross-check whether all documented `state` values are actively emitted by current Shell versions.

