# Research: sources/desktop/plasma-workspace/runners/appstream/plasma-runner-appstream.json

Source group: `group-013107-18a60aa75f88`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/runners/appstream/CMakeLists.txt`

- **Purpose**: Builds and registers the `krunner_appstream` plugin (KRunner runner) and wires logging + link dependencies.
- **Important symbols/configuration**:
  - `TRANSLATION_DOMAIN="plasma_runner_appstream"`: ties `i18n()` strings to this catalog.
  - `kcoreaddons_add_plugin(... INSTALL_NAMESPACE "kf6/krunner")`: installs as a KF6 KRunner plugin.
  - `ecm_qt_declare_logging_category(...)`:
    - `IDENTIFIER RUNNER_APPSTREAM`
    - category `org.kde.plasma.runner.appstream`
    - default severity `Warning`.
- **Dependencies**:
  - Qt: `Qt::Gui`
  - KDE Frameworks: `KF6::Runner`, `KF6::I18n`, `KF6::Service`, `KF6::KIOGui`, `KF6::JobWidgets`
  - App metadata: `AppStreamQt`
- **Integration role**: Build glue between runner implementation and Plasma/KRunner plugin loading + logging infrastructure.
- **Risks**:
  - Link-time/runtime breakage if any KF/AppStreamQt component is missing or version-mismatched.
  - Logging default at `Warning` may hide useful debug behavior unless category is enabled.
- **Study notes**:
  - Confirm generated plugin artifact name matches runtime lookup (`krunner_appstream` vs JSON metadata in source).
  - Check install namespace conventions across other runners for consistency.

## `sources/desktop/plasma-workspace/runners/appstream/Messages.sh`

- **Purpose**: Extracts translatable strings from `*.cpp` into `plasma_runner_appstream.pot`.
- **Important symbols/configuration**:
  - Uses `$XGETTEXT` and `$podir` from KDE l10n tooling environment.
- **Dependencies**:
  - Shell + gettext tooling in build/l10n pipeline.
- **Integration role**: i18n extraction entrypoint used by translation update workflows.
- **Risks**:
  - Only scans `*.cpp`; strings in other file types would be missed.
  - Relies on environment vars being set correctly by calling tooling.
- **Study notes**:
  - Verify this matches project-wide i18n extraction conventions (especially domain naming).

## `sources/desktop/plasma-workspace/runners/appstream/appstreamrunner.cpp`

- **Purpose**: Implements `InstallerRunner`, a KRunner source that suggests installing missing desktop apps from AppStream metadata.
- **Important symbols/configuration**:
  - `K_PLUGIN_CLASS_WITH_JSON(InstallerRunner, "plasma-runner-appstream.json")`: plugin registration.
  - Constructor:
    - `addSyntax(":q:")` user-facing query help.
    - `setMinLetterCount(2)` throttles short queries.
  - `componentIcon(...)`: picks icon from AppStream icon kinds (`Local`, `Cached`, `Stock`), fallback `package-x-generic`.
  - `match(...)` core logic:
    - waits ~200ms via local event loop to let other runners populate results.
    - suppresses suggestions if any existing match id starts with `exec://`.
    - searches AppStream pool and keeps up to 3 unique component IDs.
    - filters to `KindDesktopApp`.
    - checks installed services via `KApplicationTrader::query`, including `X-Flatpak-RenamedFrom`.
    - creates low-priority `QueryMatch` with `appstream://<id>` data and relevance heuristic (1.0 exact name, else 0.7).
  - `run(...)`: opens `appstream://` URL with `KIO::OpenUrlJob` and UI delegate for error handling.
  - `init(...)`: calls `KSycoca::disableAutoRebuild()` to avoid watcher overhead on runner threads.
  - `findComponentsByString(...)`:
    - lazy-loads `AppStream::Pool m_db` once (`static bool opened = m_db.load()`).
    - logs load errors (first as warning, then debug).
- **Dependencies**:
  - AppStreamQt (`Component`, `Pool`, icon model).
  - KRunner API (`AbstractRunner`, `RunnerContext`, `QueryMatch`).
  - KDE service discovery (`KApplicationTrader`, `KService`, `KSycoca`).
  - KIO job launching (`OpenUrlJob`, `KNotificationJobUiDelegate`).
  - Qt event loop/timer, icons, URLs, string literals.
- **Integration role**: Acts as a fallback discovery path in KRunner when typed command/app isn’t installed, forwarding user to software-center handler for installation.
- **Risks**:
  - 200ms blocking wait in `match()` may impact responsiveness under high query frequency.
  - `static bool opened = m_db.load()` means DB load state is fixed after first call; later recovery/reload is not attempted.
  - AppStream ID vs desktop entry matching heuristics may miss edge naming patterns.
  - Uses unordered set cap of 3 results; potentially hides relevant options.
  - Behavior depends on external handler for `appstream://` scheme.
- **Study notes**:
  - Validate thread model of KRunner runner calls vs static initialization here.
  - Compare with other runners’ match prioritization to ensure intended ranking.
  - Check whether AppStream pool should be refreshed when metadata changes.

## `sources/desktop/plasma-workspace/runners/appstream/appstreamrunner.h`

- **Purpose**: Declares `InstallerRunner` class API and state.
- **Important symbols/configuration**:
  - Inherits `KRunner::AbstractRunner`.
  - Overrides: `match(...)`, `run(...)`, protected `init()`.
  - Private helpers/state: `findComponentsByString(...)`, `AppStream::Pool m_db`.
- **Dependencies**:
  - `<KRunner/AbstractRunner>`
  - `<AppStreamQt/pool.h>`
- **Integration role**: Defines runner contract expected by KRunner plugin loader and runtime dispatch.
- **Risks**:
  - `m_db` lifecycle/load behavior is controlled in `.cpp`; header exposes no explicit reload strategy.
- **Study notes**:
  - Small, stable interface; most behavioral complexity is in `.cpp`.

## `sources/desktop/plasma-workspace/runners/appstream/plasma-runner-appstream.json`

- **Purpose**: Plugin metadata for discovery, identity, localization, and default enablement.
- **Important symbols/configuration**:
  - `KPlugin.Name`: “Software Center” (many translations).
  - `KPlugin.Description`: “Lets you find software” (translated).
  - `EnabledByDefault: true`
  - `Icon: applications-other`
  - `License: GPL`
  - `Authors` list with localized names.
- **Dependencies**:
  - KDE plugin metadata system (consumed via `K_PLUGIN_CLASS_WITH_JSON` registration).
- **Integration role**: Controls how runner appears in plugin management/UI and whether it is active by default.
- **Risks**:
  - Metadata drift risk if display intent diverges from actual behavior (install suggestion runner, not full software center).
  - Large translation surface requires sync discipline with localization workflows.
- **Study notes**:
  - Confirm JSON filename stays aligned with macro reference in `.cpp`.
  - Audit naming/description consistency with user-visible KRunner settings.

