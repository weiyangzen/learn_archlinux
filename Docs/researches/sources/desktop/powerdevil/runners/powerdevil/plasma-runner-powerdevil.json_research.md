# Research: sources/desktop/powerdevil/runners/powerdevil/plasma-runner-powerdevil.json

Source group: `group-013334-323f6db085c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/powerdevil/runners/powerdevil/CMakeLists.txt`

- **Purpose**: Builds and installs the KRunner plugin `krunner_powerdevil` for PowerDevil-related commands.
- **Important symbols/config**:
  - `add_definitions(-DTRANSLATION_DOMAIN=\"plasma_runner_powerdevil\")` sets i18n domain used by `i18n/ki18nc`.
  - `kcoreaddons_add_plugin(... INSTALL_NAMESPACE "kf6/krunner")` registers it as a KRunner-loadable plugin.
  - `target_link_libraries(...)` pulls in DBus, KF6 Runner, i18n/config, Plasma libs, and `PW::KWorkspace`.
- **Dependencies**: Qt DBus, KF6 (`ConfigCore`, `I18n`, `Runner`), Plasma, KWorkspace.
- **Integration role**: Entry point for build-system integration; ties sources and runtime plugin namespace together.
- **Risks**:
  - Missing/incorrect link targets would fail build or produce runtime symbol issues.
  - Translation domain mismatch would silently break localization lookup.
- **Study notes**: `INSTALL_NAMESPACE "kf6/krunner"` is key for discovery by KRunner plugin loader.

---

## `sources/desktop/powerdevil/runners/powerdevil/Messages.sh`

- **Purpose**: Extracts translatable strings from `*.cpp` into `plasma_runner_powerdevil.pot`.
- **Important symbols/config**:
  - Uses `$XGETTEXT` and outputs to `$podir/plasma_runner_powerdevil.pot`.
- **Dependencies**: KDE translation tooling environment (expects `XGETTEXT` and `podir` variables).
- **Integration role**: Part of localization pipeline for this plugin.
- **Risks**:
  - Only scans `*.cpp`; user-facing strings in headers/JSON won’t be extracted here.
  - Environment-variable dependence can break extraction in non-standard tooling contexts.
- **Study notes**: POT filename matches translation domain naming convention in CMake.

---

## `sources/desktop/powerdevil/runners/powerdevil/PowerDevilRunner.cpp`

- **Purpose**: Implements a KRunner runner that offers power actions (sleep/hibernate/hybrid) and brightness actions from typed queries.
- **Important symbols/config**:
  - `K_PLUGIN_CLASS_WITH_JSON(PowerDevilRunner, "plasma-runner-powerdevil.json")` binds C++ plugin to metadata.
  - Constructor initializes localized keyword set (`RunnerKeyword`) and `SessionManagement`.
  - `setMinLetterCount(3)` limits activation for short queries.
  - `updateSyntaxes()` dynamically advertises syntax based on capabilities (`canSuspend/canHibernate/canHybridSuspend`).
  - `match(...)` resolves query into `KRunner::QueryMatch` results with IDs: `BrightnessChange`, `DimTotal`, `DimHalf`, `Sleep`.
  - `run(...)` dispatches DBus calls to `org.kde.Solid.PowerManagement` and brightness control, plus `SessionManagement` suspend methods.
  - `matchesScreenBrightnessKeywords(...)` parses `%` value (bounded 0–100) from query prefixes.
- **Dependencies**:
  - KRunner APIs (`AbstractRunner`, `RunnerContext`, `QueryMatch`).
  - Session management (`sessionmanagement.h` / `SessionManagement` class).
  - DBus interfaces for Solid PowerManagement and brightness action object paths.
  - KConfig for `powermanagementprofilesrc` (`SuspendSession/suspendThenHibernate` behavior).
- **Integration role**:
  - Runtime bridge from textual KRunner intent to system power manager actions.
  - Respects current platform/session capabilities before exposing actions.
- **Risks**:
  - DBus calls are mostly unchecked for failure; silent no-op behavior is possible.
  - `DimHalf` uses async reply assignment to `QDBusReply<int>`; behavior depends on Qt DBus conversion semantics and could be fragile.
  - Keyword matching uses `startsWith` on localized strings; collisions/ambiguous prefixes may surface unexpected matches.
  - Action routing depends on ID string stripping (`AbstractRunner::id()` prefix); fragile if ID conventions change.
- **Study notes**:
  - Relevance ranking intentionally biases Sleep > Hibernate > Hybrid.
  - `screen brightness <percent>` parsing is strict prefix-based and requires trailing-space expression forms.
  - Includes both `PowerDevilRunner.moc` and `moc_PowerDevilRunner.cpp`; worth verifying whether build setup intentionally requires both.

---

## `sources/desktop/powerdevil/runners/powerdevil/PowerDevilRunner.h`

- **Purpose**: Declares runner interface, helper methods, and keyword model.
- **Important symbols/config**:
  - `struct RunnerKeyword` stores untranslated trigger, translated trigger, and partial-match support.
  - `PowerDevilRunner` overrides `match` and `run`.
  - Private helpers:
    - `updateSyntaxes`, `addSuspendMatch`
    - `matchesScreenBrightnessKeywords` (`-1` sentinel = no match)
    - `matchesRunnerKeywords`, `addSyntaxForKeyword`
  - Member keywords define recognized command vocabulary (`power`, `suspend`, `sleep`, `hibernate`, `hybrid`, `dim screen`, etc.).
- **Dependencies**: KLocalizedString, KRunner, Qt DBus forward usage, external `SessionManagement`.
- **Integration role**: Encapsulates keyword/localization model used by implementation and plugin lifecycle hooks.
- **Risks**:
  - Storing `translatedTriggerWord` at construction means locale-switch-at-runtime handling depends on plugin reload semantics.
  - Partial-match behavior is per-keyword and may produce uneven UX if not curated carefully.
- **Study notes**: `RunnerKeyword` builds canonical + translated token pair, enabling mixed-language matching.

---

## `sources/desktop/powerdevil/runners/powerdevil/plasma-runner-powerdevil.json`

- **Purpose**: Plugin metadata manifest for Plasma/KRunner discovery and UI presentation.
- **Important symbols/config**:
  - `KPlugin` block: authorship, localized `Name`/`Description`, `Icon`, `License`, `EnabledByDefault`.
  - `"X-Plasma-ShowDesciptionInOverview": true` custom Plasma key controlling overview behavior.
- **Dependencies**: Consumed by KDE plugin infrastructure; linked by `K_PLUGIN_CLASS_WITH_JSON`.
- **Integration role**: Declares identity and localization for the runner in plugin listings and overview UI.
- **Risks**:
  - Custom key spelling is `ShowDesciption` (as provided); if consumer expects different spelling, feature may be ignored.
  - Large localized metadata surface can drift from actual behavior if not maintained.
- **Study notes**: Manifest localization scope is extensive; runtime command localization still comes from C++ strings/extracted POT flow.

