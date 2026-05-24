# Research: sources/desktop/plasma-workspace/po/kn/plasma_applet_org.kde.plasma.devicenotifier.po

Source group: `group-012882-7e38cb0bd249`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/po/kn/klipper.po`
- **Purpose:** Kannada localization for Klipper (clipboard manager), covering config dialogs, QML UI, action system, history, and tooltips.
- **Important symbols/config:** Header has `POT-Creation-Date: 2026-05-22`, very old `PO-Revision-Date: 2010`; many `#, fuzzy` markers; plural handling via `Plural-Forms: nplurals=2; plural=n != 1;`; many context-sensitive strings (`msgctxt`, `@info`, `@action`).
- **Dependencies/integration role:** Maps to `configdialog.cpp`, `editactiondialog.cpp`, `historymodel.cpp`, `klipper.kcfg`, and multiple QML files; directly affects Plasma clipboard UX text and action hints.
- **Risks/study notes:** High drift risk (new strings untranslated, old wording retained under fuzzy); placeholder-heavy text (`%1`, `%v`, HTML/KUIT tags) needs strict preservation; long explanatory tooltips currently missing translations can degrade Kannada UX consistency.

### FILE: `sources/desktop/plasma-workspace/po/kn/krdb.po`
- **Purpose:** Kannada localization for `krdb` text emitted into generated config comments (GTK/Plasma color override notes).
- **Important symbols/config:** Very small catalog; one active message at `krdb.cpp:262`; old fuzzy-obsolete block shows prior longer guidance text.
- **Dependencies/integration role:** Used when Plasma writes theme/config bridge files; user-facing mostly as comments in generated config artifacts.
- **Risks/study notes:** Minimal functional risk, but untranslated active string leaves mixed-language generated files; obsolete block indicates historical behavior changes worth checking against current `krdb.cpp`.

### FILE: `sources/desktop/plasma-workspace/po/kn/ksmserver.po`
- **Purpose:** Kannada localization for Plasma session manager (logout, startup failure messages, session resource exhaustion notices).
- **Important symbols/config:** Includes CLI descriptions/options from `main.cpp`, runtime notifications from `server.cpp`, and status strings from `logout.cpp`.
- **Dependencies/integration role:** Tied to KSMServer startup and shutdown flows; affects critical session lifecycle prompts and error reporting.
- **Risks/study notes:** Several new strings are untranslated (`msgstr ""`), especially startup/access errors and modern notification texts; this can leave fallback English during high-stakes session failures.

### FILE: `sources/desktop/plasma-workspace/po/kn/libkworkspace.po`
- **Purpose:** Kannada localization for workspace library display/session labeling (`kdisplaymanager.cpp`).
- **Important symbols/config:** Context-heavy labels like `"%1: TTY login"`, `"X login on %1"`, session/location composition strings.
- **Dependencies/integration role:** Feeds user/session listings in display manager/session tools.
- **Risks/study notes:** Some entries are fuzzy or untranslated; punctuation/ellipsis context changed (`user: …`) and must match source semantics to avoid confusing session origin labels.

### FILE: `sources/desktop/plasma-workspace/po/kn/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Kannada localization for Analog Clock applet configuration and tooltip text.
- **Important symbols/config:** QML-bound strings from `config.qml`, `configGeneral.qml`, `main.qml`; includes appearance toggles and dynamic tooltip with `%1/%2`.
- **Dependencies/integration role:** Impacts panel/widget settings UI and hover information.
- **Risks/study notes:** Old translation date vs newer POT; a few strings still untranslated, so mixed UI language likely in config pages/tooltips.

### FILE: `sources/desktop/plasma-workspace/po/kn/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Kannada localization for Device Notifier applet (mount/eject/repair/status/error messaging).
- **Important symbols/config:** Broad coverage across C++ actions (`mount`, `check`, `messageinfo`) and QML device states (`Checking…`, `Removing…`, free-space status); pluralized blocking-app messages.
- **Dependencies/integration role:** Integrates with Solid/UDisks policy and device workflow UI; user-facing during removable media operations.
- **Risks/study notes:** Many security/authorization and error strings are fuzzy/untranslated; placeholder/plural correctness is critical (`%1`, `%2`, list separator), otherwise device-failure guidance becomes unclear.

### FILE: `sources/desktop/plasma-workspace/po/kn/plasma_applet_org.kde.plasma.lock_logout.po`
- **Purpose:** Kannada localization for Lock/Logout applet actions (lock, switch user, shutdown, restart, sleep, hibernate).
- **Important symbols/config:** Action labels/descriptions in `data.js`, config labels in QML; includes tooltip context for logout screen.
- **Dependencies/integration role:** Drives launcher/action names shown in panel widget and related config UI.
- **Risks/study notes:** Several modern strings are untranslated while legacy obsolete strings remain; action wording consistency matters because these are safety-critical power/session commands.

### FILE: `sources/desktop/plasma-workspace/po/kn/plasma_containmentactions_contextmenu.po`
- **Purpose:** Kannada localization for desktop/panel context menu containment actions.
- **Important symbols/config:** Menu actions from `menu.cpp` (`Show KRunner`, `Open Terminal`, `Lock Screen`, `Display Configuration`), plugin config labels, special pseudo-items (`[Separator]`, `[Other Actions]`).
- **Dependencies/integration role:** Appears in Plasma containment right-click menus and plugin configuration.
- **Risks/study notes:** Mix of translated and untranslated core actions; context tags (`plasma_containmentactions_contextmenu`) should be preserved to avoid collisions with similarly named global strings.

### FILE: `sources/desktop/plasma-workspace/po/kn/plasma_containmentactions_switchwindow.po`
- **Purpose:** Kannada localization for “switch window” containment action and its config UI.
- **Important symbols/config:** `config.ui` radio options for listing windows by desktop scope; runtime labels in `switch.cpp` (`Windows`, `All Desktops`).
- **Dependencies/integration role:** Controls how window switch menus are presented from containment actions.
- **Risks/study notes:** Mostly translated but some fuzzy flags remain; ensure scope labels remain semantically distinct (all desktops vs current desktop vs submenu-per-desktop).

### FILE: `sources/desktop/plasma-workspace/po/kn/plasma_runner_bookmarksrunner.po`
- **Purpose:** Kannada localization for KRunner bookmarks plugin query/help text.
- **Important symbols/config:** Trigger/help strings like `"bookmarks"` and description of `:q:` matching behavior.
- **Dependencies/integration role:** Used by KRunner plugin metadata and result category commands.
- **Risks/study notes:** Duplicate keyword context entries exist; verify both contexts remain intentionally identical and still align with current runner behavior.

### FILE: `sources/desktop/plasma-workspace/po/kn/plasma_runner_calculatorrunner.po`
- **Purpose:** Kannada localization for calculator runner prompts/actions.
- **Important symbols/config:** `"Copy to Clipboard"`, expression capability description (includes `!` and `^`), approximation label context.
- **Dependencies/integration role:** KRunner math evaluation UI text and result actions.
- **Risks/study notes:** Core help text updated in source but may be outdated in translation; fuzzy state can misdocument supported operators.

### FILE: `sources/desktop/plasma-workspace/po/kn/plasma_runner_kill.po`
- **Purpose:** Kannada localization for process-kill runner and its config UI.
- **Important symbols/config:** Signals (`SIGTERM`, `SIGKILL`), trigger word (`kill`), sort options (`CPU usage`), termination result labels (`Process ID: %1`).
- **Dependencies/integration role:** Used by KRunner process management and plugin settings dialog (`killrunner_config.ui`).
- **Risks/study notes:** Potentially dangerous action domain; untranslated or unclear strings increase misuse risk. Verify consistency between trigger-word config text and runtime behavior.

### FILE: `sources/desktop/plasma-workspace/po/kn/plasma_runner_locations.po`
- **Purpose:** Kannada localization for runner that resolves files, directories, URLs, and email destinations.
- **Important symbols/config:** Query description and action verbs (`Open %1`, `Launch with %1`, `Go to %1`, `Send email to %1`).
- **Dependencies/integration role:** KRunner location matching and action list generation.
- **Risks/study notes:** Description string currently untranslated; action wording should clearly distinguish open vs launch-with vs navigate-to.

### FILE: `sources/desktop/plasma-workspace/po/kn/plasma_runner_placesrunner.po`
- **Purpose:** Kannada localization for places runner (file manager locations).
- **Important symbols/config:** Keyword `"places"` and two descriptions (list all / find matching `:q:`).
- **Dependencies/integration role:** KRunner integration with file-manager “Places” model.
- **Risks/study notes:** Small, mostly stable catalog; check that keyword translation strategy (translated vs literal command token) matches KRunner search expectations for Kannada users.

### FILE: `sources/desktop/plasma-workspace/po/kn/plasma_runner_recentdocuments.po`
- **Purpose:** Kannada localization for recent documents runner.
- **Important symbols/config:** `"Open Containing Folder"` action and query description for recently used documents.
- **Dependencies/integration role:** KRunner result actions for recent files.
- **Risks/study notes:** Both active strings are untranslated, so plugin likely appears English-only despite Kannada environment.

### FILE: `sources/desktop/plasma-workspace/po/kn/plasma_runner_services.po`
- **Purpose:** Kannada localization for application/service runner.
- **Important symbols/config:** Jump-list formatted result `"%1 - %2"` and general search description for app name/description matching.
- **Dependencies/integration role:** KRunner app discovery and jump-list action presentation.
- **Risks/study notes:** Formatting token order in `"%1 - %2"` is UI-critical; ensure translators do not break semantic mapping of action vs application.

### FILE: `sources/desktop/plasma-workspace/po/kn/plasma_runner_sessions.po`
- **Purpose:** Kannada localization for session-control runner (logout, shutdown, restart, lock, save session, switch user).
- **Important symbols/config:** Keyword synonym lists in `msgctxt` semicolon format (no whitespace constraint), command labels and descriptions.
- **Dependencies/integration role:** KRunner command triggers for session management actions.
- **Risks/study notes:** Keyword strings are behavior-sensitive; mistranslation can break discoverability. Several entries fuzzy/untranslated, and command naming consistency (Log Out vs Logout, Shut Down vs Shutdown) should be normalized.

### FILE: `sources/desktop/plasma-workspace/po/kn/plasma_runner_shell.po`
- **Purpose:** Kannada localization for shell command runner.
- **Important symbols/config:** `"Run in Terminal Window"`, command matching description using shell syntax, `"Run %1"`.
- **Dependencies/integration role:** KRunner execution path for shell commands and result actions.
- **Risks/study notes:** Help/description untranslated; could reduce clarity around potentially unsafe command execution from launcher.

### FILE: `sources/desktop/plasma-workspace/po/kn/plasma_runner_webshortcuts.po`
- **Purpose:** Kannada localization for web shortcuts runner (including DuckDuckGo bang syntax and private/incognito options).
- **Important symbols/config:** Search template `"Search %1 for %2"`, query description (`:q:`), mode-specific actions (`private`/`incognito` window).
- **Dependencies/integration role:** KRunner web search dispatch via configured web shortcuts.
- **Risks/study notes:** New feature strings (bang syntax/private search) are untranslated; user may miss privacy-mode actions. Placeholder ordering must remain intact.

### FILE: `sources/desktop/plasma-workspace/po/kn/soliduiserver.po`
- **Purpose:** Kannada localization for Solid UI server prompts, especially password-required device access.
- **Important symbols/config:** Single active message with `%1` device label.
- **Dependencies/integration role:** Appears in storage/device authentication flows managed by Solid UI services.
- **Risks/study notes:** Very small file but high UX impact during auth prompts; translator metadata is incomplete (blank translator), suggesting maintenance gap.

