# Research: sources/desktop/plasma-workspace/po/sl/plasma_applet_org.kde.plasma.manageinputmethod.po

Source group: `group-013002-7ba61737f4fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/sl/plasma_applet_org.kde.plasma.lock_logout.po`
- **Purpose:** Slovenian localization for the Lock/Logout applet UI and action labels/tooltips.
- **Important symbols/config:** `data.js` actions (`Lock`, `Switch user…`, `Shut down`, `Restart`, `Log out`, `Sleep`, `Hibernate`), `ConfigGeneral.qml` (`Unavailable`), `config.qml` (`General`), Slovenian plural rule (`nplurals=4`).
- **Dependencies:** Plasma applet QML/JS action definitions; KDE i18n (`kde-format`, `msgctxt`).
- **Integration role:** Supplies end-user text for session/power commands in panel/menu surfaces.
- **Risks:** Includes many obsolete (`#~`) entries; possible drift between active source strings and translation history.
- **Study notes:** Compare with current lock/logout QML/JS to confirm no missing new strings.

## `sources/desktop/plasma-workspace/po/sl/plasma_applet_org.kde.plasma.manageinputmethod.po`
- **Purpose:** Localization for virtual keyboard management applet.
- **Important symbols/config:** `qml/main.qml` strings for states (`unavailable`, `disabled`, `visible`) and actions (`Configure Virtual Keyboards...`, `Show Virtual Keyboard`).
- **Dependencies:** Plasma QML UI and virtual keyboard subsystem state exposure.
- **Integration role:** User-facing status/action text for input-method tray applet.
- **Risks:** State wording must match backend semantics precisely; one obsolete entry indicates UI state model changed.
- **Study notes:** Verify whether “enabled” state was intentionally removed upstream.

## `sources/desktop/plasma-workspace/po/sl/plasma_applet_org.kde.plasma.mediacontroller.po`
- **Purpose:** Slovenian strings for media controller applet compact/expanded UI.
- **Important symbols/config:** Playback controls (`Play/Pause/Next/Previous/Stop/Quit`), rate UI (`%1x`, `Playback rate`), modes (`Shuffle`, `Repeat`), no-media fallbacks.
- **Dependencies:** QML files (`ExpandedRepresentation.qml`, `main.qml`, `AlbumArtStackView.qml`), MPRIS/player integration.
- **Integration role:** Text layer for media control interactions in Plasma panel/popup.
- **Risks:** Dynamic tooltip interpolation (`%1`, `%2`) and action contexts must remain consistent to avoid mistranslation.
- **Study notes:** Check string-context fidelity (`@action`, `@info:tooltip`) when reviewing translation quality.

## `sources/desktop/plasma-workspace/po/sl/plasma_applet_org.kde.plasma.notifications.po`
- **Purpose:** Major localization file for Notifications applet and job progress UI.
- **Important symbols/config:** Notification actions (`Reply`, `Configure`, `Close`), relative time/plural forms, job metrics (`%2 of %1`, `%1/s`), DND durations/states, global shortcuts labels.
- **Dependencies:** QML components, C++ helpers (`fileinfo.cpp`, `filemenu.cpp`, `globalshortcuts.cpp`), notification service backend.
- **Integration role:** Core text for notification center, file-transfer jobs, history, DND mode, and OSD labels.
- **Risks:** High complexity in plurals and placeholders; many legacy strings suggest frequent feature churn and potential stale translations.
- **Study notes:** Prioritize checks on pluralized countdown/job strings and DND condition messages.

## `sources/desktop/plasma-workspace/po/sl/plasma_applet_org.kde.plasma.systemmonitor.po`
- **Purpose:** Localization for the System Monitor plasmoid.
- **Important symbols/config:** Config tabs (`Appearance`, `%1 Details`, `Sensors Details`), action (`Open System Monitor…`), title and sensor-value format (`%1: %2`).
- **Dependencies:** QML package config and UI.
- **Integration role:** Provides minimal display/config text for embedded monitor widget.
- **Risks:** Small file but old PO revision vs newer POT suggests untranslated additions may exist elsewhere.
- **Study notes:** Audit whether new sensor-related strings were added after 2023 revision.

## `sources/desktop/plasma-workspace/po/sl/plasma_applet_org.kde.plasma.systemtray.po`
- **Purpose:** Localization for System Tray applet behavior and settings UI.
- **Important symbols/config:** Visibility modes (`Show when relevant`, `Always show`, `Show only in popup`, `Never show`), icon sizing/spacing/direction controls, risk-warning usage tips.
- **Dependencies:** QML config/expanded representations, tray entry models.
- **Integration role:** Text for configuring tray entries and panel behavior, plus runtime tray popup actions.
- **Risks:** Warning text is policy-sensitive; translation must preserve liability/risk nuance.
- **Study notes:** Validate long `kde-kuit-format` tips for markup correctness (`<application>`, `<nl/>`).

## `sources/desktop/plasma-workspace/po/sl/plasma_containmentactions_applauncher.po`
- **Purpose:** Localization for containment action plugin that launches applications.
- **Important symbols/config:** `config.ui` option `Show applications by name`; plugin config title in `launch.cpp`.
- **Dependencies:** Plasma containment actions framework; Qt UI (`config.ui`).
- **Integration role:** Provides labels for desktop/panel mouse-action plugin settings.
- **Risks:** Sparse string set; old PO revision indicates potential stale coverage.
- **Study notes:** Confirm whether trigger/action naming changed in Plasma 6 cycle.

## `sources/desktop/plasma-workspace/po/sl/plasma_containmentactions_contextmenu.po`
- **Purpose:** Localization for desktop/context-menu containment action plugin.
- **Important symbols/config:** Actions (`Show KRunner`, `Open Terminal`, `Lock Screen`, `Show Logout Screen`, `Display Configuration`), menu placeholders (`[Other Actions]`, `[Separator]`).
- **Dependencies:** `menu.cpp`, Plasma containment action infrastructure.
- **Integration role:** Text for right-click desktop/panel contextual menu actions.
- **Risks:** Placeholder-style entries (`[Separator]`) are structural and must not be semantically altered.
- **Study notes:** Review legacy removed entries for changed UX labels (“Run Command...” etc.).

## `sources/desktop/plasma-workspace/po/sl/plasma_containmentactions_switchwindow.po`
- **Purpose:** Localization for window-switch containment action plugin.
- **Important symbols/config:** `config.ui` modes (flat list, submenu per desktop, current desktop only), runtime labels (`Windows`, `All Desktops`), config title.
- **Dependencies:** `switch.cpp`, Qt UI config.
- **Integration role:** Controls display mode labels for window switching from containment actions.
- **Risks:** Very old revision (2014) with new POT date implies probable untranslated/new strings risk.
- **Study notes:** High-priority refresh candidate.

## `sources/desktop/plasma-workspace/po/sl/plasma_interactiveconsole.po`
- **Purpose:** Localization for Plasma interactive scripting console.
- **Important symbols/config:** Toolbar/actions (`Execute`, `Plasma`, `KWin`, `Templates`, `Load`, `Use`), panes (`Editor`, `Output`), file dialogs and runtime status.
- **Dependencies:** `interactiveconsole.cpp`; scripting backends for Plasma/KWin.
- **Integration role:** UI strings for developer/admin scripting tool inside Plasma workspace.
- **Risks:** Mixed untranslated English terms (`Output`) may reduce UX consistency.
- **Study notes:** Verify consistency with same strings duplicated in other PO files (plasmashell/plasmashellprivateplugin obsolete blocks).

## `sources/desktop/plasma-workspace/po/sl/plasma_lookandfeel_org.kde.lookandfeel.po`
- **Purpose:** Localization for look-and-feel package screens, especially logout/shutdown/splash UX.
- **Important symbols/config:** Countdown/pluralized reboot/shutdown/logout messages, update-install variants, firmware/bootloader reboot targets, action buttons (`Restart Now`, `Shut Down Now`, etc.).
- **Dependencies:** `contents/logout/Logout.qml`, `contents/splash/Splash.qml`; session/power management.
- **Integration role:** Critical textual layer in high-visibility lock/logout/splash flows.
- **Risks:** Safety-critical messaging (other users logged in, firmware boot target) must remain unambiguous.
- **Study notes:** Check plural rules and `%1` substitutions carefully in countdown and user-count warnings.

## `sources/desktop/plasma-workspace/po/sl/plasma_runner_appstream.po`
- **Purpose:** Localization for KRunner AppStream runner (non-installed software discovery).
- **Important symbols/config:** Query description (`:q:`), action label (`Get %1…`).
- **Dependencies:** `appstreamrunner.cpp`; AppStream metadata/provider.
- **Integration role:** Search result/action text for installable components in KRunner.
- **Risks:** Old PO revision may miss newer discovery wording or actions.
- **Study notes:** Confirm whether runner now supports additional verbs (install/open store).

## `sources/desktop/plasma-workspace/po/sl/plasma_runner_baloosearch.po`
- **Purpose:** Localization for file/content search runner backed by Baloo.
- **Important symbols/config:** Runner name (`File Search`), result actions (`Open Containing Folder`), category labels (`Audio`, `Images`, `Documents`, etc.).
- **Dependencies:** `baloosearchrunner.cpp`; Baloo indexing/search services.
- **Integration role:** Human-readable result grouping and actions in KRunner file search.
- **Risks:** Category naming consistency impacts discoverability.
- **Study notes:** Compare taxonomy with current Baloo MIME grouping to detect drift.

## `sources/desktop/plasma-workspace/po/sl/plasma_runner_bookmarksrunner.po`
- **Purpose:** Localization for browser bookmarks runner.
- **Important symbols/config:** Query help, command keyword (`bookmarks`), list-all action label.
- **Dependencies:** `bookmarksrunner.cpp`; bookmark sources (browser/Konqueror).
- **Integration role:** Enables bookmark search/list commands in KRunner.
- **Risks:** Very old translation baseline may mismatch modern bookmark providers.
- **Study notes:** Verify whether keyword localization strategy still matches runner trigger behavior.

## `sources/desktop/plasma-workspace/po/sl/plasma_runner_calculatorrunner.po`
- **Purpose:** Localization for calculator runner.
- **Important symbols/config:** Action (`Copy to Clipboard`), parser capability help (operators/functions), result qualifier (`Approximation`).
- **Dependencies:** `calculatorrunner.cpp`; math parsing/evaluation backend.
- **Integration role:** User guidance and action labeling for inline calculations in KRunner.
- **Risks:** Help text implies supported syntax; if backend changes, docs string may become inaccurate.
- **Study notes:** Recheck advertised operator set against current evaluator.

## `sources/desktop/plasma-workspace/po/sl/plasma_runner_kill.po`
- **Purpose:** Localization for process termination runner.
- **Important symbols/config:** Signal actions (`SIGTERM`, `SIGKILL`), trigger word (`kill`), process metadata (`Process ID: %1`), config options (`Sort by`, CPU usage modes).
- **Dependencies:** `killrunner.cpp`, `killrunner_config.cpp`, `killrunner_config.ui`; process listing/control.
- **Integration role:** Exposes safe/force kill actions in KRunner with optional trigger gating.
- **Risks:** Destructive functionality; translation must clearly distinguish terminate vs kill.
- **Study notes:** Verify config tooltip phrasing (“not sure this will take effect”) for clarity.

## `sources/desktop/plasma-workspace/po/sl/plasma_runner_locations.po`
- **Purpose:** Localization for generic locations/URI runner.
- **Important symbols/config:** Query description includes local files, network locations, internet sites; actions (`Open %1`, `Launch with %1`, `Go to %1`, `Send email to %1`).
- **Dependencies:** `locationrunner.cpp`; URI detection and preferred app resolution.
- **Integration role:** Converts typed paths/URIs/emails into runnable KRunner actions.
- **Risks:** Action verb choice must map correctly to URI scheme handling.
- **Study notes:** Old PO revision suggests validating newer protocol/action strings.

## `sources/desktop/plasma-workspace/po/sl/plasma_runner_placesrunner.po`
- **Purpose:** Localization for file-manager “Places” runner.
- **Important symbols/config:** Keyword `places`; list-all and match-query descriptions.
- **Dependencies:** `placesrunner.cpp`; KDE Places model.
- **Integration role:** Quick navigation to bookmarked locations via KRunner.
- **Risks:** Minimal strings, but stale revision may hide missing modern variants.
- **Study notes:** Confirm whether multiple trigger keywords are now supported.

## `sources/desktop/plasma-workspace/po/sl/plasma_runner_recentdocuments.po`
- **Purpose:** Localization for recent documents runner.
- **Important symbols/config:** Query help and action `Open Containing Folder`.
- **Dependencies:** `recentdocuments.cpp`; recent-document history source.
- **Integration role:** KRunner lookup for recently used documents.
- **Risks:** Old PO may miss labels for privacy/clearing features if added later.
- **Study notes:** Check for runner changes in Plasma 6 around activity-aware recents.

## `sources/desktop/plasma-workspace/po/sl/plasma_runner_services.po`
- **Purpose:** Localization for application/service runner.
- **Important symbols/config:** Search description by app name/description; jump-list display format `%1 - %2`.
- **Dependencies:** `servicerunner.cpp`; desktop entry/service discovery.
- **Integration role:** Main app-launch search text in KRunner.
- **Risks:** Formatting string must preserve action-app pairing for clarity.
- **Study notes:** Confirm deprecated categories (obsolete strings) are intentionally removed.

## `sources/desktop/plasma-workspace/po/sl/plasma_runner_sessions.po`
- **Purpose:** Localization for session-management runner commands.
- **Important symbols/config:** Trigger keyword sets for logout/shutdown/restart/lock/save/switch-user; command labels and descriptions.
- **Dependencies:** `sessionrunner.cpp`; session/power control backends.
- **Integration role:** Natural-language command mapping for session operations in KRunner.
- **Risks:** Keyword localization directly affects command discoverability and accidental invocation.
- **Study notes:** Validate localized trigger terms for ambiguity and consistency with session-shortcuts module.

## `sources/desktop/plasma-workspace/po/sl/plasma_runner_shell.po`
- **Purpose:** Localization for shell command runner.
- **Important symbols/config:** Action (`Run in Terminal Window`), capability description (common shell syntax), result action (`Run %1`).
- **Dependencies:** `shellrunner.cpp`; command lookup/execution and terminal launcher.
- **Integration role:** Enables direct command execution from KRunner.
- **Risks:** Security/safety expectations depend on clear action wording; very old translation.
- **Study notes:** Re-check if privilege/run-as options were removed intentionally (present only in obsolete strings).

## `sources/desktop/plasma-workspace/po/sl/plasma_runner_webshortcuts.po`
- **Purpose:** Localization for web-shortcuts runner (including bang syntax).
- **Important symbols/config:** Search template `Search %1 for %2`, provider description, private/incognito search variants.
- **Dependencies:** `webshortcutrunner.cpp`; web shortcuts provider list and browser integration.
- **Integration role:** Query routing to web engines from KRunner.
- **Risks:** Different browser capabilities (private/incognito wording) must remain distinct.
- **Study notes:** Check current DuckDuckGo bang behavior against help text.

## `sources/desktop/plasma-workspace/po/sl/plasma_wallpaper_org.kde.color.po`
- **Purpose:** Localization for solid-color wallpaper plugin config.
- **Important symbols/config:** `Color:` and `Select Background Color`.
- **Dependencies:** `contents/ui/config.qml`.
- **Integration role:** Basic UI text for choosing plain background wallpaper.
- **Risks:** Very small surface; low risk except stale terminology.
- **Study notes:** Keep consistent with same color-picker strings in image wallpaper plugin.

## `sources/desktop/plasma-workspace/po/sl/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Extensive localization for image/slideshow wallpaper plugin and CLI/tooling.
- **Important symbols/config:** Positioning modes, dynamic wallpaper switching policy, slideshow order/intervals, folder/image management actions, CLI tool messages (`plasma-apply-wallpaperimage.cpp`) including validation/errors.
- **Dependencies:** Multiple QML modules, image backend plugin, file item action plugin, CLI tool.
- **Integration role:** End-to-end text for wallpaper selection, slideshow configuration, and context-menu/CLI wallpaper application.
- **Risks:** Large placeholder-heavy file; error/help strings must stay exact to avoid user confusion in CLI and file-manager actions.
- **Study notes:** Review markup and escaped symbols; verify fill-mode names align with actual accepted backend enums.

## `sources/desktop/plasma-workspace/po/sl/plasmashell.po`
- **Purpose:** Core plasmashell localization (desktop UI, startup flags/errors, OSD messages, panel/desktops actions).
- **Important symbols/config:** Version banner strings, crash/startup/OpenGL failure messages, edit mode toggles, shell CLI options, OSD states (audio/network/bluetooth/touchpad/power profiles), panel warnings.
- **Dependencies:** Core C++ modules (`desktopview.cpp`, `main.cpp`, `osd.cpp`, `panelview.cpp`, `shellcorona.cpp`, etc.).
- **Integration role:** Primary text layer for shell runtime UX, diagnostics, and global actions.
- **Risks:** Contains potentially outdated hardcoded version-specific labels (`KDE Plasma 6.0 ...`) and high-impact error messaging.
- **Study notes:** Focus on OSD brevity contexts (“keep short”) and startup failure wording accuracy.

## `sources/desktop/plasma-workspace/po/sl/plasmashellprivateplugin.po`
- **Purpose:** Localization for internal plasmashell plugin components (calendar, widget explorer, sessions private, timezone selector, battery naming).
- **Important symbols/config:** Calendar navigation/events labels; screen lock KConfig labels (`kscreenlockersettings.kcfg`); widget compatibility warnings; widget category taxonomy; timezone selector controls.
- **Dependencies:** Mixed QML/C++ private plugin components and config schema.
- **Integration role:** Supports internal shell widgets/settings UIs not exposed as standalone apps.
- **Risks:** Broad scope with many subsystems; compatibility warning strings must remain precise.
- **Study notes:** Good source to map internal model/view boundaries (calendar, explorer, timezone) for architecture study.

## `sources/desktop/plasma-workspace/po/sl/plasmawindowed.po`
- **Purpose:** Localization for `plasmawindowed` runtime (running plasmoids in standalone windows).
- **Important symbols/config:** App name, CLI options (QML debugger, shell plugin, keep alive in notification area, applet args), window close action.
- **Dependencies:** `main.cpp`, `plasmawindowedcorona.cpp`, `plasmawindowedview.cpp`.
- **Integration role:** Bridges plasmoids into windowed mode outside standard panel/desktop containment.
- **Risks:** Older translation may lag evolving CLI semantics.
- **Study notes:** Compare command-line option phrasing with `plasmashell` for consistency.

## `sources/desktop/plasma-workspace/po/sl/session-shortcuts-kded.po`
- **Purpose:** Localization for session-management global shortcut daemon module.
- **Important symbols/config:** Shortcut action labels (`Show Logout Screen`, `Log Out`, `Shut Down`, `Reboot`, plus no-confirmation variants).
- **Dependencies:** `main.cpp` for KDED module; session control backend.
- **Integration role:** Names presented in shortcut settings and action dispatch.
- **Risks:** “Without confirmation” actions are high-impact; wording must clearly indicate bypass behavior.
- **Study notes:** Cross-check terminology with `plasma_runner_sessions.po` to avoid inconsistent verbs.

## `sources/desktop/plasma-workspace/po/sl/soliduiserver.po`
- **Purpose:** Localization for Solid UI server authentication prompt.
- **Important symbols/config:** Password-required device access message (`'%1' needs a password...`).
- **Dependencies:** `soliduiserver.cpp`; Solid hardware/device access layer.
- **Integration role:** User prompt text when mounting/accessing protected devices/resources.
- **Risks:** Security prompt clarity is critical; mistranslation can cause unsafe user decisions.
- **Study notes:** Minimal active string set; obsolete auto-action strings indicate older device-notification UX was removed.

