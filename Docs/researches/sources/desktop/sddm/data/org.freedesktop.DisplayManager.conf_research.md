# Research: sources/desktop/sddm/data/org.freedesktop.DisplayManager.conf

Source group: `group-017515-5647be892932`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/sddm/data/CMakeLists.txt`

**Purpose**
- Defines install-time packaging for SDDM runtime data under `data/` (flags, DBus policy file, default face icons, session helper scripts), and wires subdirectories (`themes`, `translations`, optional `man`).

**Important symbols / configuration**
- `DATA_INSTALL_DIR`: target root for runtime data payload.
- `DBUS_CONFIG_DIR` + `DBUS_CONFIG_FILENAME`: control where/how DBus policy is installed and renamed.
- `BUILD_MAN_PAGES`: gates inclusion of `man` subdirectory.
- Explicit script permissions ensure executability for all users (`OWNER/GROUP/WORLD ... EXECUTE`).

**Dependencies**
- Relies on CMake `install()` and `add_subdirectory()`.
- Assumes existence of:
  - `flags/`
  - `faces/root.face.icon.png`, `faces/default.face.icon.png`
  - session scripts (`Xsession`, `Xsetup`, `Xstop`, `wayland-session`)
  - `themes/`, `translations/`, optionally `man/`
- Coupled to external DBus setup via install destination variables.

**Integration role**
- Bridge from source tree artifacts to deployed filesystem layout expected by SDDM at runtime.
- Installs DBus access-control config consumed by the system bus.
- Provides default visual/user assets and session lifecycle scripts used by display manager startup/shutdown flow.

**Risks**
- Mis-set install dir variables can place files in wrong paths, breaking runtime discovery.
- Renaming face icons to `root.face.icon` / `.face.icon` is convention-sensitive; mismatches may break avatar fallback behavior.
- Script permission block is explicit; changes can accidentally remove execute bits and break login/session startup.

**Study notes**
- Track where `DATA_INSTALL_DIR`, `DBUS_CONFIG_DIR`, and `DBUS_CONFIG_FILENAME` are defined in higher-level CMake.
- Verify whether distro packaging overrides these paths.
- Check how installed scripts are invoked (X11 vs Wayland paths) to understand runtime control flow.

---

## `sources/desktop/sddm/data/org.freedesktop.DisplayManager.conf`

**Purpose**
- DBus bus policy for `org.freedesktop.DisplayManager`, defining ownership and method/interface access controls.

**Important symbols / configuration**
- Service name: `org.freedesktop.DisplayManager`.
- `policy user="root"`:
  - Only root may `own` the service.
  - Root may call `AddSeat` on `org.freedesktop.DisplayManager` interface.
- `policy context="default"`:
  - Broadly allows sending to Properties, Introspectable, DisplayManager, Seat, Session interfaces.
  - Explicitly denies `AddSeat` for default context.

**Dependencies**
- Depends on system DBus daemon loading this XML busconfig.
- Depends on service implementing:
  - `org.freedesktop.DisplayManager`
  - `org.freedesktop.DisplayManager.Seat`
  - `org.freedesktop.DisplayManager.Session`
  - standard `org.freedesktop.DBus.Properties` / `Introspectable`.

**Integration role**
- Security boundary between unprivileged clients and privileged display-manager operations.
- Enables general introspection/property/session interaction while protecting seat-creation capability.

**Risks**
- Policy broadness in default context may expose more callable surface than minimally necessary.
- If `AddSeat` privilege rules are changed incorrectly, could permit unauthorized seat management.
- Tight coupling to interface/member names; service-side renames can silently break access patterns.

**Study notes**
- Compare with current service-side DBus adaptor definitions to confirm exact callable methods.
- Audit whether all currently allowed interfaces are still required by clients.
- Review ordering/specificity of `allow`/`deny` semantics in DBus policy evaluation for regression-safe edits.

