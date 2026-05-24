# Research: sources/desktop/plasma-workspace/runners/sessions/plasma-runner-sessions.json

Source group: `group-013129-5b72165d44a1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/runners/sessions/CMakeLists.txt`
- **Purpose**: Builds and installs the KRunner plugin for session actions (`krunner_sessions`).
- **Important symbols/config**:
  - `TRANSLATION_DOMAIN="plasma_runner_sessions"` sets i18n domain for strings in this target.
  - `krunner_sessions_SRCS` includes `sessionrunner.cpp/.h`.
  - `qt_add_dbus_interface(... ${SCREENSAVER_DBUS_INTERFACE} screensaver_interface)` generates DBus interface code from an external XML/interface variable.
  - `kcoreaddons_add_plugin(... INSTALL_NAMESPACE "kf6/krunner")` registers plugin install path for KRunner discovery.
  - Links: `Qt::DBus`, `KF6::Runner`, `KF6::I18n`, `PW::KWorkspace`.
- **Dependencies**: KDE Frameworks 6 runner/i18n/plugin infra, Qt DBus, Plasma Workspace library target exposing session/screen/workspace APIs.
- **Integration role**: Entry point for plugin build wiring; ensures generated DBus code and plugin metadata are packaged correctly for KRunner runtime loading.
- **Risks**:
  - `SCREENSAVER_DBUS_INTERFACE` must be defined upstream; missing variable breaks configure/build.
  - Tight coupling to KF6 install namespace and target names.
- **Study notes**: Trace where `SCREENSAVER_DBUS_INTERFACE` is defined to confirm interface generation and runtime use.

### `sources/desktop/plasma-workspace/runners/sessions/Messages.sh`
- **Purpose**: Extracts translatable strings from `*.cpp` into `plasma_runner_sessions.pot`.
- **Important symbols/config**:
  - Uses `$XGETTEXT` and outputs to `$podir/plasma_runner_sessions.pot`.
- **Dependencies**: KDE translation extraction environment (expects `XGETTEXT` and `podir` set by build/l10n tooling).
- **Integration role**: i18n pipeline hook for translator catalogs.
- **Risks**: Only scans `*.cpp`; translatable strings in JSON metadata are handled elsewhere (not by this script).
- **Study notes**: Confirm how plugin JSON localization keys are extracted in the broader Plasma l10n process.

### `sources/desktop/plasma-workspace/runners/sessions/plasma-runner-sessions.json`
- **Purpose**: KPlugin metadata for the session runner.
- **Important symbols/config**:
  - `KPlugin.Name`: “Desktop Sessions” (many localized variants).
  - `KPlugin.Description`: “Fast user switching” (localized).
  - `EnabledByDefault: true`, `Icon: system-switch-user`, `License: LGPL`, author info.
  - Custom key: `X-Plasma-ShowDesciptionInOverview: true` (note spelling `Desciption` in key).
- **Dependencies**: KDE plugin metadata loader and Plasma-specific handling of `X-Plasma-*` keys.
- **Integration role**: Controls plugin identity, discoverability, UI labels/descriptions, and default enablement in runner ecosystem.
- **Risks**:
  - Typo-like custom key spelling could be intentional legacy contract; changing it may break behavior.
  - Very large localization surface can drift from behavior if action scope changes.
- **Study notes**: Verify whether `X-Plasma-ShowDesciptionInOverview` is consumed with this exact spelling in host code.

### `sources/desktop/plasma-workspace/runners/sessions/sessionrunner.cpp`
- **Purpose**: Implements KRunner command matching and execution for session-management actions (logout, shutdown, reboot, lock, save session, switch user).
- **Important symbols/config**:
  - `K_PLUGIN_CLASS_WITH_JSON(SessionRunner, "plasma-runner-sessions.json")` binds implementation to metadata.
  - Constructor initializes localized keyword lists via `i18nc(...).split(';')` and conditionally advertises syntax via `addSyntax(...)` based on capability checks (`m_session.can*()`).
  - `anyKeywordMatches(...)` requires exact case-insensitive equality against full query term.
  - `match(...)` builds one `QueryMatch` (highest category relevance, `0.9` relevance) and uses `else if` chain, so at most one action match is emitted.
  - `run(...)` dispatches integer action IDs to `SessionManagement` methods (`requestLogout`, `requestReboot`, etc.).
- **Dependencies**: `KRunner::AbstractRunner`, `KLocalizedString`, `SessionManagement` API, Qt meta-type system for match data typing.
- **Integration role**: Runtime behavior layer connecting KRunner text queries to privileged/session actions.
- **Risks**:
  - Exact-match logic means no prefix/fuzzy matching here; relies on KRunner query behavior and exact translated keywords.
  - `else if` chain suppresses multiple simultaneous matches.
  - Includes both `#include "sessionrunner.moc"` and `#include "moc_sessionrunner.cpp"`; potentially redundant depending on automoc setup.
- **Study notes**: Check whether host runner framework normalizes/filters query text before `match`; review automoc conventions in this repository.

### `sources/desktop/plasma-workspace/runners/sessions/sessionrunner.h`
- **Purpose**: Declares `SessionRunner` plugin class and action enum/state.
- **Important symbols/config**:
  - Inherits `KRunner::AbstractRunner`; overrides `match` and `run`.
  - Anonymous enum action IDs (`LogoutAction`..`SwitchAction`) used as `QueryMatch` payload values.
  - Stores keyword lists and `SessionManagement m_session`.
  - Declares `matchCommands(...)` private helper, but implementation is not present in provided `.cpp`.
  - Contains both `m_usersKeywords` and `m_switchKeyword`; only plural form appears used in provided implementation.
- **Dependencies**: `krunner/abstractrunner.h`, `sessionmanagement.h`, and includes `kdisplaymanager.h` (usage not visible in snippet).
- **Integration role**: API contract between plugin loader/KRunner framework and implementation.
- **Risks**:
  - Stale declarations (`matchCommands`, `m_switchKeyword`, possibly `kdisplaymanager.h`) can mislead maintainers and suggest incomplete refactor cleanup.
- **Study notes**: Confirm whether unused declarations are truly dead and safe to remove; check header include minimization opportunity.

