# Research: sources/desktop/plasma-workspace/runners/places/plasma-runner-places.json

Source group: `group-013124-85d8fe60a059`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/runners/places/CMakeLists.txt`
- **Purpose**: Builds and installs the KRunner plugin `krunner_placesrunner` for Plasma “Places” search.
- **Important symbols/config**:
  - `add_definitions(-DTRANSLATION_DOMAIN=\"plasma_runner_placesrunner\")` sets i18n domain used by `i18n(...)`.
  - `kcoreaddons_add_plugin(... INSTALL_NAMESPACE "kf6/krunner")` registers plugin in KRunner plugin path.
  - Target name: `krunner_placesrunner`.
- **Dependencies**:
  - `KF6::KIOCore`, `KF6::KIOFileWidgets` for URL opening and places model.
  - `KF6::I18n` for translatable strings.
  - `KF6::Runner` for `AbstractRunner`/match APIs.
  - `KF6::Notifications` for job UI delegate notifications.
- **Integration role**: Wiring layer between source files and KDE Frameworks runtime plugin discovery.
- **Risks**:
  - Missing/incorrect framework linkage would fail plugin load at runtime.
  - Translation domain mismatch would break message lookup.
- **Study notes**: Plugin install namespace confirms this is a KRunner plugin, not a standalone binary.

### FILE: `sources/desktop/plasma-workspace/runners/places/Messages.sh`
- **Purpose**: Extraction script for translatable strings into POT catalog.
- **Important symbols/config**:
  - `$XGETTEXT *.cpp -o $podir/plasma_runner_placesrunner.pot`
- **Dependencies**:
  - Build/l10n tooling provides `XGETTEXT` and `podir`.
- **Integration role**: Feeds localization pipeline for strings in `placesrunner.cpp`.
- **Risks**:
  - Only scans `*.cpp`; translatable strings outside cpp files are ignored.
- **Study notes**: POT filename matches CMake translation domain, keeping i18n assets aligned.

### FILE: `sources/desktop/plasma-workspace/runners/places/placesrunner.cpp`
- **Purpose**: Implements “Places” KRunner behavior: list/match file-manager places and open mounted/unmounted targets.
- **Important symbols/config**:
  - `K_PLUGIN_CLASS_WITH_JSON(PlacesRunner, "plasma-runner-places.json")`: plugin entrypoint + metadata binding.
  - `PlacesRunner::init()`: lazy-creates `KFilePlacesModel`; handles async `setupDone`.
  - `match(...)`: builds `KRunner::QueryMatch` list from places.
  - `run(...)`: opens URL via `KIO::OpenUrlJob` or triggers device setup path.
  - `openDevice(const QString &udi)`: requests mount/setup by UDI and defers open until `setupDone`.
  - `setRunExecutables(false)`: hardening against executing files when opening URLs.
- **Dependencies**:
  - Qt core/model/metaobject facilities.
  - KDE KRunner API, KIO jobs, KFilePlacesModel, i18n, notification UI delegate.
- **Integration role**:
  - Bridges KRunner query lifecycle (`match`/`run`) with Dolphin/KIO “Places” data model.
  - Handles both bookmarks and device entries, including mount-before-open flow.
- **Risks**:
  - Loop uses `for (int i = 0; i <= m_places->rowCount(); i++)`; `<=` likely creates one invalid index iteration.
  - `m_pendingUdi` tracks one pending device only; concurrent mount requests may race/overwrite state.
  - Asynchronous setup depends on matching UDI in callback; model changes could affect assumptions.
  - Includes both `#include "placesrunner.moc"` and `#include "moc_placesrunner.cpp"`; unusual duplication risk depending on build setup.
- **Study notes**:
  - Match relevance tiers are explicit (`Highest` exact / “places” query, `High` contains match).
  - Subtext uses place group name unless it duplicates runner category name.

### FILE: `sources/desktop/plasma-workspace/runners/places/placesrunner.h`
- **Purpose**: Declares `PlacesRunner` plugin class and minimal state.
- **Important symbols/config**:
  - Inherits `KRunner::AbstractRunner`.
  - Overrides `match`, `run`, `init`.
  - `Q_INVOKABLE openDevice(...)` allows queued/invoked dispatch via meta-object.
  - State: `KFilePlacesModel *m_places`, `QString m_pendingUdi`.
- **Dependencies**:
  - `KFilePlacesModel`, `KRunner/AbstractRunner`, Qt meta-object system (`Q_OBJECT`).
- **Integration role**: Contract surface consumed by KRunner runtime and implemented in cpp.
- **Risks**:
  - Raw pointer relies on QObject parent ownership discipline (currently parented in `init`, so safe if invariant holds).
- **Study notes**: Header is intentionally small; behavior complexity sits in async mount/open flow in cpp.

### FILE: `sources/desktop/plasma-workspace/runners/places/plasma-runner-places.json`
- **Purpose**: Plugin metadata and localization catalog for discovery and UI presentation.
- **Important symbols/config**:
  - `KPlugin.Name = "Places"`, `Description = "Open devices and folder bookmarks"`.
  - `EnabledByDefault: true`, `Icon: "user-home"`, `License: "LGPL"`.
  - Extensive localized `Name[...]` and `Description[...]` entries.
  - Author metadata for David Edmundson.
- **Dependencies**:
  - KDE plugin loader reads `KPlugin` block.
  - Bound by `K_PLUGIN_CLASS_WITH_JSON(...)` in cpp.
- **Integration role**: Determines how runner is listed, labeled, and enabled in Plasma/KRunner.
- **Risks**:
  - Metadata/string drift vs runtime behavior can confuse users (e.g., if capabilities change but descriptions lag).
  - Large localization surface requires consistent translation maintenance.
- **Study notes**: JSON confirms user-facing identity and default activation; not just build-time metadata.

