# Research: sources/desktop/plasma-workspace/startkde/session-restore/org.kde.plasma-fallback-session-restore.desktop.in

Source group: `group-013159-e3045399c04f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/startkde/session-restore/CMakeLists.txt`
- **Purpose**: Builds and installs two fallback session helpers: `plasma-fallback-session-save` and `plasma-fallback-session-restore`, plus their desktop entries and shared logging category.
- **Important symbols/config**:
  - `ecm_qt_declare_logging_category(... FALLBACK_SESSION_RESTORE ...)` generates `debug.h` logging category.
  - `kconfig_add_kcfg_files(... smserversettings.kcfgc)` generates `SMServerSettings` for restore binary.
  - Install targets to `KDE_INSTALL_FULL_LIBEXECDIR`; install desktop files to app/autostart dirs.
- **Dependencies**:
  - Save: `Qt6::Core`, `KF6::KIOGui`, `KF6::ConfigCore`, `PW::LibTaskManager`, `Qt6::GuiPrivate`, `Wayland::Client`.
  - Restore: `Qt6::Core`, `KF6::KIOGui`, `KF6::ConfigCore`, `KF6::ConfigGui`.
- **Integration role**: Wire-up between source files, generated config class, runtime autostart descriptors, and KDE install layout.
- **Risks**: Uses `Qt6::GuiPrivate` (private API surface, upgrade fragility); correct install dirs are critical for autostart behavior.
- **Study notes**: Validate where `openStateConfig()` resolves on target system and how startkde invokes the installed desktop entries.

---

### `sources/desktop/plasma-workspace/startkde/session-restore/org.kde.plasma-fallback-session-restore.desktop.in`
- **Purpose**: Autostart descriptor for restore helper.
- **Important symbols/config**:
  - `Exec=@KDE_INSTALL_FULL_LIBEXECDIR@/plasma-fallback-session-restore`
  - `OnlyShowIn=KDE;`, `NoDisplay=true`, `X-KDE-StartupNotify=false`
- **Dependencies**: KDE desktop/autostart handling; CMake variable substitution.
- **Integration role**: Ensures restore helper runs in KDE sessions without UI exposure.
- **Risks**: Wrong `Exec` path or autostart dir breaks restore silently; hidden app makes debugging less obvious.
- **Study notes**: Confirm autostart ordering relative to ksmserver and other session components.

---

### `sources/desktop/plasma-workspace/startkde/session-restore/org.kde.plasma-fallback-session-save.desktop.in`
- **Purpose**: Desktop entry for session-save helper, likely invoked in KDE session lifecycle.
- **Important symbols/config**:
  - `Exec=@KDE_INSTALL_FULL_LIBEXECDIR@/plasma-fallback-session-save`
  - `OnlyShowIn=KDE;`, `NoDisplay=true`
  - `X-KDE-Wayland-Interfaces=org_kde_plasma_window_management` (Wayland capability requirement hint).
- **Dependencies**: KDE launcher and Wayland interface exposure.
- **Integration role**: Declares a non-UI helper used to persist app IDs for fallback restore.
- **Risks**: If required Wayland interface unavailable, save quality/completeness may degrade.
- **Study notes**: Track who triggers this entry (logout hook, autostart, or explicit call in startkde flow).

---

### `sources/desktop/plasma-workspace/startkde/session-restore/restore.cpp`
- **Purpose**: Restores previously saved apps by launching services from state config, while avoiding duplicates with standard autostart/ksmserver restoration.
- **Important symbols/config**:
  - `SMServerSettings::loginMode()` gate:
    - `emptySession` => exit
    - `restorePreviousLogout` => `"Session: saved at previous logout"`
    - `restoreSavedSession` => `"Session: saved by user"`
  - Reads fallback state via `KSharedConfig::openStateConfig()` groups with `appId`.
  - Duplicate-avoidance sets:
    - `autoStartFiles` from `~/.config/autostart/*.desktop` (all config locations)
    - `ksmserverAutostart` from `programN` entries mapped via `KApplicationTrader` + `KIO::DesktopExecParser`.
  - Launch via `KIO::ApplicationLauncherJob`; waits for all jobs through `QEventLoop`.
- **Dependencies**: Qt GUI/Core, KIO launcher/parser, KService lookup, KConfig, generated `SMServerSettings`.
- **Integration role**: Fallback layer complementing ksmserver/session manager behavior, designed to avoid double-launch.
- **Risks**:
  - App matching heuristic `app.endsWith(binary)` can mis-match wrappers/symlinks.
  - Uses first trader match only; ambiguous service mappings possible.
  - Hidden failures unless logs enabled (`FALLBACK_SESSION_RESTORE` category).
- **Study notes**: Compare saved `appId` source format from `save.cpp` against `KService::serviceByMenuId` expectations for reliability.

---

### `sources/desktop/plasma-workspace/startkde/session-restore/save.cpp`
- **Purpose**: Captures currently open app IDs from task model and writes them to state config for later fallback restore.
- **Important symbols/config**:
  - Initializes `TaskManager::WindowTasksModel`.
  - Wayland sync via two `wl_display_roundtrip(display)` calls to populate IDs/properties.
  - Clears all existing groups in `openStateConfig()` before writing fresh entries.
  - Writes `group.writeEntry("appId", appId)` per unique app.
  - Exclusion list loaded once (static lambda) from `ksmserverrc` `General/excludeApps`, split by `[,:]`.
  - Calls `QThreadPool::globalInstance()->waitForDone()` to avoid teardown crashes from async icon fetch.
- **Dependencies**: Plasma TaskManager (`PW::LibTaskManager`), Wayland client, Qt private native interface (`qplatformnativeinterface.h`), KConfig.
- **Integration role**: Producer of restore state consumed by `restore.cpp`.
- **Risks**:
  - Uses row index as group name; gaps/ordering changes could affect traceability.
  - Full delete+rewrite means interrupted run can leave empty/incomplete state.
  - Dependence on Wayland/native resources may behave differently on X11/non-Wayland paths.
- **Study notes**: Validate how `AppId` is derived per app/window class and whether duplicates across launch contexts are expected.

---

### `sources/desktop/plasma-workspace/startkde/session-restore/smserversettings.kcfg`
- **Purpose**: Declarative schema for `ksmserverrc` general session settings, including login restoration mode and excluded apps.
- **Important symbols/config**:
  - `kcfgfile name="ksmserverrc"`
  - `loginMode` enum `LoginModeType`:
    - `restorePreviousLogout`
    - `restoreSavedSession`
    - `emptySession`
  - `excludeApps` string entry used by save path.
- **Dependencies**: KDE KConfigXT codegen/tooling.
- **Integration role**: Single typed config contract shared with generated `SMServerSettings` used in restore/save flow.
- **Risks**: `excludeApps` is plain string with delimiter parsing in code; malformed formats are easy.
- **Study notes**: Confirm whether legacy values or translated keys ever appear in existing `ksmserverrc` deployments.

---

### `sources/desktop/plasma-workspace/startkde/session-restore/smserversettings.kcfgc`
- **Purpose**: KConfigXT codegen control file for `SMServerSettings`.
- **Important symbols/config**:
  - `File=smserversettings.kcfg`
  - `ClassName=SMServerSettings`
  - `Mutators=true` (generates setters as well as getters).
- **Dependencies**: `kconfig_add_kcfg_files` in CMake.
- **Integration role**: Bridges XML schema into usable C++ API in restore executable.
- **Risks**: Renaming class/file without synchronized CMake/code updates breaks build.
- **Study notes**: Generated headers/sources are not shown here; inspect generated API to confirm enum mapping and defaults at compile time.

