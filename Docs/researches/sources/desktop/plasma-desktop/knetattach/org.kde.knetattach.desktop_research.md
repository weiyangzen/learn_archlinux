# Research: sources/desktop/plasma-desktop/knetattach/org.kde.knetattach.desktop

Source group: `group-011931-f00d35f4e7cf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/knetattach/CMakeLists.txt`
- **Purpose:** Build/install definition for the `knetattach` GUI wizard binary.
- **Important symbols/configuration:**
  - `knetattach_SRCS`: `main.cpp`, `knetattach.cpp`, plus generated UI code from `knetattach.ui`.
  - `target_compile_definitions(... PROJECT_VERSION=...)`: injects version string used in `main.cpp`.
  - `target_link_libraries`: links KDE Frameworks components `KIOWidgets`, `I18n`, `Codecs`.
  - Installs executable and desktop launcher (`org.kde.knetattach.desktop`).
- **Dependencies:** CMake + KDE ECM macros (`ki18n_wrap_ui`), KF6 libs.
- **Integration role:** Entry point for packaging/build pipeline; ties source, i18n UI generation, and install layout into Plasma desktop tree.
- **Risks:** Legacy-ish install macro usage and commented icon macro suggest migration debt; wrong `PROJECT_VERSION` propagation would break about/version display.
- **Study notes:** Check parent build system for where `PROJECT_VERSION` is defined and for KF6 migration conventions.

### `sources/desktop/plasma-desktop/knetattach/Messages.sh`
- **Purpose:** Translation extraction script for UI/resources and C++ strings.
- **Important symbols/configuration:**
  - `$EXTRACTRC *.ui >> rc.cpp` extracts translatable UI text.
  - `$XGETTEXT *.cpp *.h -o $podir/knetattach.pot` generates POT catalog.
  - Temporary `rc.cpp` cleanup.
- **Dependencies:** KDE l10n tooling environment variables (`EXTRACTRC`, `XGETTEXT`, `podir`).
- **Integration role:** Used by localization tooling to keep string catalogs updated.
- **Risks:** Assumes specific env vars and shell context; missing toolchain silently breaks l10n refresh.
- **Study notes:** Verify if repository uses modern `ecm_create_qm_loader`/newer extraction flows elsewhere.

### `sources/desktop/plasma-desktop/knetattach/TODO`
- **Purpose:** Backlog of feature gaps.
- **Important symbols/configuration:**
  - SMB browser support
  - Protocol extensibility via plugin/desktop-file interface
  - `kdnssd` integration (service discovery)
- **Dependencies:** Implies potential future dependency on discovery/network browsing components.
- **Integration role:** Indicates intended evolution from fixed-protocol wizard to discoverable/extensible architecture.
- **Risks:** Current implementation likely static/hardcoded; future features may require substantial UI and config model changes.
- **Study notes:** Compare TODO items with current `updateForProtocol` hardcoded branches to estimate refactor scope.

### `sources/desktop/plasma-desktop/knetattach/knetattach.cpp`
- **Purpose:** Core wizard behavior for creating/testing/opening remote folder connections and storing recents.
- **Important symbols/configuration:**
  - `KNetAttach::validateCurrentPage()`: main state machine for protocol selection and final connect/save flow.
  - `updateForProtocol(...)`: protocol-specific UI visibility and behavior toggles.
  - `doConnectionTest(const QUrl&)`: blocking `KIO::stat` connectivity test.
  - Writes protocol charset config to `kio_fishrc` / `kio_ftprc`.
  - Reads/writes recents in `krecentconnections` (`General/Index` + per-name groups).
  - Optional `.desktop` link generation under `GenericDataLocation/remoteview/`.
- **Dependencies:** Qt Widgets/Wizard, KIO jobs, KConfig/KConfigGroup, KCharsets, KMessageBox, KDirNotify, QDesktopServices.
- **Integration role:** Implements user-facing network-folder attach workflow used by standalone `knetattach` app and KDE remote location ecosystem.
- **Risks:**
  - Synchronous `job->exec()` can block UI on slow/unreachable hosts.
  - Recent-entry capacity logic drops last item unconditionally when adding new names (fixed-size behavior hidden, not configurable).
  - Manual path normalization (`prepend '/'`) may be insufficient for edge URL/path semantics.
  - Limited error branching (`FIXME: handle error`) for malformed saved protocol type.
- **Study notes:** This file is the primary refactor/test target; protocol logic is string-based (`"WebFolder"`, `"Fish"`, etc.) and could benefit from enum/state abstraction.

### `sources/desktop/plasma-desktop/knetattach/knetattach.h`
- **Purpose:** Declaration of `KNetAttach` wizard class and slots.
- **Important symbols/configuration:**
  - Inherits `QWizard` and generated `Ui_KNetAttach`.
  - `_type` stores selected protocol type as `QString`.
  - Public slot `setInformationText`, private slots for validation/UI updates/help/page change.
- **Dependencies:** Qt meta-object system (`Q_OBJECT`), UI header generated from `.ui`.
- **Integration role:** Contract for wizard behavior used by `main.cpp`.
- **Risks:** Protocol state kept as free-form string rather than strong type; easier to introduce typo/invalid-state bugs.
- **Study notes:** Header is thin; most behavior concentration is in `.cpp`.

### `sources/desktop/plasma-desktop/knetattach/knetattach.ui`
- **Purpose:** Qt Designer definition of two-page wizard UI.
- **Important symbols/configuration:**
  - Page `_folderType`: protocol selection (`_webfolder`, `_ftp`, `_smb`, `_fish`, `_recent`).
  - Page `_folderParameters`: connection fields (`_connectionName`, `_user`, `_host`, `_port`, `_protocolText`, `_path`, `_encoding`, `_createIcon`, `_useEncryption`).
  - Custom KDE widgets: `KLineEdit`, `KComboBox`.
  - Default states: WebFolder selected; create-icon enabled.
- **Dependencies:** Qt Widgets form system; KDE widget classes from `klineedit.h`, `kcombobox.h`.
- **Integration role:** Provides object names/signals used extensively by `knetattach.cpp` logic.
- **Risks:** UI/logic coupling via hardcoded object names is tight; field visibility/requirements depend on code-side toggling and can drift.
- **Study notes:** Helpful to map each widget name to `updateForProtocol` and validation rules during maintenance.

### `sources/desktop/plasma-desktop/knetattach/main.cpp`
- **Purpose:** Application bootstrap for `knetattach`.
- **Important symbols/configuration:**
  - Creates `QApplication`, sets i18n domain to `knetattach`.
  - Configures `KAboutData` including `PROJECT_VERSION`.
  - Parses command line via `QCommandLineParser` + `KAboutData`.
  - Instantiates and shows `KNetAttach`.
- **Dependencies:** Qt application framework, KDE localization/about-data stack.
- **Integration role:** Runtime entry point for binary produced by CMake target.
- **Risks:** Minimal; mostly standard startup code. Version macro dependency must match build definitions.
- **Study notes:** Good anchor for tracing lifecycle; no business logic here.

### `sources/desktop/plasma-desktop/knetattach/org.kde.knetattach.desktop`
- **Purpose:** Desktop entry metadata for launching and indexing the app.
- **Important symbols/configuration:**
  - `Exec=knetattach`, `Icon=knetattach`, `Type=Application`.
  - Rich localized `Name` and `GenericName`.
  - `NoDisplay=true` (hidden from normal app menus).
  - `Categories=Qt;KDE;Network;RemoteAccess;`
  - `X-DocPath=knetattach/index.html`, `X-DBUS-ServiceName=org.kde.knetattach`.
- **Dependencies:** Desktop environment launcher/spec support and installed binary/icon.
- **Integration role:** Enables system discovery/invocation and translation-aware metadata in KDE desktop stack.
- **Risks:** `NoDisplay=true` may reduce discoverability; mismatches between desktop entry and installed binary/service name would break launch integration.
- **Study notes:** Check callers/entry points in Plasma that invoke `knetattach` despite hidden menu presence.

