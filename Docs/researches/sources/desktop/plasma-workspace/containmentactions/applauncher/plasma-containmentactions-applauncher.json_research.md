# Research: sources/desktop/plasma-workspace/containmentactions/applauncher/plasma-containmentactions-applauncher.json

Source group: `group-012510-f6250ab51c26`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/containmentactions/applauncher/CMakeLists.txt`
- **Purpose:** Build and install the Plasma containment action plugin `plasma_containmentactions_applauncher`.
- **Important symbols/config:**
  - `TRANSLATION_DOMAIN="plasma_containmentactions_applauncher"` for i18n context.
  - `applauncher_SRCS` includes `launch.cpp/.h` and generated UI code via `ki18n_wrap_ui(... config.ui)`.
  - Plugin target output renamed to `org.kde.applauncher`.
  - Install namespace: `plasma/containmentactions`.
- **Dependencies:** `Plasma::Plasma`, `KF6::KIOCore`, `KF6::KIOWidgets`, `KF6::I18n`.
- **Integration role:** Registers as a loadable KDE Plasma plugin with expected naming/location conventions.
- **Risks/study notes:** Build/link assumptions are KF6-specific; plugin ID/name mismatches here would break discovery/loading.

### FILE: `sources/desktop/plasma-workspace/containmentactions/applauncher/Messages.sh`
- **Purpose:** Extract translatable strings for this plugin.
- **Important symbols/config:**
  - `$EXTRACTRC *.ui >> rc.cpp` extracts UI strings.
  - `$XGETTEXT *.cpp -o $podir/plasma_containmentactions_applauncher.pot` extracts C++ strings.
- **Dependencies:** KDE i18n tooling/environment (`EXTRACTRC`, `XGETTEXT`, `podir`).
- **Integration role:** Feeds translation catalog generation for localization workflows.
- **Risks/study notes:** Script assumes execution in this directory and expected env vars; missing tools/env silently break translation updates.

### FILE: `sources/desktop/plasma-workspace/containmentactions/applauncher/config.ui`
- **Purpose:** Configuration UI for plugin behavior.
- **Important symbols/config:**
  - Single checkbox `showAppsByName` with label “Show applications by name”.
- **Dependencies:** Qt Widgets `.ui` generation; consumed by `Ui::Config` in `launch.h/.cpp`.
- **Integration role:** Provides user-facing toggle persisted by plugin config methods.
- **Risks/study notes:** Minimal UI means behavior complexity is in code, not form; translation of label handled via extraction pipeline.

### FILE: `sources/desktop/plasma-workspace/containmentactions/applauncher/launch.cpp`
- **Purpose:** Implements the containment action plugin that builds app-launch actions from the KDE service database.
- **Important symbols/config:**
  - `AppLauncher : Plasma::ContainmentActions`.
  - `m_group = KServiceGroup("/")` starts from root service group.
  - `contextualActions()` rebuilds action list each call (`qDeleteAll` + `makeMenu`).
  - `makeMenu(QMenu*, KServiceGroup::Ptr)` recursively maps:
    - `KService` -> launchable action via `KIO::ApplicationLauncherJob`.
    - `KServiceGroup` -> submenu action.
    - `KServiceSeparator` -> menu separator (submenu case).
  - Name display controlled by `m_showAppsByName` (service `name` vs `genericName`).
  - Config lifecycle: `createConfigurationInterface`, `configurationAccepted`, `restore`, `save`.
  - Plugin export: `K_PLUGIN_CLASS_WITH_JSON(..., "plasma-containmentactions-applauncher.json")`.
- **Dependencies:** Qt (`QAction`, `QMenu`, `QIcon`), KService/KSycoca, KIO launcher job, Plasma plugin framework, KConfig.
- **Integration role:** Supplies dynamic contextual actions for Plasma containment interactions (application launcher behavior).
- **Risks/study notes:**
  - Launch path does not check null from `KService::serviceByStorageId`; relies on downstream robustness.
  - Recursive menu generation can be heavy for large service trees; rebuilt on every `contextualActions()` call.
  - `&` escaping in labels is deliberate to avoid unintended accelerators.
  - Ownership of dynamically created submenu/actions depends on Qt parent/association semantics; worth validating with leak tooling in long sessions.

### FILE: `sources/desktop/plasma-workspace/containmentactions/applauncher/launch.h`
- **Purpose:** Declares plugin class interface and state.
- **Important symbols/config:**
  - Overrides: `contextualActions`, config UI hooks, `restore/save`.
  - Helper: `makeMenu(...)` for recursive action construction.
  - State:
    - `m_group` service tree root.
    - `m_actions` cached/generated actions.
    - `m_ui` generated from `config.ui`.
    - `m_showAppsByName` default `true`.
- **Dependencies:** Plasma containment actions API, `KServiceGroup`, Qt menu/action, generated `ui_config.h`.
- **Integration role:** Contract between Plasma runtime and plugin implementation.
- **Risks/study notes:** `init(const KConfigGroup&)` is declared/defined but empty; config loading is fully in `restore`.

### FILE: `sources/desktop/plasma-workspace/containmentactions/applauncher/plasma-containmentactions-applauncher.json`
- **Purpose:** Plugin metadata and localization map for name.
- **Important symbols/config:**
  - `KPlugin.Name` with extensive locale variants.
  - `"X-Plasma-HasConfigurationInterface": true` signals settings UI availability.
- **Dependencies:** KDE plugin metadata loader, Plasma plugin discovery.
- **Integration role:** Enables runtime identification, display name localization, and config UI wiring.
- **Risks/study notes:** Metadata flag must stay aligned with actual implementation (`createConfigurationInterface` exists); drift causes UX/runtime inconsistencies.

