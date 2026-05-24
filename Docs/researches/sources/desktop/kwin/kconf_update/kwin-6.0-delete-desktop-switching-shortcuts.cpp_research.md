# Research: sources/desktop/kwin/kconf_update/kwin-6.0-delete-desktop-switching-shortcuts.cpp

Source group: `group-010946-30dea43d871b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/kconf_update/CMakeLists.txt`
- **Purpose:** Builds and installs KWin `kconf_update` helper executables used for one-time config/shortcut migrations, plus installs the `kwin.upd` manifest.
- **Important symbols/config:** Defines 5 executables named by migration version (`kwin-6.0-*`, `kwin-6.1-*`, `kwin-6.5-*`); installs binaries to `${KDE_INSTALL_LIBDIR}/kconf_update_bin/`; installs manifest to `${KDE_INSTALL_KCONFUPDATEDIR}`.
- **Dependencies:** `KF6::GlobalAccel` for shortcut cleanup tools; `KF6::ConfigCore` for config key migration tools; mixed for showpaint migration.
- **Integration role:** Connects source files to KDE’s update framework layout so `kconf_update` can locate scripts declared in `kwin.upd`.
- **Risks:** Name coupling is strict: `Script=` names in `kwin.upd` must match installed binary names; any rename/path mismatch silently breaks updates.
- **Study notes:** Versioned naming encodes migration chronology and avoids reusing generic script names.

### `sources/desktop/kwin/kconf_update/kwin-6.0-delete-desktop-switching-shortcuts.cpp`
- **Purpose:** Removes legacy global shortcuts related to desktop switching.
- **Important symbols/config:** `actionNames` list includes four legacy action object names (walk desktops/list, forward/reverse); sets `componentName="kwin"` and `componentDisplayName="KWin"` on transient `QAction`.
- **Dependencies:** `QGuiApplication` runtime, `QAction`, `KGlobalAccel`.
- **Integration role:** Executed via `kconf_update` to clean stale accelerator bindings during KDE6 migration.
- **Risks:** Relies on exact action object names; renamed/translated identifiers would not match. No error checks on accel API calls.
- **Study notes:** Uses both `setShortcut(..., NoAutoloading)` and `removeAllShortcuts()` to force-clear bindings without autoloading previous state.

### `sources/desktop/kwin/kconf_update/kwin-6.0-remove-breeze-tabbox-default.cpp`
- **Purpose:** Removes obsolete default TabBox layout keys from `kdedefaults/kwinrc`.
- **Important symbols/config:** Targets `TabBox` group keys: `LayoutName` (only when value is `org.kde.breeze.desktop`), `DesktopListLayout`, `DesktopLayout`.
- **Dependencies:** `KConfig`, `KConfigGroup`, `QStandardPaths` (via include transitively/expected), `KConfig::SimpleConfig`.
- **Integration role:** Cleans distro/default config baseline rather than user `kwinrc`, preventing old default tabbox behavior from persisting.
- **Risks:** Hardcoded path/value match; if defaults move or value changes, cleanup becomes partial. Sync failure returns `EXIT_FAILURE`.
- **Study notes:** `needsSync` avoids unnecessary writes; early return if `TabBox` group absent.

### `sources/desktop/kwin/kconf_update/kwin-6.0-reset-active-mouse-screen.cpp`
- **Purpose:** Deletes deprecated `Windows/ActiveMouseScreen` key from user `kwinrc`.
- **Important symbols/config:** Opens shared `kwinrc`, checks group `Windows`, removes key `ActiveMouseScreen`, syncs group.
- **Dependencies:** `KSharedConfig`, `KConfigGroup`.
- **Integration role:** Small targeted config schema migration for KDE6 behavior reset.
- **Risks:** Only handles presence/absence; no migration of value semantics. If sync fails, returns failure but no diagnostics.
- **Study notes:** Defensive early exits keep run idempotent and low-impact.

### `sources/desktop/kwin/kconf_update/kwin-6.1-remove-gridview-expose-shortcuts.cpp`
- **Purpose:** Removes outdated global shortcuts for desktop grid/expose effects.
- **Important symbols/config:** Deletes shortcuts for action names `ShowDesktopGrid`, `Expose`, `ExposeAll`, `ExposeClass`, `ExposeClassCurrentDesktop`; sets KWin component properties on action.
- **Dependencies:** `QGuiApplication`, `QAction`, `KGlobalAccel`.
- **Integration role:** Follow-up shortcut migration after 6.0 set, likely aligning with effect/action changes in 6.1.
- **Risks:** Same string-identity fragility as other accel migration script; no explicit error handling.
- **Study notes:** Pattern intentionally mirrors other shortcut cleanup tool for consistency and idempotent reruns.

### `sources/desktop/kwin/kconf_update/kwin-6.5-showpaint-changes.cpp`
- **Purpose:** Migrates showpaint effect behavior change by removing old toggle shortcut, deleting persisted enable key, and unloading effect over D-Bus.
- **Important symbols/config:** Clears `Toggle` action shortcut under component `kwin`; edits `Plugins/showpaintEnabled` in `kwinrc`; sends D-Bus call to `org.kde.KWin` `/Effects` method `unloadEffect("showpaint")`.
- **Dependencies:** `QGuiApplication`, `QAction`, `QDBusConnection/QDBusMessage`, `KGlobalAccel`, `KSharedConfig/KConfigGroup`.
- **Integration role:** Hybrid migration (input binding + config state + runtime effect state) to prevent old showpaint activation semantics from leaking into new behavior.
- **Risks:** D-Bus call result is ignored; if KWin not reachable, runtime unload may not occur immediately. `pluginsGroup.sync()` return is not checked.
- **Study notes:** Comments capture rationale: effect no longer “activates” by toggle, so old enabled state/shortcut could cause unexpected visible behavior.

### `sources/desktop/kwin/kconf_update/kwin.upd`
- **Purpose:** `kconf_update` manifest enumerating KWin migration scripts for versioned updates.
- **Important symbols/config:** `Version=6`; ordered `Id`/`Script` pairs for 6.0, 6.1, and 6.5 migrations.
- **Dependencies:** KDE `kconf_update` runner expecting installed scripts in update bin path.
- **Integration role:** Declarative entry point tying upgrade lifecycle to compiled helpers from `CMakeLists.txt`.
- **Risks:** Script IDs/names are operational contract points; divergence from built/install names breaks migration execution.
- **Study notes:** Comments succinctly describe intent per migration, useful as high-level audit trail of behavior/config cleanup across releases.

