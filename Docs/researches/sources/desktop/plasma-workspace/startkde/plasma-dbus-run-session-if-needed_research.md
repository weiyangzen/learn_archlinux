# Research: sources/desktop/plasma-workspace/startkde/plasma-dbus-run-session-if-needed

Source group: `group-013152-17f391d50e9d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/startkde/CMakeLists.txt`

- **Purpose:** Build orchestration for `startkde` components (core startup object library, X11/Wayland entry binaries, helpers/subdirs, install rules).
- **Important symbols/config:**
  - `add_library(startplasma OBJECT ...)` central shared implementation.
  - Entry executables: `startplasma-wayland`, optional `startplasma-x11` behind `WITH_X11_SESSION`.
  - `SYSTEMD_FOUND` gates systemd-specific subdir.
  - `qt_add_dbus_interface(...)` generates `ksplashinterface`.
  - `kconfig_target_kcfg_file(...)` generates `LookAndFeelSettings` bindings.
  - Conditional `XCURSOR_PATH` compile definition when install prefix is not `/usr` (`FIXME` flagged in file).
- **Dependencies:** Qt Core/DBus; KDE Frameworks (`ConfigGui`, `DBusAddons`, `Notifications`, `Package`); Plasma Workspace libs (`PW::KLookAndFeel`, `PW::KWorkspace`); `KNightTime`; X11 for `kcheckrunning`.
- **Integration role:** Wires build-time feature flags to runtime behavior in `startplasma*.cpp`, and installs runtime scripts used for env sourcing and D-Bus session wrapping.
- **Risks:** Prefix-based cursor path patch is acknowledged as “fishy”; feature gating across `SYSTEMD_FOUND`/`WITH_X11_SESSION` can create behavior skew between builds.
- **Study notes:** Track generated artifacts (`debug.h`, `ksplashinterface.h`, `lookandfeelsettings.h`) because many core functions depend on them indirectly.

---

## `sources/desktop/plasma-workspace/startkde/README.md`

- **Purpose:** High-level behavioral map for startup/shutdown/session helper binaries/scripts.
- **Important symbols/config:** Defines responsibilities for `startplasma-{x11,wayland}`, `plasma-session` fallback, `plasma-shutdown`, `session-shortcuts`, `session-restore`, `kcminit`, `waitforname`, `plasma-sourceenv.sh`, and `plasma-dbus-run-session-if-needed`.
- **Dependencies:** Explicitly frames systemd target flow vs legacy `plasma-session` flow; D-Bus activation semantics in `waitforname`.
- **Integration role:** Serves as architecture glue to interpret code paths in `startplasma.cpp` (session lifecycle, shutdown waiting, fallback modes).
- **Risks:** README notes “workaround” and “future deprecation” areas (`plasma-dbus-run-session-if-needed`, `kcminit`) indicating technical debt and transitional behavior.
- **Study notes:** Use this as the entry index before deep-diving into helper subdirectories listed in CMake.

---

## `sources/desktop/plasma-workspace/startkde/config-startplasma.h.cmake`

- **Purpose:** Template for compile-time path/feature macros consumed by runtime startup code.
- **Important symbols/config:**
  - Paths: `CMAKE_INSTALL_FULL_BINDIR`, `KDE_INSTALL_FULL_DATAROOTDIR`, `CMAKE_INSTALL_FULL_LIBEXECDIR`, `KWIN_WAYLAND_BIN_PATH`.
  - `KWIN_BIN` macro passthrough.
  - `#cmakedefine01 WITH_X11` feature flag.
- **Dependencies:** Filled by CMake configure step; included via `startplasma.h`.
- **Integration role:** Bridges build configuration into runtime decisions (binary/script lookup and X11 conditional behavior).
- **Risks:** Wrong configured paths break process launches/source scripts silently at runtime.
- **Study notes:** Verify generated header in build tree when diagnosing startup on nonstandard prefixes.

---

## `sources/desktop/plasma-workspace/startkde/plasma-dbus-run-session-if-needed`

- **Purpose:** Minimal wrapper to run a command under `dbus-run-session` only when no session bus is present.
- **Important symbols/config:** Checks `DBUS_SESSION_BUS_ADDRESS`; conditionally sets `drs=dbus-run-session`; `exec ${drs} "$@"`.
- **Dependencies:** POSIX shell + `dbus-run-session` availability.
- **Integration role:** Compatibility shim for setups lacking an already-established session bus.
- **Risks:** No quoting around `${drs}` is fine for empty/single token but still fragile style; script assumes `dbus-run-session` in `PATH`.
- **Study notes:** Useful when reproducing startup differences between display manager launches and ad-hoc shell launches.

---

## `sources/desktop/plasma-workspace/startkde/plasma-sourceenv.sh`

- **Purpose:** Source provided env scripts and print resulting environment as NUL-separated output.
- **Important symbols/config:** Iterates positional args and `. $i`; outputs via `env -0` fallback to `genv -0`.
- **Dependencies:** Shell sourcing semantics; either `env -0` or GNU `genv -0`.
- **Integration role:** Called by `sourceFiles()` in `startplasma.cpp` to import env deltas from `plasma-workspace/env/*.sh`.
- **Risks:** Unquoted `. $i` can mis-handle paths with spaces; sourced scripts execute arbitrary shell code by design.
- **Study notes:** Central mechanism for user/system env injection precedence.

---

## `sources/desktop/plasma-workspace/startkde/startplasma-wayland.cpp`

- **Purpose:** Wayland-specific startup entrypoint around shared startplasma helpers.
- **Important symbols/config:**
  - `setupWorkarounds()` sets `_JAVA_AWT_WM_NONREPARENTING` (when `WITH_X11` compile flag is on) for Java UI correctness.
  - Sets `QT_WAYLAND_RECONNECT=1`, `XDG_SESSION_TYPE=wayland`.
  - Queries `org.freedesktop.locale1` on system bus and maps XKB vars (`XKB_DEFAULT_*`).
  - Lifecycle: env setup → D-Bus env sync/import → `startPlasmaSession(true)` → shutdown cleanup.
- **Dependencies:** Qt Core/DBus, shared helpers in `startplasma.cpp`, system D-Bus `locale1`.
- **Integration role:** Glue between low-level environment priming and common session orchestration for Wayland mode.
- **Risks:** Locale1 parsing assumes reply structure; failure path logs warning but continues. Hard failure if `DBUS_SESSION_BUS_ADDRESS` absent.
- **Study notes:** Compare with X11 entrypoint to isolate session-type divergences (scale handling, portal env, splash behavior).

---

## `sources/desktop/plasma-workspace/startkde/startplasma-x11.cpp`

- **Purpose:** X11-specific startup entrypoint with display/session-running checks and X11-tailored env behavior.
- **Important symbols/config:**
  - Ignores `SIGHUP` from `xinit` to allow cleanup.
  - Pre-start guard via `kCheckRunning()` (`NoX11`, `PlasmaRunning`, `NoPlasmaRunning`).
  - Reads `kdeglobals` `KScreen/ScreenScaleFactors` into `QT_SCREEN_SCALE_FACTORS`.
  - Temporarily sets `QT_NO_XDG_DESKTOP_PORTAL=1`, then unsets before session start.
  - Launches splash via `setupKSplash()`.
- **Dependencies:** `kcheckrunning`, KConfig, shared startup/session helpers.
- **Integration role:** Implements X11-specific preflight and scale/portal semantics before delegating to shared orchestration.
- **Risks:** Scale-factor env import can conflict with external scaling expectations; portal disable/enable timing is subtle.
- **Study notes:** Return-code conventions differ slightly from Wayland path (`startPlasmaSession(false)` failure returns `1`).

---

## `sources/desktop/plasma-workspace/startkde/startplasma.cpp`

- **Purpose:** Core shared startup/shutdown/session orchestration for both X11 and Wayland.
- **Important symbols/config:**
  - Env/script handling: `sourceFiles`, `runEnvironmentScripts`, `runStartupConfig`, `setupCursor`, `setupPlasmaEnvironment`.
  - Session/systemd sync: `getSystemdEnvironment`, `importSystemdEnvrionment` (note spelling), `dropSessionVarsFromSystemdEnvironment`, `syncDBusEnvironment`, `cleanupPlasmaEnvironment`.
  - Boot mode: `useSystemdBoot()` with `startkderc [General] systemdBoot` (`false`/`force`/default auto).
  - Session launch: `startPlasmaSession(bool)` via legacy `plasma_session` or systemd target start.
  - Lifecycle/watchers: waits on D-Bus service unregistration (`org.kde.ksmserver` or `org.kde.KWinWrapper` + `org.kde.Shutdown`).
  - Migration: `migrateUserScriptsAutostart()` converts legacy autostart scripts to `.desktop`.
  - Shutdown robustness: `waitForKonqi`, `stopSystemdSession`, `gentleTermination`.
  - Look-and-feel auto-switch: `dayNightLookAndFeel`, hash-based color scheme reapply/cache invalidation.
- **Dependencies:** Qt (Core/DBus/Process), KDE Frameworks (Config, Package, SharedConfig, KDarkLightSchedule), systemd D-Bus API, generated `LookAndFeelSettings`, `OrgKdeKSplashInterface`, helper class `AutostartScriptDesktopFile`.
- **Integration role:** This is the behavioral center of `startkde`; entrypoint files mostly sequence calls into this unit.
- **Risks:**
  - Multiple best-effort D-Bus/systemd calls often ignore detailed failure handling.
  - Environment mutation is broad; ordering is critical and easy to regress.
  - Auto-migration of user scripts is destructive/renaming behavior if assumptions are wrong.
  - Mixed sync/async process waits can stall startup/shutdown in edge failures.
- **Study notes:** For incident analysis, trace in order: env construction → D-Bus sync → boot mode decision → session watcher exit conditions.

---

## `sources/desktop/plasma-workspace/startkde/startplasma.h`

- **Purpose:** Shared public header declaring startup/shutdown helper API and process deleter utility.
- **Important symbols/config:**
  - Exposes `out` stream, startup steps, session controls, D-Bus/systemd env helpers.
  - `KillBeforeDeleter` RAII deleter calls `gentleTermination` before `delete`.
  - Includes generated/config headers and `ksplashinterface`.
- **Dependencies:** Compile-time generated headers (`config-startplasma.h`, `ksplashinterface.h`), `kcheckrunning`.
- **Integration role:** Contract between entrypoint translation units and shared implementation in `startplasma.cpp`.
- **Risks:** API surface is broad and loosely namespaced; typo in function name (`importSystemdEnvrionment`) becomes ABI/API sticky.
- **Study notes:** Good map for quickly locating implementation responsibilities in `startplasma.cpp`.

