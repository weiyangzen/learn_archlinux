# Research: sources/desktop/plasma-workspace/runners/shell/plasma-runner-shell.json

Source group: `group-013130-6cd9162a42c0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/desktop/plasma-workspace/runners/shell/CMakeLists.txt](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/runners/shell/CMakeLists.txt)
- **Purpose:** Build and register the `krunner_shell` plugin for KRunner.
- **Important symbols/configuration:**  
`TRANSLATION_DOMAIN="plasma_runner_shell"` for i18n domain; `kcoreaddons_add_plugin(... INSTALL_NAMESPACE "kf6/krunner")` controls plugin type/location; conditional `BUILD_TESTING` includes autotests.
- **Dependencies:** Links KDE Frameworks and Plasma runtime pieces: `KF6::Runner`, `Plasma::Plasma`, `KIOCore/KIOGui`, `I18n`, `JobWidgets`, `Completion`.
- **Integration role:** Defines how this runner is produced and discoverable by KRunner in KF6 plugin namespace.
- **Risks:** Missing/changed KF6 component names or install namespace mismatch would silently break runner discovery/loading.
- **Study notes:** This file is the authoritative dependency map for runtime capabilities used in `shellrunner.cpp`.

### [sources/desktop/plasma-workspace/runners/shell/Messages.sh](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/runners/shell/Messages.sh)
- **Purpose:** Translation extraction script for this runner.
- **Important symbols/configuration:**  
`$EXTRACTRC *.ui` extracts translatable UI strings; `$XGETTEXT *.cpp` generates `plasma_runner_shell.pot`; cleans temp `rc.cpp`.
- **Dependencies:** KDE l10n tooling environment variables (`EXTRACTRC`, `XGETTEXT`, `podir`).
- **Integration role:** Feeds localization pipeline so plugin metadata/runtime strings remain translatable.
- **Risks:** If tooling env vars are unset or file patterns miss sources, strings will drop from POT updates.
- **Study notes:** No `.ui` is shown in this work item, but script is generic KDE pattern shared across components.

### [sources/desktop/plasma-workspace/runners/shell/plasma-runner-shell.json](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/runners/shell/plasma-runner-shell.json)
- **Purpose:** Plugin metadata manifest consumed by KPlugin/KRunner.
- **Important symbols/configuration:**  
`KPlugin` block (name, description, icon, license, enabled-by-default, authors, many translations); runner flags `X-Plasma-Runner-Unique-Results=true`, `X-Plasma-Runner-Weak-Results=true`.
- **Dependencies:** Loaded by `K_PLUGIN_CLASS_WITH_JSON(...)` in C++; relies on KDE plugin metadata schema.
- **Integration role:** Controls how the runner appears in UI and how KRunner treats its results (unique/weak ranking behavior).
- **Risks:** Metadata/schema key mistakes can cause plugin load issues or degraded ranking/UX; large translation set increases maintenance overhead.
- **Study notes:** Functional identity is “Command Line” / “Executes shell commands”; default-enabled means it participates unless policy disables execution.

### [sources/desktop/plasma-workspace/runners/shell/shellrunner.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/runners/shell/shellrunner.cpp)
- **Purpose:** Core runner logic: match shell-like queries and execute commands.
- **Important symbols/configuration:**  
`K_PLUGIN_CLASS_WITH_JSON(ShellRunner, "plasma-runner-shell.json")`; authorization gates `KAuthorized::authorize("run_command")` and `KAuthorized::SHELL_ACCESS`; syntax hint `:q:`; action id `run-in-terminal`; parser `parseShellCommand`.
- **Dependencies:** KRunner APIs, KShell parsing/joining, `QStandardPaths::findExecutable`, `KIO::CommandLauncherJob`, `KTerminalLauncherJob`, `KNotificationJobUiDelegate`, Qt process/env utilities.
- **Integration role:** Bridges KRunner query lifecycle (`match`/`run`) to actual command launching with optional terminal action and environment-prefix handling.
- **Risks:**  
Environment assignment detection is broad (`^.+\=.+$`) and allows malformed names; default run path uses `context.query()` while terminal action uses parsed command/env from match data, so execution paths are not perfectly symmetric; parser uses `split.indexOf(entry)` which can mis-handle repeated tokens when computing argument tail.
- **Study notes:** Parser accepts leading env assignments until first resolvable executable; non-matching token before executable aborts match.

### [sources/desktop/plasma-workspace/runners/shell/shellrunner.h](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/runners/shell/shellrunner.h)
- **Purpose:** Declares `ShellRunner` class contract for KRunner plugin implementation.
- **Important symbols/configuration:**  
Overrides `match` and `run`; private helper `parseShellCommand`; immutable members `m_actionList`, `m_matchIcon`.
- **Dependencies:** `KRunner::AbstractRunner`, `KRunner::Action`, Qt `QIcon`, C++ `std::optional`.
- **Integration role:** Defines runner’s externally-invoked hooks and encapsulated parsing state.
- **Risks:** Minimal at header level; behavior risks are in corresponding `.cpp`.
- **Study notes:** Small API surface indicates behavior is intentionally centralized in parser + launch logic.

