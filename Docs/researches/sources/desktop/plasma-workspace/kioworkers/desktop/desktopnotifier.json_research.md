# Research: sources/desktop/plasma-workspace/kioworkers/desktop/desktopnotifier.json

Source group: `group-012618-4e5a8dc9207b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/kioworkers/desktop/CMakeLists.txt`
- **Purpose**: Builds two plugins in this directory: KIO worker `desktop` and KDED module `desktopnotifier`; wires DBus interface codegen and installs data files.
- **Important symbols/config**:
  - `-DTRANSLATION_DOMAIN="kio_desktop"`
  - `qt_add_dbus_interface(... ${KDED_DBUS_INTERFACE} kded_interface)`
  - `qt_generate_dbus_interface(desktopnotifier.h .../desktopnotifier.xml)` + interface wrapper generation
  - `kcoreaddons_add_plugin(kio_desktop ... INSTALL_NAMESPACE "kf6/kio")`, output name set to `"desktop"`
  - `kcoreaddons_add_plugin(desktopnotifier ... INSTALL_NAMESPACE "kf6/kded")`
  - Installs `directory.desktop` and `directory.trash` to `${KDE_INSTALL_DATADIR}/kio_desktop`
- **Dependencies**: Qt DBus/Gui/Network, KF6 KIOCore/I18n/ConfigCore/DBusAddons, KCoreAddons plugin infra.
- **Integration role**: Declares build-time contract between worker and notifier via generated DBus bindings; controls runtime discoverability via plugin install namespaces.
- **Risks**: DBus interface generation from header can drift if method signatures or annotations change unexpectedly; plugin namespace/output-name mismatch would break loading.
- **Study notes**: Good entry point for understanding target names, install paths, and DBus glue generation sequence.

### `sources/desktop/plasma-workspace/kioworkers/desktop/ExtraDesktop.sh`
- **Purpose**: Translation tooling helper: lists non-`.desktop` files that still use desktop-entry syntax.
- **Important symbols/config**: `find -name \*.trash -print`.
- **Dependencies**: POSIX shell + `find`.
- **Integration role**: Feeds localization tooling so `.trash` metadata gets translated.
- **Risks**: Unquoted glob/path behavior depends on invocation cwd; simple heuristic (only `*.trash`) may miss other desktop-syntax extensions.
- **Study notes**: Small but important for i18n completeness of nonstandard desktop-entry files.

### `sources/desktop/plasma-workspace/kioworkers/desktop/Messages.sh`
- **Purpose**: Extracts translatable strings from C++ sources into `kio_desktop.pot`.
- **Important symbols/config**: `$XGETTEXT \`find . -name \*.cpp\` -o $podir/kio_desktop.pot`.
- **Dependencies**: Bash, `find`, `xgettext` via `$XGETTEXT`, `$podir`.
- **Integration role**: Standard KDE l10n extraction hook for this component’s code strings.
- **Risks**: Backtick expansion and unquoted file list are fragile with unusual filenames; only scans `.cpp` (not JSON/desktop files).
- **Study notes**: Complements `ExtraDesktop.sh`; together they cover code strings + desktop-entry metadata.

### `sources/desktop/plasma-workspace/kioworkers/desktop/desktop.json`
- **Purpose**: Declares KIO protocol capabilities for `desktop:/`.
- **Important symbols/config**:
  - Protocol key: `"desktop"`
  - Class/output: `":local"`, `"filesystem"`
  - Capabilities: `reading/writing/opening/moving/linking/deleting/makedir`
  - `maxInstances: 4`
  - Listing columns (`Name`, `Type`, `Size`, etc.)
- **Dependencies**: KIO plugin metadata consumption.
- **Integration role**: Runtime behavior contract used by KIO framework/clients to expose operations on `desktop:/`.
- **Risks**: Capability flags must stay aligned with actual worker behavior; mismatch causes UX/runtime inconsistencies.
- **Study notes**: Treat this as declarative API surface for clients before reading implementation.

### `sources/desktop/plasma-workspace/kioworkers/desktop/desktopnotifier.cpp`
- **Purpose**: KDED module that watches desktop/config paths and emits KDirNotify signals so `desktop:/` views refresh.
- **Important symbols/config**:
  - Plugin export: `K_PLUGIN_CLASS_WITH_JSON(DesktopNotifier, "desktopnotifier.json")`
  - Watches desktop dir, `trashrc`, `user-dirs.dirs` via `QFileSystemWatcher`
  - `dirty()` branches:
    - `trashrc`: find desktop links to `trash:/`, emit `emitFilesChanged`
    - `user-dirs.dirs`: call `checkDesktopLocation()`
    - other paths: emit `emitFilesAdded` on `desktop:` URL
  - DBus-exposed slot: `watchDir(const QString&)`
- **Dependencies**: `QFileSystemWatcher`, `QStandardPaths`, `KDesktopFile`, `org::kde::KDirNotify`.
- **Integration role**: Event bridge between filesystem/config changes and KIO model updates; supports dynamic watched dirs requested by worker.
- **Risks**:
  - `QFileSystemWatcher` paths can drop on file recreation; code re-adds some watched files but not all edge cases.
  - Emits `FilesAdded` to force reread; semantics may be coarse for some change types.
  - Assumes config path strings exactly match generated paths.
- **Study notes**: Core runtime freshness mechanism; read alongside worker `listDir()` DBus call to `watchDir`.

### `sources/desktop/plasma-workspace/kioworkers/desktop/desktopnotifier.h`
- **Purpose**: Interface/class declaration for the notifier KDED module.
- **Important symbols/config**:
  - Inherits `KDEDModule`
  - `Q_CLASSINFO("D-Bus Interface", "org.kde.DesktopNotifier")`
  - Public DBus slot `watchDir`
  - Private slots/members: `dirty`, `checkDesktopLocation`, `QFileSystemWatcher *watcher`, `QUrl m_desktopLocation`
- **Dependencies**: Qt object system/DBus annotations, KDED module base.
- **Integration role**: Defines DBus surface consumed by the KIO desktop worker.
- **Risks**: Raw pointer member is parent-owned (safe in Qt pattern), but lifetime assumptions rely on QObject parenting.
- **Study notes**: Minimal public API; most behavior in `dirty()` and `checkDesktopLocation()`.

### `sources/desktop/plasma-workspace/kioworkers/desktop/desktopnotifier.json`
- **Purpose**: Plugin metadata and localization strings for `desktopnotifier` KDED module.
- **Important symbols/config**:
  - `KPlugin` `Name`/`Description` translations
  - `X-KDE-Kded-autoload: false`
  - `X-KDE-Kded-load-on-demand: true`
- **Dependencies**: KPlugin/KDED metadata loader.
- **Integration role**: Enables on-demand load rather than startup autoload, reducing baseline overhead.
- **Risks**: If load-on-demand wiring fails, watcher functionality won’t activate until module is explicitly loaded.
- **Study notes**: Runtime loading behavior here matches worker constructor calling `kded.loadModule("desktopnotifier")`.

### `sources/desktop/plasma-workspace/kioworkers/desktop/directory.desktop`
- **Purpose**: Seed `.directory` metadata for desktop folder appearance/type.
- **Important symbols/config**: `Icon=user-desktop`, `Type=Directory`.
- **Dependencies**: Freedesktop desktop-entry parsing; copied by worker setup.
- **Integration role**: Used during first-time/empty desktop initialization (`checkLocalInstall()` copies it to `~/.desktop/.directory` equivalent).
- **Risks**: Very minimal file; missing localized name/comment may be intentional but limits customization.
- **Study notes**: Static default metadata, not dynamic logic.

### `sources/desktop/plasma-workspace/kioworkers/desktop/directory.trash`
- **Purpose**: Desktop link definition for Trash (`URL=trash:/`) with extensive i18n labels/comments.
- **Important symbols/config**:
  - `Type=Link`, `URL=trash:/`
  - `Icon=user-trash-full`, `EmptyIcon=user-trash`
  - `OnlyShowIn=KDE;`
  - Localized `Name`/`Comment` entries
- **Dependencies**: Desktop-entry handling, trash KIO protocol, icon theme names.
- **Integration role**: Provides canonical desktop Trash link metadata installed to shared data dir; notifier watches `trashrc` to refresh linked icon state.
- **Risks**: KDE-only visibility is explicit; icon names depend on theme availability.
- **Study notes**: Paired with notifier logic that scans `*.desktop` links targeting `trash:/`.

### `sources/desktop/plasma-workspace/kioworkers/desktop/kio_desktop.cpp`
- **Purpose**: Main implementation of `desktop:/` KIO forwarding worker with desktop-specific behavior.
- **Important symbols/config**:
  - Entry point `kdemain(...)` creates `QCoreApplication` and runs `DesktopProtocol::dispatchLoop()`
  - Metadata shim `Q_PLUGIN_METADATA(... FILE "desktop.json")`
  - Constructor:
    - `checkLocalInstall()` bootstraps desktop dir contents
    - DBus call to `org.kde.kded6` `loadModule("desktopnotifier")`
  - `rewriteUrl()`: maps `desktop:/...` to local desktop filesystem path
  - `listDir()`: delegates to base then asks notifier to `watchDir(actual.path())`
  - `desktopFile()`/`adjustUDSEntry()`: derives display name from desktop files, hides non-executable entries, sets root label `"Desktop Folder"`, sets `UDS_TARGET_URL`
  - `rename()`: special handling for `.desktop` files, updates localized `Name`, ensures `.desktop` suffix, emits rename notify
  - `fileSystemFreeSpace()`: reports storage totals via `QStorageInfo`
- **Dependencies**: KF6 KIO (`ForwardingWorkerBase`, `UDSEntry`, notifications), KConfig/KDesktopFile/KLocalizedString, Qt DBus/FS/path utilities, generated DBus interfaces.
- **Integration role**: Core protocol adapter translating virtual `desktop:` operations into real filesystem actions plus desktop-entry semantics.
- **Risks**:
  - `checkLocalInstall()` copies defaults only when desktop is empty; behavior depends on initial state.
  - `rename()` mutates `.desktop` content and may relink unwritable files into user applications location; failure paths need careful testing.
  - DBus dependency on kded module loading; if unavailable, watch integration degrades.
- **Study notes**: Most critical file; focus tests on URL rewrite correctness, `.desktop` rename behavior, and notification side effects.

### `sources/desktop/plasma-workspace/kioworkers/desktop/kio_desktop.h`
- **Purpose**: Class declaration for `DesktopProtocol` worker.
- **Important symbols/config**:
  - Inherits `KIO::ForwardingWorkerBase`
  - Overrides: `rewriteUrl`, `listDir`, `adjustUDSEntry`, `rename`, `fileSystemFreeSpace`
  - Helper methods: `checkLocalInstall`, `desktopFile`
- **Dependencies**: KIO worker base API.
- **Integration role**: Defines the protocol-specific extension points over generic forwarding behavior.
- **Risks**: API changes in `ForwardingWorkerBase`/override contracts would directly affect behavior.
- **Study notes**: Header cleanly maps where custom protocol semantics are injected.

