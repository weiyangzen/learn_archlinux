# Research: sources/desktop/plasma-workspace/runners/helprunner/helprunner.json

Source group: `group-013120-2ab3dc67f3c7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/runners/helprunner/CMakeLists.txt`
- **Purpose**: Builds and installs the `helprunner` KRunner plugin.
- **Important configuration/symbols**:
  - `kcoreaddons_add_plugin(helprunner ... INSTALL_NAMESPACE "kf6/krunner")`: registers plugin in KRunner plugin namespace.
  - Sources: `helprunner.cpp`, `helprunner.h`.
  - Linked libs: `Qt::Widgets`, `KF6::I18n`, `KF6::Runner`, `KF6::KIOGui`.
- **Dependencies**: KDE Frameworks 6 runner/i18n/KIO GUI stack plus Qt Widgets.
- **Integration role**: This is the build-system entry point that makes HelpRunner discoverable by KRunner at runtime.
- **Risks**:
  - Missing/incorrect `INSTALL_NAMESPACE` would make plugin not load.
  - Over-linking to Widgets could be unnecessary if no widget APIs are used (minor footprint concern).
- **Study notes**: Check sibling runners’ CMake for consistency in install namespace and linked modules.

### FILE: `sources/desktop/plasma-workspace/runners/helprunner/helprunner.cpp`
- **Purpose**: Implements a helper runner that surfaces usage/help for other runners when query starts with `help` or `?`.
- **Important symbols/logic**:
  - `HelpRunner::HelpRunner(...)`: sets trigger words and predefines action list (`configure`).
  - `m_manager = qobject_cast<RunnerManager *>(parent); Q_ASSERT(m_manager);`: assumes parent is `RunnerManager`.
  - `match(RunnerContext&)`:
    - Removes own trigger prefix from query (`matchRegex()`).
    - Filters out itself and runners with empty syntaxes.
    - If no sanitized query: lists all runners; else filters by runner `id()` / `name()` contains query.
    - `showExtendedHelp` when exactly one runner matches and query length >= 3.
    - Extended mode: emits one `QueryMatch` per `RunnerSyntax` with HTML-formatted examples + description.
    - Overview mode: emits one low-category-relevance match per runner with metadata payload; optional configure action if `X-KDE-ConfigModule` present.
  - `run(...)`:
    - Always ignores history for current match.
    - If action selected: launches `systemsettings kcm_plasmasearch --args <pluginId>`.
    - If overview match: rewrites query to `?` + runner name.
    - If syntax match: inserts example query and cursor before trailing `<placeholder>`.
  - `K_PLUGIN_CLASS_WITH_JSON(HelpRunner, "helprunner.json")`: plugin registration.
- **Dependencies**:
  - KRunner APIs: `AbstractRunner`, `RunnerManager`, `RunnerContext`, `QueryMatch`, `RunnerSyntax`.
  - KIO: `CommandLauncherJob` for opening settings.
  - KPlugin metadata used both for rendering and action routing.
- **Integration role**: Acts as an introspection/UX bridge for KRunner ecosystem, helping users discover other runner syntaxes and jump to configuration.
- **Risks**:
  - Hard assertion on parent type can crash in unexpected construction contexts.
  - Uses metadata key `X-Plasma-ShowDesciptionInOverview` (spelling appears intentionally/legacy typo); mismatched key naming elsewhere could silently alter UI behavior.
  - Relies on `syntaxes().constFirst()` and `exampleQueries().constFirst()` in overview/extended paths; guarded by prior empty-syntax filtering, but assumes each syntax has at least one example.
  - HTML rendering in match text is escaped for user content, which is good; still relies on consumers correctly interpreting rich text.
- **Study notes**:
  - Compare with other runners’ metadata extension keys to confirm typo-key compatibility.
  - Check KRunner sorting behavior with `setRelevance(1 / i)` and `CategoryRelevance::Low` to understand final ordering.

### FILE: `sources/desktop/plasma-workspace/runners/helprunner/helprunner.h`
- **Purpose**: Declares `HelpRunner` class and its runner interface overrides.
- **Important symbols**:
  - Inherits `KRunner::AbstractRunner`.
  - Overrides: `match(...)`, `run(...)`.
  - Members:
    - `RunnerManager *m_manager;` runtime access to all runners.
    - `const Actions m_actionList;` predefined action set (configure plugin).
  - `using namespace KRunner;` used at header scope.
- **Dependencies**: KRunner core headers, plugin metadata, Qt object basics.
- **Integration role**: Defines plugin’s contract with KRunner runtime.
- **Risks**:
  - Header-level `using namespace` can leak namespace pollution to includers (localized here but still generally discouraged).
  - Raw pointer `m_manager` assumes owner lifetime and type correctness.
- **Study notes**: Could be modernized with forward declarations and narrower namespace usage if style policy allows.

### FILE: `sources/desktop/plasma-workspace/runners/helprunner/helprunner.json`
- **Purpose**: KPlugin metadata manifest for Help Runner (identity, description, icon, localization, default enablement).
- **Important configuration**:
  - `EnabledByDefault: true`.
  - `Icon: "help-contextual"`.
  - `Name: "Help Runner"` and many translations.
  - `Description`: explicitly documents trigger behavior (`"?"` / `"help"`), also heavily localized.
- **Dependencies**: Consumed by KDE plugin loader and surfaced in UI/settings; tied to `K_PLUGIN_CLASS_WITH_JSON`.
- **Integration role**: Makes plugin discoverable and user-facing with translated metadata in Plasma/KRunner configuration surfaces.
- **Risks**:
  - Metadata text says trigger words are `?` or `help`; if code triggers change without manifest update, UX/docs drift.
  - Large translation block is maintenance-heavy; potential staleness across locales.
- **Study notes**:
  - Verify metadata keys align with KDE plugin schema conventions.
  - Cross-check with runtime behavior in `match()` to ensure description remains accurate.

