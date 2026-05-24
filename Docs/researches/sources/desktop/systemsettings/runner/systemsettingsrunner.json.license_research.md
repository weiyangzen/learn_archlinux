# Research: sources/desktop/systemsettings/runner/systemsettingsrunner.json.license

Source group: `group-017653-25de475af924`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/systemsettings/runner/CMakeLists.txt`
- **Purpose**: Builds and installs the KRunner plugin `krunner_systemsettings` from `systemsettingsrunner.cpp/.h` into `kf6/krunner`.
- **Important symbols/config**: `kcoreaddons_add_plugin(...)`, plugin target name `krunner_systemsettings`, install namespace `kf6/krunner`.
- **Dependencies**: Links KDE Frameworks and Plasma libs needed for runner behavior, launching, metadata, i18n, UI job handling, and activity tracking: `KF6::Runner`, `KF6::KIOGui`, `KF6::Service`, `KF6::KCMUtils`, `Plasma::Activities`, etc.
- **Integration role**: Declares this component as a discoverable KRunner plugin in the desktop stack.
- **Risks**: Link/runtime breakage if any KF6/Plasma component ABI changes or if install namespace does not match runner discovery expectations.
- **Study notes**: `systemsettings_debug` suggests logging category integration elsewhere; this file is purely build wiring.

## `sources/desktop/systemsettings/runner/systemsettingsrunner.cpp`
- **Purpose**: Implements a KRunner provider that searches System Settings / Info KCM metadata and launches the selected module.
- **Important symbols/config**:
  - `K_PLUGIN_CLASS_WITH_JSON(SystemsettingsRunner, "systemsettingsrunner.json")` registers plugin + metadata.
  - Constructor hooks `prepare`/`teardown` to cache and clear `m_modules` via `findKCMsMetaData(MetaDataSource::All)`.
  - `match(...)` computes relevance/category relevance from name, description, and `X-KDE-Keywords`.
  - `run(...)` launches via `KIO::CommandLauncherJob` choosing among `kinfocenter`, `systemsettings`, or `kcmshell6`.
  - `mimeDataForMatch(...)` exposes `.desktop` file URL for drag/drop style integrations.
  - `KActivities::ResourceInstance::notifyAccessed(...)` reports usage for activity/history systems.
- **Dependencies**: Qt core types, KRunner API, KIO launcher/job UI delegate, KService lookup, KPluginMetaData, KCM helper functions (`isKinfoCenterKcm`, `findKCMsMetaData`).
- **Integration role**: Bridges KRunner query flow to KCM metadata corpus and module launch entrypoints used by KDE settings apps.
- **Risks**:
  - Matching quality depends on simple token logic (`split(' ')`) and prefix/contains heuristics; locale/tokenization edge cases possible.
  - Keyword parsing assumes comma-separated `X-KDE-Keywords`; malformed metadata degrades ranking.
  - Launch routing relies on metadata field `X-KDE-System-Settings-Parent-Category`; incorrect metadata can misroute.
  - Uses service lookup by `pluginId + ".desktop"`; missing service entries reduce URL/mime enrichment.
- **Study notes**: Relevance and category relevance are independent and both influence ranking/UX; exact-name matches are strongly boosted.

## `sources/desktop/systemsettings/runner/systemsettingsrunner.h`
- **Purpose**: Declares `SystemsettingsRunner` as a `KRunner::AbstractRunner` implementation.
- **Important symbols/config**: Overrides `match`, `run`, `mimeDataForMatch`; keeps cached `QList<KPluginMetaData> m_modules`.
- **Dependencies**: `KRunner/AbstractRunner` and Qt meta-object system via `Q_OBJECT`.
- **Integration role**: Defines the runner contract used by plugin loader/runtime.
- **Risks**: Cache lifetime correctness depends on `prepare`/`teardown` signal usage in implementation.
- **Study notes**: Thin interface; behavior complexity lives entirely in `.cpp`.

## `sources/desktop/systemsettings/runner/systemsettingsrunner.json`
- **Purpose**: Plugin metadata manifest (name, description, icon, default-enabled, translations) consumed by KDE plugin infrastructure.
- **Important symbols/config**: `KPlugin.Name`, `KPlugin.Description`, `Icon: "systemsettings"`, `EnabledByDefault: true`.
- **Dependencies**: Used by `K_PLUGIN_CLASS_WITH_JSON` binding at compile/runtime; translation keys rely on KDE i18n ecosystem.
- **Integration role**: Controls how the runner is identified/presented in plugin management and localization contexts.
- **Risks**:
  - Metadata drift (name/description/icon) can confuse discovery/UI consistency.
  - Translation completeness/quality affects multilingual UX.
- **Study notes**: No execution logic; purely declarative but critical for plugin identity and defaults.

## `sources/desktop/systemsettings/runner/systemsettingsrunner.json.license`
- **Purpose**: SPDX sidecar license declaration for the JSON metadata file.
- **Important symbols/config**: `SPDX-License-Identifier: LGPL-2.1-or-later`, copyright attribution.
- **Dependencies**: Tooling/compliance pipelines that read SPDX headers/sidecars.
- **Integration role**: Ensures license traceability for non-source artifact (`.json`) in distribution and audits.
- **Risks**: Mismatch with project licensing expectations could trigger compliance review noise.
- **Study notes**: Administrative/legal metadata; no runtime effect.

