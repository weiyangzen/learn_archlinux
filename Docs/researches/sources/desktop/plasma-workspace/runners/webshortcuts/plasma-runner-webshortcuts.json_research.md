# Research: sources/desktop/plasma-workspace/runners/webshortcuts/plasma-runner-webshortcuts.json

Source group: `group-013132-aa0b9b43fd84`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/runners/webshortcuts/CMakeLists.txt`
- **Purpose:** Builds and installs the `krunner_webshortcuts` KRunner plugin.
- **Important symbols/config:** `add_definitions(-DTRANSLATION_DOMAIN="plasma_runner_webshortcuts")`; `kcoreaddons_add_plugin(... INSTALL_NAMESPACE "kf6/krunner")`.
- **Dependencies:** Links `Qt::DBus`, `KF6::Runner`, `KF6::Service`, `KF6::KIOWidgets`, `KF6::I18n`, `PW::KWorkspace`.
- **Integration role:** Declares runtime dependencies needed by `webshortcutrunner.cpp` (DBus reload hooks, runner API, service/action launching, i18n).
- **Risks:** Build/runtime breakage if any KF6 component or `PW::KWorkspace` target changes ABI/name; translation domain mismatch would break string extraction/lookup.
- **Study notes:** Verify plugin discovery path (`kf6/krunner`) against the host Plasma install layout.

## FILE: `sources/desktop/plasma-workspace/runners/webshortcuts/Messages.sh`
- **Purpose:** Extracts translatable strings into a POT catalog.
- **Important symbols/config:** `$XGETTEXT *.cpp -o $podir/plasma_runner_webshortcuts.pot`.
- **Dependencies:** Requires KDE l10n tooling env (`XGETTEXT`, `podir`).
- **Integration role:** Feeds localization pipeline for strings used in runner code.
- **Risks:** Only scans `*.cpp`; strings in JSON metadata or other files depend on separate extraction flows.
- **Study notes:** Confirm this script is invoked by the broader Plasma i18n tooling, not standalone.

## FILE: `sources/desktop/plasma-workspace/runners/webshortcuts/plasma-runner-webshortcuts.json`
- **Purpose:** KPlugin metadata for the web shortcuts runner.
- **Important symbols/config:** `KPlugin` block (name/description/translations, icon, license, author, `EnabledByDefault: true`); `X-KDE-ConfigModule: plasma/kcms/systemsettings_qwidgets/kcm_webshortcuts`.
- **Dependencies:** Consumed by KDE plugin loader via `K_PLUGIN_CLASS_WITH_JSON(...)` in C++.
- **Integration role:** Controls how the runner is presented/enabled and links it to its System Settings module.
- **Risks:** Config module path drift would break settings entry; metadata translation staleness can diverge from behavior.
- **Study notes:** Compare JSON `Name`/`Description` semantics with runtime syntax/help text from `loadSyntaxes()` for UX consistency.

## FILE: `sources/desktop/plasma-workspace/runners/webshortcuts/webshortcutrunner.cpp`
- **Purpose:** Implements query matching and execution for keyword/bang-based web searches in KRunner.
- **Important symbols/config:**  
  - `WebshortcutRunner` ctor sets match relevance/category and connects signals.  
  - DBus hook: `org.kde.KUriFilterPlugin.configure` -> `loadSyntaxes()`.  
  - `KSycoca::databaseChanged` -> `configurePrivateBrowsingActions()`.  
  - `RunnerManager::queryFinished` fallback: if no match, prepend `m_defaultKey` and try default provider.  
  - `loadSyntaxes()` derives delimiter, builds regex and `RunnerSyntax` list, reads `DefaultWebShortcut` from `kuriikwsfilterrc` (`General`), default `"duckduckgo"`.  
  - `match()` parses `!bang` or provider prefix, caches last key/provider, avoids re-filtering on every keystroke (`m_filterBeforeRun`).  
  - `run()` opens URL normally (`KIO::OpenUrlJob`) or via private/incognito action (`KIO::CommandLauncherJob`) with `%u/%U` substitution and quoted URL.
- **Dependencies:** `KUriFilter`, `KRunner`, `KIO`, `KConfig/KSharedConfig`, `KSycoca`, `DefaultService::browser`, Qt DBus/regex/string.
- **Integration role:** Core runtime bridge between user query text, configured web providers, and browser launch behavior.
- **Risks:**  
  - Private/incognito action detection matches literal `"private"`/`"incognito"` in action text, which may fail on localized/non-standard browser action labels.  
  - Cached `m_lastFailedKey` can suppress retries until syntax reload, potentially hiding transiently fixed configs.  
  - Regex/prefix parsing is simple and may behave unexpectedly with unusual separators or edge whitespace.  
  - Command assembly relies on `.desktop` action `exec()` shape; unsupported placeholders could mislaunch.
- **Study notes:** Validate behavior with multiple browsers, localized desktop entries, custom delimiter/provider configs, and bang syntax edge cases.

## FILE: `sources/desktop/plasma-workspace/runners/webshortcuts/webshortcutrunner.h`
- **Purpose:** Declares `WebshortcutRunner` class interface/state.
- **Important symbols/config:** Overrides `match`, `run`, `init`; slot `loadSyntaxes`; helper `configurePrivateBrowsingActions`; state fields for caching and execution (`m_last*`, `m_regex`, `m_privateAction`, `m_defaultKey`).
- **Dependencies:** `KRunner::AbstractRunner`, `KRunner::Action`, `KServiceAction`, `QRegularExpression` (via usage), Qt meta-object (`Q_OBJECT`).
- **Integration role:** Defines persistent runner state used across keystroke-level matching and execution.
- **Risks:** Stateful cache variables can cause subtle stale behavior if lifecycle/signal timing changes; `m_action` appears unused in provided implementation.
- **Study notes:** Cross-check member usage for cleanup/refactor candidates (`m_action`), and confirm thread/lifecycle assumptions from KRunner framework.

