# Research: sources/desktop/plasma-workspace/login-sessions/plasmawayland-dev.desktop.cmake

Source group: `group-012668-789b34c0b58e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/login-sessions/CMakeLists.txt`
- **Purpose:** Generates and installs session `.desktop` launch entries for end users (Wayland, optional X11) and generates developer session artifacts.
- **Important symbols/configuration:** `configure_file(...)`, `install(FILES ... DESTINATION ...)`, `WITH_X11_SESSION`, `KDE_INSTALL_DATADIR`, generated names like `plasma.desktop`, `plasmax11.desktop`, `plasmawayland-dev6.desktop`, `install-sessions.sh`.
- **Dependencies:** CMake configure-time substitution, KDE install dir variables, template files in this directory.
- **Integration role:** Build-time orchestration point that decides which session entry files exist in final install and which dev helper scripts are produced.
- **Risks:** Behavior differs by `WITH_X11_SESSION`; missing gate awareness can cause expected X11 entries/scripts not to be generated. Filename choices (`plasma.desktop` from Wayland template) can be non-obvious during debugging.
- **Study notes:** Distinguishes “end user” install paths from “developer” generated-only files; dev install is delegated to `install-sessions.sh`.

### `sources/desktop/plasma-workspace/login-sessions/install-sessions.sh.cmake`
- **Purpose:** Post-build helper to register development Plasma sessions and DBus metadata on a machine so dev sessions show in login chooser and DBus can discover new service files.
- **Important symbols/configuration:** Uses `sudo install` into `/usr/local/share/{wayland-sessions,xsessions}`, installs `plasma-dev-prefix.sh` and `startplasma-dev.sh` into libexec, copies `@KDE_INSTALL_FULL_DBUSDIR@` to `/opt/kde-dbus-scripts`, writes `/etc/dbus-1/session.d/00-plasma.conf` and `/etc/dbus-1/system.d/00-plasma.conf`.
- **Dependencies:** Root privileges, `install`, `cp`, `mkdir`, `mv`, writable `/etc/dbus-1/*`, CMake-substituted absolute paths.
- **Integration role:** Operational bridge from build tree to system-wide login/DBus integration for development sessions.
- **Risks:** Global system mutation (DBus config and `/opt` copies), potential stale copied DBus files over time, security/policy sensitivity, hardcoded temp file `/tmp/00-plasma.conf`, and no uninstall/rollback logic.
- **Study notes:** Explicitly works around distro DBus policies that reject home-directory DBus files/symlinks.

### `sources/desktop/plasma-workspace/login-sessions/plasmawayland-dev.desktop.cmake`
- **Purpose:** Desktop-session entry for launching a **development** Plasma Wayland session.
- **Important symbols/configuration:** `Exec=@.../plasma-dbus-run-session-if-needed @.../startplasma-dev.sh -wayland`, `DesktopNames=KDE`, localized `Name[...]` including `${CMAKE_INSTALL_FULL_BINDIR}`, `X-KDE-PluginInfo-Version=${PROJECT_VERSION}`.
- **Dependencies:** Generated `startplasma-dev.sh`, `plasma-dbus-run-session-if-needed`, libexec install paths.
- **Integration role:** Makes a clearly labeled dev Wayland session selectable from a display manager.
- **Risks:** No `TryExec`; entry may appear even if target executable is missing. Embedding install bindir in name can clutter UI and expose local path details.
- **Study notes:** Large i18n surface; functional fields are small, most content is localization strings.

### `sources/desktop/plasma-workspace/login-sessions/plasmawayland.desktop.cmake`
- **Purpose:** Standard end-user Plasma Wayland session descriptor.
- **Important symbols/configuration:** `Exec=@.../plasma-dbus-run-session-if-needed ${...}/startplasma-wayland`, `TryExec=${...}/startplasma-wayland`, `DesktopNames=KDE`, localized names/comments, `X-KDE-PluginInfo-Version`.
- **Dependencies:** Installed `startplasma-wayland` binary/script and DBus wrapper helper.
- **Integration role:** Canonical Wayland login-session entry installed to `wayland-sessions`.
- **Risks:** Launch depends on wrapper and start script both being present and executable; path substitution mistakes break login entry.
- **Study notes:** Compared to dev entry, includes `TryExec`, improving display-manager filtering.

### `sources/desktop/plasma-workspace/login-sessions/plasmax11-dev.desktop.cmake`
- **Purpose:** Desktop-session entry for launching a **development** Plasma X11 session.
- **Important symbols/configuration:** `Type=XSession`, `Exec=@.../startplasma-dev.sh -x11`, `DesktopNames=KDE`, localized `Name[...]` with `${CMAKE_INSTALL_FULL_BINDIR}`, `X-KDE-PluginInfo-Version`.
- **Dependencies:** Generated `startplasma-dev.sh`; generated only when `WITH_X11_SESSION` is enabled.
- **Integration role:** Dev-mode X11 counterpart to Wayland dev entry.
- **Risks:** No `TryExec`; could expose broken entry if script missing. Availability is build-option dependent, so downstream tooling must not assume it always exists.
- **Study notes:** Uses same localization/comment block pattern as other session files for consistency.

### `sources/desktop/plasma-workspace/login-sessions/plasmax11.desktop.cmake`
- **Purpose:** Standard end-user Plasma X11 session descriptor.
- **Important symbols/configuration:** `Type=XSession`, `Exec=${...}/startplasma-x11`, `TryExec=${...}/startplasma-x11`, `DesktopNames=KDE`, localized names/comments, plugin version key.
- **Dependencies:** Installed `startplasma-x11`; build configured with X11 session support.
- **Integration role:** Canonical X11 login-session entry installed to `xsessions`.
- **Risks:** If X11 support is disabled at build time, this file won’t be generated/installed, affecting expected session availability.
- **Study notes:** Mirrors Wayland structure except direct `startplasma-x11` execution (no DBus wrapper here).

### `sources/desktop/plasma-workspace/login-sessions/startplasma-dev.sh.cmake`
- **Purpose:** Dev-session launcher wrapper that injects dev environment, temporarily overlays user systemd units, starts `startplasma-*`, then cleans up.
- **Important symbols/configuration:** `source .../plasma-dev-prefix.sh`; runtime copy to `$XDG_RUNTIME_DIR/systemd/user.control`; `systemctl --user daemon-reload`; `trap 'kill -TERM $PID; wait $PID' TERM`; `startplasma$@ &`.
- **Dependencies:** Bash, systemd user session, `cp/rm`, populated `@KDE_INSTALL_FULL_SYSTEMDUSERUNITDIR@`, `plasma-dev-prefix.sh`.
- **Integration role:** Core runtime shim used by dev `.desktop` entries (`-wayland`/`-x11`) to run built-from-source Plasma with adjusted environment and unit visibility.
- **Risks:** Cleanup only on normal flow/TERM (not exhaustive for all exits), unquoted loop/path operations, potential stale runtime unit copies on abnormal termination.
- **Study notes:** `startplasma$@` relies on argument suffixing (`-wayland` => `startplasma-wayland`, `-x11` => `startplasma-x11`), which is compact but subtle.

