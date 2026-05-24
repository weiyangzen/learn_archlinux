# Research: sources/desktop/plasma-workspace/po/sr@latin/plasma_applet_org.kde.plasma.mediacontroller.po

Source group: `group-013027-ea1149bc9ba1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/po/sr@latin/plasma_applet_org.kde.plasma.digitalclock.po`
- **Purpose:** Serbian Latin localization for the Digital Clock plasmoid (clock, calendar, time zones, tooltip, clipboard, no-timezone warnings).
- **Important symbols/config:** Standard PO header (`Language: sr@latin`, `Plural-Forms: nplurals=4 ...`), many `msgctxt` UI-role hints (`@action:button`, `@label:listbox`), plural entries for hour offsets, many `#, fuzzy` and empty `msgstr`.
- **Dependencies & integration role:** Bound to QML/C++ sources (`CalendarView.qml`, `configAppearance.qml`, `plugin/timezonemodel.cpp`, etc.); consumed by KDE i18n runtime to render localized UI text.
- **Risks:** High staleness (`PO-Revision-Date: 2016`) vs recent POT (2026); untranslated/fuzzy strings may cause English fallback and inconsistent terminology.
- **Study notes:** Verify placeholder/grammar correctness (`%1`, `%1:%2`), timezone terminology consistency, and modernized ellipsis/button label style.

### FILE: `sources/desktop/plasma-workspace/po/sr@latin/plasma_applet_org.kde.plasma.icon.po`
- **Purpose:** Localization for Icon plasmoid actions/errors (create widget folder, copy desktop file, open containing folder, properties).
- **Important symbols/config:** Small string set from `iconapplet.cpp` and `qml/main.qml`; mostly translated.
- **Dependencies & integration role:** Tied to file-management actions inside icon applet backend/frontend.
- **Risks:** Old revision (2017) may miss new wording conventions; error message quality is important for diagnostics.
- **Study notes:** Check `%1/%2` path placeholder fidelity and consistency of “Properties” translation across Plasma.

### FILE: `sources/desktop/plasma-workspace/po/sr@latin/plasma_applet_org.kde.plasma.lock_logout.po`
- **Purpose:** Localization for lock/logout applet and session-power actions.
- **Important symbols/config:** Strings in `data.js`, `ConfigGeneral.qml`; includes lock/switch user/shutdown/restart/logout/sleep/hibernate labels and tooltips.
- **Dependencies & integration role:** Integrates with session management UI, power actions, and logout screen entry points.
- **Risks:** Several untranslated/fuzzy entries; action wording ambiguity can affect user trust for destructive operations.
- **Study notes:** Prioritize consistent verbs for shutdown/restart/logout; verify tooltip text matches actual behavior.

### FILE: `sources/desktop/plasma-workspace/po/sr@latin/plasma_applet_org.kde.plasma.mediacontroller.po`
- **Purpose:** Localization for media controller plasmoid (playback controls, rate, shuffle/repeat, tooltips, player selection).
- **Important symbols/config:** QML-heavy references (`ExpandedRepresentation.qml`, `main.qml`), contexts for action semantics (“Pause”, “Play”, “Next Track”), dynamic tooltip templates.
- **Dependencies & integration role:** Works with MPRIS/player integration and plasmoid compact/expanded representations.
- **Risks:** Untranslated/fuzzy strings in high-visibility controls; tooltip placeholders `%1/%2` must remain accurate.
- **Study notes:** Review consistency of playback terminology (track/song/player) and plural/format behavior around rate/time.

### FILE: `sources/desktop/plasma-workspace/po/sr@latin/plasma_applet_org.kde.plasma.notifications.po`
- **Purpose:** Localization for Notifications plasmoid, including job progress, DND modes, quick actions, and global shortcut feedback.
- **Important symbols/config:** Large, context-rich set across QML + C++ (`HeadingButtons.qml`, `JobDetails.qml`, `globalshortcuts.cpp`, etc.), many plural forms (`%1 ...`), many fuzzy/untranslated strings.
- **Dependencies & integration role:** Core desktop notification UX; also file-job integration, context menus, and OSD-like status text.
- **Risks:** Stale translation can break clarity in critical status messages (remaining time, failed/finished jobs, DND state); placeholder order (`%2 of %1`) must match locale grammar.
- **Study notes:** Audit all plurals and short-status wording; ensure consistency for “history”, “active/unread”, and “clear” actions.

### FILE: `sources/desktop/plasma-workspace/po/sr@latin/plasma_applet_org.kde.plasma.systemtray.po`
- **Purpose:** Localization for System Tray UI/configuration and hidden-items popup behavior.
- **Important symbols/config:** Config options for visibility modes, icon size/spacing/direction, cautionary usage tips, category headings.
- **Dependencies & integration role:** Bridges tray host UI with app entries and built-in applets (clipboard/notifications warnings).
- **Risks:** Safety warnings are long and currently untranslated; mis-translation can lead to user misconfiguration or misplaced bug reports.
- **Study notes:** Preserve nuance in warning text (“at your own risk”), and align “show when relevant/always/popup/disabled” semantics.

### FILE: `sources/desktop/plasma-workspace/po/sr@latin/plasma_containmentactions_applauncher.po`
- **Purpose:** Localization for app-launcher containment action plugin and its config.
- **Important symbols/config:** Minimal set from `config.ui` and `launch.cpp`.
- **Dependencies & integration role:** Used by desktop/panel mouse action plugin configuration.
- **Risks:** Untranslated “Show applications by name”; low volume but directly visible in settings.
- **Study notes:** Confirm plugin naming style matches other “Configure ... Plugin” strings.

### FILE: `sources/desktop/plasma-workspace/po/sr@latin/plasma_containmentactions_contextmenu.po`
- **Purpose:** Localization for desktop contextual-menu containment action plugin.
- **Important symbols/config:** Action entries (KRunner, terminal, lock/logout, display config), plugin config title, special placeholders (`[Other Actions]`, `[Separator]`).
- **Dependencies & integration role:** Populates right-click desktop context actions.
- **Risks:** Fuzzy “Show Logout Screen”; bracketed pseudo-items must stay distinct for config UX.
- **Study notes:** Ensure action verbs are imperative and consistent with system-wide session strings.

### FILE: `sources/desktop/plasma-workspace/po/sr@latin/plasma_containmentactions_switchwindow.po`
- **Purpose:** Localization for window-switch containment action plugin behavior/config.
- **Important symbols/config:** `config.ui` options for list/submenu/current desktop; C++ labels for “Windows” and “All Desktops”.
- **Dependencies & integration role:** Controls how desktop action shows/switches window lists across virtual desktops.
- **Risks:** Mostly translated but old; terminology for desktop/workspace (“površ”) should stay consistent across Plasma 6.
- **Study notes:** Validate noun forms in UI options and virtual-desktop naming consistency.

### FILE: `sources/desktop/plasma-workspace/po/sr@latin/plasma_lookandfeel_org.kde.lookandfeel.po`
- **Purpose:** Localization for look-and-feel package strings, mainly logout/shutdown/restart dialog countdowns and related warnings.
- **Important symbols/config:** Heavy plural countdowns and action labels from `contents/logout/Logout.qml`; many new untranslated entries (updates + restart/shutdown, firmware/bootloader notes).
- **Dependencies & integration role:** Used in lock/logout shell screens and splash branding text.
- **Risks:** High impact: power/session actions with untranslated/fuzzy text can confuse users at critical moments.
- **Study notes:** Prioritize countdown plurals and destructive-action buttons (“Now” variants), plus firmware/bootloader explanatory messages.

### FILE: `sources/desktop/plasma-workspace/po/sr@latin/plasma_runner_baloosearch.po`
- **Purpose:** Localization for KRunner file search runner powered by Baloo.
- **Important symbols/config:** Runner name/labels and media-type categories (`Audio`, `Images`, `Videos`, `Documents`, etc.).
- **Dependencies & integration role:** Appears in KRunner results and actions (“Open Containing Folder”).
- **Risks:** Translator placeholder metadata still default (“Your names/emails”); some category strings fuzzy/untranslated.
- **Study notes:** Normalize category plurality and casing; verify runner title/action consistency with other runners.

### FILE: `sources/desktop/plasma-workspace/po/sr@latin/plasma_runner_bookmarksrunner.po`
- **Purpose:** Localization for KRunner bookmarks runner.
- **Important symbols/config:** Description text, keyword trigger `bookmarks`, list-all command text.
- **Dependencies & integration role:** Integrates browser/Konqueror bookmark sources into KRunner.
- **Risks:** Very old revision (2010); wording quality issues (“koje poklapaju”) indicate outdated grammar.
- **Study notes:** Refresh descriptions to modern Serbian style; ensure trigger keywords remain usable.

### FILE: `sources/desktop/plasma-workspace/po/sr@latin/plasma_runner_calculatorrunner.po`
- **Purpose:** Localization for calculator runner (expression evaluation and clipboard copy).
- **Important symbols/config:** Expression capability text includes operators `+, -, /, *, !, ^`; “Approximation” result marker; “Enter a common math function”.
- **Dependencies & integration role:** KRunner math quick-calc flow.
- **Risks:** Fuzzy long description and untranslated prompt; incorrect math terminology can mislead feature scope.
- **Study notes:** Verify operator list translation precision and keep concise technical phrasing.

### FILE: `sources/desktop/plasma-workspace/po/sr@latin/plasma_runner_kill.po`
- **Purpose:** Localization for process-termination runner and its config UI.
- **Important symbols/config:** Actions `Send SIGTERM/SIGKILL`, trigger word `kill`, sort modes (`CPU usage`, inverted, none), UI labels in `killrunner_config.ui`.
- **Dependencies & integration role:** KRunner administrative action runner; process list and termination.
- **Risks:** Safety-sensitive wording; mistranslation may cause accidental force kill vs graceful terminate confusion.
- **Study notes:** Distinguish “terminate” vs “kill”, and verify PID/context strings are explicit.

### FILE: `sources/desktop/plasma-workspace/po/sr@latin/plasma_runner_locations.po`
- **Purpose:** Localization for location/path runner (files, directories, URLs, email targets).
- **Important symbols/config:** Action templates `Open %1`, `Launch with %1`, `Go to %1`, `Send email to %1`.
- **Dependencies & integration role:** KRunner path/URI dispatch and app association launching.
- **Risks:** Uses advanced Serbian inflection macros in translations; fragile if placeholders or grammar markers are changed incorrectly.
- **Study notes:** Preserve macro syntax exactly; validate locale-specific inflection behavior in runtime.

### FILE: `sources/desktop/plasma-workspace/po/sr@latin/plasma_runner_placesrunner.po`
- **Purpose:** Localization for KRunner “places” runner (file manager locations).
- **Important symbols/config:** Trigger keyword `places`; list/find descriptions.
- **Dependencies & integration role:** Connects KRunner with Dolphin/KIO places model.
- **Risks:** Old translation with awkward phrasing (“koje poklapaju”).
- **Study notes:** Modernize description grammar while keeping trigger compatibility.

### FILE: `sources/desktop/plasma-workspace/po/sr@latin/plasma_runner_recentdocuments.po`
- **Purpose:** Localization for recently used documents runner.
- **Important symbols/config:** Runner description + “Open Containing Folder”.
- **Dependencies & integration role:** Hooks recent-document index into KRunner actions.
- **Risks:** Limited string set, but stale wording can reduce clarity.
- **Study notes:** Harmonize “recent documents” terminology with notifications/file dialogs.

### FILE: `sources/desktop/plasma-workspace/po/sr@latin/plasma_runner_services.po`
- **Purpose:** Localization for service/application search runner.
- **Important symbols/config:** Jump-list result format `%1 - %2`; app search description.
- **Dependencies & integration role:** Core KRunner app discovery, including service actions.
- **Risks:** Minimal but central; delimiter and phrase style should match UI norms.
- **Study notes:** Ensure “name or description match :q:” translation is natural and precise.

### FILE: `sources/desktop/plasma-workspace/po/sr@latin/plasma_runner_sessions.po`
- **Purpose:** Localization for session-control runner commands (logout, shutdown, restart, lock, save session, switch user).
- **Important symbols/config:** Keyword lists split by semicolons (`logout;log out`, `shutdown;...` etc.), command labels and descriptions.
- **Dependencies & integration role:** Ties KRunner textual commands to session manager actions.
- **Risks:** Keywords are functional, not just display text; bad translation can break discoverability/command matching.
- **Study notes:** Preserve delimiter/no-whitespace rule in keyword strings and align action naming with lock/logout applet.

### FILE: `sources/desktop/plasma-workspace/po/sr@latin/plasma_runner_shell.po`
- **Purpose:** Localization for shell command runner.
- **Important symbols/config:** “Run in Terminal Window”, command-matching description, `Run %1`.
- **Dependencies & integration role:** KRunner shell execution path.
- **Risks:** Security/clarity sensitive; users must clearly understand terminal vs direct execution.
- **Study notes:** Keep imperative forms short and unambiguous.

### FILE: `sources/desktop/plasma-workspace/po/sr@latin/plasma_runner_webshortcuts.po`
- **Purpose:** Localization for web shortcuts runner (including DuckDuckGo bang syntax).
- **Important symbols/config:** Template `Search %1 for %2`, private/incognito search options, provider-description string.
- **Dependencies & integration role:** KRunner web search dispatch through configured web shortcuts.
- **Risks:** New strings untranslated; privacy-mode labels vary by browser and must stay generic enough.
- **Study notes:** Check punctuation/quotes and preserve two-placeholder order in search template.

### FILE: `sources/desktop/plasma-workspace/po/sr@latin/plasma_wallpaper_org.kde.color.po`
- **Purpose:** Localization for solid-color wallpaper plugin config.
- **Important symbols/config:** Very small set: `Color:` and `Select Background Color`.
- **Dependencies & integration role:** Plasma wallpaper configuration UI.
- **Risks:** Low risk; maintain consistency with similar color-picker labels elsewhere.
- **Study notes:** Reuse exact wording used in image wallpaper/background dialogs.

### FILE: `sources/desktop/plasma-workspace/po/sr@latin/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Localization for image/slideshow wallpaper plugin and CLI/file action helpers.
- **Important symbols/config:** Large mixed QML/C++ set: positioning modes, dynamic light/dark/day-night behavior, add/get/select actions, slideshow interval/order, CLI `plasma-apply-wallpaperimage` errors/success, file manager “Set as Wallpaper”.
- **Dependencies & integration role:** Desktop wallpaper UI, command-line wallpaper setter, file item action plugin, slideshow backend.
- **Risks:** Many untranslated/fuzzy strings in high-traffic settings; technical error strings and fill-mode values must remain precise.
- **Study notes:** Audit new dynamic-wallpaper and day-night cycle text first; verify action casing/ellipsis consistency and `%1` error placeholders.

### FILE: `sources/desktop/plasma-workspace/po/sr@latin/plasmashell.po`
- **Purpose:** Localization for core Plasma shell runtime UI/messages (version banner, edit mode, OSD, startup errors, panel actions, shortcuts).
- **Important symbols/config:** Broad C++ coverage (`desktopview.cpp`, `osd.cpp`, `shellcorona.cpp`, `main.cpp`, etc.); includes short OSD strings, warning dialogs, and command-line option descriptions.
- **Dependencies & integration role:** Central shell process messaging and user-facing operational text across desktop/panel workflows.
- **Risks:** Significant drift: translation dated 2016, POT 2026; many new strings untranslated/fuzzy, including critical startup/OpenGL failure and configuration actions.
- **Study notes:** Prioritize OSD/status brevity correctness, edit-mode labels, and crash/startup diagnostics.

### FILE: `sources/desktop/plasma-workspace/po/sr@latin/plasmashellprivateplugin.po`
- **Purpose:** Localization for private shell plugin components (calendar internals, battery naming, widget explorer, timezone selector, session settings).
- **Important symbols/config:** Diverse subsystems: `eventdatadecorator`, `MonthViewHeader.qml`, widget compatibility warnings, category names, “Get New Widgets”, timezone selector labels.
- **Dependencies & integration role:** Shared private UI components backing multiple shell/plasmoid experiences.
- **Risks:** Many untranslated strings and default translator placeholders; compatibility-warning text is complex and easy to mistranslate.
- **Study notes:** Validate technical compatibility messages (`Plasma %1/%2`), widget category taxonomy, and timezone selection accessibility labels.

### FILE: `sources/desktop/plasma-workspace/po/sr@latin/soliduiserver.po`
- **Purpose:** Localization for Solid UI server password prompt for device/resource access.
- **Important symbols/config:** Single key runtime prompt with `%1` resource placeholder.
- **Dependencies & integration role:** Used by hardware/storage access flow requiring authentication.
- **Risks:** Small surface but sensitive UX; prompt must clearly indicate why password is needed.
- **Study notes:** Keep quote style and placeholder handling consistent with system authentication dialogs.

