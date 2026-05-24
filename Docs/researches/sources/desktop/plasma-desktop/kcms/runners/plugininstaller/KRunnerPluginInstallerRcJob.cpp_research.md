# Research: sources/desktop/plasma-desktop/kcms/runners/plugininstaller/KRunnerPluginInstallerRcJob.cpp

Source group: `group-011909-7abdb4484f05`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/kcms/runners/plugininstaller/AbstractJob.cpp`
- **Purpose:** Shared helper logic for job subclasses; runs shell commands in a terminal and emits success/failure signals.
- **Important symbols/config:** `runScriptInTerminal(script, pwd)`, `terminalCloseMessage(install)`.
- **Dependencies:** `KTerminalLauncherJob`, `KJob`, `KLocalizedString` (`i18nc/xi18nc`).
- **Integration role:** Base behavior used by script/zypper-style installers to unify terminal execution and status signaling.
- **Risks:** Terminal command string is passed in whole; safety depends on caller-side quoting.
- **Study notes:** Success is only `job->error()==0`; no richer exit-status handling here.

## `sources/desktop/plasma-desktop/kcms/runners/plugininstaller/AbstractJob.h`
- **Purpose:** Abstract interface for install/uninstall jobs.
- **Important symbols/config:** Pure virtual `executeOperation(const QFileInfo&, const QString&, bool)`, signals `finished()` and `error(QString)`.
- **Dependencies:** Qt `QObject`; forward-declared `QFileInfo`.
- **Integration role:** Polymorphic contract used by `main.cpp` to dispatch backend-specific behavior.
- **Risks:** Error channel is string-only (no structured error code).
- **Study notes:** Subclasses must emit either `finished` or `error` to terminate app flow cleanly.

## `sources/desktop/plasma-desktop/kcms/runners/plugininstaller/CMakeLists.txt`
- **Purpose:** Build wiring for `krunner-plugininstaller`.
- **Important symbols/config:** `HAVE_PACKAGEKIT` conditional source/link; `BUILD_TESTING` for autotests.
- **Dependencies:** Qt Widgets; KF6 CoreAddons/I18n/Service/KIO; optional `PK::packagekitqt6`.
- **Integration role:** Controls which runtime backends are compiled in (notably PackageKit path).
- **Risks:** Behavior differs across builds depending on `HAVE_PACKAGEKIT`; user-visible capability skew.
- **Study notes:** Installs a standalone executable, not a plugin library.

## `sources/desktop/plasma-desktop/kcms/runners/plugininstaller/KRunnerPluginInstallerRcJob.cpp`
- **Purpose:** Handles `.krunner-plugininstallerrc`-driven install/uninstall by writing D-Bus service + metadata desktop file.
- **Important symbols/config:** `installDBusServicePath`, `installMetaDataPath`, `getInstallerInfo`, `doInstall`, `doUninstall`; reads `Exec`, `MetaDataFile`, and desktop key `X-Plasma-DBusRunner-Service`.
- **Dependencies:** `KConfig`, `KDesktopFile`, `QStandardPaths`, filesystem APIs, `ScriptConfirmationDialog`.
- **Integration role:** Specialized backend selected when target dir contains `krunner-plugininstallerrc`.
- **Risks:** Trust boundary is weak: `Exec` and metadata are accepted from package content; minimal validation. Removal/copy failures surface late. Writes into user data dirs directly.
- **Study notes:** `Exec` supports `%{PROJECTDIR}` substitution; uninstall removes both metadata and generated `.service`.

## `sources/desktop/plasma-desktop/kcms/runners/plugininstaller/KRunnerPlugininstallerRcJob.h`
- **Purpose:** Declares rc-based job class.
- **Important symbols/config:** `KRunnerPluginInstallerRcJob(bool skipConfigmDialog)`, private `m_skipConfirmDialog`.
- **Dependencies:** `AbstractJob`; `InstallerInfo` forward declaration.
- **Integration role:** Carries `--no-confirm` behavior into rc install flow.
- **Risks:** Constructor parameter name typo (`skipConfigmDialog`) suggests minor maintainability issue.
- **Study notes:** Split between execution entrypoint and two private install/uninstall helpers.

## `sources/desktop/plasma-desktop/kcms/runners/plugininstaller/PackageKitConfirmationDialog.h`
- **Purpose:** Warning/consent dialog before binary package install.
- **Important symbols/config:** “Accept Risk And Continue”, “View File” action using `KIO::highlightInFileManager`.
- **Dependencies:** Qt Widgets, `KLocalizedString`, `KIO/OpenFileManagerWindowJob`.
- **Integration role:** UX gate used by `PackageKitJob` for install path.
- **Risks:** Install safety is user-judgment only; no signature/trust validation here.
- **Study notes:** Cancel is focused by default to reduce accidental acceptance.

## `sources/desktop/plasma-desktop/kcms/runners/plugininstaller/PackageKitJob.cpp`
- **Purpose:** Uses PackageKit transactions for install/uninstall of binary packages.
- **Important symbols/config:** `supportedPackagekitMimeTypes()` via D-Bus property `MimeTypes`; transaction handlers `transactionError`/`transactionFinished`.
- **Dependencies:** `PackageKit::Daemon/Transaction`, D-Bus, Qt, confirmation dialog.
- **Integration role:** Default binary-package backend when compiled with PackageKit and MIME matches.
- **Risks:** Assumes D-Bus reply shape (`arguments().at(0)`), which can fail if service/properties unavailable. Uninstall path depends on `getDetailsLocal` accuracy.
- **Study notes:** Uninstall resolves package ID from local file first, then calls `removePackage(packageId)`.

## `sources/desktop/plasma-desktop/kcms/runners/plugininstaller/PackageKitJob.h`
- **Purpose:** Declares PackageKit-backed job class.
- **Important symbols/config:** Slots for install/uninstall/remove and transaction callbacks.
- **Dependencies:** `AbstractJob`, `PackageKit/Transaction`.
- **Integration role:** Backend abstraction matching `AbstractJob` interface.
- **Risks:** No explicit timeout/retry strategy declared.
- **Study notes:** MIME support probe is private helper, not cached.

## `sources/desktop/plasma-desktop/kcms/runners/plugininstaller/ScriptConfirmationDialog.h`
- **Purpose:** Generic script-risk confirmation UI for script/rc flows, with contextual warnings and helper buttons.
- **Important symbols/config:** `InstallerInfo` struct (`exec`, `dbusService`, `desktopFilePath`); message branching by `install`, missing installer, README presence, rc-info mode.
- **Dependencies:** Qt Widgets, `KLocalizedString`, `QDesktopServices`, `KConfig` headers (included but not used here).
- **Integration role:** Central consent UX for potentially unsafe script execution or manual install/uninstall cases.
- **Risks:** Complex branching can drift/duplicate wording; relies on filesystem naming (`README*`) and user inspection for safety.
- **Study notes:** Supports three inspect actions: script, source dir, README; OK label changes to “Mark entry as installed/uninstalled” when no script exists.

## `sources/desktop/plasma-desktop/kcms/runners/plugininstaller/ScriptJob.cpp`
- **Purpose:** Script-based fallback backend for plugin install/uninstall.
- **Important symbols/config:** Script discovery by basename (`install*`/`uninstall*`), `formatScriptCommand`.
- **Dependencies:** `ScriptConfirmationDialog`, `KShell` quoting, `AbstractJob::runScriptInTerminal`.
- **Integration role:** Default job when input is neither PackageKit binary nor rc-format directory.
- **Risks:** Picks last matching `install*`/`uninstall*` if exact name absent; ordering-dependent ambiguity. Shell chaining (`|| $SHELL`) intentionally keeps terminal open on failure.
- **Study notes:** Install always asks confirmation; uninstall skips dialog when uninstall script exists.

## `sources/desktop/plasma-desktop/kcms/runners/plugininstaller/ScriptJob.h`
- **Purpose:** Declares script backend.
- **Important symbols/config:** `formatScriptCommand(bool, QString)`.
- **Dependencies:** `AbstractJob`.
- **Integration role:** Encapsulates script discovery/execution strategy.
- **Risks:** Command formatting is string-based; correctness relies on quoting discipline.
- **Study notes:** Minimal class surface; most behavior in `.cpp`.

## `sources/desktop/plasma-desktop/kcms/runners/plugininstaller/ZypperRPMJob.cpp`
- **Purpose:** SUSE-specific RPM path using zypper/pkexec.
- **Important symbols/config:** Install command `sudo zypper install <file>` in terminal; uninstall resolves RPM name via `rpm -qi <file>` regex `Name *: (.+)` then runs `pkexec zypper remove --no-confirm`.
- **Dependencies:** `QProcess`, `QRegularExpression`, `KShell`, `KLocalizedString`.
- **Integration role:** Preferred over PackageKit for RPM when OS `idLike` contains `suse` (selected in `main.cpp`).
- **Risks:** Mixed privilege paths (`sudo` for install, `pkexec` for uninstall). Error message on uninstall failure says “install command” (misleading). Regex parse on localized `rpm -qi` output may be fragile.
- **Study notes:** Uses non-interactive uninstall (`--no-confirm`) after privilege escalation.

## `sources/desktop/plasma-desktop/kcms/runners/plugininstaller/ZypperRPMJob.h`
- **Purpose:** Declares SUSE RPM backend.
- **Important symbols/config:** Override `executeOperation`.
- **Dependencies:** `AbstractJob`.
- **Integration role:** OS-specific branch target from dispatcher.
- **Risks:** No additional abstraction around command execution.
- **Study notes:** Stateless class, all logic in `.cpp`.

## `sources/desktop/plasma-desktop/kcms/runners/plugininstaller/main.cpp`
- **Purpose:** CLI entrypoint and backend dispatcher (`install|uninstall <path>`).
- **Important symbols/config:** `--no-confirm`; `PLUGININSTALLER_TEST_MODE`; MIME routing; SUSE `application/x-rpm` override; rc-directory detection via `krunner-plugininstallerrc`.
- **Dependencies:** Qt app/CLI/filesystem/mime; KF i18n/messagebox/OS release; job classes; compile-time `HAVE_PACKAGEKIT`.
- **Integration role:** Orchestrates lifecycle: parse args, select `AbstractJob` subtype, connect `finished/error` to app exit and UX error handling.
- **Risks:** `binaryPackages` includes compressed MIME types (`application/x-xz`, `application/zstd`) that may not always represent installable package files by themselves. Cancellation uses empty error string contract (implicit behavior dependency).
- **Study notes:** `fail("")` exits `130` to signal cancel semantics to KNewStuff (explicit bug-reference behavior).

