# Research: sources/desktop/plasma-workspace/runners/kill/plasma-runner-kill.json

Source group: `group-013121-1633f921495c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/runners/kill/CMakeLists.txt`
- **Purpose:** Builds two KDE plugins for the kill runner: runtime runner (`krunner_kill`) and its config module (`kcm_krunner_kill`).
- **Important symbols/config:** `TRANSLATION_DOMAIN="plasma_runner_kill"`, `KRUNNER_PLUGIN_NAME="krunner_kill"`, install namespaces `kf6/krunner` and `kf6/krunner/kcms`.
- **Dependencies:** Qt Core/Gui; KF6 CoreAddons, KCMUtils, I18n, Completion, Runner, ConfigCore, AuthCore; KSysGuard ProcessCore.
- **Integration role:** Wires plugin targets into KRunner discovery paths and binds UI `.ui` compilation via `ki18n_wrap_ui`.
- **Risks:** Build/runtime breakage if plugin name macro and JSON metadata/plugin IDs diverge; tight coupling to KF6/KSysGuard ABI.
- **Study notes:** Good entry point for understanding deploy layout and which library owns each concern (runner, config UI, auth, process list).

## `sources/desktop/plasma-workspace/runners/kill/Messages.sh`
- **Purpose:** Translation extraction script for UI and C++ strings.
- **Important symbols/config:** Uses `$EXTRACTRC` on `*.ui`; `$XGETTEXT` on `*.cpp`; outputs `plasma_runner_kill.pot`.
- **Dependencies:** KDE l10n tooling environment variables and gettext tooling.
- **Integration role:** Feeds localization pipeline for runner and config module strings.
- **Risks:** Shell env/tooling mismatch can silently skip strings; only `*.cpp` and `*.ui` are scanned.
- **Study notes:** Confirms translation domain/resource generation alignment with `CMakeLists.txt`.

## `sources/desktop/plasma-workspace/runners/kill/config_keys.h`
- **Purpose:** Centralizes config key constants and sorting enum shared by runtime/config UI.
- **Important symbols/config:** `CONFIG_USE_TRIGGERWORD`, `CONFIG_TRIGGERWORD`, `CONFIG_SORTING`; `enum Sort { NONE, CPU, CPUI }`.
- **Dependencies:** None beyond C++ headers.
- **Integration role:** Contract between `killrunner.cpp` and `killrunner_config.cpp` for persisted settings.
- **Risks:** Enum order becomes on-disk ABI for config values; reordering breaks compatibility.
- **Study notes:** Small but critical for config stability.

## `sources/desktop/plasma-workspace/runners/kill/killrunner.cpp`
- **Purpose:** Implements process matching and signal dispatch for “Terminate Applications” KRunner plugin.
- **Important symbols/config:** `K_PLUGIN_CLASS_WITH_JSON`, `m_actionList` (SIGTERM=15, SIGKILL=9), `reloadConfiguration()`, `match()`, `run()`, `m_processes` (`KSysGuard::Processes`), KAuth fallback action.
- **Dependencies:** KRunner APIs, KConfig, KLocalizedString, KProcess, KAuth, KSysGuard process model.
- **Integration role:** Core runtime behavior: parses query (with optional trigger word), enumerates processes, emits query matches, executes kill signal directly or via privileged helper.
- **Risks:** `m_needsRefresh` appears uninitialized in header/ctor; `setMinLetterCount(minLetterCount()+2)` may accumulate across repeated reloads; relevance `9` for `Sort::NONE` is suspicious if expected normalized range; default action is SIGKILL (aggressive); `setId(name)` is non-unique for duplicate process names; synchronous `KProcess::execute` blocks.
- **Study notes:** Main logic seam for correctness/perf/security review; worth tracing KAuth helper policy and KRunner relevance expectations.

## `sources/desktop/plasma-workspace/runners/kill/killrunner.h`
- **Purpose:** Declares `KillRunner` class and state for matching/execution/config reload.
- **Important symbols/config:** Overrides `match`, `run`, `reloadConfiguration`; members `m_actionList`, `m_triggerWord`, `m_hasTrigger`, `m_processes`, `m_sorting`, `m_needsRefresh`.
- **Dependencies:** KRunner interfaces plus `config_keys.h`; forward declarations for KSysGuard classes.
- **Integration role:** Defines runtime contract with KRunner plugin framework.
- **Risks:** `m_needsRefresh` has no in-class initializer; behavior depends on constructor/prepare flow.
- **Study notes:** Header confirms intended lazy refresh strategy and shared config enum usage.

## `sources/desktop/plasma-workspace/runners/kill/killrunner_config.cpp`
- **Purpose:** KCModule implementation for editing kill runner settings in KRunner config UI.
- **Important symbols/config:** `K_PLUGIN_CLASS(KillRunnerConfig)`, reads/writes `krunnerrc` under `Runners/<KRUNNER_PLUGIN_NAME>`, maps combo data to `Sort`.
- **Dependencies:** KCModule, KConfigGroup, KSharedConfig, generated UI class.
- **Integration role:** Persists settings consumed by runtime plugin (`reloadConfiguration()`).
- **Risks:** `currentIndexChanged` signal connection may rely on overload resolution; plugin-name macro mismatch would redirect config to wrong group.
- **Study notes:** Clear config path and defaults (`useTriggerWord=true`, trigger word `kill`, sorting `NONE`).

## `sources/desktop/plasma-workspace/runners/kill/killrunner_config.h`
- **Purpose:** Declares config module class wrapping load/save/defaults.
- **Important symbols/config:** `KillRunnerConfig : KCModule`, slot overrides `save/load/defaults`, `Ui::KillRunnerConfigUi*`.
- **Dependencies:** `KCModule`, generated `ui_killrunner_config.h`.
- **Integration role:** Entry point used by `X-KDE-ConfigModule` metadata.
- **Risks:** Raw pointer UI ownership relies on parent widget lifecycle; typical Qt pattern but worth confirming no leaks in generated setup.
- **Study notes:** Minimal wrapper; behavior is almost entirely in `.cpp` and `.ui`.

## `sources/desktop/plasma-workspace/runners/kill/killrunner_config.ui`
- **Purpose:** Defines config form: trigger-word toggle/input and sort mode selector.
- **Important symbols/config:** Widgets `useTriggerWord`, `triggerWord` (`KLineEdit`), `sorting` (`KComboBox`); signal connection toggles trigger input enabled state.
- **Dependencies:** Qt Designer UI runtime, KDE widgets (`klineedit.h`, `kcombobox.h`).
- **Integration role:** Compiled into config plugin UI; translated strings extracted by `Messages.sh`.
- **Risks:** Tooltip says effect is uncertain (“not sure...”), signaling potential behavior mismatch; accessibility depends on buddy labels/tab order correctness.
- **Study notes:** UI indicates user-facing intent for optional trigger and sorting, matching config keys exactly.

## `sources/desktop/plasma-workspace/runners/kill/plasma-runner-kill.json`
- **Purpose:** Plugin metadata for KRunner registration, display text, i18n names/descriptions, and config-module linkage.
- **Important symbols/config:** `EnabledByDefault: true`, `Icon: application-exit`, `Name/Description` translations, `X-KDE-ConfigModule: kf6/krunner/kcms/kcm_krunner_kill`.
- **Dependencies:** KDE plugin metadata loader and KRunner plugin discovery.
- **Integration role:** Bridges built plugin binary with runtime catalog and settings module.
- **Risks:** Metadata/config-module path drift can make settings inaccessible; translation-heavy file can be noisy in diffs/merges.
- **Study notes:** Confirms product surface (“Terminate Applications”) and default-on behavior in desktop search.

